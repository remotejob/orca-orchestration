// Command server runs the portfolio API.
//
// "server probe <url>" makes one HTTP request from inside the container and
// reports the outcome. The image has no shell, so this is how egress
// restrictions are checked.
package main

import (
	"cmp"
	"context"
	"errors"
	"fmt"
	"io"
	"log/slog"
	"net"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"

	"github.com/remotejob/orca-orchestration/api/internal/edge"
	"github.com/remotejob/orca-orchestration/api/internal/httpapi"
)

const (
	gatewayTimeout  = 5 * time.Second
	shutdownTimeout = 10 * time.Second
)

func main() {
	if len(os.Args) == 3 && os.Args[1] == "probe" {
		os.Exit(probeURL(os.Args[2], os.Stdout))
	}
	log := slog.New(slog.NewJSONHandler(os.Stdout, nil))
	if err := run(log); err != nil {
		log.Error("server stopped", "error", err.Error())
		os.Exit(1)
	}
}

func run(log *slog.Logger) error {
	gateway, err := edge.NewClient(cmp.Or(os.Getenv("GATEWAY_URL"), edge.DefaultURL), gatewayTimeout)
	if err != nil {
		return err
	}
	ctx, stop := signal.NotifyContext(context.Background(), syscall.SIGTERM, os.Interrupt)
	defer stop()
	l, err := new(net.ListenConfig).Listen(ctx, "tcp", cmp.Or(os.Getenv("ADDR"), ":8080"))
	if err != nil {
		return err
	}

	log.Info("listening", "addr", l.Addr().String())
	err = serve(ctx, newServer(httpapi.New(gateway, log), log), l, shutdownTimeout)
	log.Info("shutdown complete")
	return err
}

// newServer sets the server timeouts. A streaming route must extend its own
// write deadline with http.ResponseController.
func newServer(h http.Handler, log *slog.Logger) *http.Server {
	return &http.Server{
		Handler:           h,
		ReadHeaderTimeout: 5 * time.Second,
		ReadTimeout:       10 * time.Second,
		WriteTimeout:      30 * time.Second,
		IdleTimeout:       60 * time.Second,
		MaxHeaderBytes:    32 << 10,
		ErrorLog:          slog.NewLogLogger(log.Handler(), slog.LevelError),
	}
}

// serve runs srv until ctx is cancelled, then drains in-flight requests.
func serve(ctx context.Context, srv *http.Server, l net.Listener, grace time.Duration) error {
	failed := make(chan error, 1)
	go func() { failed <- srv.Serve(l) }()

	select {
	case err := <-failed:
		return err
	case <-ctx.Done():
	}
	shutdownCtx, cancel := context.WithTimeout(context.Background(), grace)
	defer cancel()
	if err := srv.Shutdown(shutdownCtx); err != nil {
		return errors.Join(err, srv.Close())
	}
	return nil
}

// probeURL returns 0 if any HTTP response arrives and 1 otherwise. The status
// is printed because an egress proxy may answer for a blocked host.
func probeURL(target string, out io.Writer) int {
	client := &http.Client{
		Timeout:       5 * time.Second,
		CheckRedirect: func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse },
	}
	// The target comes from the operator's own command line, never from a request.
	req, err := http.NewRequestWithContext(context.Background(), http.MethodGet, target, nil) //nolint:gosec // G704
	if err != nil {
		_, _ = fmt.Fprintf(out, "unreachable: %v\n", err)
		return 1
	}
	res, err := client.Do(req) //nolint:gosec // G704: see above
	if err != nil {
		_, _ = fmt.Fprintf(out, "unreachable: %v\n", err)
		return 1
	}
	defer func() { _ = res.Body.Close() }()
	body, _ := io.ReadAll(io.LimitReader(res.Body, 200))
	_, _ = fmt.Fprintf(out, "response: status %d, body %q\n", res.StatusCode, body)
	return 0
}
