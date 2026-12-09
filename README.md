<div align="center">

<img src="./assets/banner.svg" alt="all-what-you-need banner" width="100%" />

<br />

[![Core Skills](https://img.shields.io/badge/Core_Skills-2,037-38bdf8?style=for-the-badge)](./CATALOG.md)
[![Meta Bundles](https://img.shields.io/badge/Meta_Bundles-19%20(%2Fall--*)-f472b6?style=for-the-badge)](#-the-19-all--meta-skills)
[![Offline Catalog](https://img.shields.io/badge/Offline_Catalog-3,030%2B-818cf8?style=for-the-badge)](./catalog/skills)
[![License](https://img.shields.io/badge/License-MIT-eab308?style=for-the-badge)](./LICENSE)
[![skills.sh](https://img.shields.io/badge/skills.sh-npx%20skills%20add-34d399?style=for-the-badge)](#-quick-install)

**One deduplicated repository containing every skill, 19 `/all-*` domain bundles, always-on rules, MCP accelerators, and offline playbooks an AI coding agent needs.**

[Browse Full Catalog](./CATALOG.md) · [19 `/all-*` Meta-Skills](#-the-19-all--meta-skills) · [Quick Install](#-quick-install) · [Upstream Attribution](#-upstream-repositories--attribution)

</div>

---

## 🎯 The 19 `/all-*` Meta-Skills

Instead of invoking individual skills one by one, invoke (or let your AI agent auto-trigger) a single `/all-*` meta-skill. Each bundle includes a **detailed, annotated index** of every matching skill so the agent picks the exact right playbooks automatically:

| Meta-Skill | Skills | Best For | Link |
| :--- | :---: | :--- | :--- |
| **`/all-ui`** | **113** | Web/mobile UIs, frontend design, `taste`, `impeccable`, Apple HIG, a11y, Tailwind | [`skills/all-ui`](./skills/all-ui/SKILL.md) |
| **`/all-slides-decks`** | **163** | HTML PPTs, pitch decks, keynotes, editorial posters, X/Xiaohongshu cards | [`skills/all-slides-decks`](./skills/all-slides-decks/SKILL.md) |
| **`/all-3d-webgl`** | **22** | WebGL shaders, Three.js, `pascal-3d`, `pixelfx`, 3D device mockups | [`skills/all-3d-webgl`](./skills/all-3d-webgl/SKILL.md) |
| **`/all-video`** | **229** | OpenMotion, Hyperframes, Remotion, GSAP, Stickman, Video Shotcraft | [`skills/all-video`](./skills/all-video/SKILL.md) |
| **`/all-image-audio`** | **53** | Imagen, Fal AI, Venice AI, SVG logo design, app icons, speech & music | [`skills/all-image-audio`](./skills/all-image-audio/SKILL.md) |
| **`/all-brand-figma`** | **34** | Figma MCP workflows, design systems, design tokens, brand voice & colors | [`skills/all-brand-figma`](./skills/all-brand-figma/SKILL.md) |
| **`/all-automation`** | **833** | SaaS, CRM, email, scraping, GitHub/Notion/Slack API automations | [`skills/all-automation`](./skills/all-automation/SKILL.md) |
| **`/all-engineering`** | **41** | Architecture, API design, code review, refactoring, `ponytail`, `delete-comment` | [`skills/all-engineering`](./skills/all-engineering/SKILL.md) |
| **`/all-testing-debug`** | **54** | TDD, E2E testing, systematic debugging, Playwright/DevTools, `unlazy` gates | [`skills/all-testing-debug`](./skills/all-testing-debug/SKILL.md) |
| **`/all-planning`** | **50** | `planning-with-files`, specs, brainstorming, `grilling`, subagent orchestration | [`skills/all-planning`](./skills/all-planning/SKILL.md) |
| **`/all-security`** | **34** | `vibesec`, Cloudflare `security-audit`, OWASP, hardening, auth & compliance | [`skills/all-security`](./skills/all-security/SKILL.md) |
| **`/all-databases`** | **9** | Postgres, BigQuery, Spanner, AlloyDB, Firestore, Redis, MySQL, Prisma | [`skills/all-databases`](./skills/all-databases/SKILL.md) |
| **`/all-cloud-devops`** | **18** | GCP, Firebase, Docker, Kubernetes, Terraform, CI/CD, Cloudflare, observability | [`skills/all-cloud-devops`](./skills/all-cloud-devops/SKILL.md) |
| **`/all-languages`** | **58** | Python, TypeScript/JS, Go, Rust, Swift, Kotlin, Flutter/Dart, Java, C++, Rails | [`skills/all-languages`](./skills/all-languages/SKILL.md) |
| **`/all-rust`** | **3** | Rust systems engineering, Cargo, async Rust, `rust-anything` | [`skills/all-rust`](./skills/all-rust/SKILL.md) |
| **`/all-writing`** | **69** | `humanizer`, `no-ai-slop`, `brag`, technical docs, ADRs, DOCX/PDF/XLSX, `caveman` | [`skills/all-writing`](./skills/all-writing/SKILL.md) |
| **`/all-obsidian-pkm`** | **15** | Obsidian Markdown, Bases, Canvas, `defuddle`, Wiki ingest/query/lint/fold | [`skills/all-obsidian-pkm`](./skills/all-obsidian-pkm/SKILL.md) |
| **`/all-research`** | **38** | `graphify` AST knowledge graph, `find-skills`, `SkillSpector`, deep/market research | [`skills/all-research`](./skills/all-research/SKILL.md) |
| **`/all-skills`** | **All 2,037+** | Master router across every `/all-*` bundle and the 3,030+ offline catalog | [`skills/all-skills`](./skills/all-skills/SKILL.md) |

---

## ⚡ How Auto-Discovery Works

```mermaid
flowchart LR
    U["User Prompt"] --> R["Always-On Rules<br/>(i-have-adhd · ponytail · agy-fast)"]
    R --> D{"Agent Semantic Router"}
    D -->|UI / Slides / 3D| UI["/all-ui · /all-slides-decks · /all-3d-webgl"]
    D -->|Video / Image / Brand| VID["/all-video · /all-image-audio · /all-brand-figma"]
    D -->|Code / Test / Plan| ENG["/all-engineering · /all-testing-debug · /all-planning"]
    D -->|Security / Cloud / DB| SEC["/all-security · /all-cloud-devops · /all-databases"]
    D -->|Writing / Obsidian| WRI["/all-writing · /all-obsidian-pkm"]
    D -->|Codebase / Speed| FAST["graphify · agy-fast MCP (5 eager tools)"]
    D -->|Specialized Domain| CAT["/all-automation (833) · catalog (3,030+)"]
```

---

## 🚀 Quick Install

### Option 1: `skills.sh` CLI (Claude, Cursor, Codex, Gemini, Antigravity)

```bash
# List all available skills in this repo
npx skills add zeravrix/all-what-you-need --list

# Install a specific /all-* bundle or individual skill
npx skills add zeravrix/all-what-you-need@all-ui
npx skills add zeravrix/all-what-you-need@all-security
```

### Option 2: Claude Code Plugin Marketplace

```text
/plugin marketplace add zeravrix/all-what-you-need
```

### Option 3: One-Command Full Global Install (Antigravity / Gemini)

```bash
git clone --depth 1 https://github.com/zeravrix/all-what-you-need.git /tmp/all-what-you-need
bash /tmp/all-what-you-need/install.sh
```

### Option 4: Search the 3,030+ Offline Catalog

```bash
python3 skills/agentic-awesome-skills/scripts/search.py "kubernetes"
```

---

## 🔗 Upstream Repositories & Attribution

All credit for the individual skills, plugins, and rules belongs to their original authors and maintainers. Duplicates across repositories were automatically detected and removed:

| Source Repository | Focus | License |
| :--- | :--- | :--- |
| [`Leonxlnx/unlazy`](https://github.com/Leonxlnx/unlazy) | Completion discipline & acceptance gates | MIT |
| [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill) | High-craft frontend taste & aesthetic discipline | MIT |
| [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail) | Minimal code, YAGNI & shortest-diff discipline | MIT |
| [`Graphify-Labs/graphify`](https://github.com/Graphify-Labs/graphify) | AST codebase knowledge graph & query tools | Apache-2.0 |
| [`sickn33/agentic-awesome-skills`](https://github.com/sickn33/agentic-awesome-skills) | 3,030+ offline domain playbooks & catalog | MIT / CC BY 4.0 |
| [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | UI/UX design intelligence, styles & palettes | MIT |
| [`blader/humanizer`](https://github.com/blader/humanizer) | Remove AI-sounding writing patterns | MIT |
| [`obra/superpowers`](https://github.com/obra/superpowers) | Debugging, TDD, planning & review workflows | MIT |
| [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) | Ultra-terse token compression & refactoring | MIT |
| [`anthropics/skills`](https://github.com/anthropics/skills) | `frontend-design` & Anthropic official skill suite | See skill `LICENSE.txt` |
| [`mattpocock/skills`](https://github.com/mattpocock/skills) | `grilling`, domain modeling & architecture workflows | MIT |
| [`dickwu/apple-design-skill`](https://github.com/dickwu/apple-design-skill) | Apple HIG reviewer (123 reference pages) | MIT |
| [`vercel-labs/skills`](https://github.com/vercel-labs/skills) | `find-skills` ecosystem discovery | MIT |
| [`BehiSecc/VibeSec-Skill`](https://github.com/BehiSecc/VibeSec-Skill) | Web application security auditing & secure coding | MIT |
| [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) | Production engineering & quality playbooks | MIT |
| [`ayghri/i-have-adhd`](https://github.com/ayghri/i-have-adhd) | Always-on ADHD-friendly output formatting rules | MIT |
| [`INK-Q/agy-fast`](https://github.com/INK-Q/agy-fast) | Batched search, multi-edits & parallel checks MCP | MIT |
| [`affaan-m/ECC`](https://github.com/affaan-m/ECC) | Everything Claude Code (engineering & domain skills) | MIT |
| [`morluto/rea`](https://github.com/morluto/rea) | Rea agentic skill suite | See repo |
| [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable) | Frontend design polish & impeccable UI suite | MIT |
| [`nexu-io/open-design`](https://github.com/nexu-io/open-design) | 560+ modular design & creative skills | See repo |
| [`nexu-io/openmotion`](https://github.com/nexu-io/openmotion) | 270+ motion graphics & video template skills | See repo |
| [`tt-a1i/archify`](https://github.com/tt-a1i/archify) | Software architecture diagramming & design skills | See repo |
| [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes) | Video composition & Hyperframes skill suite | See repo |
| [`ComposioHQ/awesome-claude-skills`](https://github.com/ComposioHQ/awesome-claude-skills) | Curated awesome-claude-skills collection | Apache-2.0 / MIT |
| [`emilkowalski/skills`](https://github.com/emilkowalski/skills) | UI engineering, micro-interactions & motion skills | MIT |
| [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) | Huashu UI/visual design skill | See repo |
| [`NVIDIA/SkillSpector`](https://github.com/NVIDIA/SkillSpector) | Skill inspection & quality auditing | Apache-2.0 |
| [`OthmanAdi/planning-with-files`](https://github.com/OthmanAdi/planning-with-files) | File-based planning & execution workflows | MIT |
| [`lemomo-ai/lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) | Lemo Opuscar creative & production skills | See repo |
| [`citrolabs/ego-lite`](https://github.com/citrolabs/ego-lite) | Ego-Lite workflow skills | See repo |
| [`pascalorg/editor`](https://github.com/pascalorg/editor) | `pascal-3d`, `architect`, PR & architecture skills | See repo |
| [`Vincentwei1021/video-shotcraft`](https://github.com/Vincentwei1021/video-shotcraft) | Video shotcraft & cinematography skill | See repo |
| [`latent-spaces/brag`](https://github.com/latent-spaces/brag) | `brag` & `brag-slim` accomplishment docs | MIT |
| [`AgriciDaniel/claude-obsidian`](https://github.com/AgriciDaniel/claude-obsidian) | Obsidian, Markdown, Canvas & Wiki knowledge skills | MIT |
| [`erkamyaman/rust-anything`](https://github.com/erkamyaman/rust-anything) | Comprehensive Rust development skill | MIT |
| [`patch-gg/pixelfx`](https://github.com/patch-gg/pixelfx) | PixelFX visual effects & shader skill | See repo |
| [`kaomei/stickman-video-director`](https://github.com/kaomei/stickman-video-director) | Stickman video directing & storyboarding skill | See repo |
| [`kaankiziltug/logo-design-skill`](https://github.com/kaankiziltug/logo-design-skill) | SVG & brand logo design skill | MIT |
| [`cloudflare/security-audit-skill`](https://github.com/cloudflare/security-audit-skill) | Cloudflare security audit & review skills | Apache-2.0 |
| `no-ai-slop` & `delete-comment` | Anti-slop prose editor & ratchet comment cleanup | See skill directories |

---

## 📄 License

This repository's packaging, installer ([`install.sh`](./install.sh)), `/all-*` meta-skills, documentation, and custom assets are licensed under the [**MIT License**](./LICENSE).

Each bundled third-party skill, rule, and catalog entry retains its original license and attribution from its upstream repository listed above.
