[English](cli.md) | [Bahasa Indonesia](cli_ID.md)

# Panduan CLI & Library Memora

## Perintah CLI

```bash
memora serve [--addr 127.0.0.1:8000]     # Jalankan server REST API kompatibel Mem0
memora mcp [--http 127.0.0.1:8001]       # Jalankan server MCP (stdio atau --http)
memora add <teks> --user <id> [--no-infer]
memora search <kueri> --user <id> [--limit 10]
memora list --user <id> [--limit 100]
memora get <memory_id>
memora update <memory_id> <teks_baru>
memora delete <memory_id>
memora history <memory_id>
memora reset
memora lang [en|id]                      # Lihat atau simpan bahasa aktif
memora version
memora help [--lang en|id]
```

## Pengaturan Bahasa (`en` / `id`)

- Override per perintah: `./memora help --lang id`
- Simpan permanen di SQLite settings: `./memora lang id` (atau `MEMORA_LANG=id`)

## Variabel Environment

Lihat [.env.example](../.env.example) untuk seluruh variabel yang didukung (`MEMORA_LANG`, `MEMORA_LLM_*`, `MEMORA_EMBED_*`, `MEMORA_DB_PATH`, `MEMORA_ADDR`, `MEMORA_API_KEY`).

## Menggunakan Memora sebagai Library Mora

```text
import "./src/memory.mr"
import "./src/llm/openai_compat.mr"
import "./src/embedder/openai_compat.mr"

fn main() {
    let cfg = MemoraConfig::from_env()
    let mem = create_memora[OpenAiCompatLlm, OpenAiCompatEmbedder](
        cfg,
        OpenAiCompatLlm { config: cfg.llm },
        OpenAiCompatEmbedder { config: cfg.embedder }
    )
    let scope = MemoryScope { user_id: Some("alice"), agent_id: None, run_id: None }
    print(len(mem.get_all(scope, 10)))
}
```
