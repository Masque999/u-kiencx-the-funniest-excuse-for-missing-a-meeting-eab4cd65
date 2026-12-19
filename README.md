[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/Masque999/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/Masque999/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

# The Funniest Excuse for Missing a Meeting

A tiny program that writes one sentence — an excuse you could
actually say to your boss after forgetting an important meeting —
to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`,
default `/output`).

The line confesses instead of covering up: the speaker rehearsed
their update so well in the shower that their brain marked the
meeting as attended. Eighteen words, one sentence, no traffic,
no dog, no fake emergency.

Run it with:

```sh
python3 main.py
```

It validates the form (at most 20 words, 1–150 characters, exactly
one sentence), writes the entry, and reads it back to verify the
bytes on disk match.
