# Memora Design System (`DESIGN.md`)

Brand and interface direction for **Memora** (`memora.muaraai.com`), the 100% Mora AI memory layer by **MuaraAI**.

## 1. Identity & Mood

- **Positioning:** A compact, native systems memory engine for AI agents. Calm, precise, and verifiable rather than flashy.
- **Logo Mark (Muara + Node):** Two converging stream paths flowing into a single solid core node, representing multiple conversation streams converging into persistent memory (and echoing *Muara*, a river mouth).
- **Liveliness Dials:**
  - **ENERGY 2** (balanced technical authority, clear hierarchy without loud hero theatrics)
  - **RHYTHM 3** (distinct section compositions: asymmetric hero, data table + bar chart, 4-stage pipeline, interactive code tabs, split roadmap + license)
  - **MOTION 1** (subtle hover/focus transitions only, zero endless loops, full `prefers-reduced-motion` support)

## 2. Color Palette (WCAG AA Verified)

### Dark Theme (Default)

- **Reason:** Developer infrastructure and systems tools spend most of their time in dark editors and terminals; deep charcoal keeps long-form technical specs and code blocks comfortable without harsh pure-black glare.
- **Tokens:**
  - `--bg`: `#0F1115` (Deep Charcoal canvas)
  - `--surface`: `#171A20` (Elevated panel)
  - `--surface-alt`: `#1E232B` (Code & table header surface)
  - `--text`: `#F0EEE9` (Warm Bone primary text, **16.30:1** on `--bg`)
  - `--muted`: `#A3A8B2` (Secondary text, **7.92:1** on `--bg`, **7.30:1** on `--surface`)
  - `--accent`: `#2DC49A` (River Teal primary accent, **8.53:1** on `--bg`)
  - `--accent-ink`: `#0B0E11` (Button text on `--accent`, **8.73:1**)
  - `--border`: `#3B4250` (Hairline structural divider)
  - `--border-strong`: `#5C6577` (Interactive control border)

### Light Theme (Toggle)

- **Reason:** High-daylight readability and documentation parity, matching archival paper warmth instead of sterile `#FFFFFF`.
- **Tokens:**
  - `--bg`: `#F5F3EE` (Warm Paper canvas)
  - `--surface`: `#FFFFFF` (Elevated panel)
  - `--surface-alt`: `#EAE6DD` (Code & table header surface)
  - `--text`: `#14171D` (Deep Ink primary text, **16.19:1** on `--bg`)
  - `--muted`: `#4B5260` (Secondary text, **7.08:1** on `--bg`, **7.85:1** on `--surface`)
  - `--accent`: `#0E7A5C` (Deep River Teal primary accent, **4.79:1** on `--bg`)
  - `--accent-ink`: `#FFFFFF` (Button text on `--accent`, **5.31:1**)
  - `--border`: `#D2CDC2` (Hairline structural divider)
  - `--border-strong`: `#6E7685` (Interactive control border, **4.12:1** on `--bg`)

## 3. Typography

- **Display & Headings:** `Plus Jakarta Sans`, falling back to `system-ui, -apple-system, sans-serif`. Tight `-0.02em` tracking on `h1` and `h2` gives architectural clarity.
- **Body Copy:** `IBM Plex Sans`, falling back to `system-ui, sans-serif`. Neutral, readable technical prose at `1rem` (`16px` base) with `1.6` line-height.
- **Code & Benchmarks:** `IBM Plex Mono`, falling back to `ui-monospace, monospace`. Tabular figures (`font-variant-numeric: tabular-nums`) keep benchmark columns aligned.

## 4. Layout, Radius & Elevation

- **Radius:** Sharp-edged engineering feel: `6px` for buttons and inputs, `10px` for panels and code blocks, `4px` for inline tags. No pill-shaped everything.
- **Elevation:** Flat surfaces separated by `1px` borders (`--border`). Shadow is reserved solely for the mobile navigation drawer when open.
- **Spacing & Breakpoints:** Three deliberate layout states (`< 640px` single-column mobile, `640px..1024px` 2-column tablet, `> 1024px` 1120px max-width desktop) with `>= 44px` tap targets.

## 5. Decision Log (One-Line Reasons)

- **Why River Teal (`#2DC49A` / `#0E7A5C`)?** Connects directly to *Muara* (river confluence) and avoids generic AI blue-purple gradients.
- **Why an asymmetric Hero with a Spec Table instead of a terminal mockup?** Shows real, verifiable facts (`258 KB`, `2.90 ms`, `Apache-2.0`) immediately without fake macOS window chrome.
- **Why 4 distinct section layouts?** Matches RHYTHM 3 so benchmarks, pipeline logic, code interfaces, and roadmap each take the shape their content needs.
- **Why zero external JS frameworks?** Static HTML, CSS, and vanilla JS load instantly, require no build step, and stay easy to host at `memora.muaraai.com`.
