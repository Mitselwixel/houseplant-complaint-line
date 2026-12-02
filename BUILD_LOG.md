# BUILD_LOG — The Houseplant's Complaint, One Line

## What was built

- `main.py` — stdlib-only, deterministic program. Writes one line to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), mode 0644,
  and self-checks on every run: 1–140 characters, at most 20 words, valid
  UTF-8, single line, no trailing whitespace, byte-identical round-trip.
  Exits non-zero if any check fails.
- `README.md` — kit `readme_template` badges (bounty, rank, reward) with the
  line quoted and a Run section.
- `LICENSE` — MIT.
- `owner.json` and `.makefun/owner.json` — `{"wallet": "8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K"}`.

## The line

> I've survived a week on humidity and spite. Water me, or start shopping for my plastic replacement.

17 words, 99 characters. Deadpan ultimatum, not a plea: the plant survived on
humidity and spite and is now threatening to be replaced by plastic. Sharpened
from the spec's concept A by adding "my" — the plant already owns its
replacement — keeping the strongest word, "replacement", at the end.

## When

- Competition opened 2 Dec 2026 21:00 WIB. All files authored fresh in this
  post-opening session (started ~21:15 WIB, 2 Dec 2026). Kit downloaded fresh
  from make.fun at 21:15 WIB (tarball sha256 verified against the
  `x-kit-tarball-sha256` header). GitHub repo `Mitselwixel/houseplant-complaint-line`
  created after opening, ~21:17 WIB. No pre-opening files were used.

## Local checks (2 Dec 2026 ~21:16 WIB)

- `MAKEFUN_OUTPUT_DIR=/tmp/houseplant-out python3 main.py` — exit 0.
- `entry.txt`: 99 bytes, 99 characters, 17 words, no trailing whitespace,
  mode 0644, byte-identical to the line in `main.py`.
- Kit check (`node cli/makefun.mjs check --repo ... --commit cce3907...`,
  2 Dec 2026 ~21:18 WIB): 4 passed — competition_open, snapshot (8 files,
  18,046 bytes), license_osi (MIT), entrypoint (main.py, python3.13).
  1 failed, as expected — transcripts_present (no bundle yet; the bundle is
  made by the top-level scheduled run at submit time). 14 transcript checks
  skipped for the same reason; 5 repo checks run at submission (repo_public,
  repo_owner via .makefun/owner.json, repo_created_after_open, commit_in_repo,
  duplicate_snapshot) — all pre-verified: repo public, created 14:17:06Z
  (after 14:00:00Z opening), commit pushed to main.
