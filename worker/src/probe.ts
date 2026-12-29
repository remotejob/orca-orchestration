import { problem } from "./problem";

export const GATEWAY_HOST = "bindings.internal";

/** Architecture probe: a fixed answer proves the container reached the Worker. */
export function handleGatewayRequest(request: Request): Response {
  const { pathname } = new URL(request.url);
  const requestId = request.headers.get("x-request-id") ?? crypto.randomUUID();
  if (pathname !== "/v1/probe") {
    return problem(404, "Not Found", requestId);
  }
  if (request.method !== "GET") {
    return problem(405, "Method Not Allowed", requestId, { headers: { allow: "GET" } });
  }
  return Response.json({ value: "gateway-ok" });
}
