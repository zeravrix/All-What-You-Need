<div align="center">

<img src="./assets/banner.svg" alt="all-what-you-need banner" width="100%" />

<br />

[![Core Skills](https://img.shields.io/badge/Core_Skills-575-38bdf8?style=for-the-badge)](./CATALOG.md)
[![Offline Catalog](https://img.shields.io/badge/Offline_Catalog-3,030%2B-818cf8?style=for-the-badge)](./catalog/skills)
[![Always-On Rules](https://img.shields.io/badge/Always--On_Rules-3-f472b6?style=for-the-badge)](./rules)
[![License](https://img.shields.io/badge/License-MIT-eab308?style=for-the-badge)](./LICENSE)
[![Agents](https://img.shields.io/badge/Works_With-Antigravity%20%7C%20Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Gemini-34d399?style=for-the-badge)](#-quick-install)

**One repository containing every skill, always-on rule, MCP accelerator, and domain playbook an AI coding agent needs — structured for automatic, zero-config discovery.**

[Browse Full Catalog](./CATALOG.md) · [Quick Install](#-quick-install) · [Architecture](#-how-auto-discovery-works) · [Skill Suites](#-included-skill-suites)

</div>

---

## ⚡ How Auto-Discovery Works

Every skill in [`skills/`](./skills/) ships with compliant YAML frontmatter (`name` + action-oriented `description`) so compatible AI agents automatically load the right playbook on demand without bloating context.

```mermaid
flowchart LR
    U["User Prompt"] --> R["Always-On Rules<br/>(i-have-adhd · ponytail · agy-fast)"]
    R --> D{"Agent Semantic Router"}
    D -->|UI / Design| UI["frontend-design · ui-ux-pro-max · apple-design"]
    D -->|Engineering / Debug| ENG["superpowers · mattpocock · addyosmani · unlazy"]
    D -->|Security / Cleanup| SEC["vibesec · delete-comment · humanizer · no-ai-slop"]
    D -->|Codebase / Speed| FAST["graphify · agy-fast MCP (5 eager tools)"]
    D -->|Specialized Domain| CAT["agentic-awesome-skills<br/>(3,030+ offline playbooks)"]
```

---

## 📦 Included Skill Suites

| Category | Suites & Highlights | Count | Directory |
| :--- | :--- | :---: | :--- |
| **Engineering & Workflows** | `superpowers`, `addyosmani-agent-skills`, `mattpocock-skills`, `ecc`, `unlazy` | 400+ | [`skills/`](./skills/) |
| **UI / UX & Design Systems** | `ui-ux-pro-max` (80 styles, 194 palettes, 141 UX rules), `frontend-design`, `apple-design` (123 Apple HIG pages), `design-system`, `slides` | 15+ | [`skills/ui-ux-pro-max`](./skills/ui-ux-pro-max) |
| **Security & Code Hygiene** | `vibesec` (OWASP/web security), `delete-comment` (ratchet comment linter), `ecc` security reviews | 20+ | [`skills/vibesec`](./skills/vibesec) |
| **Writing & Anti-AI-Slop** | `humanizer`, `no-ai-slop`, `caveman` (ultra-terse token compression) | 25+ | [`skills/humanizer`](./skills/humanizer) |
| **Codebase Graph & Speed** | `graphify` (AST knowledge graph), `agy-fast` (batched search, atomic multi-edits, parallel checks), `find-skills` | 8 | [`plugins/agy-fast`](./plugins/agy-fast) |
| **Always-On Behavior** | `i-have-adhd` (action-first, numbered steps), `ponytail` (YAGNI, shortest diff), `agy-fast` (tool routing) | 3 | [`rules/`](./rules) |
| **Offline Domain Catalog** | `agentic-awesome-skills` (Cloud, Kubernetes, Rust, Go, Python, Django, AI/ML, DevOps, Mobile, etc.) | 3,030+ | [`catalog/skills/`](./catalog/skills) |

> See [`CATALOG.md`](./CATALOG.md) for the complete indexed table of all **575** installed skills.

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

## 📁 Repository Layout

```text
all-what-you-need/
├── README.md          # Overview, architecture diagram, and quick start
├── CATALOG.md         # Full index of all 575 installed skills
├── install.sh         # Global installer for ~/.gemini/config/
├── skills.json        # Antigravity skills manifest
├── assets/
│   └── banner.svg     # Hero visual banner
├── rules/             # Always-on agent rules (i-have-adhd, ponytail, agy-fast)
├── plugins/           # Bundled MCP & hook plugins (agy-fast)
├── skills/            # 575 ready-to-discover skill directories
└── catalog/           # 3,030+ offline domain skills + skills_index.json
```

---

## 🔗 Upstream Repositories & Attribution

All credit for the individual skills, plugins, and rules belongs to their original authors and maintainers:

| Source Repository | Focus | License |
| :--- | :--- | :--- |
| [`Leonxlnx/unlazy`](https://github.com/Leonxlnx/unlazy) | Completion discipline & acceptance gates | MIT |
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
| [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) | 26 production engineering & quality playbooks | MIT |
| [`ayghri/i-have-adhd`](https://github.com/ayghri/i-have-adhd) | Always-on ADHD-friendly output formatting rules | MIT |
| [`INK-Q/agy-fast`](https://github.com/INK-Q/agy-fast) | Batched search, multi-edits & parallel checks MCP | MIT |
| [`affaan-m/ECC`](https://github.com/affaan-m/ECC) | Everything Claude Code (329 engineering & domain skills) | MIT |
| `no-ai-slop` & `delete-comment` | Anti-slop prose editor & ratchet comment cleanup | See skill directories |

---

## 📄 License

This repository's packaging, installer ([`install.sh`](./install.sh)), documentation, and custom assets are licensed under the [**MIT License**](./LICENSE).

Each bundled third-party skill, rule, and catalog entry retains its original license and attribution from its upstream repository listed above.
