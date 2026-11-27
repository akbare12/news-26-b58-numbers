# news-image-20261126 — b58 (V56 dark theme)

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b58-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b58-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up world news on **Thursday 26 November 2026** — 50 stories, 12+ regions, 1024×1024 px, under the 1 MiB cap.

## Layout V56 — dark theme #2

Dark navy background with gold masthead, a two-line DATE CHECK (events deliberately
excluded because they happened on 22/24/25 Nov), three vertical hero columns on top
(Macy's 100th Thanksgiving Parade postponed by the storm; IRGC claims two tankers hit
by mines in Hormuz; global markets rebound as the tariff salvo lands soft), a
full-width world-map strip with 12 pinned regions *before* the 2×5 card grid, a
three-column ALSO section with 37 more stories, plus a timeline and a source footer.
Tag legend in the footer: `[C] CONFIRMED · [R] REPORTED · [CL] CLAIM / 25 NOV EVENT`.
Map pins are real lon/lat coordinates projected onto the strip (no hand-placed
pixels); every pin maps to a story told in the image.

## Files

- `gen.py` — renders `entry.png` at build time with Pillow (DejaVu fonts, all strings
  measured, no truncation). Run `python3 gen.py`.
- `main.py` — stdlib-only runner: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy byte-for-byte
  (sha256 + size). It imports only `hashlib`, `os`, `shutil`, `sys`.
- `entry.png` — the rendered 1024×1024 image.

## Verification

- `entry.png`: 1024×1024 px, 183921 bytes,
  sha256 `c30c5b81fa6a8602d25590d29d1734c37af00170430d9137eb98bf66170a6753`
- `python3 gen.py` exits 0 with all layout asserts passing (date divider clear of the
  date text, hero WHY→stat gap ≥ 6 px, map label boxes disjoint, 0 red pixels inside
  or within 9 px of map labels, every dot ≥ 18 px from every label box, dot–dot
  ≥ 18 px, every pin backed by a story in the image, 50 stories, no banned phrases,
  DATE CHECK exclusions each appearing exactly once in the full rendered text).
- Stdlib-venv simulation (venv without Pillow, different cwd, empty out dir, read-only
  repo copy): `main.py` exits 0 and the output sha256 matches the source.
- Reviser fixes (27 Nov): tag legend added to footer; FCC card retagged [CL] (25 Nov
  approval); Saudi-missiles and Ras Tanura ALSO items retagged [CL] with 25 Nov;
  DATE CHECK no longer lists tariffs/Ras Tanura as excluded; Starmind ALSO item
  replaced by the distinct Cartagena hostages story (kanon, 25 Nov [CL]); BEIJING
  pin replaced by CARTAGENA and all pins converted to lon/lat projection.

## Sources

Reuters, AP, BBC, CNN, UKMTO, ONS, KCNA — as credited in the image footer.
