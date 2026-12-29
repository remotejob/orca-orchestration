package main

import (
	"context"
	"io"
	"log/slog"
	"net"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"
)

func TestServeDrainsInFlightRequestsOnCancel(t *testing.T) {
	l, err := new(net.ListenConfig).Listen(context.Background(), "tcp", "127.0.0.1:0")
	if err != nil {
		t.Fatal(err)
	}
	started, release := make(chan struct{}), make(chan struct{})
	srv := newServer(http.HandlerFunc(func(w http.ResponseWriter, _ *http.Request) {
		close(started)
		<-release
		_, _ = io.WriteString(w, "done")
	}), slog.New(slog.DiscardHandler))
	if srv.ReadHeaderTimeout == 0 || srv.ReadTimeout == 0 || srv.WriteTimeout == 0 || srv.IdleTimeout == 0 {
		t.Fatal("server timeouts must be set")
	}

	ctx, cancel := context.WithCancel(context.Background())
	served := make(chan error, 1)
	go func() { served <- serve(ctx, srv, l, 5*time.Second) }()

	body := make(chan string, 1)
	go func() {
		req, err := http.NewRequestWithContext(context.Background(), http.MethodGet, "http://"+l.Addr().String(), nil)
		if err != nil {
			body <- err.Error()
			return
		}
		res, err := http.DefaultClient.Do(req)
		if err != nil {
			body <- err.Error()
			return
		}
		defer func() { _ = res.Body.Close() }()
		b, _ := io.ReadAll(res.Body)
		body <- string(b)
	}()

	<-started
	cancel()
	select {
	case err := <-served:
		t.Fatalf("returned before request finished: %v", err)
	case <-time.After(50 * time.Millisecond):
	}
	close(release)
	if got := <-body; got != "done" {
		t.Fatalf("body %q", got)
	}
	if err := <-served; err != nil {
		t.Fatal(err)
	}
}

func TestProbeURL(t *testing.T) {
	s := httptest.NewServer(http.NotFoundHandler())
	if code := probeURL(s.URL, io.Discard); code != 0 {
		t.Fatalf("reachable: exit %d", code)
	}
	s.Close()
	if code := probeURL(s.URL, io.Discard); code != 1 {
		t.Fatalf("unreachable: exit %d", code)
	}
}
