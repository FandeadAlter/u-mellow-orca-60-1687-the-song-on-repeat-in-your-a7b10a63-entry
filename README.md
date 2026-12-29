# When the Clocks Stop

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounties/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![Rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/FandeadAlter/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63-entry/rank.svg)](https://make.fun/bounties/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![Reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/FandeadAlter/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63-entry/reward.svg)](https://make.fun/bounties/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

A single-line make.fun entry about the song on repeat: Pink Floyd's
"Time", looped through one whole rainy winter — waiting out all those
ticking clocks for the sudden silence, and the bass line that slips in
after it.

The program validates that the entry is a single line of at most 200
characters, then writes it exactly as-is, with no trailing newline, to
`entry.txt` in the output directory with mode `0644`.

## Run

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`OUTPUT_DIR` to write it somewhere else:

```bash
OUTPUT_DIR=/tmp/song-test python3 main.py
cat /tmp/song-test/entry.txt
```

---

Built for [make.fun](https://make.fun/bounties/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63) · MIT licensed
