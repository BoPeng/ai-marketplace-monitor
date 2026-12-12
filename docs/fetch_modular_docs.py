"""Copy the documentation of the modular aimm repositories into ``docs/modular/``.

Run it before building the site: ``python docs/fetch_modular_docs.py``. Read the Docs runs it in
``.readthedocs.yaml`` (``jobs.pre_build``). For each repository in ``modular-repos.txt`` it takes
the latest release tag (the default branch if there is none), and copies the repository's
``docs/`` folder if that has an ``index.md``, or else its ``README.md`` as the page. Relative
links and images in a README are made to point to GitHub. A repository that cannot be fetched is
skipped with a warning, so that it never breaks the build.
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "modular"
TAG = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


def run(*args: str) -> str:
    return subprocess.run(args, check=True, capture_output=True, text=True, timeout=120).stdout


def latest_tag(url: str) -> str | None:
    """The highest vX.Y.Z tag of the repository, or None."""
    tags = []
    for line in run("git", "ls-remote", "--tags", "--refs", url).splitlines():
        name = line.split("refs/tags/", 1)[-1]
        if m := TAG.match(name):
            tags.append((tuple(int(g) for g in m.groups()), name))
    return max(tags)[1] if tags else None


def absolute_links(text: str, repo: str, ref: str) -> str:
    """Point the relative links and images of a README at GitHub."""

    def fix(m: re.Match[str]) -> str:
        bang, label, target = m.group(1), m.group(2), m.group(3)
        if re.match(r"([a-z][a-z0-9+.-]*:|#|/)", target, re.I):
            return m.group(0)
        path = target.removeprefix("./")
        if bang:
            return f"![{label}](https://raw.githubusercontent.com/{repo}/{ref}/{path})"
        return f"[{label}](https://github.com/{repo}/blob/{ref}/{path})"

    return re.sub(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)", fix, text)


def fetch(repo: str) -> str:
    name = repo.split("/")[1]
    url = f"https://github.com/{repo}.git"
    tag = latest_tag(url)
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / name
        branch = ["--branch", tag] if tag else []
        run("git", "clone", "--depth", "1", *branch, url, str(clone))
        target = OUT / name
        shutil.rmtree(target, ignore_errors=True)
        if (clone / "docs" / "index.md").is_file():
            shutil.copytree(clone / "docs", target, ignore=shutil.ignore_patterns(".*"))
            return f"{name} {tag or 'default branch'}: docs/"
        readme = clone / "README.md"
        target.mkdir(parents=True)
        (target / "index.md").write_text(
            absolute_links(readme.read_text(encoding="utf-8"), repo, tag or "HEAD"),
            encoding="utf-8",
        )
        return f"{name} {tag or 'default branch'}: README.md"


def main() -> None:
    repos = [
        line.strip()
        for line in (HERE / "modular-repos.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")
    ]
    OUT.mkdir(exist_ok=True)
    for repo in repos:
        try:
            print(f"fetched {fetch(repo)}")
        except Exception as e:  # a missing repository must not break the build
            print(f"WARNING: skipped {repo}: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
