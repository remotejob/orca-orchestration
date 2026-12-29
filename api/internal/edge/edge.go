// Package edge is the client for the bindings gateway, the only way the
// container reaches Cloudflare services.
package edge

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"strings"
	"time"
)

// DefaultURL is the internal hostname the Worker intercepts.
const DefaultURL = "http://bindings.internal"

const maxResponseBytes = 64 << 10

// Client calls the bindings gateway over HTTP.
type Client struct {
	base string
	http *http.Client
}

// NewClient returns a gateway client. Each call is bounded by timeout.
func NewClient(baseURL string, timeout time.Duration) (*Client, error) {
	u, err := url.Parse(baseURL)
	if err != nil || (u.Scheme != "http" && u.Scheme != "https") || u.Host == "" {
		return nil, fmt.Errorf("invalid gateway URL %q", baseURL)
	}
	t := http.DefaultTransport.(*http.Transport).Clone()
	t.Proxy = nil
	return &Client{
		base: strings.TrimSuffix(u.String(), "/"),
		http: &http.Client{
			Transport: t,
			Timeout:   timeout,
			// The gateway never redirects; following one could leave it.
			CheckRedirect: func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse },
		},
	}, nil
}

// Probe returns the fixed value served by the gateway.
func (c *Client) Probe(ctx context.Context, requestID string) (string, error) {
	req, err := http.NewRequestWithContext(ctx, http.MethodGet, c.base+"/v1/probe", nil)
	if err != nil {
		return "", fmt.Errorf("gateway probe: %w", err)
	}
	req.Header.Set("X-Request-Id", requestID)
	res, err := c.http.Do(req)
	if err != nil {
		return "", fmt.Errorf("gateway probe: %w", err)
	}
	defer func() { _ = res.Body.Close() }()
	if res.StatusCode != http.StatusOK {
		return "", fmt.Errorf("gateway probe: status %d", res.StatusCode)
	}
	var body struct {
		Value string `json:"value"`
	}
	if err := json.NewDecoder(io.LimitReader(res.Body, maxResponseBytes)).Decode(&body); err != nil {
		return "", fmt.Errorf("gateway probe: decode: %w", err)
	}
	if body.Value == "" {
		return "", errors.New("gateway probe: empty value")
	}
	return body.Value, nil
}
