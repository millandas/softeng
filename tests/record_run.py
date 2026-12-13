"""Run tests and append a test-run record to docs/test_record.md.

Usage, from the project folder:
    .venv/bin/python -m tests.record_run              # whole suite
    .venv/bin/python -m tests.record_run -k ord_26    # selected cases (unittest -k patterns)

The record names the version tested, a git tag such as v7 on the current commit, so
the run is refused while code differs from that commit or the commit has no version tag.
Exit status is 1 if any selected test fails.
"""
import argparse
import platform
import re
import subprocess
import sys
import unittest
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECORD = ROOT / "docs" / "test_record.md"
HEADER = """# Test record

One section per test run, appended by `python -m tests.record_run`. Each case ID
links the test specification, the executable test and its verdict. Discrepancies
and decisions about them are written under the run they concern.

Each run names the version tested (v0, v1, ...). Versions are numbered in order, and
each one is a git tag on the exact commit tested in the project repository.
"""
VERSION_TAG = re.compile(r"v(\d+)")


def git(*args: str) -> str:
    """Output of a git command run in the project folder; exit if git cannot answer."""
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                              check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        sys.exit("Recording needs the project's git repository, to name the version tested.\n"
                 "Without it, run the tests with: python -m unittest discover -s tests -t . -b")


def version_tags(*tag_args: str) -> dict[str, int]:
    """Version tags (v0, v1, ...) selected by the git tag arguments, with their numbers."""
    return {tag: int(match.group(1)) for tag in git("tag", "--list", *tag_args).split()
            if (match := VERSION_TAG.fullmatch(tag))}


def tested_version() -> str:
    """Version tag of the current commit, or exit if the working tree differs from that
    commit or the commit has no version tag."""
    changes = [entry for entry in git("status", "--porcelain").splitlines()
               if not entry.endswith(RECORD.relative_to(ROOT).as_posix())]
    if changes:
        sys.exit("Commit first, so the record names the exact version tested:\n"
                 + "\n".join(changes))
    tags = version_tags("--points-at", "HEAD")
    if not tags:
        next_number = max(version_tags().values(), default=-1) + 1
        sys.exit("Tag this commit with its version first, so the record can name it:\n"
                 f"    git tag v{next_number}")
    return max(tags, key=tags.get)


def first_line(text: str) -> str:
    """First line of a failure message, empty if there is none."""
    return (text.splitlines() or [""])[0]


class Verdicts(unittest.TestResult):
    """Collects one (test, verdict, detail) row per test, with output buffered."""

    def __init__(self):
        super().__init__()
        self.buffer = True
        self.rows = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.rows.append((test, "pass", ""))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.rows.append((test, "FAIL", first_line(str(err[1]))))

    def addError(self, test, err):
        super().addError(test, err)
        self.rows.append((test, "ERROR", first_line(f"{err[0].__name__}: {err[1]}")))


def case_row(test, verdict: str, detail: str) -> str:
    """Markdown table row: case ID, description, verdict, detail."""
    case_id, _, description = (test.shortDescription() or test.id()).partition(":")
    return f"| {case_id} | {description.strip()} | {verdict} | {detail.replace('|', '/')} |"


def main() -> int:
    """Run the selected tests and append their verdicts to the record."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("-k", action="append", default=[], metavar="PATTERN",
                        help="only run tests whose name contains PATTERN")
    patterns = parser.parse_args().k
    tested = tested_version()

    loader = unittest.TestLoader()
    loader.testNamePatterns = [f"*{pattern}*" for pattern in patterns] or None
    suite = loader.discover(str(ROOT / "tests"), top_level_dir=str(ROOT))
    result = Verdicts()
    suite.run(result)

    failed = len(result.failures) + len(result.errors)
    selection = " ".join(f"-k {p}" for p in patterns) or "whole suite"
    lines = [
        f"\n## Run {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC - version {tested}\n",
        f"- Selection: {selection}",
        f"- Environment: Python {platform.python_version()}, Flask {version('flask')}, "
        f"{platform.system()} {platform.release()}",
        f"- Result: {result.testsRun} run, {result.testsRun - failed} passed, {failed} failed\n",
        "| Case | Description | Verdict | Detail |",
        "| --- | --- | --- | --- |",
        *(case_row(*row) for row in sorted(result.rows, key=lambda r: r[0].shortDescription())),
    ]
    if not RECORD.exists():
        RECORD.write_text(HEADER, encoding="utf-8")
    with RECORD.open("a", encoding="utf-8") as record:
        record.write("\n".join(lines) + "\n")
    print(f"{result.testsRun} run, {failed} failed; appended to {RECORD.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
