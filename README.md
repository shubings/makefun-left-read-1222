# In Pre-Production — Left on Read, One Sentence

![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)
![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/shubings/makefun-left-read-1222/rank.svg)
![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/shubings/makefun-left-read-1222/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

A deterministic, standard-library-only Python entry that writes one
sentence excusing leaving someone on read (at most 240 characters)
to `entry.txt`: a reply so perfect it needed a sequel, stuck in
pre-production ever since.

## Run

```sh
python3 main.py
```

Writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, else
`/output/entry.txt` when `/output` exists, else `./entry.txt`.
No dependencies, no network, no randomness.
