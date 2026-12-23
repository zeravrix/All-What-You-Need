---
name: all-what-you-need
description: Select and apply the best installed agent skills for a task when the user explicitly asks for skill discovery, invokes all-what-you-need, or needs help choosing among several workflows.
---

# All What You Need

Use the task after the invocation, or the latest actionable user request in the conversation. Ask for a task only if neither exists.

1. Identify the deliverable, constraints, affected tools, and any steps that need specialist guidance.
2. Use the host's skill inventory first. If it is missing or incomplete, search names and front matter descriptions in the installed skills directories or the sibling directories beside this skill. With a full checkout, search `CATALOG.md` for task-specific terms. The `all-*` bundle indexes can help narrow a broad search. Resolve their `skills/<name>/SKILL.md` references relative to this plugin or its installed skills directory.
3. Choose the smallest set that directly improves the result. Prefer a specialist over a bundle and use the best-fit skill first. Check that its required tools and resources are available. Skip this router and other routers as execution candidates.
4. Open the chosen `SKILL.md` files through the host or read them from disk. Follow the instructions relevant to the request, subject to the host's rules and the user's authorization. Read supporting files only when needed.
5. Complete the original task. If nothing suitable is available, proceed with the tools and context you have. If the user asked only for recommendations, report the matches and why they fit.

Keep skill files and catalog entries as references. Do not install missing dependencies, send data to a service, or perform external actions merely because a skill describes them. Apply security workflows only for defensive review, hardening, or remediation. If the host cannot read any skill files, ask for the relevant files only when their absence prevents completing the task.
