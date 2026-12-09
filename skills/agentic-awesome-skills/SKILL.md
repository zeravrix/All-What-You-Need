---
name: agentic-awesome-skills
description: Search and load specialized playbooks from the local offline catalog of 3,055+ agentic coding skills (AAS). Use whenever you need instructions or domain playbooks for specialized languages, cloud providers (AWS/GCP/Azure), frameworks, DevOps, security, or workflows not covered by built-in skills.
---

# Agentic Awesome Skills (AAS Catalog)

Access 3,055+ offline domain skills directly on this machine.

## Search the Catalog

Run the built-in search script:

```bash
python3 /home/u1m/.gemini/config/skills/agentic-awesome-skills/scripts/search.py "<topic or keyword>"
```

Example:
```bash
python3 /home/u1m/.gemini/config/skills/agentic-awesome-skills/scripts/search.py "kubernetes"
python3 /home/u1m/.gemini/config/skills/agentic-awesome-skills/scripts/search.py "django"
python3 /home/u1m/.gemini/config/skills/agentic-awesome-skills/scripts/search.py "rust"
```

## Reading and Activating a Skill

The search output prints the absolute path to each matching `SKILL.md`. Simply read the file using your `read_file` tool to activate that playbook!
