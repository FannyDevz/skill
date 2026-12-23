#!/usr/bin/env python3
"""Perbarui semua sha upstream ke commit terbaru. Butuh `gh`. Cek `git diff` sebelum commit."""
import json, pathlib, subprocess

path = pathlib.Path(__file__).parent.parent / ".claude-plugin/marketplace.json"
data = json.loads(path.read_text())
for plugin in data["plugins"]:
    src = plugin["source"]
    if isinstance(src, dict):
        repo = src.get("repo") or src["url"].removeprefix("https://github.com/").removesuffix(".git")
        new = subprocess.check_output(["gh", "api", f"repos/{repo}/commits/{src.get('ref', 'HEAD')}", "--jq", ".sha"], text=True).strip()
        if new != src["sha"]:
            print(f"{plugin['name']}: https://github.com/{repo}/compare/{src['sha'][:12]}...{new[:12]}")
            src["sha"] = new
path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
