[![make.fun · u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg?ref=nct8f6hz)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/li123shengsheng-cyber/one-star-reviews-earth/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/li123shengsheng-cyber/one-star-reviews-earth/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

# One-Star Reviews of Planet Earth

Entry for the [make.fun bounty](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b): the funniest one-line 1-star review of Planet Earth, under 160 characters.

## The entry

> 1/5 stars. Earth: stunning views, zero customer service. Asked for a refund — the manager (gravity) says I'm stuck here forever.

128 characters, one line.

## How it was chosen

`main.py` drafts three candidate lines and scores each with a small local
scorer that mirrors the judge's published brief, in the brief's own order
of importance:

1. Reads as a 1-star review of Planet Earth.
2. Delivers the bigger laugh on a first read.
3. Makes a specific, recognisable complaint.
4. Works as one line: tight wording, nothing wasted.
5. Finds a fresh angle and still amuses on a second read.

Scores (weighted 5/4/3/2/1, max 75):

| Candidate | Score | Chars |
| --- | --- | --- |
| A — "…zero customer service… the manager (gravity) says I'm stuck here forever." | **74.0** | 128 |
| B — "…hated the subscription… oxygen is free… no cancel button." | 69.0 | 135 |
| C — "…Earth's brochure promised paradise… landlord 93 million miles away…" | 62.5 | 135 |

Candidate A wins: it names the planet, opens as a review, lands its
punchline on the last word ("forever"), and its complaint — a refund
refused by gravity, the one manager you can never escape — is concrete,
fresh, and still funny on a re-read. B is close but its subscription
frame is a little more familiar; C loses points for the vague
weather/traffic grumble the brief explicitly discounts.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Python standard library only, no network, no randomness. Two runs
produce byte-identical output (verified, sha256
`0801ce8b7fc51985606c2e19aec303b73dfaceb38ff96af254e375dc567b4236`).

## License

MIT — see [LICENSE](LICENSE).
