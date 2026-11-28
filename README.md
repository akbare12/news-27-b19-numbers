# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b19-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b19-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image that sums up the world's news of **Friday 27 November 2026**:
a newspaper front page, 1024×1024, with 36 stories across 6 regions.

## The day in numbers

**155** drones over Ukraine · **110** shot down · **27** locations hit ·
**€45bn** EU loan stalled · **65–65** NZ parliament · **$97.71** Brent crude

## The three heroes

1. **New Zealand hung at 65–65** — the official count leaves both blocs on
   65 of 130 seats; 66 are needed to govern, so Opportunity (7 seats)
   decides who governs. No bloc reaches 66.
2. **EU summit ends with no deal on €45bn** — after 12+ hours, leaders fail
   on the 2028–2034 budget and the Ukraine loan, though 24 of 27 backed it.
3. **Russia fires 155 drones at Ukraine** — 83 jet-powered Shaheds; air
   defences down 110; strikes hit 27 sites in 9 regions; power exports stop.

Below them: 12 picture cards (Hormuz oil scare, Houthi strike on the Jazan
refinery, Gaza, China stocks +4.2%, the Thanksgiving storm, Nvidia Blackwell
chips in China, Ebola in Congo, the Mecca defence pact, the Latvian airspace
drone, Ukraine's Tula strike, the Sevastopol blackout, 2,000 migrants in the
Canaries), 21 more numbered stories in ALSO, a dotted tan world map with
numbered pins, a red-border DATE CHECK box (stories left out because they
happened on other days, plus what has not happened yet), and a HOW SURE
legend — O official, C confirmed (2+ outlets), R reported (1 outlet),
CL claim (one side, unverified).

## How it works

- `gen.py` (Pillow, build time only) draws `entry.png` from scratch —
  every scene is a drawn illustration, not a photograph.
- `main.py` (Python standard library only: `os`, `shutil`, `hashlib`)
  copies `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`, verifies the
  copy byte-for-byte, and sets mode 0644. It never touches the network
  and never chmods the output directory.

## Run it

```sh
python3 gen.py            # renders entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Date check

Left out on purpose — not 27 Nov: the IRGC mine claim in Hormuz
(25–26 Nov), the Huawei guilty verdict (24 Nov), COP31 failing
(22 Nov), the Macy's parade postponement (25 Nov), Trump tariffs
(25 Nov), SpaceX Starmind (25 Nov). Not yet: the COP31 final vote,
and a New Zealand re-election if no deal is struck.

## Sources

Kyiv Post · RNZ · Electoral Commission NZ · BBC · Reuters · AP · AFP ·
Argus · Brief Daily · OpenChronicle · News Digest. Stories from 25–26 Nov
(Jazan, Gaza, the 80,000-troop announcement, NFL games) are labelled with
their day; the DATE CHECK box names what was deliberately left out.

## License

MIT — see [LICENSE](LICENSE).
