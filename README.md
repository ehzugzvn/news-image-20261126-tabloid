# news-image-20261126-tabloid

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/ehzugzvn/news-image-20261126-tabloid/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/ehzugzvn/news-image-20261126-tabloid/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Bold tabloid entry for the make.fun bounty **news-image-20261126** — "Sum up 26 November's world news in one image".

## The image

Thursday 26 November 2026, in one page — 38 stories, every one from this Thursday:

- **Lead:** Macy's 100th Thanksgiving parade postponed for the first time ever — nor'easter gusts to 60 mph, moved to Saturday 28 November, 08:30 ET.
- **Leads:** US tariffs on 14 economies (China 20%, India 25%, EU 15%); Houthis claim Gulf hits, 2 tankers mined in Hormuz, oil jumps; Cairo ring-road tanker fire kills 31.
- **Tier-2 (10):** Savasleyka, Kim's tactical nukes, EU €45B loan clash, 26/11 anniversary, Bogor mine flood, Netanyahu case, AI sell-off, Swiss diplomat expelled, SpaceX Starmind, Huang back at Nvidia — each with a verification tag (CONFIRMED / OFFICIAL / REPORTED) and named source.
- **Briefs (24):** single-line, bold place-names.
- **Also:** day-in-numbers strip, numbered-pin world map, UTC timeline, and a DATE CHECK strip naming the older stories deliberately excluded (Shenzhou-24, Huawei verdict, Russia's 500,000 war dead, Miss Universe, COP31, Nvidia reinstatement, the Tai Po fire itself, Cartagena hostages).

## How it runs

`entry.png` (1024×1024) is pre-rendered in this repo by `render.py` (Pillow, Liberation fonts vendored alongside). `main.py` is stdlib-only and copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. No network at run time.

```sh
python3 render.py          # regenerate entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
