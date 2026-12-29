import { DurableObject } from "cloudflare:workers";
import { GATEWAY_HOST } from "./probe";
import { waitForReady } from "./readiness";

const PORT = 8080;
const INACTIVITY_TIMEOUT_MS = 10 * 60 * 1000;
const READY_TIMEOUT_MS = 15_000;

export class ApiContainer extends DurableObject<Env> {
  #starting: Promise<void> | undefined;

  override async fetch(request: Request): Promise<Response> {
    // Concurrent requests share one startup and readiness check.
    this.#starting ??= this.#ensureReady().finally(() => {
      this.#starting = undefined;
    });
    await this.#starting;

    const url = new URL(request.url);
    url.protocol = "http:";
    url.host = "container";
    const forwarded = new Request(url, request);
    forwarded.headers.delete("host");
    return this.#container().getTcpPort(PORT).fetch(forwarded);
  }

  #container(): Container {
    if (!this.ctx.container) {
      throw new Error("No container is attached to this Durable Object");
    }
    return this.ctx.container;
  }

  async #ensureReady(): Promise<void> {
    const container = this.#container();
    // Registered every time: a restarted Durable Object must restore it.
    await container.interceptOutboundHttp(GATEWAY_HOST, this.ctx.exports.BindingsGateway);

    if (!container.running) {
      const image = container.images.base;
      if (!image) {
        throw new Error("Container image 'base' is not configured");
      }
      container.start({ image, instance: "lite", enableInternet: false });
      container.monitor().catch((error: unknown) => {
        console.error(JSON.stringify({ message: "container failed", error: String(error) }));
      });
    }
    await container.setInactivityTimeout(INACTIVITY_TIMEOUT_MS);

    const port = container.getTcpPort(PORT);
    try {
      await waitForReady({
        check: async (signal) => {
          const response = await port.fetch("http://container/healthz", { signal });
          await response.body?.cancel();
          if (!response.ok) {
            throw new Error(`/healthz returned ${response.status}`);
          }
        },
        isRunning: () => container.running,
        timeoutMs: READY_TIMEOUT_MS,
        attemptTimeoutMs: 1000,
        intervalMs: 100,
      });
    } catch (error) {
      // Start from scratch on the next request instead of keeping a sick instance.
      if (container.running) {
        await container.destroy("not ready");
      }
      throw error;
    }
  }
}
