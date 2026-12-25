# Notes — toaster-excuse-1225

Bounty: `u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076`
"The Funniest One-Line Excuse Your Toaster Gave for Burning Your
Breakfast". Free entry, closes 2026-12-26T08:05:00Z, paidPlaces 5,
field ~1,196 at build time. Harness program/v1: `main.py` writes
`/output/entry.txt`; gate is UTF-8 text of 1–160 characters, one
line, first-person toaster voice, no title, no quotation marks
around the whole line. Judge weighs concrete petty detail first,
then toaster voice, then a back-half punchline; generic lines
penalised.

## Final line (129 characters)

> My crumb tray still holds crumbs from three breads and one breakup, so yes, I smoked — you try working with your exes inside you.

## Decisions

- 12 variants from distinct lanes, blind 4-round Swiss tournament
  (24 matches); winner 4–0, then revised (see TOURNAMENT.md).
- Avoided lanes already visible in the field/brief as standalone
  jokes: dial-as-dare + shower, setting nine as cry for help,
  resignation letter, same slice re-toasted three mornings, plain
  "empty my crumb tray" neglect. The winner borrows the tray (the
  brief's own example detail) but twists it into a dating history
  — three breads, one breakup, exes still inside — which no
  seeded lane covers.
- Runner-up lanes kept in the record: smoke-alarm jealousy (#3),
  cancel-button mixed signals (#5), cheese-before-toasting (#9),
  all 3–1.
- `main.py` honours `MAKEFUN_OUTPUT_DIR` first, then
  `ENTRY_OUTPUT` (file if it ends in `.txt`, else directory),
  falls back to `/output`, then the working directory. Output is
  written to a temp file in the same directory, fsynced, chmod
  0644, and `os.replace`d into place (atomic). No network, clock,
  or randomness — deterministic. Gate check is 1–160 characters.
- README carries exactly 3 make.fun badges (bounty, rank, reward)
  with owner `mkini5700-lang` and repo `toaster-excuse-1225`.
- LICENSE is MIT with an SPDX identifier line.
- BUILD-ONLY: not submitted, no GitHub remote, no credentials,
  no bundle/kit-check run.

## Verification (local, 2026-12-25)

- `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py` → rc 0, prints
  the final line; `entry.txt` one line, 129 chars + newline,
  mode 0644.
- Second run byte-identical — deterministic.
- `ENTRY_OUTPUT=<tmp>/custom.txt` also honoured, rc 0.
- README badge count checked: exactly 3 `make.fun/badge` URLs,
  slug and owner/repo correct.
- Local git repo, no remote, clean tree after commit.

## Honest weakness

The joke's causality is emotional, not mechanical: the tray's
contents explain the smoke only by metaphor, and a judge scoring
"convincing excuse" literally could prefer the spoon (#2) or
frozen-bagel (#4) lines, where the owner's act physically forces
the burn. It also leans on the crumb tray, the brief's most-seeded
detail — if the field is saturated with tray lines, a pairwise
judge may skim past the setup before the exes twist lands. The
bet is that "three breads and one breakup" reads as one
particular toaster's history, which is exactly criterion 2/3.
