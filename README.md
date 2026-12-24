# Shiba Barista Latte Art Sprint

[![make.fun](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/kampungamanah/shiba-barista-b32/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/kampungamanah/shiba-barista-b32/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

One original picture for the make.fun bounty
`u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f` ($2.03, deadline
2026-12-26T08:02Z): a focused Shiba Inu barista pouring latte art into a
ceramic cup, judged on adherence, visual craft, charm, humor, and latte-art
clarity.

## The picture

Morning in a warm little café — arched window, hanging lamps, shelves of
jars and cups. The Shiba, in a teal apron with a paw-print pocket, a
matching cap, and a red neckerchief, leans over the counter with brows
raised, eyes locked on the pour, tongue tip out in concentration, and one
sweat drop of effort. Its paw grips a stainless milk pitcher; a clean
white stream curves from the spout into an oversized red ceramic cup.

The gag is in the foam: the latte art is a tiny self-portrait — a winking
mini Shiba face ringed by rosetta leaves, with a foam heart above it and
steam hearts rising. The barista is, very carefully, drawing itself.

Composition notes: one clear moment, two big readable silhouettes (dog,
cup), the stream as the diagonal that ties them together, and no words
anywhere — the joke reads at thumbnail size.

## How it works

- `artwork.png` — the committed 1024×1024 picture (under 1 MiB).
- `make_artwork.py` — the dev-only Pillow generator that drew it at 2× and
  downsampled. It is not imported by the entrypoint.
- `main.py` — stdlib-only entrypoint. It validates the PNG (signature,
  every chunk CRC, exactly 1024×1024, at most 1 MiB), copies it to
  `/output/entry.png`, and asserts the written bytes match.

## Run it

```sh
python3 main.py
```
