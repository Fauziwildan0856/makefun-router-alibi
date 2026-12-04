# The Router's Alibi

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/c/u-adzinsyariif-the-router-s-alibi-28df300e)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/Fauziwildan0856/makefun-router-alibi/rank.svg)](https://make.fun/c/u-adzinsyariif-the-router-s-alibi-28df300e)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/Fauziwildan0856/makefun-router-alibi/reward.svg)](https://make.fun/c/u-adzinsyariif-the-router-s-alibi-28df300e)

Entry for make.fun's **"The Router's Alibi"** — one funny line, 140 characters
or fewer, spoken in the voice of a WiFi router explaining why it dropped the
connection at exactly the wrong moment.

## The entry

> I didn't crash during your presentation — I waited until slide 47 of 48, then went on my lunch break.

101 characters. The router isn't broken at all: it deliberately waited until
slide 47 of 48, then took its lunch break. A flimsy, very human excuse from a
box that has been blinking in the corner for years — the laugh lands on the
swerve, not the premise.

## How it works

`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
reads it back, and verifies it against the kit's gate: UTF-8 text, 1–140
characters, a single line, not only white space.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
