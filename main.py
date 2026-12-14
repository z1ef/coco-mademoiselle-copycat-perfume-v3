"""Orange Over Rose v3: Coco Mademoiselle-inspired DIY perfume recipe.

Program/v1 entry: writes one recipe text to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). No stdin, no network.
Formula check: concentrate grams sum to 4.50g and percentages to 100.0;
4.50g concentrate + 25.50g alcohol = 30.00g at 15% scent load.
Revision note (v3): real perfumery molecules with g/% pairs, a 10g trial
batch, IFRA Cat4/SDS safety, 14-day maceration and per-failure fixes,
replacing v2's generic fragrance oils and overnight-only rest.
"""

import os

ENTRY = (
    "Orange Over Rose - Coco-inspired, original: 30g spray, 15%. "
    "0.01g scale, amber bottle, coffee filter. "
    "Concentrate 4.50g=100%, g/%: "
    "Top Sicilian orange EO .60/13.3, bergamot FCF .45/10; "
    "Heart Hedione .90/20, PEA (rose) .63/14, benzyl acetate-jasmine .27/6, "
    "rose oxide-lychee .05/1.1; "
    "Base Iso E Super .75/16.7, patchouli .30/6.7, vetiver .15/3.3, "
    "Galaxolide (white musk) .25/5.6, Ambrofix .10/2.2, vanillin .04/.9, "
    "ethyl maltol .01/.2. +25.50g alcohol. "
    "1) 10g trial: g/3 (traces 10% dil). "
    "2) Heart+base, 40C bath till vanillin/musk dissolve; 2h rest; "
    "citrus last=twist; +alcohol. "
    "3) Wear day1; best 14d dark/shake daily; test d7/d14; 1 change/time. "
    "IFRA Cat4 via SDS (citrus under); 24h patch-test. "
    "Cloudy chill+filter; sharp +.10g Hedione; weak +.05g Ambrofix; "
    "splits rewarm/shake. Store cool/dark."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
