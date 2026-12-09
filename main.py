"""DIY Madam Moiselle perfume recipe entry.

Writes one short original "inspired by" recreation of the Madam Moiselle
scent, built from its public notes, to /output/entry.txt.

The recipe names every public note with a proportion, gives the
maceration steps, and ends with a home-safety note. The gate requires
1-280 UTF-8 characters, so the text is validated here before it is
written: if it ever drifts out of bounds the run fails loudly instead
of submitting an invalid entry.

The validation below is structural, not cosmetic: it parses the three
drop-ratio groups out of the recipe text and checks them against the
public scent profile (4 top notes, 4 heart notes, 6 base notes = 14
notes in total), verifies each ratio group has one positive part per
note and the expected drop total, and guards against a duplicated or
missing note, a missing maceration step, or a missing safety note.
"""

import os
import re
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

# The public scent profile, normalised (lowercase, hyphens as spaces).
TOP_NOTES = {"orange", "mandarin", "bergamot", "orange blossom"}
HEART_NOTES = {"turkish rose", "jasmine", "ylang ylang", "mimosa"}
BASE_NOTES = {
    "patchouli",
    "white musk",
    "vanilla",
    "vetiver",
    "tonka",
    "opoponax",
}
ALL_NOTES = TOP_NOTES | HEART_NOTES | BASE_NOTES

# Expected drop totals per group, from the ratios in the recipe text.
EXPECTED_TOTALS = {"top": 31, "heart": 11, "base": 9}

# Maceration steps and the safety note the recipe must carry.
REQUIRED_STEPS = ("Shake", "age 4 wks", "filter")
REQUIRED_SAFETY = "Patch-test"

_GROUP_RE = re.compile(
    r"(?:drops )?top (?P<top_ratios>(?:\d+:)+\d+) (?P<top_notes>[^;]+);"
    r" heart (?P<heart_ratios>(?:\d+:)+\d+) (?P<heart_notes>[^;]+);"
    r" base (?P<base_ratios>(?:\d+:)+\d+) (?P<base_notes>[^+]+?)"
    r" \+ white musk\b"
)


def _normalise(note: str) -> str:
    return note.strip().lower().replace("-", " ")


def _parse_group(ratios: str, notes: str) -> tuple[list[int], list[str]]:
    parts = [int(p) for p in ratios.split(":")]
    names = [_normalise(n) for n in notes.split("/")]
    return parts, names


def _check_group(
    name: str,
    ratios: str,
    notes: str,
    expected: set[str],
    errors: list[str],
) -> list[str]:
    parts, names = _parse_group(ratios, notes)
    if len(parts) != len(names):
        errors.append(
            f"{name}: {len(parts)} ratio parts but {len(names)} notes"
        )
    if any(p <= 0 for p in parts):
        errors.append(f"{name}: ratio parts must be positive, got {parts}")
    if sum(parts) != EXPECTED_TOTALS[name]:
        errors.append(
            f"{name}: drop total {sum(parts)}, expected "
            f"{EXPECTED_TOTALS[name]}"
        )
    if set(names) != expected:
        errors.append(
            f"{name}: notes {sorted(names)} do not match the public "
            f"profile {sorted(expected)}"
        )
    if len(set(names)) != len(names):
        errors.append(f"{name}: duplicated note in {names}")
    return names


def validate_recipe(text: str) -> list[str]:
    """Return a list of validation errors; empty means the recipe is sound."""
    errors: list[str] = []
    if not text.strip():
        errors.append("recipe is empty")
        return errors
    if len(text) > MAX_CHARS:
        errors.append(
            f"recipe is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    match = _GROUP_RE.search(text)
    if not match:
        errors.append("recipe does not carry the top/heart/base ratio groups")
        return errors
    seen: list[str] = []
    seen += _check_group(
        "top", match.group("top_ratios"), match.group("top_notes"),
        TOP_NOTES, errors,
    )
    seen += _check_group(
        "heart", match.group("heart_ratios"), match.group("heart_notes"),
        HEART_NOTES, errors,
    )
    # White musk carries no ratio of its own; it is the sixth base note.
    seen += _check_group(
        "base", match.group("base_ratios"), match.group("base_notes"),
        BASE_NOTES - {"white musk"}, errors,
    )
    seen.append("white musk")
    if len(set(seen)) != len(seen):
        errors.append(f"duplicated scent note across groups: {seen}")
    if set(seen) != ALL_NOTES:
        errors.append(
            f"recipe covers {len(set(seen))} of the 14 public notes; "
            f"missing {sorted(ALL_NOTES - set(seen))}"
        )
    for step in REQUIRED_STEPS:
        if step not in text:
            errors.append(f"missing maceration step: {step!r}")
    if REQUIRED_SAFETY not in text:
        errors.append(f"missing safety note: {REQUIRED_SAFETY!r}")
    if "30ml" not in text:
        errors.append("missing carrier volume (30ml perfumer's alcohol)")
    return errors


def main() -> int:
    text = RECIPE.strip()
    errors = validate_recipe(text)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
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
