"""Write the letter after a first crypto mistake to entry.txt.

Craft note: name the shame first, keep one lesson only (size the bet
so a mistake stays a lesson), and end steadier, not richer.
"""
import os
from pathlib import Path

ENTRY = """Dear friend,
I know that hot, hollow feeling. I once sent rent money to the wrong network at 1 a.m. and refreshed the explorer 40 times, as if staring could reverse it. It could not, and I still ate, slept and laughed that month.
Here is the one lesson worth keeping: never risk an amount whose loss would change how you sleep. Small enough to survive, and a mistake is tuition. Too big, and it is just pain with a chart attached.
You are not behind, and you are not foolish. You are early in the expensive part of learning. Write down what happened, keep the rest safe, and come back smaller and calmer. I will be here, kettle on."""
assert len(ENTRY) <= 700

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
# Revision: one lesson only; the market-explainer paragraphs were cut.
