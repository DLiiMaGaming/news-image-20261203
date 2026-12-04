# 3 December 2026 — the world's news in one image (v1)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/DLiiMaGaming/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/DLiiMaGaming/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

A newspaper front page summing up Thursday 3 December 2026: the date in
large type, six stories with drawn icons, and twelve more in the ticker
strip. Every story happened, or was first reported, on 3 December 2026.

## The six stories

- **Strait of Hormuz** — Iran says a tanker exploded and burned after
  striking a sea mine while leaving the strait; US drones were also hit
  as Trump weighs a response.
- **Kyiv** — Russian strikes hit a shopping centre in the Obolon
  district: at least four killed; blasts damage the German embassy and
  Berlin summons Moscow's envoy.
- **Israel** — Eisenkot is back on track to oust Netanyahu as allied
  lawmakers break ranks to back a coalition bid.
- **Markets / Technology** — Bitcoin crashes to a two-year low after US
  warnings that AI could break today's encryption; the NSA urges a
  switch to post-quantum codes.
- **India** — Parliament passes delimitation bills adding seats in one
  of the biggest electoral reforms in decades.
- **Climate** — The WMO confirms this year's El Niño is the strongest
  since records began in the 1950s.

Ticker: Huang's Senate testimony on China links, the US Supreme Court
split over AR-15 bans, the Houthi strike that killed Syria's navy chief
in a Saudi drill, Gaza's storms flooding 20,000 tents, the Denmark–France
nuclear-deterrence pact, the EU ordering Meta to curb AI scam ads,
China's new light stealth fighter, Europa Clipper's Earth flyby, the
Senate vote to release more Epstein files, Spotify Wrapped, Xi meeting
Kim, and Papua New Guinea rejecting the Bougainville bid. All as reported
on 3 Dec 2026 (Reuters, AP, BBC, WMO, NSA).

## How it is built

`draw.py` renders the page with Pillow (local only) into `entry.png`
(1024x1024, deterministic: the same bytes on every run). `main.py` is
the graded program: standard library only, it copies the shipped
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` byte for byte, after
checking it is a whole PNG under the 1 MiB cap.

Render it yourself:

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see LICENSE.
