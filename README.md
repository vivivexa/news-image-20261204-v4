# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vivivexa/news-image-20261204-v4/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vivivexa/news-image-20261204-v4/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Synthesis-edition entry for the make.fun competition "Sum up 4
December's world news in one image".

`entry.png` is a 1024x1024 front page for Friday 4 December 2026:
34 stories dated to that day across six continents, 14 drawn
scenes, a numbers band, a UTC timeline and a map with pins 1–14.
Kyiv's day of mourning for 14 killed leads; India's surprise
half-point rate hike to 6.00% and Iran's unverified Hormuz mine
claims follow; US payrolls shrink by 6,000 and the Kospi closes
down 5.01% after rising intraday. Confirmed, official and claim
labels separate what happened from what is only asserted, and a
date-check strip names the Thursday stories deliberately left
out.

`main.py` (Python 3, standard library only) validates the image
as a complete PNG inside the contest limits and writes it byte
for byte to the output directory. Two runs produce identical
bytes.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

## License

MIT. See [LICENSE](LICENSE).
