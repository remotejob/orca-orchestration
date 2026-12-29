import { WorkerEntrypoint } from "cloudflare:workers";
import { handleGatewayRequest } from "./probe";

/** Reachable only from the container, through its outbound intercept. */
export class BindingsGateway extends WorkerEntrypoint<Env> {
  override fetch(request: Request): Response {
    return handleGatewayRequest(request);
  }
}
