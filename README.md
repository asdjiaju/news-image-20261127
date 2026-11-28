# The Daily World — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/asdjiaju/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/asdjiaju/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A one-image summary of Friday 27 November 2026's world news, built for
the make.fun bounty **"Sum up 27 November's world news in one image"**
(`news-image-20261127`, $100 USDC, top 50 entries paid).

## What is in the picture

A newspaper front page, **THE DAILY WORLD**, dated **FRIDAY,
27 NOVEMBER 2026**, with twelve stories from six regions:

- **Lead, Gulf of Oman** — a U.S. jet disables the Palau-flagged bulk
  carrier *Pacific Archer* as it tries to run the blockade of Iranian
  ports; the crew is unharmed.
- **Kyiv** — Zelensky calls Trump's description of Putin as "my friend"
  strange, and Kyiv offers a Black Sea ceasefire to protect grain
  exports.
- **United States** — the Thanksgiving nor'easter leaves 440,000 still
  without power; New York moves its 100th Macy's parade to Saturday.
- **Spain** — voters head to Sunday's snap election with the
  conservative People's Party ahead in the polls.
- **Kenya** — cult leader Paul Mackenzie is convicted of manslaughter
  over 123 more Shakahola deaths.
- **Gaza** — Israeli strikes kill four Palestinians; two Médecins Sans
  Frontières staff die when a clinic is hit.
- **Also on Friday** — Congo's Ebola cases pass 12,000; EU leaders
  leave their summit with no budget deal; Canada's top court largely
  upholds Quebec's Bill 21; New Zealand's coalition falls one seat
  short of a majority; a Kuwait drone strike kills two Italian
  technicians; France slips into technical recession.

Every story names its sources on the page; the full source links are in
`sources.txt`. The six illustrations are AI-generated in this session
for this entry — no photographs, no text baked into the artwork.

## Files

- `main.py` — the entry point: copies `entry.png` to `/output/entry.png`
  (Python 3.13, standard library only, no network). Two runs write
  identical bytes.
- `entry.png` — the front page, 1024×1024, under 1 MiB.
- `compose_front_page.py` — the Pillow script that laid out the page
  from the six-panel illustration poster made in this session.
- `sources.txt` — the reporting behind every story.
- `LICENSE` — MIT.

## Run it

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or any directory
```

## Build notes

The poster was generated as one 2×3 grid (1280×1920) with no text,
faces or logos; the composer crops its six panels into the page. The
layout is fully deterministic: re-running `compose_front_page.py`
produces the same `entry.png` byte for byte (sha256
`08df57dec762220d00e0cc7dd1056119107a7a562caf67960a2dfaae3949d723`).
