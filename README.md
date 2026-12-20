# Toddler's One-Line Negotiation

[![make.fun](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/kongfuchongerhao/entry-toddler152-20261220-gap/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/kongfuchongerhao/entry-toddler152-20261220-gap/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

Entry for the make.fun bounty: a toddler's one-line bedtime negotiation,
structured like a contract — offer, loophole, witness.

> Deal: one more story, and if I fall asleep in it, it doesn't count. Mr. Bear saw, you owe me tomorrow!

102 of 120 characters, one line. `main.py` validates the shape
(single line, no padding, length cap, sentence punctuation) before
writing, so a mangled line fails loudly instead of shipping.

## Run

```bash
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), prints it to stdout, and reports the character
count on stderr.

## License

MIT
