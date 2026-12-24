"""Rewrites the open source block of README.md from GitHub's own record.

Output: README.md, the text between the `<!-- merged:start -->` and
`<!-- merged:end -->` markers. Everything else in the file is hand written.

It asks the GitHub search API for every merged pull request this account
opened in a repository it does not own, groups them by repository, reads each
repository's star count and prints every project as plain markdown: no image,
no third party service, nothing that can break.

Run it locally with a token in the environment:
    GITHUB_TOKEN=$(gh auth token) python build_readme.py
The workflow in .github/workflows/build.yml runs it every day.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

USER = "Yasser-Ameur"
# Not upstream work: his own account and organisation, a university team
# repository, and a collaborator's private project.
OWN = ("Yasser-Ameur", "Project-Nexus-YR", "SwEnt-FestivAR", "FlowerYes")
# An entry added to a link list is not a code contribution. Those lists are
# the repositories named awesome-*; a title filter would also drop real work
# such as "Add ReadStartTime to TraceBatchQueryData", so there is none.
SKIP_REPO = re.compile(r"/awesome[-_]", re.IGNORECASE)
LATEST = 5  # most recent merges listed under the table
TOP = 10  # largest projects shown before the rest fold away
START, END = "<!-- merged:start -->", "<!-- merged:end -->"


def get(url: str, token: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "profile-readme",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def stars(repos: list[str], token: str) -> dict[str, int]:
    """The star count of each repository, so a reader can weigh the projects."""
    return {
        repo: get(f"https://api.github.com/repos/{repo}", token)["stargazers_count"]
        for repo in repos
    }


def short(count: int) -> str:
    """1234 as 1.2k, 92900 as 92.9k, 950 as 950."""
    if count < 1000:
        return str(count)
    return f"{count / 1000:.1f}".rstrip("0").rstrip(".") + "k"


def search(query: str, token: str) -> list[dict]:
    """Every result of one issue search, following pages until it runs out."""
    items: list[dict] = []
    for page in range(1, 11):  # the search API stops at 1,000 results
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": query, "per_page": 100, "page": page, "sort": "updated"}
        )
        answer = get(url, token)
        if answer.get("incomplete_results"):
            # A partial answer would print a lower count than the truth.
            raise SystemExit(
                "GitHub returned incomplete results: leaving README.md as it is"
            )
        batch = answer["items"]
        items.extend(batch)
        if len(batch) < 100:
            break
    return items


def merged_upstream(token: str) -> list[dict]:
    exclusions = " ".join(f"-user:{owner}" for owner in OWN)
    found = search(f"is:pr is:merged author:{USER} {exclusions}", token)
    rows = []
    for item in found:
        repo = item["repository_url"].split("/repos/", 1)[1]
        if SKIP_REPO.search("/" + repo):
            continue
        merged_at = item["pull_request"].get("merged_at") or item["closed_at"]
        rows.append(
            {
                "repo": repo,
                "title": item["title"],
                "url": item["html_url"],
                "number": item["number"],
                "merged": merged_at[:10],
            }
        )
    return rows


def render(rows: list[dict], starred: dict[str, int]) -> str:
    if not rows:
        raise SystemExit("no merged pull requests found: refusing to blank the section")
    per_repo = Counter(row["repo"] for row in rows)
    # The most starred projects first; the rest fold away, most merges first.
    by_stars = sorted(
        per_repo.items(), key=lambda pair: (-starred[pair[0]], pair[0].lower())
    )
    largest = by_stars[:TOP]
    others = sorted(by_stars[TOP:], key=lambda pair: -pair[1])

    def link(repo: str) -> str:
        query = urllib.parse.quote(f"is:pr is:merged author:{USER}")
        return f"[{repo}](https://github.com/{repo}/pulls?q={query})"

    head = ["| Project | Stars | Merged |", "|---|--:|--:|"]

    def table(pairs: list[tuple[str, int]]) -> list[str]:
        return head + [
            f"| {link(repo)} | {short(starred[repo])} | {count} |"
            for repo, count in pairs
        ]

    lines = [
        (
            f"**{len(rows)} pull requests merged into {len(per_repo)} projects**, "
            f"counted from GitHub every day. The {len(largest)} largest:"
        ),
        "",
        *table(largest),
    ]
    if others:
        # GitHub renders markdown inside <details> only after a blank line.
        lines += [
            "",
            f"<details><summary>{len(others)} more projects</summary>",
            "",
            *table(others),
            "",
            "</details>",
        ]
    everything = urllib.parse.quote(
        f"is:pr is:merged author:{USER} " + " ".join(f"-user:{owner}" for owner in OWN)
    )
    lines += [
        "",
        f"[All of them](https://github.com/search?q={everything}&type=pullrequests).",
        "",
        "Latest:",
        "",
    ]
    newest = sorted(rows, key=lambda row: row["merged"], reverse=True)[:LATEST]
    lines += [
        f"- {row['merged']} · [{row['repo']}#{row['number']}]({row['url']}) · {row['title']}"
        for row in newest
    ]
    return "\n".join(lines)


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "")
    if not token:
        print("GITHUB_TOKEN is not set", file=sys.stderr)
        return 2
    readme = Path(__file__).with_name("README.md")
    text = readme.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print("markers not found in README.md", file=sys.stderr)
        return 2
    rows = merged_upstream(token)
    block = render(rows, stars(sorted({row["repo"] for row in rows}), token))
    head, _, tail = text.partition(START)
    _, _, tail = tail.partition(END)
    updated = f"{head}{START}\n{block}\n{END}{tail}"
    if updated != text:
        readme.write_text(updated, encoding="utf-8", newline="\n")
        print("README.md updated")
    else:
        print("README.md already current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
