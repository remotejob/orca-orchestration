import { describe, expect, it, vi } from "vitest";
import { waitForReady, type ReadinessOptions } from "../src/readiness";

function options(overrides: Partial<ReadinessOptions>): ReadinessOptions {
  return {
    check: async () => {},
    isRunning: () => true,
    timeoutMs: 50,
    attemptTimeoutMs: 10,
    intervalMs: 1,
    ...overrides,
  };
}

describe("waitForReady", () => {
  it("retries until the check passes", async () => {
    const check = vi
      .fn<ReadinessOptions["check"]>()
      .mockRejectedValueOnce(new Error("refused"))
      .mockResolvedValue(undefined);
    await waitForReady(options({ check }));
    expect(check).toHaveBeenCalledTimes(2);
  });

  it("gives up after the deadline", async () => {
    const check = () => Promise.reject(new Error("refused"));
    await expect(waitForReady(options({ check }))).rejects.toThrow("not ready within 50 ms");
  });

  it("aborts a check that hangs", async () => {
    const check = (signal: AbortSignal) =>
      new Promise<void>((_resolve, reject) => {
        signal.addEventListener("abort", () => reject(new Error("aborted")));
      });
    await expect(waitForReady(options({ check }))).rejects.toThrow("not ready within 50 ms");
  });

  it("fails at once when the container has exited", async () => {
    const check = vi.fn<ReadinessOptions["check"]>();
    await expect(waitForReady(options({ check, isRunning: () => false }))).rejects.toThrow("exited");
    expect(check).not.toHaveBeenCalled();
  });
});
