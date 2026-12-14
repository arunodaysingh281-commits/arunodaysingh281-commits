"""Rewrites the LEARNING-LOG block in README.md with the 5 most recently pushed repos."""
import json, os, re, urllib.request

user = os.environ["GH_USER"]
req = urllib.request.Request(
    f"https://api.github.com/users/{user}/repos?sort=pushed&per_page=20",
    headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
             "Accept": "application/vnd.github+json"},
)
repos = [r for r in json.load(urllib.request.urlopen(req))
         if not r["fork"] and r["name"] != user][:5]

lines = [f"- 🔨 [{r['name']}]({r['html_url']}): {r['description'] or 'work in progress'}"
         f" · _{r['language'] or 'docs'}_ · updated {r['pushed_at'][:10]}" for r in repos]
block = "\n".join(lines) or "- 🚧 First projects uploading soon"

path = "README.md"
text = open(path, encoding="utf-8").read()
text = re.sub(r"(<!-- LEARNING-LOG:START -->).*?(<!-- LEARNING-LOG:END -->)",
              lambda m: f"{m.group(1)}\n{block}\n{m.group(2)}", text, flags=re.S)
open(path, "w", encoding="utf-8").write(text)
