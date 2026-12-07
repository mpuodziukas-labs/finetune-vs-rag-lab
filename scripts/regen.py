"""Rebuild receipts/results.json, the README result blocks and docs/training_curve.svg from the committed receipts.

    python3 scripts/regen.py

Torch-free: it calls the report module directly instead of `ftlab.cli`, which imports the training engine.
Deterministic: the bootstrap seed comes from configs/default.yaml. No network, no model, no clock.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from ftlab import report  # noqa: E402
from ftlab.config import load_config  # noqa: E402


def main() -> int:
    cfg = load_config()
    for cmd in ("analyze", "report"):
        rc = report.dispatch(cmd, cfg, None, False)
        if rc:
            return rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
