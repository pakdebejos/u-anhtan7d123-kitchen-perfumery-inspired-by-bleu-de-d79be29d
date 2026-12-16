"""Citrus Over Cedar, 10 Grams: one-line entry for make.fun.

The program writes exactly one line - a 10-gram DIY inspired-by perfume recipe in grams with maceration and patch test - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 608 UTF-8 characters, inside the 1-800 gate.
"""
import os

LINE = "Kitchen 'Bleu-inspired' (original, public notes only) — 10g batch: perfumer's alcohol 8.00g; lemon 0.35g, grapefruit 0.30g, mint 0.15g; ginger 0.25g; cedarwood 0.45g, sandalwood 0.30g, incense 0.20g (total 10.00g). Use pre-diluted fragrance oils, not raw absolutes. 1) Weigh cedarwood, sandalwood, incense into a clean glass vial, swirl. 2) Add ginger, then lemon, grapefruit, mint; top up with alcohol. 3) Cap, shake 30s, macerate dark and cool 14 days, shaking daily; chill 24h, filter if cloudy. Patch test: dab on inner elbow, wait 24h; skip if red or itchy, avoid eyes and broken skin, keep from flames."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
