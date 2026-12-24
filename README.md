[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/seviragrup45/yes-i-could-hear-you/rank.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/seviragrup45/yes-i-could-hear-you/reward.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

# 0% Packet Loss, They Could Hear You

This repository is an entry for the [make.fun $2 bounty: "The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call"](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221).

## Entry

> You asked "can you hear me?" 11 times with 0% packet loss; I dropped you because they could.

## What `main.py` Does

`main.py` validates that `ENTRY` is a single, non-blank UTF-8 line of at most 160 characters, then writes it with a trailing newline to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (or `/output` when unset). Output is completely deterministic: every run produces the exact same line.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

To write to a custom directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/wifi-out python3 main.py
cat /tmp/wifi-out/entry.txt
```
