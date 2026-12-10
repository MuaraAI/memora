// Memora always-on lifecycle plugin for OpenCode (V1 plugin API).
//
// Install: copy or symlink this file to ~/.config/opencode/plugins/memora.js
// (global) or .opencode/plugins/memora.js (per project). Explicit memory
// tools come from the MCP server in opencode.json (`memora mcp`); this
// plugin only wires the automatic recall/capture hooks through the
// `memora hook` CLI, mirroring the Claude Code / Cursor plugins.
//
// Every hook call is fail-open with a hard timeout: a missing or slow
// `memora` binary never blocks a turn.

import { spawn } from "node:child_process";

const BIN = process.env.MEMORA_BIN?.trim() || "memora";
const USER_ID = process.env.MEMORA_USER_ID?.trim() || "default";
const AGENT_ID = process.env.MEMORA_AGENT_ID?.trim() || "opencode";
const RECALL_TIMEOUT_MS = intFromEnv("MEMORA_RECALL_TIMEOUT_MS", 8000);
const CAPTURE_TIMEOUT_MS = intFromEnv("MEMORA_CAPTURE_TIMEOUT_MS", 15000);

function intFromEnv(key, fallback) {
  const n = Number.parseInt(process.env[key] ?? "", 10);
  return Number.isFinite(n) && n > 0 ? n : fallback;
}

function runHook(eventName, payload, timeoutMs) {
  return new Promise((resolve) => {
    let settled = false;
    const finish = (value) => {
      if (settled) return;
      settled = true;
      resolve(value);
    };
    let child;
    try {
      child = spawn(BIN, ["hook", eventName], {
        env: { ...process.env, MEMORA_USER_ID: USER_ID, MEMORA_AGENT_ID: AGENT_ID },
        stdio: ["pipe", "pipe", "ignore"],
      });
    } catch {
      finish("");
      return;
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
    child.stdout?.on("data", (chunk) => {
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
    child.stdin?.on("error", () => {});
    child.stdin?.end(JSON.stringify({ user_id: USER_ID, ...payload }));
  });
}

function parseAdditionalContext(stdout) {
  const text = (stdout ?? "").trim();
  if (!text) return "";
  try {
    const parsed = JSON.parse(text);
    const ctx = parsed?.hookSpecificOutput?.additionalContext;
    return typeof ctx === "string" ? ctx : "";
  } catch {
    return text.startsWith("[Memora") ? text : "";
  }
}

function textOfParts(parts) {
  if (!Array.isArray(parts)) return "";
  return parts
    .map((part) => {
      if (typeof part === "string") return part;
      if (part && typeof part === "object" && part.type === "text" && typeof part.text === "string") {
        return part.text;
      }
      return "";
    })
    .filter(Boolean)
    .join("\n")
    .trim();
}

function extractTurn(messages) {
  let prompt = "";
  let lastAssistant = "";
  if (!Array.isArray(messages)) return { prompt, lastAssistant };
  for (const item of messages) {
    const role = item?.info?.role ?? item?.role;
    const text = textOfParts(item?.parts) || (typeof item?.content === "string" ? item.content : "");
    if (!text.trim()) continue;
    if (role === "user") prompt = text.trim();
    else if (role === "assistant") lastAssistant = text.trim();
  }
  return { prompt, lastAssistant };
}

export const MemoraPlugin = async ({ client, directory } = {}) => {
  const pendingBySession = new Map();
  const lastUserBySession = new Map();
  const lastAssistantBySession = new Map();

  async function capture(sessionID) {
    let { prompt, lastAssistant } = {
      prompt: lastUserBySession.get(sessionID) ?? "",
      lastAssistant: lastAssistantBySession.get(sessionID) ?? "",
    };
    if (client?.session?.messages && sessionID) {
      try {
        const res = await client.session.messages({ path: { id: sessionID } });
        const list = res?.data ?? res?.messages ?? res;
        const turn = extractTurn(list);
        if (turn.prompt) prompt = turn.prompt;
        if (turn.lastAssistant) lastAssistant = turn.lastAssistant;
      } catch {
        // fall back to tracked texts above
      }
    }
    if (!prompt && !lastAssistant) return;
    await runHook(
      "stop",
      {
        session_id: sessionID,
        cwd: directory,
        prompt: prompt || undefined,
        last_assistant_message: lastAssistant || undefined,
      },
      CAPTURE_TIMEOUT_MS,
    );
  }

  return {
    "chat.message": async (input, output) => {
      try {
        const sessionID = input?.sessionID;
        const promptText =
          textOfParts(output?.parts) ||
          (typeof output?.message?.content === "string" ? output.message.content : "");
        if (sessionID && promptText) lastUserBySession.set(sessionID, promptText);

        let recalled = sessionID ? pendingBySession.get(sessionID) ?? "" : "";
        if (sessionID) pendingBySession.delete(sessionID);
        if (!recalled && promptText.length >= 4) {
          const out = await runHook(
            "user-prompt",
            { session_id: sessionID, cwd: directory, prompt: promptText },
            RECALL_TIMEOUT_MS,
          );
          recalled = parseAdditionalContext(out);
        }
        if (recalled && Array.isArray(output?.parts)) {
          output.parts.push({ type: "text", text: recalled, synthetic: true });
        }
      } catch {
        // fail-open: never break the turn
      }
    },

    event: async ({ event } = {}) => {
      try {
        const type = event?.type;
        const props = event?.properties ?? {};
        const sessionID = props.sessionID ?? props.info?.id;
        if (type === "session.created" && sessionID) {
          const out = await runHook(
            "session-start",
            { session_id: sessionID, cwd: directory },
            RECALL_TIMEOUT_MS,
          );
          const recalled = parseAdditionalContext(out);
          if (recalled) pendingBySession.set(sessionID, recalled);
        } else if (type === "message.part.updated") {
          const part = props.part;
          if (sessionID && part?.type === "text" && typeof part.text === "string" && part.text) {
            lastAssistantBySession.set(sessionID, part.text);
          }
        } else if (type === "session.idle" && sessionID) {
          await capture(sessionID);
        }
      } catch {
        // fail-open
      }
    },
  };
};

export default MemoraPlugin;
