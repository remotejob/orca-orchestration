/**
 * Geometry of the architecture diagrams. The words come from docs/content, by stop name.
 * Every diagram is drawn twice: wide for desktop and tall for narrow screens.
 */
export interface Stop {
  x: number;
  y: number;
  /** Position of the label relative to the stop. */
  dx: number;
  dy: number;
  anchor?: "start" | "middle" | "end";
}

export interface Drawing {
  width: number;
  height: number;
  lines: { d: string; dashed?: boolean }[];
  /** Arrow heads: x, y, rotation in degrees. */
  arrows: [number, number, number][];
  stops: Record<string, Stop>;
  /** A label without a stop, in the middle of a loop. */
  centre?: { name: string; x: number; y: number };
}

const above = { dx: -14, dy: -54 };
const below = { dx: 0, dy: 50, anchor: "middle" } as const;
const beside = { dx: 32, dy: -2 };

/** Stops on one straight line, evenly spaced. */
function route(names: string[], direction: "wide" | "tall"): Drawing {
  const stops: Record<string, Stop> = {};
  const arrows: Drawing["arrows"] = [];
  const last = names.length - 1;
  if (direction === "wide") {
    // Labels alternate below and above the line, so long ones do not meet.
    const step = 760 / last;
    names.forEach((name, i) => {
      const anchor = i === 0 ? "start" : i === last ? "end" : "middle";
      stops[name] = { x: 110 + i * step, y: 90, dx: i === 0 ? -14 : i === last ? 14 : 0, dy: i % 2 ? -54 : 54, anchor };
      if (i > 0) arrows.push([110 + (i - 0.5) * step, 90, 0]);
    });
    return { width: 980, height: 180, lines: [{ d: "M110 90H870" }], arrows, stops };
  }
  names.forEach((name, i) => {
    stops[name] = { x: 24, y: 30 + i * 100, ...beside };
    if (i > 0) arrows.push([24, 30 + (i - 0.5) * 100, 90]);
  });
  const end = 30 + last * 100;
  return { width: 354, height: end + 40, lines: [{ d: `M24 30V${end}` }], arrows, stops };
}

const wideLoop = {
  width: 980,
  height: 440,
  arrows: [
    [514, 114, -45],
    [726, 114, 45],
    [726, 326, 135],
    [514, 326, 225],
  ] satisfies Drawing["arrows"],
  ring: "M470 220a150 150 0 1 1 300 0a150 150 0 1 1 -300 0",
  stops: {
    model: { x: 620, y: 70, dx: 26, dy: -34 },
    tools: { x: 770, y: 220, dx: 30, dy: 0 },
    result: { x: 620, y: 370, dx: 34, dy: 22 },
  },
};

const tallLoop = {
  arrows: [
    [46, 316, -45],
    [154, 316, 45],
    [154, 424, 135],
    [46, 424, 225],
  ] satisfies Drawing["arrows"],
  ring: "M24 370a76 76 0 1 1 152 0a76 76 0 1 1 -152 0",
  stops: {
    agent: { x: 24, y: 370, dx: 26, dy: -4 },
    model: { x: 100, y: 294, dx: 22, dy: -32 },
    tools: { x: 176, y: 370, dx: 24, dy: -2 },
    result: { x: 100, y: 446, dx: 22, dy: 36 },
  },
};

const power = {
  wide: route(["request", "plinth", "llama", "card"], "wide"),
  tall: route(["request", "plinth", "llama", "card"], "tall"),
};

export const diagrams: Record<string, { wide: Drawing; tall: Drawing }> = {
  "ai-agents-in-go": {
    wide: {
      width: wideLoop.width,
      height: wideLoop.height,
      lines: [{ d: "M40 220H470" }, { d: wideLoop.ring }, { d: "M470 220V400H330", dashed: true }],
      arrows: wideLoop.arrows,
      stops: {
        you: { x: 40, y: 220, ...above },
        chat: { x: 240, y: 220, ...below },
        agent: { x: 470, y: 220, dx: -30, dy: -54, anchor: "end" },
        ...wideLoop.stops,
        memory: { x: 330, y: 400, dx: -30, dy: 0, anchor: "end" },
      },
      centre: { name: "loop", x: 620, y: 216 },
    },
    tall: {
      width: 380,
      height: 640,
      lines: [{ d: "M24 30V370" }, { d: tallLoop.ring }, { d: "M24 370V600", dashed: true }],
      arrows: tallLoop.arrows,
      stops: {
        you: { x: 24, y: 30, ...beside },
        chat: { x: 24, y: 125, ...beside },
        ...tallLoop.stops,
        memory: { x: 24, y: 600, ...beside },
      },
    },
  },
  "simple-harness-agent": {
    wide: {
      width: wideLoop.width,
      height: wideLoop.height,
      lines: [{ d: "M40 220H470" }, { d: wideLoop.ring }, { d: "M250 380H470V220", dashed: true }],
      arrows: wideLoop.arrows,
      stops: {
        cli: { x: 40, y: 220, ...above },
        config: { x: 250, y: 380, dx: -30, dy: 0, anchor: "end" },
        agent: { x: 470, y: 220, dx: -30, dy: -54, anchor: "end" },
        ...wideLoop.stops,
      },
    },
    tall: {
      width: 380,
      height: 530,
      lines: [{ d: "M24 125V370" }, { d: tallLoop.ring }, { d: "M24 30V125", dashed: true }],
      arrows: tallLoop.arrows,
      stops: {
        config: { x: 24, y: 30, ...beside },
        cli: { x: 24, y: 125, ...beside },
        ...tallLoop.stops,
      },
    },
  },
  "gpu-homelab-use": {
    wide: {
      ...power.wide,
      height: 330,
      lines: [...power.wide.lines, { d: "M110 240H617" }],
      arrows: [...power.wide.arrows, [363, 240, 0]],
      stops: {
        ...power.wide.stops,
        service: { x: 110, y: 240, dx: -14, dy: 54 },
        screen: { x: 617, y: 240, dx: 0, dy: 54, anchor: "middle" },
      },
    },
    tall: {
      ...power.tall,
      height: 590,
      lines: [...power.tall.lines, { d: "M24 450V550" }],
      arrows: [...power.tall.arrows, [24, 500, 90]],
      stops: {
        ...power.tall.stops,
        service: { x: 24, y: 450, ...beside },
        screen: { x: 24, y: 550, ...beside },
      },
    },
  },
  "sandbox-sdk-cloudflare": {
    wide: route(["request", "worker", "object", "container"], "wide"),
    tall: route(["request", "worker", "object", "container"], "tall"),
  },
  "openai-sdk-cloudflare": {
    wide: {
      width: 1010,
      height: 310,
      lines: [{ d: "M50 150H790" }, { d: "M600 150L690 40H790" }, { d: "M600 150L690 260H790", dashed: true }],
      arrows: [
        [142, 150, 0],
        [325, 150, 0],
        [508, 150, 0],
        [735, 40, 0],
        [715, 150, 0],
        [735, 260, 0],
      ],
      stops: {
        list: { x: 50, y: 150, dx: -14, dy: 54 },
        program: { x: 234, y: 150, dx: 0, dy: -54, anchor: "middle" },
        library: { x: 417, y: 150, dx: 0, dy: 54, anchor: "middle" },
        gateway: { x: 600, y: 150, dx: 8, dy: -54, anchor: "end" },
        openai: { x: 790, y: 40, ...beside },
        google: { x: 790, y: 150, ...beside },
        workers: { x: 790, y: 260, ...beside },
      },
    },
    tall: {
      width: 354,
      height: 670,
      lines: [
        { d: "M24 30V330" },
        { d: "M24 330V370L84 430V530" },
        { d: "M84 530V630", dashed: true },
      ],
      arrows: [
        [24, 80, 90],
        [24, 180, 90],
        [24, 280, 90],
        [24, 364, 90],
      ],
      stops: {
        list: { x: 24, y: 30, ...beside },
        program: { x: 24, y: 130, ...beside },
        library: { x: 24, y: 230, ...beside },
        gateway: { x: 24, y: 330, ...beside },
        openai: { x: 84, y: 430, ...beside },
        google: { x: 84, y: 530, ...beside },
        workers: { x: 84, y: 630, ...beside },
      },
    },
  },
};
