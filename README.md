# the-world-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/forzagege17-glitch/the-world-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/forzagege17-glitch/the-world-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One front page for **Sunday 6 December 2026**, entered for the make.fun bounty "Sum up 6 December's world news in one image": **THE WORLD — Sunday 6 December 2026**, a newspaper cover drawn from scratch (original vector-style illustration and typography, no photographs) that sums up the day across war, diplomacy, justice, space, elections, markets and sport.

## The front page

- **Lead — UKRAINE · WAR IN EUROPE:** "Missiles pound Kyiv." Russia launches 123 drones and 25 cruise missiles in a fourth straight day of attacks; homes and the Kaniv hydroelectric dam on the Dnipro are hit, at least 12 dead in the weekend's strikes. (Reuters via The Moscow Times / The Straits Times; Inshorts; Voice from Ukraine, 6 Dec 2026.)
- **THE GULF:** "F-16 down near Hormuz." The pilot ejected and was rescued by a Saronic Corsair drone boat, then Air Force search-and-rescue; the US is investigating possible friendly fire. (CNN; The Wall Street Journal; Air & Space Forces Magazine.)
- **UNITED STATES:** "First military execution since 1961." Fort Hood gunman Nidal Hasan, who killed 13 in 2009, faces a 14-soldier firing squad — the first US firing-squad execution since 1945. (The Wall Street Journal; CNN; AP.)
- **SPACE:** "A weapon fired from orbit." China test-fired a weapon from an orbiting satellite at a missile launched from Earth; Adm. Samuel Paparo calls it "brazen" and warns of space warfare. (Reuters, 5 Dec 2026, reported at the Reagan National Defense Forum.)
- **PAKISTAN:** "Mine siege ends, 8 hostages dead." Balochistan Liberation Front militants seized Barrick's Reko Diq copper-gold mine in Chagai; 8 hostages killed, more than 950 people evacuated. (CNN; The Times.)
- **THE GAMBIA:** "Barrow leads the marble count." Gambians vote by dropping marbles into drums; early results (about 19% reported on Sunday morning) put President Adama Barrow ahead in his bid for a third term. (Partial official results, 6 Dec 2026; The Times; Al Jazeera.)
- **PAPUA:** "64 dead, 11,000 flee unrest." Riots that began 1 December leave 64 dead and 11,111 displaced; President Prabowo orders an investigation. (ANTARA figures via Indonesian police, 4 Dec 2026; ongoing 6 Dec coverage.)
- **MARKETS:** "Nvidia delays its results." The chip giant misses its 10-Q deadline, admits "material weaknesses" in its financial controls amid the board's probe of CEO Jensen Huang; shares slide about 8%. (SEC Form 12b-25; The Wall Street Journal; TechCrunch.)
- **SPORT:** "Verstappen wins Abu Dhabi." Max Verstappen (Red Bull) passes Oscar Piastri (McLaren) on the penultimate lap to win Formula 1's season finale at Yas Marina; world champion Kimi Antonelli (Mercedes) finishes third. Ireland's women beat Poland 2–0 (3–0 on aggregate) to reach the 2027 World Cup in Brazil. (Reuters, 6 Dec 2026; Autosport; The Irish Times; FAI.)

The page was composed on 6 December 2026 (about 13:45 WIB) and updated the same evening (about 22:15 WIB) with the Abu Dhabi Grand Prix result; every headline traces to reporting published on or for 6 December 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png (1024x1024, under the 1 MiB cap)
```

`main.ts` (Node 22, standard library only) checks `assets/entry.png` against the gate's caps — a whole PNG, at most 1 MiB, at most 1024×1024 — and copies it to `/output/entry.png`. Two runs write identical bytes.

## Rebuild the image

`compose.py` (Python + Pillow) draws `assets/entry.png` from scratch: masthead, lead skyline with missile arcs, and one small original illustration per story (jet over the strait, star and stripes, satellite and missile, mine headframe, marble drums, Papua, chip and falling chart, football and chequered flag), typeset in Liberation Serif and Noto Sans.

---

<sub>Entered on [make.fun](https://make.fun/?ref=5erhmtem&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>

## License

MIT — see `LICENSE`.
