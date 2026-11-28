# Seokhwan An (`wndi1130-dot`) — AX Harness & Rust/Python Systems Builder

> **Business Problem Framing × Pure Rust/Python Systems × Fail-Closed Multi-Model AI Harness Engineering**  
> Building deterministic verification gates, ultra-light native runtimes, and production-tested AI workflows — and measuring when to simplify them.

**한국어 요약**: 경영학 기반 문제 정의에 **Rust·Python 풀스택 구현**과 **4대 모델(Claude·Codex·DeepSeek·Gemini) Fail-Closed AI 하네스**를 결합한 빌더입니다. 공모전 수상 **6건**·국립광주과학관 **300만 원** 개발지원금 1인 완주·**라이브 웹 5종**·**자동화 테스트 6,000+건**을 실측 근거로 검증해 왔습니다.

---

## Verified Snapshot (2026-11-29)

| Axis | Measured Proof |
|---|---|
| **External Validation** | **6 Competition Awards** (1 Grand Prize + Patent Support, 2 Excellence, 3 Encouragement) · **KRW 3M National Science Museum Grant** completed solo (94.3% execution) |
| **Live Deployments** | **5 Public Live Web Apps** (Fly.io · Vercel · GitHub Pages — all verified HTTP 200) |
| **Engineering Rigor** | **6,000+ Automated Tests** across Rust / Python / C# / TypeScript · `mypy --strict` · `unsafe_code = "forbid"` / `clippy::unwrap_used = "deny"` |
| **AX Harness Scale** | **46 Lifecycle Hooks** · **53 Custom Skills** · **12 Specialized Agents** · **15 Rust CLIs (~91K LOC)** + 9-crate Rust harness rebuild |

---

## Live Web Demos (Click to Verify)

| Service | Live URL | Stack & Measured Highlights |
|---|---|---|
| **안심리듬 이음 (Ansim Rhythm Ieum)** | [ansim-ieum-demo.fly.dev](https://ansim-ieum-demo.fly.dev/) | Non-contact 60GHz/24GHz mmWave elderly care console · Zero-framework Python 3 stdlib + SSE + SQLite + Rust edge collector · `pytest 413/413`, browser `452/452`, alerts `-81.9%` |
| **University & Lab Open-Source AI Models Atlas** | [wndi1130-dot.github.io/univ-ai-models-atlas](https://wndi1130-dot.github.io/univ-ai-models-atlas/) | **210** university/lab open-source AI models tracked via Rust CLI (`atlas-sync`, 1,633 LOC) · real `.safetensors` sizes & live GitHub/HF metrics · zero-dependency static viewer |
| **Olympic Park Multilingual Route Card** | [rnlwpql0928-ui.github.io/olympicpark-route-card](https://rnlwpql0928-ui.github.io/olympicpark-route-card/) | **70** concerts × 4 languages (KO/EN/ZH/JA) subway congestion & last-train card · compiled by Rust `kspo_evidence` (`cargo test 127`) · **6,440+** combo checks, 0 errors |
| **Concert Day Class Calendar** | [rnlwpql0928-ui.github.io/olympicpark-class-calendar](https://rnlwpql0928-ui.github.io/olympicpark-class-calendar/) | Pool & sports center classes cross-matched against 215,528 parking records & concert schedules + ops notice generator · 17 live screen checks, 0 failures |
| **Terms Radar MVP (약관레이더)** | [terms-radar-2026.vercel.app](https://terms-radar-2026.vercel.app) | Financial T&C diff analyzer separating **LLM extraction** from **deterministic server rule/calculator verdict** · Next.js 16 + FastAPI + Zod/JSON Schema contracts |

---

## Open-Source & Release Pipeline

### Public Repositories (Live Now)
- [**`hancom-visual-qa-accelerator`**](https://github.com/wndi1130-dot/hancom-visual-qa-accelerator) — Accelerates HWPX visual QA with pre-GUI logic checks, stateful burst CLI, and TOCTOU SHA double-verification. **Measured**: GUI wall-time **-67.6%** (`1,683s → 544.6s`), Computer Use calls **-55.6%**, `32/32` unit tests.
- [**`gui-token-diet`**](https://github.com/wndi1130-dot/gui-token-diet) — Cuts agent GUI/DOM token waste via L0–L4 tiers and loop breakers (**-99.0% ~ -99.5%** on static/government pages, screenshots `6 → 0`), while explicitly publishing failure bounds (`6/7` failure on dynamic local SPAs).
- [**`univ-ai-models-atlas`**](https://github.com/wndi1130-dot/univ-ai-models-atlas) — Rust API collector (`1,633 LOC`, `clippy -D warnings` clean) + 275KB zero-dependency web atlas covering **210** open-source academic models.
- [**`codex-notch`**](https://github.com/wndi1130-dot/codex-notch) — Local-only Windows multi-agent top-bar notch (Electron baseline, later rewritten to Rust/Tauri 2 **`Relay`** cutting private RAM **175MB → 104MB (-41%)** and CPU **-39%**).
- [**`olympicpark-route-card`**](https://github.com/rnlwpql0928-ui/olympicpark-route-card) & [**`olympicpark-class-calendar`**](https://github.com/rnlwpql0928-ui/olympicpark-class-calendar) — Public-data Rust static compilers + responsive zero-dependency SPAs (hosted under public-data demo account `rnlwpql0928-ui`).

### Open-Source Flagships (Built, Benchmarked & Ready for Public Release)
- [**`agent-harness-rs`**](https://github.com/wndi1130-dot/agent-harness-rs) — Pure-Rust (`unsafe_code = "forbid"`, 2 direct deps) fail-closed policy guard, RAM-gated process supervisor (PID+start-time identity), multi-model circuit-breaker router, and built-in `evals/` runner. **Measured**: `30/30` tests + `26/26` eval scenarios (`pass@1 = 100%`, **`pass^5 = 100%`** over 130 trials), policy eval **p50 1.90 µs (505K ops/s)**, 4 KiB secret redaction **182.1 MiB/s**, router failover **762K ops/s**.
- [**`phone-bridge`**](https://github.com/wndi1130-dot/phone-bridge) — Ultra-light E2E-encrypted PC↔Android bridge (**1.30 MiB** Rust daemon, ~4.6 MB idle RAM + **60.6 KiB** zero-framework Java Android APK). PBKDF2-60k → HKDF-SHA256 → AES-256-GCM anti-replay, 4-transport failover (USB ADB / Outbound Wi-Fi / Tailscale / Bluetooth RFCOMM), Lock-Free Seqlock SHM (`0.21 µs/tick`). **Measured**: AES-256-GCM 64 KiB **1,738.8 MiB/s** open / **1,024.5 MiB/s** seal, HKDF handshake **2.48 µs** (403K/s), 64 KiB framing **14,478 MiB/s**.
- [**`mcp-a2a-rust-bridge`**](https://github.com/wndi1130-dot/mcp-a2a-rust-bridge) — Cross-language **MCP (JSON-RPC 2.0 stdio)** + **Google A2A (`/.well-known/agent.json` HTTP)** Rust bridge (`#![forbid(unsafe_code)]`, zero HTTP/async framework deps) with zero-dep Python 3.13 & Node ESM E2E clients. **Measured**: **`30/30`** Rust tests, long Korean+English `evaluate_edit` **85.30× faster** than Python `difflib` (`770 µs` vs `65.38 ms`), MCP stdio round-trip **p50 0.797 ms (1,216 req/s)**.
- [**`refclip`**](https://github.com/wndi1130-dot/refclip) — Local-first X & Pinterest reference collector: Chrome/Edge MV3 120fps GPU overlay picker + **2.40 MiB** 6-worker Rust Native Messaging host (SSRF allowlist, magic-byte sniffing, `ffmpeg` HLS→MP4 remux, `INDEX_RWLOCK` + `REBUILD_MUTEX` NTFS-safe concurrency) + **0-dependency** Rust Studio Gallery (`refgallery` **414 KiB** · `refserve` **344 KiB**, HTTP `206` Range video seek, drag-and-drop moves, 1-click AI classification prompt). **Measured**: **`129/129`** CI tests (live headless Chrome 31-assertion suite + 10-thread NTFS stress + HLS remux), **5,446 items / 329 videos** rebuilt atomically in < 0.4 s.

---

## Flagship Private / Local Systems (Architecture & Metrics Verified)

- **Cross-Host Multi-Model AI Harness (`.ai-harness/rs` · `cos-gemini` · `codex-worker-rs`)** — Routes tasks across Anthropic (5 isolated accounts), OpenAI (RAM-aware Rust queue v2.3), DeepSeek (4-tier failover), and Gemini (`cos-gemini`, 30.3K LOC Rust/Tauri 2, 149 unit + 16/16 system tests). Includes `hwpx-core` pure-Rust ZIP/XML byte-preserving editor (`VerifiedBytes`).
- **Gongil-Beat (`gongil-beat`)** — **70,354 LOC Pure Rust** 120Hz mobile rhythm-coding engine (`wgpu 30` + `kira 0.12` + `cpal` + Android NDK, zero commercial game engine). Real Galaxy Note20 Ultra benchmarks: **119.76–119.95 Hz (0 frame drops)**, audio clock jitter **0.01–0.75 ms**, cold-start to first frame **550 ms**, deterministic CI simulator (`stage-sim`).
- **AX Quantamental (`axq-v2`)** — Point-in-Time (zero look-ahead bias) equity research & **8 open-source TSFM** benchmark desktop app (Chronos-2, TimesFM 2.5, Moirai 2.0, Toto, Granite TTM, T0-Gamma). SHA-256 hash-chained forecast preregistration ledger, F12 LLM number hallucination gate, **2,628 tests + `mypy --strict` (357 files)**.
- **Architecture Office Local-First SaaS (Python → Rust Migration)** — Differential byte-level parity migration of a 27.5K-LOC local drawing/estimate workbench to 8 Rust crates (`unsafe_code = "forbid"`): **63,149+ parity cases 100% byte-identical** (`pytext` 11,425 · `pydecimal` 4,365 · `ledger` 32,839+19 · `estimate_sheet` 14,501).
- **StarCharter (`항성헌장`)** — Unity 6 (`6000.0.85f1`) + 12 custom UPM C# packages (`56K LOC`) + Rust tooling (`75K LOC`) + **1,057 headless tests** (0 errors), clean-room verified Windows/Android vertical slice.

---

## Engineering Philosophy: Failure → Guardrail & Knowing When to Fold

> *Prompts are advice; hooks, type systems, and measurement are law.*

- **Warn-Only Fails (`rust-default-guard`)**: Transcript audit proved agents followed warn-only Rust rules only **4 times out of 87 (4.6%)** → converted to hard `permissionDecision: "deny"` across Write & shell bypasses.
- **Process Identity over PID/Name (`codex-reaper-rs`)**: After **61 leaked brokers (9.5 GB)** and an earlier path-filter incident, moved to Win32 `NtQuerySystemInformation` matching `(PID, created_at_100ns, command_line)` — `PidReused` is never killed.
- **Browser & Artifact Gates**: Measured `--disable-features=msImplicitSignin` to stop **81 overnight Edge auto-signin popups**; enforced a 4-stage `artifact-open-gate` after an HWPX file passed 3 schema validators and 14/14 field checks while silently dropping 3 table cells.
- **Measured Downsizing (Anti-Overengineering)**: Retired a 484-test Obsidian LLM Wiki after auditing **822 API calls / 9.3 hrs / 1,982 hook failures vs. 0 explicit recalls** and retired Notion sync (**595 attempts / 16 days unnoticed outage / 0 reads**) in favor of per-project `00_인계.md` + `24.7 GB` daily transcript archive + `rg`.

---

## Core Tech Stack

- **Systems & Engines**: `Rust` (Edition 2021/2024, `wgpu`, `kira`, `windows-sys`, `Tauri 2`, `quick-xml`, `rusqlite`) · `C#` (Unity 6 UPM / Burst) · `Native Android Java/NDK`
- **AI / AX & Data**: `Python 3.13` (FastAPI, Starlette, PyTorch/TSFM, `mypy --strict`, `pytest`, `hypothesis`) · `TypeScript` (Next.js 16, React 19, Expo/RN) · `MCP` · `A2A` · `SQLite` · `PostgreSQL/PostGIS` · `DuckDB`

---

## Links & Contact

- **Main GitHub (AX / Systems / Rust)**: [github.com/wndi1130-dot](https://github.com/wndi1130-dot)
- **Public-Data Demo GitHub**: [github.com/rnlwpql0928-ui](https://github.com/rnlwpql0928-ui)
- **Portfolio Site / Contact**: *(GitHub Pages portfolio URL & contact links to be added upon publication)*
