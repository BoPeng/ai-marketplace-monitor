"""Copy the documentation of the modular aimm repositories into ``docs/modular/``.

Each plugin documents itself in its ``docs/`` folder: ``index.md`` describes the package, and
``ai.md``, ``notification.md``, ``email.md``, ``marketplaces.md`` or ``commands.md`` describe what
it provides of that kind (a repository with only a README gets that as ``index.md``). What a
package provides is read from the ``aimm_core.*`` entry points of its ``pyproject.toml``. From
those the script writes the overview page and one page for each kind, listing its packages.

Run it before building the site: ``python docs/fetch_modular_docs.py``. Read the Docs runs it in
``.readthedocs.yaml`` (``jobs.pre_build``). For each repository in ``modular-repos.txt`` it takes
the latest release tag (the default branch if there is none), and copies the repository's
``docs/`` folder if that has an ``index.md``, or else its ``README.md`` as the page. Relative
links and images in a README are made to point to GitHub. A repository that cannot be fetched is
skipped with a warning, so that it never breaks the build.

To preview the site with documentation that is not released yet, set ``AIMM_DOCS_SOURCES`` to a
folder with checkouts of the repositories (``aimm-openai/``, ...): those are read instead of the
releases on GitHub.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib

HERE = Path(__file__).parent
OUT = HERE / "modular"
TAG = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")
# the kinds of plugin, as the suffix of an aimm_core.* entry point group, and the page title
KINDS = {
    "marketplaces": "Marketplaces",
    "ai": "AI services",
    "notification": "Notification channels",
    "email": "Email",
    "commands": "Commands and interfaces",
    "resources": "Shared resources",
}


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


def fetch(repo: str) -> dict:
    name = repo.split("/")[1]
    local = os.environ.get("AIMM_DOCS_SOURCES")
    if local and (Path(local) / name).is_dir():
        return copy_docs(Path(local) / name, repo, name, "HEAD", "local checkout")
    url = f"https://github.com/{repo}.git"
    tag = latest_tag(url)
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / name
        branch = ["--branch", tag] if tag else []
        run("git", "clone", "--depth", "1", *branch, url, str(clone))
        return copy_docs(clone, repo, name, tag or "HEAD", tag or "default branch")


def copy_docs(clone: Path, repo: str, name: str, ref: str, label: str) -> dict:
    """Copy the documentation of the checkout ``clone`` into ``docs/modular/<name>/``."""
    target = OUT / name
    shutil.rmtree(target, ignore_errors=True)
    project = tomllib.loads((clone / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    entry_points = project.get("entry-points", {})
    info = {
        "name": name,
        "description": project.get("description", ""),
        "kinds": [k for k in KINDS if f"aimm_core.{k}" in entry_points],
        "source": "docs/" if (clone / "docs" / "index.md").is_file() else "README.md",
        "ref": label,
    }
    if info["source"] == "docs/":
        shutil.copytree(clone / "docs", target, ignore=shutil.ignore_patterns(".*", "examples"))
        info["pages"] = {p.stem for p in target.glob("*.md")}
        add_toctree(target)
        return info
    target.mkdir(parents=True)
    (target / "index.md").write_text(
        absolute_links((clone / "README.md").read_text(encoding="utf-8"), repo, ref),
        encoding="utf-8",
    )
    info["pages"] = {"index"}
    return info


def add_toctree(target: Path) -> None:
    """List the other pages of a package under its index, so that the site can reach them."""
    pages = sorted(
        (p.relative_to(target).with_suffix("").as_posix() for p in target.rglob("*.md")),
        key=lambda p: (p.count("/"), p),
    )
    pages = [p for p in pages if p != "index"]
    if pages:
        with open(target / "index.md", "a", encoding="utf-8") as f:
            f.write("\n```{toctree}\n:hidden:\n\n" + "\n".join(pages) + "\n```\n")


def write_overview(packages: list[dict]) -> None:
    """The page listing every package, and a page for each kind listing its packages."""
    rows = "\n".join(
        f"| [{p['name']}]({p['name']}/index.md) | {p['description']} | "
        + ", ".join(KINDS[k] for k in p["kinds"])
        + " |"
        for p in packages
    )
    (OUT / "overview.md").write_text(
        "# All packages\n\n"
        "| Package | What it adds | Provides |\n| --- | --- | --- |\n" + rows + "\n",
        encoding="utf-8",
    )
    for kind, title in KINDS.items():
        items = []
        for p in packages:
            if kind not in p["kinds"]:
                continue
            page = kind if kind in p["pages"] else "index"
            items.append(f"- [{p['name']}]({p['name']}/{page}.md): {p['description']}")
        if items:
            (OUT / f"{kind}.md").write_text(f"# {title}\n\n" + "\n".join(items) + "\n", encoding="utf-8")


def main() -> None:
    repos = [
        line.strip()
        for line in (HERE / "modular-repos.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")
    ]
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    packages = []
    for repo in repos:
        try:
            info = fetch(repo)
        except Exception as e:  # a missing repository must not break the build
            print(f"WARNING: skipped {repo}: {e}", file=sys.stderr)
            continue
        packages.append(info)
        kinds = ", ".join(info["kinds"]) or "no plugin kinds"
        print(f"fetched {info['name']} {info['ref']}: {info['source']} ({kinds})")
    write_overview(packages)


if __name__ == "__main__":
    main()
