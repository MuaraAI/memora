#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef _WIN32
#include <windows.h>
typedef HMODULE memora_dl_t;
static memora_dl_t memora_dlopen(const char* p) { return LoadLibraryA(p); }
static void* memora_dlsym(memora_dl_t h, const char* s) { return (void*)GetProcAddress(h, s); }
static void memora_dlclose(memora_dl_t h) { if (h) FreeLibrary(h); }
#else
#include <dlfcn.h>
typedef void* memora_dl_t;
static memora_dl_t memora_dlopen(const char* p) { return dlopen(p, RTLD_LAZY | RTLD_GLOBAL); }
static void* memora_dlsym(memora_dl_t h, const char* s) { return dlsym(h, s); }
static void memora_dlclose(memora_dl_t h) { if (h) dlclose(h); }
#endif

typedef struct { unsigned char raw[256]; } memora_opaque_params_t;

typedef void (*fn_backend_init_t)(void);
typedef memora_opaque_params_t (*fn_model_default_params_t)(void);
typedef void* (*fn_model_load_t)(const char* path, memora_opaque_params_t params);
typedef void (*fn_model_free_t)(void* model);
typedef memora_opaque_params_t (*fn_ctx_default_params_t)(void);
typedef void* (*fn_init_from_model_t)(void* model, memora_opaque_params_t params);
typedef void (*fn_free_ctx_t)(void* ctx);
typedef void (*fn_set_embeddings_t)(void* ctx, unsigned char embeddings);
typedef const void* (*fn_model_get_vocab_t)(const void* model);
typedef int32_t (*fn_model_n_embd_t)(const void* model);
typedef int32_t (*fn_tokenize_t)(const void* vocab, const char* text, int32_t text_len, int32_t* tokens, int32_t n_tokens_max, unsigned char add_special, unsigned char parse_special);
typedef memora_opaque_params_t (*fn_batch_get_one_t)(int32_t* tokens, int32_t n_tokens);
typedef int32_t (*fn_decode_t)(void* ctx, memora_opaque_params_t batch);
typedef float* (*fn_get_embeddings_seq_t)(void* ctx, int32_t seq_id);
typedef float* (*fn_get_embeddings_t)(void* ctx);
typedef unsigned char (*fn_vocab_is_eog_t)(const void* vocab, int32_t token);
typedef int32_t (*fn_token_to_piece_t)(const void* vocab, int32_t token, char* buf, int32_t length, int32_t lstrip, unsigned char special);
typedef memora_opaque_params_t (*fn_sampler_chain_def_t)(void);
typedef void* (*fn_sampler_chain_init_t)(memora_opaque_params_t params);
typedef void (*fn_sampler_chain_add_t)(void* chain, void* smpl);
typedef void* (*fn_sampler_init_greedy_t)(void);
typedef int32_t (*fn_sampler_sample_t)(void* smpl, void* ctx, int32_t idx);
typedef void (*fn_sampler_free_t)(void* smpl);

static memora_dl_t g_dl = NULL;
static char g_loaded_lib[512] = {0};
static char g_loaded_model[1024] = {0};
static void* g_model = NULL;
static void* g_ctx = NULL;
static int32_t g_n_embd = 0;

static fn_model_free_t g_free_model = NULL;
static fn_free_ctx_t g_free_ctx = NULL;
static fn_model_get_vocab_t g_get_vocab = NULL;
static fn_tokenize_t g_tokenize = NULL;
static fn_batch_get_one_t g_batch_get_one = NULL;
static fn_decode_t g_decode = NULL;
static fn_get_embeddings_seq_t g_get_emb_seq = NULL;
static fn_get_embeddings_t g_get_emb = NULL;

static const char* make_err(const char* msg) {
    size_t n = strlen(msg) + 8;
    char* buf = (char*)malloc(n);
    if (!buf) return "ERR:out_of_memory";
    snprintf(buf, n, "ERR:%s", msg);
    return buf;
}

const char* memora_gguf_embed_json(const char* lib_path, const char* model_path, const char* text, int64_t max_dims) {
    if (!model_path || !model_path[0]) return make_err("MEMORA_GGUF_PATH is empty");
    if (!text) text = "";

    const char* req_lib = (lib_path && lib_path[0]) ? lib_path : "libllama.so";
    if (!g_dl || strcmp(g_loaded_lib, req_lib) != 0) {
        if (g_ctx && g_free_ctx) { g_free_ctx(g_ctx); g_ctx = NULL; }
        if (g_model && g_free_model) { g_free_model(g_model); g_model = NULL; }
        if (g_dl) { memora_dlclose(g_dl); g_dl = NULL; }

        g_dl = memora_dlopen(req_lib);
        if (!g_dl && strcmp(req_lib, "libllama.so") == 0) {
            g_dl = memora_dlopen("/usr/local/lib/ollama/libllama.so");
        }
        if (!g_dl) return make_err("Failed to dlopen libllama.so; set MEMORA_LLAMA_LIB");
        snprintf(g_loaded_lib, sizeof(g_loaded_lib), "%s", req_lib);

        fn_backend_init_t backend_init = (fn_backend_init_t)memora_dlsym(g_dl, "llama_backend_init");
        if (backend_init) backend_init();

        g_free_model = (fn_model_free_t)memora_dlsym(g_dl, "llama_free_model");
        g_free_ctx = (fn_free_ctx_t)memora_dlsym(g_dl, "llama_free");
        g_get_vocab = (fn_model_get_vocab_t)memora_dlsym(g_dl, "llama_model_get_vocab");
        g_tokenize = (fn_tokenize_t)memora_dlsym(g_dl, "llama_tokenize");
        g_batch_get_one = (fn_batch_get_one_t)memora_dlsym(g_dl, "llama_batch_get_one");
        g_decode = (fn_decode_t)memora_dlsym(g_dl, "llama_decode");
        g_get_emb_seq = (fn_get_embeddings_seq_t)memora_dlsym(g_dl, "llama_get_embeddings_seq");
        g_get_emb = (fn_get_embeddings_t)memora_dlsym(g_dl, "llama_get_embeddings");
    }

    if (!g_get_vocab || !g_tokenize || !g_batch_get_one || !g_decode || (!g_get_emb_seq && !g_get_emb)) {
        return make_err("Required llama.cpp embedding symbols not found in shared library");
    }

    if (!g_model || !g_ctx || strcmp(g_loaded_model, model_path) != 0) {
        if (g_ctx && g_free_ctx) { g_free_ctx(g_ctx); g_ctx = NULL; }
        if (g_model && g_free_model) { g_free_model(g_model); g_model = NULL; }

        fn_model_default_params_t model_def = (fn_model_default_params_t)memora_dlsym(g_dl, "llama_model_default_params");
        fn_model_load_t model_load = (fn_model_load_t)memora_dlsym(g_dl, "llama_model_load_from_file");
        fn_ctx_default_params_t ctx_def = (fn_ctx_default_params_t)memora_dlsym(g_dl, "llama_context_default_params");
        fn_init_from_model_t init_ctx = (fn_init_from_model_t)memora_dlsym(g_dl, "llama_init_from_model");
        fn_set_embeddings_t set_emb = (fn_set_embeddings_t)memora_dlsym(g_dl, "llama_set_embeddings");
        fn_model_n_embd_t model_n_embd = (fn_model_n_embd_t)memora_dlsym(g_dl, "llama_model_n_embd");

        if (!model_def || !model_load || !ctx_def || !init_ctx || !model_n_embd) {
            return make_err("Missing llama_model/context init symbols");
        }

        memora_opaque_params_t mp = model_def();
        g_model = model_load(model_path, mp);
        if (!g_model) return make_err("llama_model_load_from_file failed");

        memora_opaque_params_t cp = ctx_def();
        g_ctx = init_ctx(g_model, cp);
        if (!g_ctx) return make_err("llama_init_from_model failed");

        if (set_emb) set_emb(g_ctx, 1);
        g_n_embd = model_n_embd(g_model);
        if (g_n_embd <= 0) return make_err("Model returned invalid n_embd");
        snprintf(g_loaded_model, sizeof(g_loaded_model), "%s", model_path);
    }

    const void* vocab = g_get_vocab(g_model);
    if (!vocab) return make_err("llama_model_get_vocab returned NULL");

    int32_t text_len = (int32_t)strlen(text);
    int32_t cap = text_len + 16;
    if (cap < 64) cap = 64;
    int32_t* tokens = (int32_t*)malloc((size_t)cap * sizeof(int32_t));
    if (!tokens) return make_err("Out of memory allocating tokens");

    int32_t n_tok = g_tokenize(vocab, text, text_len, tokens, cap, 1, 0);
    if (n_tok < 0) {
        cap = -n_tok + 4;
        free(tokens);
        tokens = (int32_t*)malloc((size_t)cap * sizeof(int32_t));
        if (!tokens) return make_err("Out of memory reallocating tokens");
        n_tok = g_tokenize(vocab, text, text_len, tokens, cap, 1, 0);
    }
    if (n_tok <= 0) {
        free(tokens);
        return make_err("llama_tokenize produced 0 tokens");
    }

    memora_opaque_params_t batch = g_batch_get_one(tokens, n_tok);
    int32_t rc = g_decode(g_ctx, batch);
    free(tokens);
    if (rc != 0) return make_err("llama_decode failed");

    float* emb = g_get_emb_seq ? g_get_emb_seq(g_ctx, 0) : NULL;
    if (!emb && g_get_emb) emb = g_get_emb(g_ctx);
    if (!emb) return make_err("llama_get_embeddings returned NULL");

    int32_t out_dims = g_n_embd;
    if (max_dims > 0 && max_dims < out_dims) out_dims = (int32_t)max_dims;

    double norm_sq = 0.0;
    for (int32_t i = 0; i < out_dims; i++) {
        norm_sq += (double)emb[i] * (double)emb[i];
    }
    double inv_norm = (norm_sq > 0.0) ? (1.0 / sqrt(norm_sq)) : 1.0;

    size_t buf_cap = (size_t)out_dims * 16 + 8;
    char* out = (char*)malloc(buf_cap);
    if (!out) return make_err("Out of memory allocating JSON embedding");

    size_t pos = 0;
    out[pos++] = '[';
    for (int32_t i = 0; i < out_dims; i++) {
        if (i > 0) out[pos++] = ',';
        double val = (double)emb[i] * inv_norm;
        pos += (size_t)snprintf(out + pos, buf_cap - pos, "%.6g", val);
    }
    out[pos++] = ']';
    out[pos] = '\0';
    return out;
}

const char* memora_gguf_chat_json(const char* lib_path, const char* model_path, const char* system_prompt, const char* user_prompt, int64_t max_tokens) {
    if (!model_path || !model_path[0]) return make_err("MEMORA_LLM_GGUF_PATH is empty");
    if (!system_prompt) system_prompt = "";
    if (!user_prompt) user_prompt = "";

    const char* req_lib = (lib_path && lib_path[0]) ? lib_path : "libllama.so";
    if (!g_dl || strcmp(g_loaded_lib, req_lib) != 0) {
        if (g_ctx && g_free_ctx) { g_free_ctx(g_ctx); g_ctx = NULL; }
        if (g_model && g_free_model) { g_free_model(g_model); g_model = NULL; }
        if (g_dl) { memora_dlclose(g_dl); g_dl = NULL; }

        g_dl = memora_dlopen(req_lib);
        if (!g_dl && strcmp(req_lib, "libllama.so") == 0) {
            g_dl = memora_dlopen("/usr/local/lib/ollama/libllama.so");
        }
        if (!g_dl) return make_err("Failed to dlopen libllama.so; set MEMORA_LLAMA_LIB");
        snprintf(g_loaded_lib, sizeof(g_loaded_lib), "%s", req_lib);

        fn_backend_init_t backend_init = (fn_backend_init_t)memora_dlsym(g_dl, "llama_backend_init");
        if (backend_init) backend_init();

        g_free_model = (fn_model_free_t)memora_dlsym(g_dl, "llama_free_model");
        g_free_ctx = (fn_free_ctx_t)memora_dlsym(g_dl, "llama_free");
        g_get_vocab = (fn_model_get_vocab_t)memora_dlsym(g_dl, "llama_model_get_vocab");
        g_tokenize = (fn_tokenize_t)memora_dlsym(g_dl, "llama_tokenize");
        g_batch_get_one = (fn_batch_get_one_t)memora_dlsym(g_dl, "llama_batch_get_one");
        g_decode = (fn_decode_t)memora_dlsym(g_dl, "llama_decode");
    }

    fn_vocab_is_eog_t is_eog = (fn_vocab_is_eog_t)memora_dlsym(g_dl, "llama_vocab_is_eog");
    fn_token_to_piece_t tok_to_piece = (fn_token_to_piece_t)memora_dlsym(g_dl, "llama_token_to_piece");
    fn_sampler_chain_def_t chain_def = (fn_sampler_chain_def_t)memora_dlsym(g_dl, "llama_sampler_chain_default_params");
    fn_sampler_chain_init_t chain_init = (fn_sampler_chain_init_t)memora_dlsym(g_dl, "llama_sampler_chain_init");
    fn_sampler_chain_add_t chain_add = (fn_sampler_chain_add_t)memora_dlsym(g_dl, "llama_sampler_chain_add");
    fn_sampler_init_greedy_t init_greedy = (fn_sampler_init_greedy_t)memora_dlsym(g_dl, "llama_sampler_init_greedy");
    fn_sampler_sample_t sampler_sample = (fn_sampler_sample_t)memora_dlsym(g_dl, "llama_sampler_sample");
    fn_sampler_free_t sampler_free = (fn_sampler_free_t)memora_dlsym(g_dl, "llama_sampler_free");
    fn_set_embeddings_t set_emb = (fn_set_embeddings_t)memora_dlsym(g_dl, "llama_set_embeddings");

    if (!g_get_vocab || !g_tokenize || !g_batch_get_one || !g_decode || !is_eog || !tok_to_piece || !chain_def || !chain_init || !chain_add || !init_greedy || !sampler_sample) {
        return make_err("Required llama.cpp generation symbols not found in shared library");
    }

    if (!g_model || !g_ctx || strcmp(g_loaded_model, model_path) != 0) {
        if (g_ctx && g_free_ctx) { g_free_ctx(g_ctx); g_ctx = NULL; }
        if (g_model && g_free_model) { g_free_model(g_model); g_model = NULL; }

        fn_model_default_params_t model_def = (fn_model_default_params_t)memora_dlsym(g_dl, "llama_model_default_params");
        fn_model_load_t model_load = (fn_model_load_t)memora_dlsym(g_dl, "llama_model_load_from_file");
        fn_ctx_default_params_t ctx_def = (fn_ctx_default_params_t)memora_dlsym(g_dl, "llama_context_default_params");
        fn_init_from_model_t init_ctx = (fn_init_from_model_t)memora_dlsym(g_dl, "llama_init_from_model");
        if (!model_def || !model_load || !ctx_def || !init_ctx) {
            return make_err("Missing llama_model/context init symbols");
        }
        g_model = model_load(model_path, model_def());
        if (!g_model) return make_err("llama_model_load_from_file failed");
        g_ctx = init_ctx(g_model, ctx_def());
        if (!g_ctx) return make_err("llama_init_from_model failed");
        snprintf(g_loaded_model, sizeof(g_loaded_model), "%s", model_path);
    }

    if (set_emb) set_emb(g_ctx, 0);
    const void* vocab = g_get_vocab(g_model);
    if (!vocab) return make_err("llama_model_get_vocab returned NULL");

    size_t prompt_cap = strlen(system_prompt) + strlen(user_prompt) + 128;
    char* prompt = (char*)malloc(prompt_cap);
    if (!prompt) return make_err("Out of memory allocating prompt");
    snprintf(prompt, prompt_cap,
        "<|im_start|>system\n%s<|im_end|>\n<|im_start|>user\n%s<|im_end|>\n<|im_start|>assistant\n",
        system_prompt, user_prompt);

    int32_t plen = (int32_t)strlen(prompt);
    int32_t cap = plen + 16;
    int32_t* tokens = (int32_t*)malloc((size_t)cap * sizeof(int32_t));
    if (!tokens) { free(prompt); return make_err("Out of memory allocating tokens"); }
    int32_t n_tok = g_tokenize(vocab, prompt, plen, tokens, cap, 1, 1);
    if (n_tok < 0) {
        cap = -n_tok + 4;
        free(tokens);
        tokens = (int32_t*)malloc((size_t)cap * sizeof(int32_t));
        if (!tokens) { free(prompt); return make_err("Out of memory reallocating tokens"); }
        n_tok = g_tokenize(vocab, prompt, plen, tokens, cap, 1, 1);
    }
    free(prompt);
    if (n_tok <= 0) { free(tokens); return make_err("llama_tokenize produced 0 tokens"); }

    if (g_decode(g_ctx, g_batch_get_one(tokens, n_tok)) != 0) {
        free(tokens);
        return make_err("llama_decode failed on prompt");
    }
    free(tokens);

    void* smpl = chain_init(chain_def());
    chain_add(smpl, init_greedy());

    int64_t limit = (max_tokens > 0 && max_tokens < 1024) ? max_tokens : 512;
    size_t out_cap = (size_t)limit * 16 + 64;
    char* out = (char*)malloc(out_cap);
    if (!out) { if (sampler_free) sampler_free(smpl); return make_err("Out of memory allocating output"); }
    size_t out_pos = 0;

    for (int64_t step = 0; step < limit; step++) {
        int32_t next_tok = sampler_sample(smpl, g_ctx, -1);
        if (is_eog(vocab, next_tok)) break;
        char piece[256];
        int32_t n = tok_to_piece(vocab, next_tok, piece, (int32_t)sizeof(piece) - 1, 0, 1);
        if (n > 0) {
            if (out_pos + (size_t)n + 1 >= out_cap) {
                out_cap *= 2;
                char* grown = (char*)realloc(out, out_cap);
                if (!grown) break;
                out = grown;
            }
            memcpy(out + out_pos, piece, (size_t)n);
            out_pos += (size_t)n;
        }
        if (g_decode(g_ctx, g_batch_get_one(&next_tok, 1)) != 0) break;
    }

    if (sampler_free) sampler_free(smpl);
    out[out_pos] = '\0';
    return out;
}
