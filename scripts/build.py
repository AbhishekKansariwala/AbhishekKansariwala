"""Regenerate every asset in assets/ from the scripts. Output is deterministic.

Usage: python scripts/build.py
"""
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent

for script in ("hero_horizon.py", "make_cards.py"):
    runpy.run_path(str(HERE / script), run_name="__main__")
