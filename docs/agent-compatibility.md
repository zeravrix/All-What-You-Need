# Agent compatibility

Choose one installation method per agent to avoid duplicate skills in its picker. Install from the updated checkout to use local changes before they are pushed to GitHub.

| Agent | Install | Invoke the router |
| --- | --- | --- |
| Codex desktop | Open the checkout as a project. In Plugins, select the **All What You Need** marketplace, then install the plugin. | Select **All What You Need** in the skill picker or use the slash suggestion when your client offers it. |
| Codex CLI | Run `codex plugin marketplace add .` from the checkout to register the marketplace. Install with `codex plugin add all-what-you-need@all-what-you-need` on versions that provide it, or use the desktop Plugins UI. For skill-only installation, use the Skills CLI command below. | Type `$all-what-you-need` or find the skill through `/skills`. |
| Claude Code | Run `/plugin marketplace add .` from the checkout, then `/plugin install all-what-you-need@all-what-you-need`. | Use `/all-what-you-need:all-what-you-need <task>`. |
| Gemini CLI | Run `gemini extensions install .` from the checkout. Restart Gemini CLI. | Use `/all-what-you-need <task>`. |
| Cursor | Use the Skills CLI command below with `--agent cursor`, or add the updated GitHub repo as a marketplace in Cursor. | Pick the router from the skill suggestions or name it in your request. |
| VS Code / GitHub Copilot | In Agent Customizations, choose **Install Plugin from Source** and select the checkout folder. You can also register the repository as a marketplace. | Use the host's skill picker or name the router in your request. |
| OpenCode, Antigravity and other hosts supported by Skills CLI | Run the command below from your target project and select your agent. | Use the host's skill picker or name the router in your request. |

## Install selected skills

Run this from the project where you want to use the skills. Replace the path with the absolute path to your checkout. The example installs the router, a specialist, and the styling themes.

```sh
npx skills add "/path/to/All-What-You-Need" --skill all-what-you-need frontend-design theme-factory
```

Once the changes are on GitHub, you can use `zeravrix/All-What-You-Need` as the source. To discover the collection first, run `npx skills add "/path/to/All-What-You-Need" --list`.

## Agents without automatic skill matching

Explicitly attach or invoke the router and include your task. For a host with no skill picker, attach [SKILL.md](../skills/all-what-you-need/SKILL.md) and grant access to the skill files, or attach the relevant specialist files yourself. The router can select only from skills the agent can discover and read. Installing the router by itself does not install specialists.

If the host treats slash text as a built-in command, use plain text: “Use the all-what-you-need skill to select and apply the best available skills for this task: …”. Command names and namespaces vary by host.

## Legacy tools

The portable plugin installs skills and their supporting files. The Gemini extension also adds the slash command. [The original Bash installer](../install.sh), [optional rules](../rules), [agy-fast plugin](../plugins/agy-fast), and [offline catalog](../catalog) remain available separately.
