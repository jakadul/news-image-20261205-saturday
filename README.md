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

- All card text is 14 px and nothing is under 13 px (the renderer reports anything smaller), and the page was checked downscaled to 768 px.
- Three lead stories about people (war, attack, execution), ten drawn panels, twenty-one one-line briefs, a large map with numbered pins, a UTC timeline axis,
  a numbers strip and a date-check strip of stories left out because they belong to another day.
- Every story carries a status: CONFIRMED (two or more outlets), OFFICIAL (government, army, league or company
  statement), REPORTED (one outlet), CLAIM (one side, unverified).

## Sources (all published 5 December 2026 unless noted)

| # | Story | Sources |
|---|---|---|
| 1 | Russian strikes kill at least 12 in Ukraine; Kaniv dam closed | Al Jazeera/Reuters; Moscow Times; US News (Reuters) |
| 2 | Reko Diq mine siege ends: 8 hostages, 1 soldier, 7 gunmen dead | BBC (via Wikipedia Current events); Reuters; Barrick |
| 3 | Army firing squad executes Fort Hood gunman Nidal Hasan | Military Times; Washington Post; CBS News; Reuters eyewitness account |
| 4 | Gaza camps flooded; WHO: 570 meningitis cases since mid-October | Al Jazeera; WHO |
| 5 | Sudan: drone strikes in West Kordofan kill 35 civilians (Friday night, first reported Saturday) | Radio Tamazuj; Darfur24 |
| 6 | Saudi-led coalition downs a Houthi missile aimed at Riyadh, and a drone | CNBC; Saudi Gazette |
| 7 | Iran says 5 tankers exploded in the Gulf (claim, unverified) | AP (via The Hill/CBS17); Times of Israel |
| 8 | The Gambia votes with marbles; Barrow seeks a third term | AP; France 24 |
| 9 | Stones thrown at María Corina Machado's convoy | Reuters (US News); Jerusalem Post |
| 10 | Tianwen-2 touches asteroid Kamo'oalewa and collects samples | CNSA (Xinhua); SpaceNews |
| 11 | Bus and taxi collide in Kassanda, Uganda: 10 dead, 6 badly hurt | Daily Monitor; Xinhua |
| 12 | Chelsea 3-0 ten-man Liverpool | ESPN; Kickoff |
| 13 | Hadjar takes his first F1 pole in Abu Dhabi | Formula1.com; Road & Track |
| 14 | Bolivia: drivers' strike over the diesel price enters its sixth day (began Mon 30 Nov) | Al Jazeera; Latin Times |
| 15 | Strike on Zaporizhzhia city kills 4 | Al Jazeera/Reuters |
| 16 | Houthi missile hits a pier at Farasan port, no injuries | Saudi-led coalition; CNBC |
| 17 | Tanker hit by an unknown projectile in Hormuz, 3 injured | Times of Israel live blog |
| 18 | Iran's army says Friday's US F-16 was downed by another US F-16 | Reuters (via Arab News); Times of Israel/AP |
| 19 | Russia says it downed 92 Ukrainian drones | Russian defence ministry via Al Jazeera |
| 20 | Hezbollah's Qassem vows protests against the Lebanese government | Reuters (via Arab News) |
| 21 | Guterres condemns "collective punishment" of Gaza at the Doha Forum | AP |
| 22 | Israel ties a Gaza withdrawal to Hamas disarming | AP |
| 23 | Belgium's De Wever calls talks to save the coalition | Reuters |
| 24 | Anthropic and OpenAI: AI models found weaknesses in some internet cryptography | AP (US News); joint statement; Korea Times |
| 25 | SpiceJet suspends scheduled flights 5–10 December | PTI (Siasat); Business Today |
| 26 | Pope Leo XIV hosts the Concert with the Poor in the Paul VI Hall | Catholic World Report; Vatican Media |
| 27 | Bitcoin falls to its lowest since 2024 | FX Leaders; 24/7 Wall St |
| 28 | Supreme Court rejects Hasan's final request for a stay | ABC News |
| 29 | Mangione letter: "certainly not a hero" | NPR; CBC |
| 30 | Thousands march for a slain chef | AP |
| 31 | Myanmar monks rally against the ICJ ruling | AP |
| 32 | Nauru requires HIV tests for travellers from Fiji | ABC (Australia); AFP |
| 33 | Landslide in Kunar, Afghanistan, kills 3 | Xinhua (via Wikipedia Current events) |
| 34 | Six "human zoo" victims buried in French Guiana | AP (via Wikipedia Current events); SCMP |

Left out as not 5 December: the Fujian tunnel fire (late 4 Dec), the US F-16 crash itself (4 Dec), the Plateau
attacks in Nigeria (3–4 Dec), Sydney's heatwave (4 Dec), the cyberattack on Greece's government systems (began
Friday 4 Dec) and the migrant boat that capsized off Mauritania (1 Dec).

License: MIT (see LICENSE).
