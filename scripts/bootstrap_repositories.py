#!/usr/bin/env python3
"""Idempotent bootstrap: create missing AGENTS.md / TASKS.md in nonempty AW repositories."""
import base64
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

OWNER = os.environ.get("GH_OWNER", "alewendell10")
TOKEN = os.environ["GH_TOKEN"]
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parents[1]
SKIP = {"infra-base"}  # central automation repository
def api(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = Request(API + path, data=data, method=method, headers={
        "Authorization": "Bearer " + TOKEN,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "aw-repository-bootstrap",
        "Content-Type": "application/json",
    })
    try:
        with urlopen(req, timeout=25) as response:
            return response.status, json.load(response)
    except HTTPError as exc:
        if exc.code in (404, 409, 422):
            return exc.code, json.loads(exc.read().decode())
        raise

def main():
    repos = []
    page = 1
    while True:
        status, batch = api("GET", f"/installation/repositories?per_page=100&page={page}")
        if status != 200:
            raise RuntimeError(f"Unable to list installation repositories: {status}")
        repos.extend(batch["repositories"])
        if len(batch["repositories"]) < 100:
            break
        page += 1
    failures = []
    for repo in repos:
        name = repo["name"]
        full = repo["full_name"]
        if repo["owner"]["login"].lower() != OWNER.lower() or repo["archived"] or repo["disabled"] or name in SKIP or "backup" in name.lower():
            continue
        if not repo.get("size", 0):
            print(f"SKIP empty: {full}")
            continue
        branch = repo.get("default_branch")
        if not branch:
            continue
        for filename in ("AGENTS.md", "TASKS.md"):
            path = f"/repos/{full}/contents/{filename}"
            status, _ = api("GET", path)
            if status == 200:
                print(f"EXISTS {full}/{filename}")
                continue
            if status != 404:
                failures.append(f"{full}/{filename}: check HTTP {status}")
                continue
            template = (ROOT / "templates" / filename).read_text(encoding="utf-8")
            content = template.replace("{repo}", name)
            status, result = api("PUT", path, {
                "message": f"docs: initialize {filename} for agent continuity",
                "content": base64.b64encode(content.encode()).decode(),
                "branch": branch,
            })
            if status == 201:
                print(f"CREATED {full}/{filename}")
            elif status == 422:
                # A concurrent run or human may have created the file.
                check, _ = api("GET", path)
                if check == 200:
                    print(f"EXISTS (concurrent) {full}/{filename}")
                else:
                    failures.append(f"{full}/{filename}: HTTP {status}: {result}")
            else:
                failures.append(f"{full}/{filename}: HTTP {status}: {result}")
    if failures:
        raise RuntimeError("\n".join(failures))

if __name__ == "__main__":
    main()
