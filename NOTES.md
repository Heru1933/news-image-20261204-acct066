# Build notes — news-image-20261204 (acct066)

## Image

- `entry.png` (1024×1024, 976,713 bytes, sha256
  `5cfbbf713390781a9d68c16cc80ce66d26c196ede8ccf1ba8b17f494e7db3183`)
  is pre-rendered: a 42-story newspaper front page for Friday
  4 December 2026, matching the user's reference layout (navy header,
  numbers strip, UTC timeline, 15 drawn heroes, 27 in-brief stories,
  numbered world map with real Natural Earth coastlines).
- Hero 2 (Bitcoin) is a candlestick downtrend chart ($53k → $42k) with
  a drawn ₿ coin; the map uses real coastlines, not hand-drawn shapes.
- This variant (seed 66) differs from the approved reference only in
  the 15 hero illustrations; layout, text, numbers and map are
  identical. Sha verified against `variants/MANIFEST.txt`.
- `main.py` is a fresh copy-entrypoint written for this account: it
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (fallback: a temp folder
  outside the repo), verifies the copied size matches the source, and
  exits 0. Stdlib only; it never writes inside the repo.

## Stories and dates

- 42 stories, all first published on 4 December 2026: 26 from the
  user's hard-news file (Part A) and 16 from same-day research.
- Excluded on date grounds: the Sarov blast (evening of 3 December)
  and reference-only items never verified in either source.
- Bitcoin figures use full-day verified numbers: broke below $50,000
  first time since August 2024; evening flush to ~$42,000; close
  ~$45,358, down ~14%.
- Each hero is tagged CONFIRMED, OFFICIAL or REPORTED.

## Checks

- Validator on the render: 0 text-box overlaps, 0 tile-bounds
  violations; full image and map zooms read.
- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"`
  is empty); only glyph data embedded in code is allowed.
