# The Houseplant's Complaint, One Line

A make.fun bounty entry (`u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb`):
one text message, one line, from a thirsty houseplant to its owner after
a week without water.

## The line

> You showered twice today and I haven't had a drink in a week. My leaves are starting to crunch.

19 words, one line, no set-up, no stage directions — just what appears on
the owner's phone.

## How it works

`main.py` (pure Python standard library, no dependencies, no network)
writes the line to `/output/entry.txt`. The output is deterministic:
the same bytes on every run.

## Drafting

- **Draft v1:** "You showered twice today and I haven't had a drink in a
  week. I can see the sink from here."
- **Revision:** the ending was a flat observation — the plant stating the
  obvious. The final version ends on a plant-body consequence instead:
  the leaves are starting to crunch. The neglect is felt from the
  plant's side, and the line lands on its strongest word.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## Bounty

https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb
