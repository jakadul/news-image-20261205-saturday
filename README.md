# Saturday 5 December 2026 — the world in one image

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
- Three lead stories about people (war, attack, execution), ten drawn panels, ten one-line briefs, a map, a UTC timeline,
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
| 5 | Truck fire in Fujian highway tunnel kills 26 (near midnight, reported Saturday) | AP; Xinhua; CCTV |
| 6 | Saudi-led coalition downs Houthi missile and drone aimed at Riyadh | CNBC; Saudi Gazette |
| 7 | Iran claims 5 tankers exploded in the Strait of Hormuz (unverified) | AP (via The Hill/CBS17); Times of Israel |
| 8 | The Gambia votes with marbles; Barrow seeks a third term | AP; France 24 |
| 9 | Stones and bottles thrown at María Corina Machado's convoy | Reuters (US News); Jerusalem Post |
| 10 | MI6 chief: over 600,000 Russian troops killed in Ukraine (Doha Forum) | AP; Times of Israel; LB.ua |
| 11 | Bitcoin falls below $42,000 | FX Leaders; 24/7 Wall St |
| 12 | Chelsea 3-0 ten-man Liverpool | ESPN; Kickoff |
| 13 | Anthropic and OpenAI: AI models found weaknesses in some internet cryptography | AP (US News); joint statement; Korea Times |
| 14 | Strike on Zaporizhzhia city kills 4 | Al Jazeera/Reuters |
| 15 | Hadjar takes first F1 pole in Abu Dhabi | Formula1.com; Racer |
| 16 | Mangione letter: "certainly not a hero", asks for at most 25 years | NPR; CBC |
| 17 | Nauru requires HIV tests for travellers from Fiji | ABC (Australia); AFP |
| 18 | SpiceJet suspends scheduled flights 5–10 December | PTI (Siasat); Business Today |
| 19 | Six "human zoo" victims buried in French Guiana | AP (via Wikipedia Current events); SCMP |
| 20 | Guterres condemns "collective punishment" of Gaza at Doha Forum | AP |
| 21 | Hezbollah's Qassem launches a campaign against the Lebanese government | Reuters |
| 22 | Belgium's De Wever calls Monday talks to save the coalition | Reuters |
| 23 | Russia says it downed 92 Ukrainian drones | Russian defence ministry via Al Jazeera |

Left out as not 5 December: the US F-16 crash near Hormuz (Friday 4 Dec), Sydney's heatwave (4 Dec),
the Papua unrest toll (4 Dec), the Mauritania boat sinking (1 Dec).

License: MIT (see LICENSE).
