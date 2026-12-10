(function () {
  "use strict";

  var COPY = {
    en: {
      page_title: "Memora: Always-On AI Second Brain in 100% Mora (< 500 KB Binary)",
      skip_to_content: "Skip to content",
      nav_benchmarks: "Benchmarks",
      nav_pipeline: "Pipeline",
      nav_interfaces: "Interfaces",
      nav_roadmap: "Roadmap",
      theme_to_light: "Light",
      theme_to_dark: "Dark",
      menu_label: "Menu",
      hero_title: "Always-On AI Second Brain in one < 500 KB binary",
      hero_sub: "Memora is a Mem0-compatible AI memory engine written 100% in Mora (.mr). 4.45 MB idle RAM, < 10 ms cold-start, zero Python or Docker required — with built-in REST API, Web Dashboard, 15 MCP tools, Lifecycle Hooks, and Bilingual EN/ID.",
      cta_interfaces: "Run Memora Locally",
      cta_benchmarks: "Inspect Benchmarks",
      spec_title: "v1.2.2 Build & Runtime Specs",
      spec_lang_k: "Language",
      spec_bin_k: "Native Binary",
      spec_cold_k: "Idle RAM & Cold-Start",
      spec_store_k: "Storage & Backends",
      spec_surface_k: "Surfaces",
      spec_surface_v: "REST + Dashboard + 15 MCP + Hooks + CLI",
      spec_tests_k: "Verified Tests",
      spec_tests_v: "41 unit tests (mora test)",
      bench_title: "Measured Head-to-Head Benchmarks",
      bench_sub: "Workload (654 ops): 500 inserts + history, top-10 cosine search (8D), filtered search ($in+$gt), lexical rerank, 100 graph ops + 1-hop, 50 updates, and scope deletion on Linux x86_64.",
      tbl_metric: "Metric",
      tbl_cold: "CLI Cold-Start",
      tbl_ram: "Peak RAM (RSS)",
      tbl_ins: "500 Inserts + History",
      tbl_search: "Top-10 Cosine + Filter + Rerank",
      tbl_graph: "100 Graph Ops + 1-Hop",
      tbl_upd: "50 Updates + Delete",
      tbl_total: "Total (654 Ops) & Throughput",
      chart_title: "Total 654-Op Workload (Lower is Faster)",
      repro_label: "Reproduce locally:",
      real_bench_title: "Real-API Head-to-Head Benchmark (v1.0.0)",
      real_bench_sub: "Tested live with gcli/grok-4.5-medium and openrouter/openai/text-embedding-3-large (3072 dims): Memora started in 27.5 ms (vs 669.6 ms for Mem0 Python SDK + Qdrant), held 4.49 MB idle RAM (vs 108.21 MB) and 20.82 MB peak RAM (vs 113.64 MB), extracted 6 facts (vs 5), and hit Top-1 on Indonesian bilingual retrieval.",
      local_bench_title: "Local-Model Head-to-Head Benchmark (v1.1.0, Zero Internet Latency)",
      local_bench_sub: "Tested locally on v1.1.0 with Ollama (muara-arus-1:latest + all-minilm 384 dims): Memora started in 25.8 ms (vs 631.8 ms), used 5.92 MB peak RAM (vs 111.09 MB, 18.8x smaller), finished add(infer=true) in 6.62 s (vs 32.43 s, 4.9x faster), and averaged 12.3 ms search latency (vs 17.1 ms).",
      offline_bench_title: "Zero-Internet Offline Edge Benchmark (v1.2.0)",
      offline_bench_sub: "Tested on v1.2.0 with MEMORA_EMBED_PROVIDER=local (384-dim q8:, 0 internet/Docker/Python/Ollama): 4.43 MB idle RAM, 10.04 MB peak RAM, 4.0 KB DB for 50 docs, 1.71 ms/doc ingest, and 2.86 ms avg search (5/5 Top-1 accurate).",
      pipe_title: "How Memory Reconciliation Works",
      pipe_sub: "Memora ports Mem0's fact-extraction and deduplication pipeline so agent memory stays concise instead of appending duplicate transcripts.",
      pipe_1_t: "Scope & Extract",
      pipe_1_d: "Validates user_id, agent_id, or run_id. When infer=true, calls your OpenAI-compatible LLM to extract structured facts in the input language.",
      pipe_2_t: "Embed & Retrieve",
      pipe_2_d: "Embeds each fact via HTTP and queries SQLite WAL for the top-K closest existing memories in the same scope using pure-Mora cosine similarity.",
      pipe_3_t: "Reconcile Decisions",
      pipe_3_d: "Maps UUIDs to short integer IDs and asks the LLM to output ADD, UPDATE, DELETE, or NONE actions, preventing duplicate or stale facts.",
      pipe_4_t: "Persist & Audit",
      pipe_4_d: "Applies mutations atomically to SQLite and appends every state transition to the Mem0-compatible history table for full auditability.",
      iface_title: "Four Ways to Run Memora",
      iface_sub: "Use one compiled binary as a REST server, MCP server, or CLI, or import the engine directly into your Mora (.mr) project.",
      tab_lib: "Mora Library",
      copy_btn: "Copy",
      copied_btn: "Copied",
      road_title: "Roadmap",
      road_v01: "Shipped: Core engine, SQLite WAL store, OpenAI-compat HTTP, REST API, MCP server, CLI, EN/ID i18n, and Linux/macOS/Windows release CI.",
      road_v02: "Shipped: GraphStore entity/relation extraction, Reranker trait, metadata operators ($in, $gt, $lt, $ne), and 654-op RSS/speed benchmarks.",
      road_v03: "Shipped (v0.3-v0.8): Web Dashboard, Qdrant/pgvector/Neo4j, Always-On Hooks, Procedural Memory, Batch Ops, Anthropic/Ollama/Gemini/Cohere, Export/Import, OpenAPI 3.0.3, and 7 agent plugins.",
      road_v10: "Shipped (v1.0.0 GA): Cross-platform native binaries (Linux, macOS, Windows PE64), full Mem0 API parity, and complete bilingual docs.",
      road_v11: "Shipped (v1.1.0): MEMORA_HTTP_TIMEOUT_MS (120s), batch embeddings, empty-scope fast-path, compact q8: SQLite vector storage, and reasoning/decision LLM routing.",
      road_v12: "Shipped (v1.2.x): automatic ~/.memora home with full .env, always-on background service, graph CLI/MCP tools, and agent integrations for Pi, Oh My Pi, DeepSeek Harness, OpenCode lifecycle plugin, and Hermes Agent memory provider.",
      lic_title: "Open-Source License & Attribution",
      lic_p1: "Memora is licensed under Apache License 2.0 by MuaraAI.",
      lic_p2: "Memora is a clean-room port in Mora (.mr) inspired by and compatible with Mem0 (github.com/mem0ai/mem0, Copyright 2023 Taranjeet Singh, Apache-2.0).",
      support_note: "Support open-source development by MuaraAI:",
      donate_saweria: "Donate via Saweria",
      donate_sociabuzz: "Support on SociaBuzz",
      footer_note: "Built by MuaraAI in 100% Mora (.mr).",
      footer_docs: "Docs",
      footer_compare: "Compare",
      footer_skill: "Agent Skill"
    },
    id: {
      page_title: "Memora: AI Second Brain Selalu Aktif dalam 100% Mora (< 500 KB)",
      skip_to_content: "Lewati ke konten",
      nav_benchmarks: "Benchmark",
      nav_pipeline: "Alur Kerja",
      nav_interfaces: "Antarmuka",
      nav_roadmap: "Roadmap",
      theme_to_light: "Terang",
      theme_to_dark: "Gelap",
      menu_label: "Menu",
      hero_title: "AI Second Brain selalu aktif dalam satu binary < 500 KB",
      hero_sub: "Memora adalah engine memori kompatibel Mem0 dalam 100% Mora (.mr). RAM idle 4.45 MB, cold-start < 10 ms, tanpa wajib Python atau Docker — sudah termasuk REST API, Web Dashboard, 15 tool MCP, Lifecycle Hooks, dan Bilingual EN/ID.",
      cta_interfaces: "Jalankan Memora Lokal",
      cta_benchmarks: "Lihat Benchmark",
      spec_title: "Spesifikasi Build & Runtime v1.2.2",
      spec_lang_k: "Bahasa",
      spec_bin_k: "Binary Native",
      spec_cold_k: "RAM Idle & Cold-Start",
      spec_store_k: "Storage & Backend",
      spec_surface_k: "Antarmuka",
      spec_surface_v: "REST + Dashboard + 15 MCP + Hooks + CLI",
      spec_tests_k: "Pengujian Terverifikasi",
      spec_tests_v: "41 unit test (mora test)",
      bench_title: "Hasil Benchmark Head-to-Head",
      bench_sub: "Beban uji (654 operasi): 500 insert + history, pencarian cosine top-10 (8D), pencarian filter ($in+$gt), rerank leksikal, 100 operasi graph + 1-hop, 50 update, dan hapus per scope di Linux x86_64.",
      tbl_metric: "Metrik",
      tbl_cold: "Cold-Start CLI",
      tbl_ram: "Peak RAM (RSS)",
      tbl_ins: "500 Insert + History",
      tbl_search: "Cosine Top-10 + Filter + Rerank",
      tbl_graph: "100 Operasi Graph + 1-Hop",
      tbl_upd: "50 Update + Hapus",
      tbl_total: "Total (654 Ops) & Throughput",
      chart_title: "Total Beban 654 Operasi (Lebih Kecil Lebih Cepat)",
      repro_label: "Uji ulang di mesin lokal:",
      real_bench_title: "Benchmark Real-API Head-to-Head (v1.0.0)",
      real_bench_sub: "Diuji live dengan gcli/grok-4.5-medium dan openrouter/openai/text-embedding-3-large (3072 dim): Memora start dalam 27,5 ms (vs 669,6 ms Mem0 Python SDK + Qdrant), memakai 4,49 MB RAM idle (vs 108,21 MB) dan 20,82 MB RAM puncak (vs 113,64 MB), mengekstrak 6 fakta (vs 5), serta tepat Top-1 pada query bilingual Indonesia.",
      local_bench_title: "Benchmark Model Lokal Head-to-Head (v1.1.0, 0 Internet Latency)",
      local_bench_sub: "Diuji lokal pada v1.1.0 dengan Ollama (muara-arus-1:latest + all-minilm 384 dim): Memora start dalam 25,8 ms (vs 631,8 ms), memakai 5,92 MB RAM puncak (vs 111,09 MB, 18,8x lebih hemat), menyelesaikan add(infer=true) dalam 6,62 detik (vs 32,43 detik, 4,9x lebih cepat), dan rata-rata search 12,3 ms (vs 17,1 ms).",
      offline_bench_title: "Benchmark Edge Offline Tanpa Internet (v1.2.0)",
      offline_bench_sub: "Diuji pada v1.2.0 dengan MEMORA_EMBED_PROVIDER=local (384-dim q8:, 0 internet/Docker/Python/Ollama): RAM idle 4,43 MB, RAM puncak 10,04 MB, DB 50 dok 4,0 KB, ingest 1,71 ms/dok, dan search 2,86 ms (5/5 Top-1 akurat).",
      pipe_title: "Cara Kerja Rekonsiliasi Memori",
      pipe_sub: "Memora mengadopsi alur ekstraksi fakta dan deduplikasi Mem0 agar memori agent tetap ringkas tanpa menumpuk transkrip duplikat.",
      pipe_1_t: "Scope & Ekstraksi",
      pipe_1_d: "Memvalidasi user_id, agent_id, atau run_id. Saat infer=true, LLM OpenAI-compatible mengekstrak fakta terstruktur sesuai bahasa input.",
      pipe_2_t: "Embed & Ambil Kandidat",
      pipe_2_d: "Menghitung embedding tiap fakta via HTTP lalu mencari top-K memori terdekat di scope yang sama pada SQLite WAL menggunakan cosine similarity Mora.",
      pipe_3_t: "Rekonsiliasi Keputusan",
      pipe_3_d: "Memetakan UUID ke ID integer sementara lalu meminta LLM memutuskan aksi ADD, UPDATE, DELETE, atau NONE agar tidak ada fakta ganda.",
      pipe_4_t: "Simpan & Audit",
      pipe_4_d: "Menjalankan mutasi secara atomik ke SQLite dan mencatat setiap perubahan ke tabel history yang kompatibel dengan skema Mem0.",
      iface_title: "Empat Cara Menjalankan Memora",
      iface_sub: "Gunakan satu binary terkompilasi sebagai REST server, MCP server, atau CLI, atau impor engine langsung di proyek Mora (.mr) Anda.",
      tab_lib: "Library Mora",
      copy_btn: "Salin",
      copied_btn: "Disalin",
      road_title: "Peta Jalan",
      road_v01: "Dirilis: Core engine, SQLite WAL store, HTTP OpenAI-compat, REST API, MCP server, CLI, i18n EN/ID, dan CI rilis Linux/macOS/Windows.",
      road_v02: "Dirilis: Ekstraksi GraphStore, trait Reranker, operator filter ($in, $gt, $lt, $ne), dan benchmark RSS/kecepatan 654 operasi.",
      road_v03: "Dirilis (v0.3-v0.8): Web Dashboard, Qdrant/pgvector/Neo4j, Always-On Hooks, Procedural Memory, Batch Ops, Anthropic/Ollama/Gemini/Cohere, Export/Import, OpenAPI 3.0.3, dan 7 plugin agent.",
      road_v10: "Dirilis (v1.0.0 GA): Binary native lintas platform (Linux, macOS, Windows PE64), parity API Mem0 penuh, dan dokumentasi bilingual lengkap.",
      road_v11: "Dirilis (v1.1.0): MEMORA_HTTP_TIMEOUT_MS (120s), batch embeddings, fast-path scope kosong, penyimpanan vektor q8: ringkas di SQLite, dan routing LLM reasoning/decision.",
      road_v12: "Dirilis (v1.2.x): home ~/.memora otomatis dengan .env lengkap, service background selalu aktif, tool graph CLI/MCP, dan integrasi agent untuk Pi, Oh My Pi, DeepSeek Harness, plugin lifecycle OpenCode, dan memory provider Hermes Agent.",
      lic_title: "Lisensi Open-Source & Atribusi",
      lic_p1: "Memora dilisensikan di bawah Apache License 2.0 oleh MuaraAI.",
      lic_p2: "Memora adalah clean-room port dalam Mora (.mr) yang terinspirasi oleh dan kompatibel dengan Mem0 (github.com/mem0ai/mem0, Copyright 2023 Taranjeet Singh, Apache-2.0).",
      support_note: "Dukung pengembangan open-source MuaraAI:",
      donate_saweria: "Donasi via Saweria",
      donate_sociabuzz: "Dukung di SociaBuzz",
      footer_note: "Dibangun oleh MuaraAI dalam 100% Mora (.mr).",
      footer_docs: "Dokumentasi",
      footer_compare: "Perbandingan",
      footer_skill: "Skill Agent"
    }
  };

  var TAB_LABELS = {
    "tab-rest": "memora serve",
    "tab-mcp": "memora mcp",
    "tab-cli": "memora CLI",
    "tab-lib": "src/memory.mr"
  };

  var CODE_TARGETS = {
    "tab-rest": "code-rest",
    "tab-mcp": "code-mcp",
    "tab-cli": "code-cli",
    "tab-lib": "code-lib"
  };

  var currentLang = localStorage.getItem("memora_site_lang") === "id" ? "id" : "en";
  var currentTheme = localStorage.getItem("memora_site_theme") === "light" ? "light" : "dark";
  var activeTabId = "tab-rest";

  function applyTheme(theme) {
    currentTheme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("memora_site_theme", theme);
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      var key = theme === "dark" ? "theme_to_light" : "theme_to_dark";
      btn.textContent = COPY[currentLang][key];
    }
  }

  function applyLang(lang) {
    currentLang = lang;
    localStorage.setItem("memora_site_lang", lang);
    document.documentElement.setAttribute("lang", lang);
    document.title = COPY[lang].page_title;

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var k = nodes[i].getAttribute("data-i18n");
      if (COPY[lang][k]) {
        nodes[i].textContent = COPY[lang][k];
      }
    }
    applyTheme(currentTheme);
  }

  function activateTab(tab) {
    var tabs = document.querySelectorAll('[role="tab"]');
    var panels = document.querySelectorAll('[role="tabpanel"]');
    for (var i = 0; i < tabs.length; i++) {
      var selected = tabs[i] === tab;
      tabs[i].setAttribute("aria-selected", selected ? "true" : "false");
      tabs[i].setAttribute("tabindex", selected ? "0" : "-1");
    }
    for (var j = 0; j < panels.length; j++) {
      var targetId = tab.getAttribute("aria-controls");
      panels[j].hidden = panels[j].id !== targetId;
    }
    activeTabId = tab.id;
    var labelEl = document.getElementById("active-panel-label");
    if (labelEl && TAB_LABELS[tab.id]) {
      labelEl.textContent = TAB_LABELS[tab.id];
    }
  }

  function init() {
    applyLang(currentLang);

    var langBtn = document.getElementById("lang-toggle");
    if (langBtn) {
      langBtn.addEventListener("click", function () {
        applyLang(currentLang === "en" ? "id" : "en");
      });
    }

    var themeBtn = document.getElementById("theme-toggle");
    if (themeBtn) {
      themeBtn.addEventListener("click", function () {
        applyTheme(currentTheme === "dark" ? "light" : "dark");
      });
    }

    var menuBtn = document.getElementById("menu-toggle");
    var mobileNav = document.getElementById("mobile-nav");
    if (menuBtn && mobileNav) {
      menuBtn.addEventListener("click", function () {
        var isOpen = !mobileNav.hidden;
        mobileNav.hidden = isOpen;
        menuBtn.setAttribute("aria-expanded", isOpen ? "false" : "true");
      });
      var mobileLinks = mobileNav.querySelectorAll("a");
      for (var m = 0; m < mobileLinks.length; m++) {
        mobileLinks[m].addEventListener("click", function () {
          mobileNav.hidden = true;
          menuBtn.setAttribute("aria-expanded", "false");
        });
      }
      document.addEventListener("keydown", function (ev) {
        if (ev.key === "Escape" && !mobileNav.hidden) {
          mobileNav.hidden = true;
          menuBtn.setAttribute("aria-expanded", "false");
          menuBtn.focus();
        }
      });
    }

    var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
    for (var t = 0; t < tabs.length; t++) {
      tabs[t].addEventListener("click", function (ev) {
        activateTab(ev.currentTarget);
      });
      tabs[t].addEventListener("keydown", function (ev) {
        var idx = tabs.indexOf(ev.currentTarget);
        var next = -1;
        if (ev.key === "ArrowRight") {
          next = (idx + 1) % tabs.length;
        } else if (ev.key === "ArrowLeft") {
          next = (idx - 1 + tabs.length) % tabs.length;
        } else if (ev.key === "Home") {
          next = 0;
        } else if (ev.key === "End") {
          next = tabs.length - 1;
        }
        if (next >= 0) {
          ev.preventDefault();
          activateTab(tabs[next]);
          tabs[next].focus();
        }
      });
    }

    var copyBtn = document.getElementById("copy-code-btn");
    var copyStatus = document.getElementById("copy-status");
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        var codeEl = document.getElementById(CODE_TARGETS[activeTabId]);
        if (!codeEl) return;
        var text = codeEl.textContent || "";
        var finish = function () {
          copyBtn.textContent = COPY[currentLang].copied_btn;
          if (copyStatus) {
            copyStatus.textContent = COPY[currentLang].copied_btn;
          }
          setTimeout(function () {
            copyBtn.textContent = COPY[currentLang].copy_btn;
          }, 1600);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(finish, finish);
        } else {
          var ta = document.createElement("textarea");
          ta.value = text;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.select();
          try { document.execCommand("copy"); } catch (e) {}
          document.body.removeChild(ta);
          finish();
        }
      });
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})();
