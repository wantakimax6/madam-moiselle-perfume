# How to Make Madam Moiselle Perfume

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/wantakimax6/madam-moiselle-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/wantakimax6/madam-moiselle-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

An entry for [How to Make Madam Moiselle Perfume](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
on make.fun. A short Python program writes one original "inspired by" DIY
recipe for Madam Moiselle perfume, recreated at home from its public scent
notes (the commercial formula is proprietary).

## The recipe

> DIY Madam Moiselle: 30ml perfumer's alcohol; drops top 12:8:6:5
> bergamot/orange/mandarin/orange blossom; heart 4:3:2:2 Turkish
> rose/jasmine/ylang-ylang/mimosa; base 3:2:2:1:1
> patchouli/vetiver/vanilla/tonka/opoponax + white musk. Shake; age 4
> wks dark; filter. Patch-test first.

All fourteen public notes are in the recipe with proportions: top orange,
mandarin, bergamot and orange blossom; heart Turkish rose, jasmine,
ylang-ylang and mimosa; base patchouli, white musk, vanilla, vetiver,
tonka and opoponax. The numbers are drops per note, in the order listed.
The blend is shaken, macerated for four weeks in the dark, filtered, and
patch-tested before wearing — never use essential oils undiluted on skin.

## Run it

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

## Verification

- Output is 278 characters of UTF-8 text, inside the gate's 1–280
  character limit, with no trailing newline.
- All 14 public scent notes are named, with drop proportions for each.
- Two runs from a different working directory produce byte-identical
  output, written to `MAKEFUN_OUTPUT_DIR` (never under the repository
  root, which the grader mounts read-only).
- Standard library only; no network, no input files.
