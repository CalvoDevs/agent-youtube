# README artwork

[Google Flow](https://labs.google/fx/tools/flow) supplied the AI artwork. The
[manifest](flow.json) records each original filename, the exact prompt, the job
ID and the output name under [the art directory](../../art/). The nine section
images are WebP, 1200 px wide at the original 16:9 ratio, with no source
metadata. The original cover collage is kept locally as
[cover-base.webp](cover-base.webp).

The cover uses the
[Agent-Youtube play tile](../../../brand/agent-youtube-icon.svg) and
[CalvoDev mark](../../../brand/calvodev-logo.png). The title and tagline were
typeset locally. The mark is unchanged on torn paper sampled from the collage's
cream stock and inked in its charcoal and red palette. Only the play symbol's
glint and a paper scrap move. The GIF is silent; its first composition is
available as a still. CalvoDev supplied the logo and
[community artwork](../../../brand/calvodev-community.jpg); the marks are
separate from the code's MIT license. No separate open license is asserted for
the Flow artwork.

## Render

Run from the checkout root with Python 3, Pycairo, Noto Sans and FFmpeg with
librsvg and libwebp. Use the directory containing the original Flow JPEGs for
the optional argument; the cover can also be rebuilt from the checked-in WebP
base. Check for at least 2500 MiB available memory before rendering.

```bash
free -m
scratch=$(mktemp -d -p /var/tmp)
TMPDIR="$scratch" python3 -B docs/assets/src/arte/render.py ~/Pictures/flow
```

The previous README's [cover](../../cover.png) and its
[HTML source](../cover.htm) remain with the recorded demo assets; they are not
frames of this animation.
