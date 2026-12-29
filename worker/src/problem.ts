export function problem(
  status: number,
  title: string,
  requestId: string,
  options: { detail?: string; headers?: Record<string, string> } = {},
): Response {
  const body = {
    type: "about:blank",
    title,
    status,
    ...(options.detail === undefined ? {} : { detail: options.detail }),
    requestId,
  };
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      ...options.headers,
      "content-type": "application/problem+json",
      "x-request-id": requestId,
    },
  });
}
