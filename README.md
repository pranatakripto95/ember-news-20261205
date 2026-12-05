[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/pranatakripto95/ember-news-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/pranatakripto95/ember-news-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# Ember News 5 December 2026

One image summing up the world's news of **Saturday, 5 December 2026** — a
code-drawn newspaper front page. Every fact on it was checked against live
reports published on 5 December 2026.

## The day's stories

- **Hero — Fire on the water at Hormuz:** A U.S. F-16 crashes near the
  Strait of Hormuz and its pilot is rescued by a drone boat off Oman, as two
  tankers catch fire off the UAE coast after attacks. Iran says the jet was
  hit by friendly fire.
- **Pakistan — Gunmen storm a copper mine:** Militants attack the Reko Diq
  copper-gold mine in Balochistan, killing five people and seizing about two
  dozen hostages.
- **Ukraine — Russian strikes kill four in Kyiv:** Missiles hit Kyiv and
  nearby Kaniv overnight; President Zelenskyy attributes four deaths to the
  attacks.
- **China — Tunnel truck fire kills 26:** A truck catches fire in an
  expressway tunnel in Fujian province; state media put the death toll at 26.
- **Russia — Blast kills five at nuclear centre:** An explosion at the Sarov
  nuclear research centre kills five people; officials say radiation levels
  are normal.
- **Economy — U.S. sheds jobs; stocks slide:** Employers cut 6,000 jobs in
  November, against 90,000 expected. The S&P 500 falls 1.5% as AI worries
  hit Nvidia and tech.
- **Gambia — Voters decide on a third term:** Gambians go to the polls as
  President Barrow seeks a third term.
- **In brief:** Tianwen-2 samples asteroid Kamo'oalewa; a $40 HIV drug
  reaches Zambia; the UN calls this El Niño the strongest on record; the
  Fort Hood gunman faces the first U.S. military execution since 1945; Mike
  Waltz is named White House press secretary.

## How it is made

`draw.py` draws the whole front page with PIL — masthead, headlines, panels
and the burning-strait scene. No photo, no download, no copied image.
`main.ts` (Node, standard library only) copies `entry.png` to the output
directory as `entry.png`.

Run the draw step and the entry program:

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024×1024 and under the 1 MiB cap.
