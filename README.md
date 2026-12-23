# All What You Need

A cross-agent collection of reusable skills for software engineering, design, research, writing, and automation. Install the collection as a plugin or pick individual skills. Use the manual router on any host that can read skill files.

## Quick start

| Agent | Install |
| --- | --- |
| Codex desktop | Open this checkout as a project and install **All What You Need** from its marketplace in Plugins. |
| Claude Code | Run `/plugin marketplace add .` from the checkout, then `/plugin install all-what-you-need@all-what-you-need`. |
| Gemini CLI | Run `gemini extensions install .` from the checkout. |
| Cursor, VS Code, Copilot, OpenCode, Antigravity and other agents | See [installation by agent](docs/agent-compatibility.md) for marketplace, plugin, and individual skill options. |

To install a few skills from a local checkout into a project, run this from the project directory:

```sh
npx skills add "/path/to/All-What-You-Need" --skill all-what-you-need frontend-design theme-factory
```

Choose your agent when prompted. When the changes are published to GitHub, you can use `zeravrix/All-What-You-Need` as the source.

## Let the agent pick a skill

Select [**All What You Need**](skills/all-what-you-need/SKILL.md) and add a task. The router finds relevant installed skills, reads the best match, and applies it to the task. For example, “Build an accessible dashboard with our existing React components” can match an accessibility or React skill, depending on what is installed and which part of the request needs specialist guidance.

- **Codex CLI:** `$all-what-you-need Build an accessible React dashboard`
- **Claude Code plugin:** `/all-what-you-need:all-what-you-need Build an accessible React dashboard`
- **Gemini CLI:** `/all-what-you-need Build an accessible React dashboard`
- **Any agent with file access:** “Read `skills/all-what-you-need/SKILL.md` and use it to select and apply the best skills for this task.”

Where a host supports automatic skill matching, individual skills remain eligible. Use the router when you want to explicitly ask the agent to select the skills.

## Explore the collection

- [Skill catalog](CATALOG.md) lists the skills and their descriptions.
- [Domain bundles](skills/all-skills/SKILL.md) group related workflows for browsing.
- [Theme Factory](skills/theme-factory/SKILL.md) includes palettes and typography for slides, documents, and web artifacts.
- [Offline catalog](catalog/) holds additional reference playbooks.
- [Agent compatibility](docs/agent-compatibility.md) covers the installation options, manual fallback, and original installer.

The main plugin packages skills and their resources. Some specialists depend on a host tool, external service, or runtime. Check the selected skill for its requirements.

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
