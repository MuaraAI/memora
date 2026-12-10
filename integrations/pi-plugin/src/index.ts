import {
	buildPayload,
	cwdOf,
	isSubagentContext,
	lastTurnFromMessages,
	loadConfig,
	parseAdditionalContext,
	recordOf,
	runMemoraHook,
	sessionIdOf,
	stringOf,
} from "./core";

/** Minimal structural view of the Pi/OMP extension API this extension uses. */
interface McpServerRegistration {
	command: string;
	args: string[];
	env: Record<string, string>;
}

interface ExtensionApiLike {
	on(event: string, handler: (event: unknown, ctx: unknown) => unknown): unknown;
	registerMcpServer?(name: string, config: McpServerRegistration): unknown;
}

/**
 * Memora extension for Pi and Oh My Pi (OMP).
 *
 * - Tools: registers the `memora mcp` stdio server so the model gets the
 *   full Memora MCP toolset (add/search/list/update/delete, graph, ...).
 * - Always-on recall: `session-start` context is held, then
 *   `before_agent_start` injects per-prompt recall from `memora hook user-prompt`.
 * - Always-on capture: `agent_end` sends the last user/assistant pair to
 *   `memora hook stop` (extraction honors MEMORA_HOOK_INFER on the binary side).
 *
 * Every hook is fail-open with a hard timeout; a missing or slow binary
 * never blocks the turn.
 */
export default function memoraExtension(pi: ExtensionApiLike): void {
	const cfg = loadConfig();
	let pendingContext = "";

	if (typeof pi.registerMcpServer === "function") {
		try {
			pi.registerMcpServer("memora", {
				command: cfg.bin,
				args: ["mcp"],
				env: { MEMORA_USER_ID: cfg.userId, MEMORA_AGENT_ID: cfg.agentId },
			});
		} catch {
			// A `memora` entry in mcp.json takes precedence over the
			// extension registration; lifecycle hooks still work.
		}
	}

	pi.on("session_start", async (_event: unknown, ctx: unknown) => {
		if (isSubagentContext(ctx)) return;
		const out = await runMemoraHook(
			cfg,
			"session-start",
			buildPayload(cfg, { sessionId: sessionIdOf(ctx), cwd: cwdOf(ctx) }),
			cfg.recallTimeoutMs,
		);
		pendingContext = parseAdditionalContext(out);
	});

	pi.on("before_agent_start", async (event: unknown, ctx: unknown) => {
		if (isSubagentContext(ctx)) return;
		const eventRecord = recordOf(event);
		const messageType = stringOf(eventRecord?.messageType);
		if (messageType && messageType !== "user") return;
		let text = pendingContext;
		pendingContext = "";
		const prompt = stringOf(eventRecord?.prompt) ?? "";
		if (!text && prompt.length >= 4) {
			const out = await runMemoraHook(
				cfg,
				"user-prompt",
				buildPayload(cfg, { sessionId: sessionIdOf(ctx), cwd: cwdOf(ctx), prompt }),
				cfg.recallTimeoutMs,
			);
			text = parseAdditionalContext(out);
		}
		if (!text) return;
		return { message: { customType: "memora", content: text, display: false } };
	});

	pi.on("agent_end", async (event: unknown, ctx: unknown) => {
		if (isSubagentContext(ctx)) return;
		const turn = lastTurnFromMessages(recordOf(event)?.messages);
		if (!turn) return;
		await runMemoraHook(
			cfg,
			"stop",
			buildPayload(cfg, {
				sessionId: sessionIdOf(ctx),
				cwd: cwdOf(ctx),
				prompt: turn.prompt || undefined,
				lastAssistant: turn.lastAssistant || undefined,
			}),
			cfg.captureTimeoutMs,
		);
	});
}
