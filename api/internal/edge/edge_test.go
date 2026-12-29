package edge_test

import (
	"context"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"

	"github.com/remotejob/orca-orchestration/api/internal/edge"
)

func server(t *testing.T, h http.HandlerFunc) string {
	t.Helper()
	s := httptest.NewServer(h)
	t.Cleanup(s.Close)
	return s.URL
}

func TestProbe(t *testing.T) {
	url := server(t, func(w http.ResponseWriter, r *http.Request) {
		if r.Method != http.MethodGet || r.URL.Path != "/v1/probe" || r.Header.Get("X-Request-Id") != "req-1" {
			t.Errorf("unexpected request %s %s id=%q", r.Method, r.URL.Path, r.Header.Get("X-Request-Id"))
		}
		_, _ = w.Write([]byte(`{"value":"fixed"}`))
	})
	c, err := edge.NewClient(url+"/", time.Second)
	if err != nil {
		t.Fatal(err)
	}
	got, err := c.Probe(context.Background(), "req-1")
	if err != nil || got != "fixed" {
		t.Fatalf("got %q, %v", got, err)
	}
}

func TestProbeFailures(t *testing.T) {
	cases := map[string]http.HandlerFunc{
		"status": func(w http.ResponseWriter, _ *http.Request) {
			http.Error(w, `{"value":"x"}`, http.StatusInternalServerError)
		},
		"not json":    func(w http.ResponseWriter, _ *http.Request) { _, _ = w.Write([]byte("nope")) },
		"empty value": func(w http.ResponseWriter, _ *http.Request) { _, _ = w.Write([]byte(`{}`)) },
		"redirect": func(w http.ResponseWriter, r *http.Request) {
			http.Redirect(w, r, "https://example.com/", http.StatusFound)
		},
		"timeout": func(_ http.ResponseWriter, r *http.Request) { <-r.Context().Done() },
	}
	for name, h := range cases {
		t.Run(name, func(t *testing.T) {
			c, err := edge.NewClient(server(t, h), 50*time.Millisecond)
			if err != nil {
				t.Fatal(err)
			}
			if v, err := c.Probe(context.Background(), "id"); err == nil {
				t.Fatalf("want error, got %q", v)
			}
		})
	}
}

func TestNewClientRejectsBadURL(t *testing.T) {
	for _, u := range []string{"", "bindings.internal", "ftp://x", "http://"} {
		if _, err := edge.NewClient(u, time.Second); err == nil {
			t.Errorf("%q: want error", u)
		}
	}
}
