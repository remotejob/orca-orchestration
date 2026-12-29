import { route } from "./router";

export { ApiContainer } from "./container";
export { BindingsGateway } from "./gateway";

export default {
  fetch(request, env, ctx) {
    return route(request, {
      api: (forwarded) => ctx.exports.ApiContainer.getByName("api").fetch(forwarded),
      assets: (assetRequest) => env.ASSETS.fetch(assetRequest),
    });
  },
} satisfies ExportedHandler<Env>;
