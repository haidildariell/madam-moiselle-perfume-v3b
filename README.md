# How to Make Madam Moiselle Perfume

[![make.fun](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/haidildariell/madam-moiselle-perfume-v3b/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/haidildariell/madam-moiselle-perfume-v3b/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Bounty: https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374

A short DIY recipe for making Madam Moiselle perfume at home — an original
"inspired by" recreation of its scent from the public notes. The program
writes the recipe to `/output/entry.txt` (1–280 characters, gate-valid).

## The recipe

> 10ml jojoba: top 4 orange,2 mandarin,2 bergamot,1 orange blossom; heart 3 rose,2 jasmine,2 ylang,1 mimosa; base 3 patchouli,2 white musk,2 vanilla,1 vetiver,1 tonka,1 opoponax; macerate 4 weeks, shake daily; patch-test; smells like hot orange peel on a sun-warmed stone.

270 characters. All 14 public notes present: orange, mandarin, bergamot,
orange blossom, rose, jasmine, ylang, mimosa, patchouli, white musk,
vanilla, vetiver, tonka, opoponax.

## How to run

```sh
python3 main.py
```

Writes `entry.txt` to `/output` by default, or to `$MAKEFUN_OUTPUT_DIR`
when set. The program validates the recipe first (1–280 characters, all
14 notes present) and refuses to write anything invalid.
