// Package httpapi serves the REST API described in api/openapi.yaml.
package httpapi

import (
	"context"
	"crypto/rand"
	"encoding/json"
	"errors"
	"log/slog"
	"net/http"
	"regexp"
	"runtime/debug"
	"time"
)

// Gateway is the subset of the bindings gateway the API needs.
type Gateway interface {
	Probe(ctx context.Context, requestID string) (string, error)
}

const requestIDHeader = "X-Request-Id"

var validRequestID = regexp.MustCompile(`^[A-Za-z0-9._-]{1,128}$`)

type requestIDKey struct{}

type api struct {
	gateway Gateway
	log     *slog.Logger
}

// New returns the API handler.
func New(g Gateway, log *slog.Logger) http.Handler {
	a := &api{gateway: g, log: log}
	mux := http.NewServeMux()
	a.get(mux, "/healthz", a.healthz)
	a.get(mux, "/api/v1/hello", a.hello)
	mux.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		a.problem(w, r, http.StatusNotFound)
	})
	return a.middleware(mux)
}

// get registers a GET route and a problem+json 405 for every other method.
func (a *api) get(mux *http.ServeMux, path string, h http.HandlerFunc) {
	mux.HandleFunc("GET "+path, h)
	mux.HandleFunc(path, func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Allow", "GET, HEAD")
		a.problem(w, r, http.StatusMethodNotAllowed)
	})
}

func (a *api) healthz(w http.ResponseWriter, r *http.Request) {
	a.writeJSON(w, r, http.StatusOK, "application/json", map[string]string{"status": "ok"})
}

func (a *api) hello(w http.ResponseWriter, r *http.Request) {
	value, err := a.gateway.Probe(r.Context(), requestID(r))
	if err != nil {
		a.log.ErrorContext(r.Context(), "gateway call failed", "requestId", requestID(r), "error", err.Error())
		a.problem(w, r, http.StatusBadGateway)
		return
	}
	type gateway struct {
		Value string `json:"value"`
	}
	a.writeJSON(w, r, http.StatusOK, "application/json", struct {
		Message string  `json:"message"`
		Gateway gateway `json:"gateway"`
	}{"hello from go", gateway{value}})
}

func (a *api) problem(w http.ResponseWriter, r *http.Request, status int) {
	a.writeJSON(w, r, status, "application/problem+json", struct {
		Type      string `json:"type"`
		Title     string `json:"title"`
		Status    int    `json:"status"`
		RequestID string `json:"requestId"`
	}{"about:blank", http.StatusText(status), status, requestID(r)})
}

func (a *api) writeJSON(w http.ResponseWriter, r *http.Request, status int, contentType string, v any) {
	w.Header().Set("Content-Type", contentType)
	w.WriteHeader(status)
	if err := json.NewEncoder(w).Encode(v); err != nil {
		a.log.WarnContext(r.Context(), "write response", "requestId", requestID(r), "error", err.Error())
	}
}

func requestID(r *http.Request) string {
	id, _ := r.Context().Value(requestIDKey{}).(string)
	return id
}

type recorder struct {
	http.ResponseWriter
	status int
}

func (r *recorder) WriteHeader(status int) {
	if r.status == 0 {
		r.status = status
	}
	r.ResponseWriter.WriteHeader(status)
}

func (r *recorder) Write(b []byte) (int, error) {
	if r.status == 0 {
		r.status = http.StatusOK
	}
	return r.ResponseWriter.Write(b)
}

// Unwrap lets http.ResponseController reach the underlying writer.
func (r *recorder) Unwrap() http.ResponseWriter { return r.ResponseWriter }

// middleware assigns the request ID, recovers panics and logs one line per
// request. Query strings, headers and bodies are never logged.
func (a *api) middleware(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		start := time.Now()
		id := r.Header.Get(requestIDHeader)
		if !validRequestID.MatchString(id) {
			id = rand.Text()
		}
		r = r.WithContext(context.WithValue(r.Context(), requestIDKey{}, id))
		rec := &recorder{ResponseWriter: w}
		rec.Header().Set(requestIDHeader, id)

		defer func() {
			if v := recover(); v != nil {
				if err, ok := v.(error); ok && errors.Is(err, http.ErrAbortHandler) {
					panic(v)
				}
				a.log.ErrorContext(r.Context(), "panic", "requestId", id, "panic", v, "stack", string(debug.Stack()))
				if rec.status == 0 {
					a.problem(rec, r, http.StatusInternalServerError)
				}
			}
			a.log.InfoContext(r.Context(), "request", "requestId", id, "method", r.Method,
				"path", r.URL.Path, "status", rec.status, "durationMs", time.Since(start).Milliseconds())
		}()

		next.ServeHTTP(rec, r)
	})
}
