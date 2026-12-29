import { describe, expect, it } from "vitest";
import { GATEWAY_HOST, handleGatewayRequest } from "../src/probe";

const url = `http://${GATEWAY_HOST}`;

describe("handleGatewayRequest", () => {
  it("answers the probe with the fixed value", async () => {
    const response = handleGatewayRequest(new Request(`${url}/v1/probe`));
    expect(response.status).toBe(200);
    expect(await response.json()).toEqual({ value: "gateway-ok" });
  });

  it.each([
    ["GET", "/other", 404],
    ["POST", "/v1/probe", 405],
  ])("rejects %s %s with %i", (method, path, status) => {
    const response = handleGatewayRequest(new Request(url + path, { method }));
    expect(response.status).toBe(status);
    expect(response.headers.get("content-type")).toBe("application/problem+json");
  });
});
