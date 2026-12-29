package httpapi_test

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"log/slog"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/remotejob/orca-orchestration/api/internal/httpapi"
)

type fakeGateway struct {
	value string
	err   error
}

func (f fakeGateway) Probe(context.Context, string) (string, error) { return f.value, f.err }

type panicGateway struct{}

func (panicGateway) Probe(context.Context, string) (string, error) { panic("boom") }

func do(g httpapi.Gateway, logs *bytes.Buffer, method, target, requestID string) *httptest.ResponseRecorder {
	h := httpapi.New(g, slog.New(slog.NewJSONHandler(logs, nil)))
	r := httptest.NewRequestWithContext(context.Background(), method, target, nil)
	if requestID != "" {
		r.Header.Set("X-Request-Id", requestID)
	}
	w := httptest.NewRecorder()
	h.ServeHTTP(w, r)
	return w
}

func problem(t *testing.T, w *httptest.ResponseRecorder, status int) map[string]any {
	t.Helper()
	if w.Code != status {
		t.Fatalf("status %d, want %d", w.Code, status)
	}
	if ct := w.Header().Get("Content-Type"); ct != "application/problem+json" {
		t.Fatalf("content type %q", ct)
	}
	var p map[string]any
	if err := json.Unmarshal(w.Body.Bytes(), &p); err != nil {
		t.Fatal(err)
	}
	if p["status"] != float64(status) || p["title"] == "" || p["requestId"] != w.Header().Get("X-Request-Id") || p["requestId"] == "" {
		t.Fatalf("problem %v", p)
	}
	return p
}

func TestHealthz(t *testing.T) {
	w := do(fakeGateway{err: errors.New("down")}, &bytes.Buffer{}, "GET", "/healthz", "")
	if w.Code != http.StatusOK {
		t.Fatalf("status %d", w.Code)
	}
}

func TestHello(t *testing.T) {
	logs := &bytes.Buffer{}
	w := do(fakeGateway{value: "fixed"}, logs, "GET", "/api/v1/hello", "abc-123")
	want := `{"message":"hello from go","gateway":{"value":"fixed"}}`
	if w.Code != 200 || strings.TrimSpace(w.Body.String()) != want {
		t.Fatalf("%d %s", w.Code, w.Body)
	}
	if w.Header().Get("Content-Type") != "application/json" || w.Header().Get("X-Request-Id") != "abc-123" {
		t.Fatalf("headers %v", w.Header())
	}
	var entry map[string]any
	if err := json.Unmarshal(logs.Bytes(), &entry); err != nil {
		t.Fatal(err)
	}
	if entry["requestId"] != "abc-123" || entry["status"] != float64(200) || entry["path"] != "/api/v1/hello" {
		t.Fatalf("log %v", entry)
	}
}

func TestHelloGatewayFailure(t *testing.T) {
	logs := &bytes.Buffer{}
	w := do(fakeGateway{err: errors.New("secret-upstream-detail")}, logs, "GET", "/api/v1/hello", "")
	problem(t, w, http.StatusBadGateway)
	if strings.Contains(w.Body.String(), "secret-upstream-detail") {
		t.Fatal("internal error leaked to client")
	}
	if !strings.Contains(logs.String(), "secret-upstream-detail") {
		t.Fatal("cause not logged")
	}
}

func TestInvalidRequestIDIsReplaced(t *testing.T) {
	for _, id := range []string{"bad id\n", strings.Repeat("a", 200)} {
		w := do(fakeGateway{value: "v"}, &bytes.Buffer{}, "GET", "/api/v1/hello", id)
		if got := w.Header().Get("X-Request-Id"); got == "" || got == id {
			t.Fatalf("id %q", got)
		}
	}
}

func TestNotFoundAndMethodNotAllowed(t *testing.T) {
	problem(t, do(fakeGateway{}, &bytes.Buffer{}, "GET", "/nope", ""), http.StatusNotFound)
	w := do(fakeGateway{}, &bytes.Buffer{}, "POST", "/api/v1/hello", "")
	problem(t, w, http.StatusMethodNotAllowed)
	if w.Header().Get("Allow") != "GET, HEAD" {
		t.Fatalf("allow %q", w.Header().Get("Allow"))
	}
}

func TestPanicBecomesProblem(t *testing.T) {
	problem(t, do(panicGateway{}, &bytes.Buffer{}, "GET", "/api/v1/hello", ""), http.StatusInternalServerError)
}
