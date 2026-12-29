export interface ReadinessOptions {
  /** Resolves when the backend is healthy; rejects otherwise. */
  check(signal: AbortSignal): Promise<void>;
  /** False once the container has exited or failed to start. */
  isRunning(): boolean;
  timeoutMs: number;
  attemptTimeoutMs: number;
  intervalMs: number;
}

export async function waitForReady(options: ReadinessOptions): Promise<void> {
  const deadline = Date.now() + options.timeoutMs;
  let lastError: unknown;
  do {
    if (!options.isRunning()) {
      throw new Error("Container exited before it became ready", { cause: lastError });
    }
    const remaining = Math.max(1, deadline - Date.now());
    try {
      await options.check(AbortSignal.timeout(Math.min(options.attemptTimeoutMs, remaining)));
      return;
    } catch (error) {
      lastError = error;
    }
    await new Promise((resolve) => setTimeout(resolve, options.intervalMs));
  } while (Date.now() < deadline);
  throw new Error(`Container was not ready within ${options.timeoutMs} ms`, { cause: lastError });
}
