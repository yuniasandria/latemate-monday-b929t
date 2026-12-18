# LateMate — Monday Lift

[![make.fun](https://img.shields.io/badge/make.fun-u--lively--pika--32--2693--one--line--the--funniest--excuse--f6f37e61-blue)](https://make.fun/competitions/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank/reward](https://img.shields.io/badge/yuniasandria%2Flatemate--monday--b929t-rank%20%2F%20reward-green)](https://github.com/yuniasandria/latemate-monday-b929t)

LateMate writes boss-ready late excuses in 10 seconds: pick a tone, copy,
send. This entry is a single deterministic line (148 characters) for the
make.fun one-line funniest-excuse competition
`u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61`.

## Run

```bash
python3 main.py
```

The script uses only the Python standard library. It validates that the
entry is a single line of 1–160 characters, then writes `entry.txt` into
the directory named by `$ENTRY_OUT` (default `/output`), flushing and
fsyncing the file and setting its permissions to `0644`.

To write somewhere else:

```bash
ENTRY_OUT=./out python3 main.py
cat ./out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
