import { afterEach, describe, expect, it, vi } from "vitest";
import { route, type Backends } from "../src/router";

function backends(api: Backends["api"] = async () => new Response("api")) {
  return {
    api: vi.fn(api),
    assets: vi.fn(async () => new Response("asset")),
  };
}

afterEach(() => vi.restoreAllMocks());

describe("route", () => {
  it.each(["/", "/about", "/apiary", "/API/v1/hello"])("serves %s from assets", async (path) => {
    const deps = backends();
    const response = await route(new Request(`http://site.test${path}`), deps);
    expect(await response.text()).toBe("asset");
    expect(deps.api).not.toHaveBeenCalled();
  });

  it.each(["/api", "/api/", "/api/v1/hello?x=1"])("sends %s to the API", async (path) => {
    const deps = backends();
    const response = await route(new Request(`http://site.test${path}`), deps);
    expect(await response.text()).toBe("api");
    expect(deps.assets).not.toHaveBeenCalled();
  });

  it("replaces a client-supplied request ID", async () => {
    const deps = backends();
    await route(new Request("http://site.test/api", { headers: { "x-request-id": "mine" } }), deps);
    const id = deps.api.mock.calls[0]?.[0].headers.get("x-request-id");
    expect(id).toMatch(/^[0-9a-f-]{36}$/);
  });

  it("answers 503 problem+json when the backend fails", async () => {
    vi.spyOn(console, "error").mockImplementation(() => {});
    const deps = backends(async () => {
      throw new Error("Container was not ready");
    });
    const response = await route(new Request("http://site.test/api/v1/hello"), deps);
    expect(response.status).toBe(503);
    expect(response.headers.get("content-type")).toBe("application/problem+json");
    expect(response.headers.get("retry-after")).toBe("5");
    const body = await response.json();
    expect(body).toMatchObject({ status: 503, title: "Service Unavailable" });
    expect(body).toHaveProperty("requestId", response.headers.get("x-request-id"));
    expect(JSON.stringify(body)).not.toContain("Container was not ready");
  });
});
