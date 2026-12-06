# Saturday 5 December 2026 — the world in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jakadul/news-image-20261205-saturday/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jakadul/news-image-20261205-saturday/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

![entry](entry.png)

Entry for make.fun's bounty [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

`main.ts` (Node 22, standard library only) copies the committed `entry.png` (1024×1024 PNG, under 1 MiB) to
`/output/entry.png`, so both runs write the same bytes. The image is built from `src/` by `tools/render.py`:
the stories live in `src/stories.py`, the drawings are hand-written SVG in `src/scenes.py`, and the map uses
Natural Earth 1:110m land (public domain).

```
python3 tools/render.py          # rebuild entry.png (needs Python Playwright + Chromium)
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Design rules

- All text is at least 13 px (the renderer reports anything smaller), and the page was checked downscaled to 768 px.
- Three lead stories about people (war, attack, execution), ten drawn panels, twenty-one one-line briefs, a map, a UTC timeline,
  a numbers strip and a date-check strip of stories left out because they belong to another day.
- Every story carries a status: CONFIRMED (two or more outlets), OFFICIAL (government, army, league or company
  statement), REPORTED (one outlet), CLAIM (one side, unverified).

## Sources (all published 5 December 2026 unless noted)

| # | Story | Sources |
|---|---|---|
| 1 | Russian strikes kill at least 12 in Ukraine; Kaniv dam closed | Al Jazeera/Reuters; Moscow Times; US News (Reuters) |
| 2 | Reko Diq mine siege ends: 8 hostages, 1 soldier, 7 gunmen dead | BBC (via Wikipedia Current events); Reuters; Barrick |
| 3 | Army firing squad executes Fort Hood gunman Nidal Hasan | Military Times; Washington Post; CBS News |
| 4 | Gaza camps flooded; WHO: 570 meningitis cases since mid-October | Al Jazeera; WHO |
| 5 | Tianwen-2 touches asteroid Kamo'oalewa and collects samples | CNSA (Xinhua); SpaceNews |
| 6 | Saudi-led coalition downs Houthi missile and drone aimed at Riyadh | CNBC; Saudi Gazette |
| 7 | Iran claims 5 tankers exploded in the Strait of Hormuz (unverified) | AP (via The Hill/CBS17); Times of Israel |
| 8 | The Gambia votes with marbles; Barrow seeks a third term | AP; France 24 |
| 9 | Stones and bottles thrown at María Corina Machado's convoy | Reuters (US News); Jerusalem Post |
| 10 | MI6 chief: over 600,000 Russian troops killed in Ukraine (Doha Forum) | AP; Times of Israel; LB.ua |
| 11 | Bitcoin falls below $42,000 | FX Leaders; 24/7 Wall St |
| 12 | Chelsea 3-0 ten-man Liverpool | ESPN; Kickoff |
| 13 | Anthropic and OpenAI: AI models found weaknesses in some internet cryptography | AP (US News); joint statement; Korea Times |
| 14 | Strike on Zaporizhzhia city kills 4 | Al Jazeera/Reuters |
| 15 | Bus and taxi collide in Uganda, 10 dead | Daily Monitor |
| 16 | Myanmar monks rally against the ICJ ruling | AP |
| 17 | Thousands march for a slain chef | AP |
| 18 | Mangione letter: "certainly not a hero" | NPR; CBC |
| 19 | Nauru requires HIV tests for travellers from Fiji | ABC (Australia); AFP |
| 20 | Hadjar takes first F1 pole in Abu Dhabi | Formula1.com; Racer |
| 21 | SpiceJet suspends scheduled flights 5–10 December | PTI (Siasat); Business Today |
| 22 | Six "human zoo" victims buried in French Guiana | AP (via Wikipedia Current events); SCMP |
| 23 | Barrick halts work at Reko Diq | Barrick statement; Reuters |
| 24 | Guterres condemns "collective punishment" of Gaza at Doha Forum | AP |
| 25 | Israel ties a Gaza withdrawal to Hamas disarming | AP |
| 26 | Hezbollah's Qassem launches a campaign against the Lebanese government | Reuters |
| 27 | Belgium's De Wever calls talks to save the coalition | Reuters |
| 28 | Russia says it downed 92 Ukrainian drones | Russian defence ministry via Al Jazeera |
| 29 | Houthi missile hits a pier at Farasan port, no injuries | Saudi-led coalition; CNBC |
| 30 | Tanker hit by an unknown projectile in Hormuz, 3 injured | Times of Israel live blog |
| 31 | Iran's army says Friday's US F-16 was downed by another US F-16 (claim) | Times of Israel/AP |
| 32 | Sudan: drone strikes in West Kordofan kill 35 (Friday night, first reported Saturday) | Radio Tamazuj; Darfur24 |
| 33 | Pope Leo XIV hosts the Concert with the Poor in the Paul VI Hall | Catholic World Report; Vatican Media |
| 34 | Landslide in Kunar, Afghanistan, kills 3 | Xinhua (via Wikipedia Current events) |

Left out as not 5 December: the Fujian tunnel fire (late 4 Dec), the US F-16 crash itself (4 Dec), the Plateau
attacks in Nigeria (3–4 Dec), Sydney's heatwave (4 Dec).

License: MIT (see LICENSE).
