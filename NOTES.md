# Notes on this build — acct066

## The picture

The file `entry.png` is 1024 by 1024 pixels and 976,713 bytes long.
Its SHA-256 is
`5cfbbf713390781a9d68c16cc80ce66d26c196ede8ccf1ba8b17f494e7db3183`,
which matches the line for this account in `variants/MANIFEST.txt`.

It was rendered in advance, not drawn by `main.py`: a 42-story front
page for Friday 4 December 2026, following the reference layout the
user approved — dark navy header, a numbers strip, a UTC timeline,
fifteen drawn hero stories, twenty-seven stories in brief, and a
numbered world map built on real Natural Earth coastlines.

The second hero, Bitcoin, is a candlestick chart falling from $53k
to $42k with a hand-drawn ₿ coin beside it. The map coastlines are
real geography, not sketched shapes. This account's rendering (seed
66) changes only the fifteen hero drawings relative to the approved
reference; the layout, wording, figures and map stay the same.

`main.py` is a fresh entrypoint written for this account. It streams
`entry.png` to `$MAKEFUN_OUTPUT_DIR`, falling back to a scratch
folder outside the repo, and verifies the copy with SHA-256 before
exiting 0. It uses only the standard library and never writes into
the repo.

## The stories and their dates

All forty-two stories were first published on 4 December 2026:
twenty-six came from the user's hard-news file (Part A) and sixteen
from same-day research.

Two things were left out on date grounds: the Sarov blast, which
happened on the evening of 3 December, and items that were only ever
cited as references and never verified in either source.

Bitcoin's figures are the verified full-day numbers. The price broke
below $50,000 for the first time since August 2024, flushed to about
$42,000 in the evening, and closed near $45,358, down roughly 14%.

Every hero story carries one of three labels: CONFIRMED, OFFICIAL
or REPORTED.

## Checks run

The render validator reported no overlapping text boxes and no tiles
outside their bounds, and the full image and the map were read at
zoom before this entry was built.

The repo holds no font files: `git ls-files` filtered for `ttf` or
`otf` returns nothing. Only glyph data embedded in code is allowed.
