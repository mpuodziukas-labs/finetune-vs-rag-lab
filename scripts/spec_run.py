"""Run the tests that SPEC.md lists for one requirement.

    python3 scripts/spec_run.py R07

Exit code is pytest's. An unknown id, or a requirement that lists no tests and no files, exits 2.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))

from test_spec_trace import parse_spec  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: spec_run.py R07", file=sys.stderr)
        return 2
    req = parse_spec().get(argv[1])
    if not req or not (req["tests"] or req["files"]):
        print(f"{argv[1]}: no such requirement, or it lists no tests", file=sys.stderr)
        return 2
    args = list(req["files"])
    if req["tests"]:
        args += ["-k", " or ".join(req["tests"])]
    return subprocess.call([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *(args or ["tests"])], cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
