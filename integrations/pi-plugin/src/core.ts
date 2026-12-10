import { spawn, type ChildProcess } from "node:child_process";

export interface MemoraConfig {
	bin: string;
	userId: string;
	agentId: string;
	recallTimeoutMs: number;
	captureTimeoutMs: number;
}

export interface HookPayload {
	session_id?: string;
	cwd?: string;
	prompt?: string;
	last_assistant_message?: string;
	user_id: string;
}

export type HookEvent = "session-start" | "user-prompt" | "stop" | "flush";

type EnvLike = Record<string, string | undefined>;

function intFromEnv(env: EnvLike, key: string, fallback: number): number {
	const raw = env[key];
	if (!raw) return fallback;
	const n = Number.parseInt(raw, 10);
	return Number.isFinite(n) && n > 0 ? n : fallback;
}

export function loadConfig(env: EnvLike = process.env): MemoraConfig {
	return {
		bin: env.MEMORA_BIN?.trim() || "memora",
		userId: env.MEMORA_USER_ID?.trim() || "default",
		agentId: env.MEMORA_AGENT_ID?.trim() || "pi",
		recallTimeoutMs: intFromEnv(env, "MEMORA_RECALL_TIMEOUT_MS", 8000),
		captureTimeoutMs: intFromEnv(env, "MEMORA_CAPTURE_TIMEOUT_MS", 15000),
	};
}

export function buildPayload(
	cfg: MemoraConfig,
	init: { sessionId?: string; cwd?: string; prompt?: string; lastAssistant?: string } = {},
): HookPayload {
	const payload: HookPayload = { user_id: cfg.userId };
	if (init.sessionId) payload.session_id = init.sessionId;
	if (init.cwd) payload.cwd = init.cwd;
	if (init.prompt) payload.prompt = init.prompt;
	if (init.lastAssistant) payload.last_assistant_message = init.lastAssistant;
	return payload;
}

/**
 * Runs `memora hook <event>` with a JSON payload on stdin.
 * Always resolves (fail-open): spawn errors, missing binary, and
 * timeouts resolve with whatever stdout was collected.
 */
export function runMemoraHook(
	cfg: MemoraConfig,
	event: HookEvent,
	payload: HookPayload,
	timeoutMs: number,
): Promise<string> {
	const { promise, resolve } = Promise.withResolvers<string>();
	let settled = false;
	const finish = (value: string) => {
		if (settled) return;
		settled = true;
		resolve(value);
	};
	let child: ChildProcess;
	try {
		child = spawn(cfg.bin, ["hook", event], {
			env: { ...process.env, MEMORA_USER_ID: cfg.userId, MEMORA_AGENT_ID: cfg.agentId },
			stdio: ["pipe", "pipe", "ignore"],
		});
	} catch {
		finish("");
		return promise;
	}
	let stdout = "";
	const timer = setTimeout(() => {
		try {
			child.kill("SIGKILL");
		} catch {
			// already gone
		}
		finish(stdout);
	}, timeoutMs);
	child.stdout?.setEncoding("utf8");
	child.stdout?.on("data", (chunk: string) => {
		stdout += chunk;
	});
	child.on("error", () => {
		clearTimeout(timer);
		finish(stdout);
	});
	child.on("close", () => {
		clearTimeout(timer);
		finish(stdout);
	});
	child.stdin?.on("error", () => {
		// broken pipe: binary already exited
	});
	child.stdin?.end(JSON.stringify(payload));
	return promise;
}

/** Narrows unknown input to a string-keyed record for checked member reads. */
export function recordOf(value: unknown): Record<string, unknown> | null {
	if (!value || typeof value !== "object") return null;
	const record: Record<string, unknown> = value as Record<string, unknown>;
	return record;
}

export function stringOf(value: unknown): string | undefined {
	return typeof value === "string" && value.length > 0 ? value : undefined;
}

/** Extracts recalled context from `memora hook` JSON output. Empty when nothing was recalled. */
export function parseAdditionalContext(stdout: string): string {
	const text = stdout.trim();
	if (!text) return "";
	let parsed: unknown;
	try {
		parsed = JSON.parse(text) as unknown;
	} catch {
		return text.startsWith("[Memora") ? text : "";
	}
	if (parsed && typeof parsed === "object" && "hookSpecificOutput" in parsed) {
		const output = parsed.hookSpecificOutput;
		if (output && typeof output === "object" && "additionalContext" in output) {
			const ctx = output.additionalContext;
			if (typeof ctx === "string") return ctx;
		}
	}
	return "";
}

export function flattenContent(content: unknown): string {
	if (typeof content === "string") return content;
	if (Array.isArray(content)) {
		return content
			.map((block) => {
				if (typeof block === "string") return block;
				if (block && typeof block === "object") {
					if ("text" in block && typeof block.text === "string") return block.text;
					if ("content" in block && typeof block.content === "string") return block.content;
				}
				return "";
			})
			.join("\n");
	}
	return "";
}

export interface CapturedTurn {
	prompt: string;
	lastAssistant: string;
}

/** Finds the last user text and last assistant text in an agent_end message list. */
export function lastTurnFromMessages(messages: unknown): CapturedTurn | null {
	if (!Array.isArray(messages)) return null;
	let prompt = "";
	let lastAssistant = "";
	for (const m of messages) {
		const msg = recordOf(m);
		if (!msg) continue;
		const role = typeof msg.role === "string" ? msg.role : "";
		const text = flattenContent(msg.content).trim();
		if (!text) continue;
		if (role === "user") prompt = text;
		else if (role === "assistant") lastAssistant = text;
	}
	if (!prompt && !lastAssistant) return null;
	return { prompt, lastAssistant };
}

export function isSubagentContext(ctx: unknown): boolean {
	return recordOf(recordOf(ctx)?.agent)?.kind === "sub";
}

export function sessionIdOf(ctx: unknown): string | undefined {
	try {
		const sessionManager = recordOf(recordOf(ctx)?.sessionManager);
		const getter = sessionManager?.getSessionId;
		if (typeof getter !== "function" || !sessionManager) return undefined;
		return stringOf(Reflect.apply(getter, sessionManager, []));
	} catch {
		return undefined;
	}
}

export function cwdOf(ctx: unknown): string | undefined {
	return stringOf(recordOf(ctx)?.cwd);
}
