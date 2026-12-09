<div align="center">

<img src="./assets/banner.svg" alt="all-what-you-need banner" width="100%" />

<br />

[![Core Skills](https://img.shields.io/badge/Core_Skills-2,027-38bdf8?style=for-the-badge)](./CATALOG.md)
[![Meta Bundles](https://img.shields.io/badge/Meta_Bundles-9%20(%2Fall--*)-f472b6?style=for-the-badge)](#-the-all--meta-skills)
[![Offline Catalog](https://img.shields.io/badge/Offline_Catalog-3,030%2B-818cf8?style=for-the-badge)](./catalog/skills)
[![License](https://img.shields.io/badge/License-MIT-eab308?style=for-the-badge)](./LICENSE)
[![Agents](https://img.shields.io/badge/Works_With-Antigravity%20%7C%20Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Gemini-34d399?style=for-the-badge)](#-quick-install)

**One deduplicated repository containing every skill, `/all-*` domain bundle, always-on rule, MCP accelerator, and offline playbook an AI coding agent needs.**

[Browse Full Catalog](./CATALOG.md) · [`/all-*` Meta-Skills](#-the-all--meta-skills) · [Quick Install](#-quick-install) · [Upstream Attribution](#-upstream-repositories--attribution)

</div>

---

## 🎯 The `/all-*` Meta-Skills

Instead of invoking individual skills one by one, invoke (or let the agent auto-trigger) a single `/all-*` meta-skill to orchestrate **all** skills of that domain together:

| Meta-Skill | Skills Included | Use When | Link |
| :--- | :---: | :--- | :--- |
| **`/all-ui`** | **308** | Any UI/UX, frontend design, animation, Apple HIG, logo, or design-system work | [`skills/all-ui`](./skills/all-ui/SKILL.md) |
| **`/all-engineering`** | **265** | Debugging, TDD, code review, refactoring, planning, architecture, CI/CD | [`skills/all-engineering`](./skills/all-engineering/SKILL.md) |
| **`/all-video`** | **204** | Video production, motion graphics, OpenMotion, Hyperframes, Stickman, Shotcraft, PixelFX | [`skills/all-video`](./skills/all-video/SKILL.md) |
| **`/all-writing`** | **119** | Humanizer, anti-AI-slop, Obsidian/Wiki knowledge bases, docs, ADRs, brag docs | [`skills/all-writing`](./skills/all-writing/SKILL.md) |
| **`/all-research`** | **54** | Deep research, `graphify` AST knowledge graph, `find-skills`, `SkillSpector`, idea refinement | [`skills/all-research`](./skills/all-research/SKILL.md) |
| **`/all-security`** | **37** | OWASP, `vibesec`, Cloudflare `security-audit-skill`, hardening, auth & secrets | [`skills/all-security`](./skills/all-security/SKILL.md) |
| **`/all-cloud-devops`** | **37** | GCP, AWS, Azure, Cloudflare, Kubernetes, Docker, Terraform, Firebase | [`skills/all-cloud-devops`](./skills/all-cloud-devops/SKILL.md) |
| **`/all-rust`** | **5** | Rust engineering, systems programming, Cargo, `rust-anything` | [`skills/all-rust`](./skills/all-rust/SKILL.md) |
| **`/all-skills`** | **All 2,027+** | Master router across every core skill and the 3,030+ offline catalog | [`skills/all-skills`](./skills/all-skills/SKILL.md) |

---

## ⚡ How Auto-Discovery Works

```mermaid
flowchart LR
    U["User Prompt"] --> R["Always-On Rules<br/>(i-have-adhd · ponytail · agy-fast)"]
    R --> D{"Agent Semantic Router"}
    D -->|UI / Design| UI["/all-ui (308 skills)"]
    D -->|Security / Audit| SEC["/all-security (37 skills)"]
    D -->|Video / Motion| VID["/all-video (204 skills)"]
    D -->|Engineering / Debug| ENG["/all-engineering (265 skills)"]
    D -->|Writing / Obsidian| WRI["/all-writing (119 skills)"]
    D -->|Codebase / Speed| FAST["graphify · agy-fast MCP (5 eager tools)"]
    D -->|Specialized Domain| CAT["agentic-awesome-skills (3,030+ offline)"]
```

---

## 🚀 Quick Install

### Option 1: One-Command Global Install (Antigravity / Gemini)

```bash
git clone --depth 1 https://github.com/zeravrix/all-what-you-need.git /tmp/all-what-you-need
bash /tmp/all-what-you-need/install.sh
```

### Option 2: Project-Scoped (Any Repo)

Copy `skills/` into `.agents/skills/` (or `.claude/skills/`) at the root of your repository, or reference [`skills.json`](./skills.json).

### Option 3: Search the 3,030+ Offline Catalog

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
