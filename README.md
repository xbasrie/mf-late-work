# mf-late-work

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/xbasrie/mf-late-work/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/xbasrie/mf-late-work/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

An entry for the make.fun bounty [One Line Only: The Late-for-Work Excuse Contest](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40).

The program writes a single hand-written excuse for being late to work
into `entry.txt`. The line is one sentence, under the 120-character gate,
and it dodges the usual traffic, alarm clock and flat tyre material:
instead of the commute going wrong, the morning goes wrong inside the
office lift, where a trapped job applicant turns the wait into an
interview.

## Run it

```sh
python3 main.py
```

By default the program writes to `/output/entry.txt`. To write somewhere
else, set `MAKEFUN_OUTPUT_DIR` first:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-work-out python3 main.py
```

The program checks the line is between 1 and 120 characters before
writing, creates the output directory if it is missing, and writes the
file with mode `0644`. It never changes permissions on the output
directory itself.

## What it writes

The excuse, exactly as written to `entry.txt`:

> Sorry I'm late — I got stuck in the lift with a job applicant who interviewed me for forty minutes.
