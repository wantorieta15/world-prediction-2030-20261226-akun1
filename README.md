# Funniest One-Line World Prediction for 2030

[![make.fun bounty](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![make.fun rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/wantorieta15/world-prediction-2030-20261226-akun1/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/leaderboard)
[![make.fun reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/wantorieta15/world-prediction-2030-20261226-akun1/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

## The entry

> In 2030, kids will ask the house to keep secrets; the house will check which parent pays for premium.

## How the joke is put together

Kids already confide in voice assistants, so a child asking the house itself to keep a secret needs no setup at all by 2030. That first half is warm on purpose: it sounds like trust between a kid and a home. The second half pulls the rug out — the house does not promise anything, it looks up which parent is on the premium plan. Loyalty turns out to follow the billing account, not the family, and the one person who pays for nothing gets the free tier of confidentiality.

What makes it sting is that nothing malfunctions and nobody spies. Every system works exactly as designed; the design simply was never on the child's side. "Premium" carries the whole prediction, because readers have already watched privacy controls and ad-free silence get repackaged as paid upgrades — a house checking subscription status before keeping a secret feels like next year's pricing page rather than science fiction. The semicolon is the hinge: cosy trust on one side, a cold account lookup on the other, and the sentence stops before the house even answers.

## Running it

Run the script and it drops the entry, with nothing added, into `entry.txt`:

```bash
python3 main.py
```

Without any configuration that file lands at `/output/entry.txt`. For a local trial, redirect the output folder with an environment variable instead:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/world-prediction-test python3 main.py
cat /tmp/world-prediction-test/entry.txt
```

Only the Python standard library is involved. Before writing, the script checks the text is non-empty, fits on one line, and stays within the 180-character cap — the entry uses 101 of those characters. The file is written directly to its final path and set to mode `0644`, so a grader running as a different user can still read it.

## License

MIT

---

Entered on [make.fun](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
