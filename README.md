# One-Star Earth: An Alien's Verdict

Entry for the make.fun bounty
[One-Star Earth: An Alien's Verdict](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
($2 prize, deadline 2026-12-03 14:30 UTC).

## What it is

A program that writes a single short text — a one-star review of planet
Earth as filed by a disappointed alien tourist, no more than two sentences —
to `/output/entry.txt`.

## The review

> I crossed four light-years for a two-week stay, and my luggage was
> inspected, weighed, charged, lost, found, and returned two days after
> I left. One star; the bag saw more of Earth than I did.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies. Deterministic: every run
writes the same text. The program asserts the gate itself (1–250 characters,
at most two sentences) before writing.

## License

MIT — see [LICENSE](LICENSE).
