# Friday 27 November 2026: the world in one day — 33 dated stories, 7 regions, 13 drawn, claims labelled

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/firlifirrizqi/news-image-27nov-makefun/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/firlifirrizqi/news-image-27nov-makefun/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One newspaper front page that sums up **Friday 27 November 2026** in
**33 stories** from **7 regions** (Europe 9, Americas 8, Africa 5,
Asia 5, Middle East 4, Oceania 1, World 1), drawn entirely in code as
a single 1024×1024 PNG. Entry for make.fun's "Sum up 27 November's
world news in one image" bounty ($100 in USDC, 50 paid places). It
follows the locked broadsheet concept from the 24 November entry —
giant date masthead, region chips, a UTC timeline, 13 illustrated
cards, a numbered world map, a numbered ALSO ON list, THE DAY IN
NUMBERS, and a DATE CHECK box. Every card carries a status badge
(CONFIRMED / OFFICIAL / REPORTED / CLAIM) and a source attribution;
every story is numbered 1–33 consistently across the cards, the map
and the list. Front-page logic: stories that broke on 26 November and
dominated the 27 November front pages are included as the day's news,
with two items that are genuinely 27 November (the Chiefs–Bills
nightcap at 01:20 UTC and the Black Friday Broncos–Steelers game).

## The 13 illustrated stories

1. **Kuwait (lead)** — Drone attack kills 2 Italian Rheinmetall
   technicians at an air-defence station; Italy and Kuwait blame
   Iran, Tehran denies it. Reuters, CNN (REPORTED).
2. **Brussels (lead)** — EU summit ends with no deal: no agreement
   on the €1.78tn 2028–2034 budget or a €45bn Ukraine loan for 2027;
   day 2 cancelled. Reuters, AP.
3. **United States (lead)** — Thanksgiving: Macy's 100th parade
   delayed to Saturday 28 November — a first in 100 years — by a
   nor'easter; Bears beat Lions 39–35; Wall Street closed. NBC, USA
   Today.
4. **Cairo** — Fuel tanker fire on the Ring Road kills 31 and
   injures 21; 27 vehicles burn; a driver is arrested. Reuters, CNN.
5. **Geneva** — Chess Worlds Game 3: a 60-move draw, 1.5–1.5;
   Sindarov had 6 seconds left at move 40; rest day Friday 27
   November. Chess.com, FIDE.
6. **Global** — World stocks rebound as the US closes: DAX +1.9% to
   25,180; Nikkei +0.9% to 57,499; SoftBank +7.3%, Kioxia +12.6%.
   AP, Reuters.
7. **Brussels** — NATO: the defence pledge now covers space, Rutte
   says, after reports of a possible Russian nuclear-armed
   satellite. Morning Brief.
8. **Congo** — Ebola passes 12,000 cases: 12,021 confirmed, 5,904
   dead — the second-largest outbreak on record. Reuters.
9. **Bogor** — Illegal gold mine flood: 13 dead, 13 missing in a
   100 m-deep pit; 325 rescuers search. Reuters, BBC.
10. **Gaza** — Israeli strikes kill 9 in Deir al-Balah, including
    Hamas deputy education minister Khaled Abu Nada. Al Jazeera.
11. **Bangkok** — Blast at a Bangchak refinery injures 9, 3
    critically; smoke over Bangkok. AP.
12. **Europe** — Europa League: Milan fight back 2–4 at
    Olympiacos; Leverkusen win 2–0 at Zagreb. UEFA.
13. **Paris** — Depardieu, 77, ordered to stand trial over the
    alleged 2018 rape of Charlotte Arnould; a second charge is
    dropped. AP, Reuters.

## Also on Friday (14–33)

14. Guinea-Bissau — Junta delays elections to Nov 2028. 15. UK —
Net migration falls to 77,000. 16. North Korea — Kim vows more
nuclear weapons. 17. Solomon Islands — Security pact names
Australia No. 1. 18. Sudan — Drone attacks kill at least 15.
19. Ibiza — Diesel tanker capsizes, 1 crew dead. 20. Hormuz — Iran
claims a tanker was hit by a mine (CLAIM). 21. Mexico — President
blasts the DEA over fentanyl. 22. Qatar — F1 lands in Doha for the
Qatar GP. 23. Africa — Cheap twice-yearly HIV jab arrives.
24. Kyiv — Russia strikes; at least 3 killed. 25. USA — GAO: ammo
stocks take years to rebuild. 26. USA — FinCEN confirms an internal
cyber breach. 27. Germany — 2 held over a synagogue attack plot.
28. USA — Black Friday NFL: Broncos–Steelers. 29. Philippines —
Coast Guard launches 3 new vessels. 30. Taiwan — Ex-navy man jailed
6 years for spying. 31. Venezuela — US–Venezuela anti-cartel pact
starts. 32. USA — Chiefs at Bills nightcap, 01:20 UTC. 33. Spain —
General election on Sunday 29 November.

## The day in UTC

01:20 Chiefs at Bills · 05:29 Ebola: 12,021 cases · 06:00 Nikkei
+0.9% at 57,499 · 14:00 Chess Game 3, Geneva · 17:45 Europa League
kick-off · 18:00 NFL: Bears at Lions · 21:30 NFL: Eagles at
Cowboys.

## The day in numbers

2 (Italians killed in Kuwait) · 31 (dead in the Cairo tanker fire)
· 12,021 (Ebola cases in Congo) · 13 / 13 (dead / missing in
Bogor) · €45bn (Ukraine loan left unagreed) · 39–35 (Bears beat
Lions).

## Date check — left out on purpose

Poundland collapses — 25 Nov · Shenzhou-24 docks — 25 Nov ·
Houthis claim the Ras Tanura strike — 25 Nov · US tariffs on 14
partners — 25 Nov · North Korea expels the Swiss envoy — 25 Nov.
Not yet: Macy's 100th parade — Sat 28 Nov · Qatar GP — Sun 29 Nov
· Spain election — Sun 29 Nov.

All 33 stories happened or were first reported on 26–27 November
2026 (front-page logic above), and none of them appears in the
26 November entry.

## How it is made

`main.py` (Python 3.13, standard library only) simply copies
`entry.png` byte for byte to the output directory. The image itself
was drawn by the accompanying Python script
(`draw_news27.py`) with PIL; running it twice produces identical
bytes (verified 27 Nov 2026: two runs give the same sha256,
205,893 bytes). The script refuses to draw any glyph within 8px of
a card or box bottom edge, refuses a location line whose text plus
status badge would not fit its card, and measures every label
inside an illustration with `font.getlength()` so it fits inside
its element.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).
