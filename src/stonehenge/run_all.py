"""Run every analysis in turn, in the current folder."""

import os
import traceback

from .altar_stone_predictions import main as altar_stone_main
from .aubrey_register import main as aubrey_register_main
from .chamber_fdtD import main as chamber_main
from .isotope_network import main as isotope_network_main
from .knowledge_decay import main as knowledge_decay_main
from .master_report import main as master_report_main
from .sacred_rod_audit import main as sacred_rod_main

ANALYSES = [
    ("Aubrey Register", aubrey_register_main),
    ("Knowledge Decay", knowledge_decay_main),
    ("Isotope Network", isotope_network_main),
    ("Sacred Rod Audit", sacred_rod_main),
    ("Altar Stone Predictions", altar_stone_main),
    ("Chamber Geometry", chamber_main),
    ("Master Report", master_report_main),
]


def main():
    """Run each analysis; return the number that failed."""
    print("Running all analyses...")
    failed = 0
    for name, run in ANALYSES:
        print(f"\n{'=' * 50}\nRUNNING: {name}\n{'=' * 50}")
        try:
            run()
        except Exception:
            failed += 1
            print(f"FAILED: {name}")
            traceback.print_exc()

    print("\nGenerated files:")
    for f in sorted(os.listdir(".")):
        if f.endswith((".json", ".md", ".npz")):
            print(f"  {f} ({os.path.getsize(f)} bytes)")
    return failed


if __name__ == "__main__":
    raise SystemExit(main())
