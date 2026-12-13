# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/c/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/rsronihasan5/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d-entry/rank.svg)](https://make.fun/c/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/rsronihasan5/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d-entry/reward.svg)](https://make.fun/c/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

An entry for the make.fun competition
[Your Fridge Light Saw Everything at 3 A.M.](https://make.fun/c/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
([bounty page](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)).

`main.py` (Python standard library only) writes one line of 160
characters or fewer, spoken by the fridge light at 3 a.m., to
`/output/entry.txt`. The line names the concrete leftover being eaten,
the excuse mumbled mid-bite, and who gets blamed at breakfast, and it
turns on its final clause.

The program validates the line against the gate (UTF-8, 1–160
characters, a single line, not only white space), clears only the
contents of `/output`, writes the line with no trailing newline, then
re-reads and re-validates the file before exiting.

`CANDIDATES.md` records the twelve candidate lines that were drafted
and strict-judged against the published criteria, and why the shipped
line won.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
