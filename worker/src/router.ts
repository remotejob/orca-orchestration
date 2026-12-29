import { problem } from "./problem";

export interface Backends {
  api(request: Request): Promise<Response>;
  assets(request: Request): Promise<Response>;
}

export async function route(request: Request, backends: Backends): Promise<Response> {
  const { pathname } = new URL(request.url);
  if (pathname !== "/api" && !pathname.startsWith("/api/")) {
    return backends.assets(request);
  }

  // Always issued here so that a client cannot choose the ID that reaches the logs.
  const requestId = crypto.randomUUID();
  const forwarded = new Request(request);
  forwarded.headers.set("x-request-id", requestId);
  try {
    return await backends.api(forwarded);
  } catch (error) {
    console.error(JSON.stringify({ message: "api unavailable", requestId, error: String(error) }));
    return problem(503, "Service Unavailable", requestId, {
      detail: "The API backend is unavailable. Try again shortly.",
      headers: { "retry-after": "5" },
    });
  }
}
