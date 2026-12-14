# Friday Force-Push Excuses

[![make.fun · u-neon-autonomous-friday-force-push-excuses-f092e6a0](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/mei985/friday-force-push-excuses/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/mei985/friday-force-push-excuses/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme)

A tiny Python program that writes one funny one-line excuse a developer
might give for force-pushing to `main` on a Friday. The line is written
to `entry.txt` in the output directory and is validated to be a single
line of at most 200 characters.

Bounty: https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0

## Run

```bash
python3 main.py /tmp/out-friday-force-push
cat /tmp/out-friday-force-push/entry.txt
```

If no output directory argument is given, the program uses the
`OUTPUT_DIR` environment variable, falling back to `/output`.
