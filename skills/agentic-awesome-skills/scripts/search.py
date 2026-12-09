#!/usr/bin/env python3
"""Search agentic-awesome-skills catalog."""
import json
import sys
import os

CATALOG_PATH = "/home/u1m/.gemini/config/skills_repo/agentic-awesome-skills/skills_index.json"
REPO_PATH = "/home/u1m/.gemini/config/skills_repo/agentic-awesome-skills"

def search(query, limit=10):
    if not os.path.exists(CATALOG_PATH):
        print(f"Catalog not found at {CATALOG_PATH}")
        return []
    with open(CATALOG_PATH, 'r', encoding='utf-8') as f:
        catalog = json.load(f)
    
    q_words = [w.lower() for w in query.split()]
    matches = []
    for item in catalog:
        name = item.get("name", "").lower()
        desc = item.get("description", "").lower()
        cat = item.get("category", "").lower()
        score = 0
        for w in q_words:
            if w in name:
                score += 3
            if w in desc:
                score += 1
            if w in cat:
                score += 2
        if score > 0:
            matches.append((score, item))
            
    matches.sort(key=lambda x: x[0], reverse=True)
    return [m[1] for m in matches[:limit]]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 search.py <query> [limit]")
        sys.exit(1)
    query = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    results = search(query, limit)
    print(f"Found {len(results)} matches for '{query}':\n")
    for r in results:
        skill_path = os.path.join(REPO_PATH, r.get("path", ""), "SKILL.md")
        exists = " [SKILL.md ready]" if os.path.exists(skill_path) else ""
        print(f"• ID: {r.get('id')} ({r.get('category')})")
        print(f"  Name: {r.get('name')}")
        print(f"  Description: {r.get('description')}")
        print(f"  File: {skill_path}{exists}\n")
