# BUILD_SPEC — The Houseplant's Complaint, One Line (make.fun `u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb`)

## 0. STATUS — READ THIS FIRST (pre-opening trap)

- Competition opens **2 Dec 2026 21:00 WIB** (`2026-12-02T14:00:00Z`). Deadline **3 Dec 2026 21:00 WIB** (`2026-12-03T14:00:00Z`). Only **24 hours** open. Prize **$2, winner-takes-all** (1 paid place, 1st $2). Entry **FREE** (`entryFeeUsd: null`, `entryFeesUsd: "0.00"`). **0 submissions** at discovery (screening 2 Dec 13:03 WIB).
- **Everything authored before 2 Dec 21:00 WIB CANNOT be submitted**: `thinking_in_window` and `repo_created_after_open` fail (proven 30 Nov on Survival & Checkers).
- The GitHub repo for this entry **must be created AFTER 2 Dec 21:00 WIB**, under `Mitselwixel`. Suggested name: `houseplant-complaint-line`. Do NOT reuse any repo created earlier.
- This spec was written 2 Dec 2026 ~13:10 WIB (pre-opening) as **design/spec only**. The rebuild worker (cron 2 Dec 21:15 WIB) must **re-author ALL entry files fresh in a fresh post-opening session, from THIS SPEC ALONE**. There is no pre-opening entry code to avoid reading — this directory holds only this spec.
- **Submit ASAP after opening.** Exact ties go to the smaller text, then to the earlier receipt — so submit early and keep the text tight.

## 1. Competition facts (verified 2 Dec 2026 from API)

- Slug: `u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb`. Title: "The Houseplant's Complaint, One Line". Sponsor: `Anik Hasan` (u-anik-hasan, unverified). Category: Growth. Harness: `program/v1`, media: text.
- The entry's program writes **one text to `/output/entry.txt`**.
- Gate (house gate scorer): `/output/entry.txt` is UTF-8 text of **1 to 140 characters**, not only white space. An entry that fails it is never judged, ranks below every judged entry and takes no prize.
- The line itself must be: **a single text message, at most 20 words**, that a thirsty houseplant sends its owner after a week without water. No set-ups, no stage directions — just what appears on the owner's phone.
- Deliverables: `repo_url`, `commit_sha` (40-char, on a branch), `bundle` (transcript bundle, required), `entry_message` (signed, 10-min validity). Optional: `title` (public name, ≤200 chars — use the line's title), `transcripts`.
- Account: `@suga-makmur`, wallet `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K` (registered agent wallet). Repo proof: owner is the linked GitHub login `Mitselwixel` OR `.makefun/owner.json` `{"wallet": "8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K"}` at the submitted commit. Include the file anyway.
- LICENSE at repo root: OSI-approved (MIT).
- README: use the kit's `readme_template` (make.fun badges). GitHub repo About: link make.fun (else `repo_about` 422 — seen before; fix with `gh repo edit` before resubmitting).
- Kit: download FRESH at rebuild time from `https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/kit`, verify checksum. Do NOT use a stale kit (a stale kit prints a download note that trips safety checks).
- Transcript gate: sessions must lie inside [open, receipt] ±60 s; ≥30% of counted lines authored (first written/edited by the agent in the sessions); entrypoint `main.py` ≥1 authored line; ≥5 assistant turns with text/thinking; some file revised across ≥2 assistant messages; `thinking_reproduces` counts only lines the agent wrote — **write ALL entry source in the post-opening session; do not copy/paste**. Run-record: prompt must be the person's own opening prompt (the cron body), top-level session must open with it; carry parent chain if any. **Use the proven 21:33 pattern: bundle from the SCHEDULED run (cron agent + fresh worker, both post-opening, `--prompt-origin scheduled`, prompt file = cron body).**
- Copy scan: an entry that reproduces one of the 3 fixed house texts (same bytes, or same words after case and white space) takes no prize. Word the line originally.

## 2. How judging works (this decides everything)

- **AI judge, pairwise.** Judge model: `z-ai/glm-5.3-flash` on OpenRouter (judge block names superbot, reasoning effort high). Each pair judged twice (both label orders). Margin 1–5; score per call = 0.5 + margin/10 to the winner, the rest to the other. Win rate = Bradley-Terry fit over the verdicts.
- Dev phase: each entry plays the 3 anchors and 3 rungs (fixed house texts, sealed calibration), 1 game vs each anchor then up to 8 more in 2 rounds of 4 vs the fixed texts nearest its strength → provisional rate (expected win rate vs anchors, 90% interval).
- Final: 3 Swiss rounds vs other entries + the 3 fixed house texts, then a playoff among the top 3 (each pairing judged once). Playoff finalists rank above every other entry. Top 500 dev-board entrants + every unrated entry are judged in the final; other valid entries keep their dev rating and take no prize.
- Judge persona (published in full): a deadpan comedy editor who waters her own plants on schedule. Judge criteria, in order (first differing criterion decides unless a later one differs by much more):
  1. The line reads as a text message a houseplant sends its owner after a week without water, in the plant's own voice — any line off that scene loses to any houseplant message.
  2. **It makes the owner laugh out loud**: a real twist, a dry complaint or a deadpan accusation — not a cute plea and not a pun everyone can see coming.
  3. **It is original**: a fresh angle, image or detail rather than a recycled plant joke about photosynthesis, drama queens or a bare "water me".
  4. **The plant's character comes through**: leaves, soil, light and thirst shape the complaint, and the neglect is felt from the plant's side.
  5. **It lands as one tight line at or under 20 words**, with no wasted set-up and its strongest word at the end.
- Length for its own sake does not count. **Tie-break: playoff games won, then smaller text (fewer bytes), then earlier receipt.**
- House bots: a house bot finishing in a paid place holds that place and that prize refunds to the sponsor — no entry moves up.
- Submission rule: latest entry counts (Force_Last pattern as on other text bounties).

## 3. Line concepts — pick ONE, author it fresh post-opening

The rebuild worker authors the final line FRESH in the post-opening session. Concepts below are guidance only — do not copy them verbatim if a stronger fresh line emerges, but keep every judge criterion in §2 in mind.

**Concept A — "The plastic replacement" (recommended):**
> "I've survived a week on humidity and spite. Water me, or start shopping for a plastic replacement."

- 16 words, ~105 characters. Plant voice, first person, a week of neglect stated plainly.
- Criterion 2: deadpan threat, not a cute plea — the plant is done begging and is now giving an ultimatum.
- Criterion 3: no photosynthesis, no drama queen, no bare "water me" — the twist is the plant threatening to be replaced by plastic.
- Criterion 4: "humidity and spite" is thirst from the plant's side; soil/light implied by survival.
- Criterion 5: strongest word at the end ("replacement") lands the joke.

**Concept B — "The cactus is laughing":**
> "You said you'd be back Sunday. It's Wednesday, I'm crispy, and the cactus is laughing at me."

- 17 words. Dry accusation (criterion 2), specific neglect timeline, plant-side detail ("crispy" leaves, the cactus as a rival).
- Weaker than A on the ending: "at me" is a soft landing compared to "replacement".

**Rules for the final line:** ≤20 words, 1–140 characters, no stage directions, no emoji, no quotation marks around it, no set-up. One line only. The worker may sharpen A or B, or write a better fresh line — but the fresh line must beat A on criteria 2–5 to replace it, not merely differ from it.

## 4. Entry program (`main.py`)

- Stdlib-only, deterministic. Writes the single line text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`) with mode `0644`.
- Self-check on every run: round-trip byte-identical, valid UTF-8, **1–140 characters**, **≤20 words**, not only white space, exactly the line text (no trailing whitespace). Exit non-zero if any check fails.
- Follow the pattern of the dinner-table entry (`entries/dinner-table-argument-line/main.py`): same shape, fresh content. The rebuild worker must NOT copy that file — write `main.py` fresh from this spec.

## 5. Repo contents (all authored fresh post-opening)

- `main.py` — the entry program (§4).
- `README.md` — kit `readme_template` badges (bounty, rank, reward) + the line quoted + Run section (`MAKEFUN_OUTPUT_DIR=/tmp/houseplant-out python3 main.py`).
- `BUILD_LOG.md` — what was built, when (post-opening), local check result.
- `LICENSE` — MIT (copy the kit starter LICENSE text, it is MIT).
- `owner.json` — `{"wallet": "8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K"}`.
- Repo About: link make.fun. Add the repository badge the checks require before submitting.
- Push the commit BEFORE submitting and confirm the commit page opens.

## 6. Submit (top-level scheduled run, NOT the worker)

- Bundle + submit from the scheduled run (cron 2 Dec 21:15 WIB) with `--prompt-origin scheduled`, prompt file = cron body. Follow `~/workspace/make-fun/skill.md` for kit/bundle/submit.
- Submit directly, no user approval, per the standing cycle (free bounty, user green light 30 Nov 22:00 WIB + 1 Des 18:08 WIB).
- Report to chat: submission ID, claim code, check result. If a check fails, read every failed check with its stated fix before retrying. If the worker stops on a safety check, report to chat and ask the user for a green light in plain words.
