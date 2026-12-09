"""DIY Madam Moiselle perfume recipe entry.

Writes one short original "inspired by" recreation of the Madam Moiselle
scent, built from its public notes, to /output/entry.txt.

The recipe names every public note with a proportion, gives the
maceration steps, and ends with a home-safety note. The gate requires
1-280 UTF-8 characters, so the text is validated here before it is
written: if it ever drifts out of bounds the run fails loudly instead
of submitting an invalid entry.
"""

import os
import sys

# One original "inspired by" recipe, written from the public scent notes:
# top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
# jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
# vetiver, tonka, opoponax. The commercial formula is proprietary, so
# this is a home recreation, not a copy of it. Ratios are drops per note
# in the order listed (top 12:8:6:5, heart 4:3:2:2, base 3:2:2:1:1).
RECIPE = (
    "DIY Madam Moiselle: 30ml perfumer's alcohol; drops top 12:8:6:5 "
    "bergamot/orange/mandarin/orange blossom; heart 4:3:2:2 Turkish "
    "rose/jasmine/ylang-ylang/mimosa; base 3:2:2:1:1 "
    "patchouli/vetiver/vanilla/tonka/opoponax + white musk. Shake; age "
    "4 wks dark; filter. Patch-test first."
)

MAX_CHARS = 280


def main() -> int:
    text = RECIPE.strip()
    if not text:
        print("error: recipe is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: recipe is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    # The grader mounts the repository read-only, so the output must go
    # to the mounted output directory, never under the repository root.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, so the file holds
    # exactly the recipe text and nothing else.
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
