"""Project a GitHub pull request into a temporary Mission Control evidence record."""

import argparse
from fnmatch import fnmatchcase
from html.parser import HTMLParser
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import sys


class Screenshots(HTMLParser):
    """Read rendered HTML so comments and Markdown examples don't count."""

    def __init__(self):
        super().__init__()
        self.heading = None
        self.in_section = False
        self.sources = set()

    def handle_starttag(self, tag, attrs):
        if tag in ("h1", "h2"):
            self.in_section = False
            self.heading = ""
        elif self.in_section and tag == "img":
            image = dict(attrs)
            src = (image.get("src") or "").strip()
            if src.startswith("https://") and (image.get("alt") or "").strip():
                self.sources.add(src)

    def handle_data(self, data):
        if self.heading is not None:
            self.heading += data

    def handle_endtag(self, tag):
        if tag in ("h1", "h2") and self.heading is not None:
            self.in_section = self.heading.strip().lower() in ("screens", "screenshots")
            self.heading = None


def evidence(pr, files, paths, exclude, label):
    if len(files) != pr["changed_files"]:
        raise ValueError("Incomplete PR file list. Check the GitHub file limit and retry.")

    def matches(path):
        return any(fnmatchcase(path, p) for p in paths) and not any(
            fnmatchcase(path, p) for p in exclude
        )

    ui = any(item["name"] == label for item in pr["labels"]) or any(
        matches(name)
        for file in files
        for name in (file["filename"], file.get("previous_filename"))
        if name
    )
    images = Screenshots()
    images.feed(pr["body_html"] or "")
    images.close()
    return ui, len(images.sources)


def validate(ui, count):
    # Only trusted booleans and counts enter the bundle. Isolate the check from
    # unrelated rules and documents in the consumer's checkout.
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        shutil.copyfile(Path(__file__).with_name("rule.yaml"), root / "rule.yaml")
        (root / "mission-control.toml").write_text('[kb]\nuse = ["./rule.yaml"]\n')
        kb = root / "kb"
        kb.mkdir()
        (kb / "index.md").write_text(
            '---\nokf_version: "0.3"\ntitle: Review\ndescription: Review evidence.\n---\n'
            '# Review\n\n- [PR](pr.md) - Screenshot evidence.\n'
        )
        (kb / "pr.md").write_text(
            '---\ntype: Pull request\ntitle: PR\ndescription: Screenshot evidence.\n'
            f'ui_change: {str(ui).lower()}\nscreenshot_count: {count}\n---\n# PR\n'
        )
        return subprocess.run(
            ["mission-control", "kb", "validate", "kb"],
            cwd=root, capture_output=True, text=True,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int)
    parser.add_argument("--ui-path", action="append", required=True)
    parser.add_argument("--exclude", action="append", default=[])
    parser.add_argument("--label", default="ui-change")
    args = parser.parse_args()
    endpoint = "repos/{owner}/{repo}/pulls/" + str(args.number)
    pr = json.loads(subprocess.check_output([
        "gh", "api", endpoint, "-H", "Accept: application/vnd.github.html+json",
    ]))
    pages = json.loads(subprocess.check_output([
        "gh", "api", endpoint + "/files?per_page=100", "--paginate", "--slurp",
    ]))
    files = [file for page in pages for file in page]
    ui, count = evidence(pr, files, args.ui_path, args.exclude, args.label)
    print(
        f"PR #{args.number} at {pr['head']['sha']}: "
        f"UI change = {ui}, screenshots = {count}", flush=True,
    )
    result = validate(ui, count)
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
