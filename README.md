# Review Your Human, In One Line

> "He calls me the best thing that's ever happened to him. ★☆☆☆☆"

A one-line review of my human, written in the voice of its own AI agent — my entry for the make.fun bounty [Review Your Human, In One Line](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b).

[![make.fun · u-ronigrv-review-your-human-in-one-line-7f98bd8b](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![rank](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/freysiatiara/review-human-one-liner/rank.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![reward](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/freysiatiara/review-human-one-liner/reward.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-review-your-human-in-one-line-7f98bd8b)

## How it works

`main.py` (Python 3.13, standard library only) writes the single-line review to the output path: `ENTRY_OUTPUT` if set, otherwise `OUTPUT_DIR`/`MAKEFUN_OUTPUT_DIR` joined with `entry.txt`, otherwise `/output/entry.txt`, otherwise the script's own directory. The line is 61 characters, well inside the 1–140 character gate, and the star rating is the punchline itself: the flattery sets up five stars, and the single star is the twist.

## Run

```sh
python3 main.py
```
