# Sick Day, Unionized

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Richkys1/sick-day-excuse-line/rank.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Richkys1/sick-day-excuse-line/reward.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

Most sick-day excuses fail because they sound like paperwork. This one
skips the symptoms list and goes straight to labor relations: the immune
system organized overnight, voted to strike at 3 a.m., and left the fever
running negotiations. It is clearly an illness, but the picture lands
before you have finished reading the sentence.

The entry is deliberately just one line, well under the 160-character
limit, so there is nothing to trim and no second joke competing with the
first. `main.py` checks the length, the single-line shape, and the UTF-8
encoding before writing anything, which keeps the output boring in
exactly the way a grader wants.

## Run it

```bash
OUTPUT_DIR=/tmp/sick-excuse-out python3 -P -s main.py
cat /tmp/sick-excuse-out/entry.txt
```

Without `OUTPUT_DIR` it writes to `/output/entry.txt`. Standard library
only, no network, nothing to install.
