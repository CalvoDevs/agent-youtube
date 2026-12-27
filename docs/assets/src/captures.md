# README captures

The figures are cropped from the original 1200 × 800 PNGs, which remain linked
from the README. They are HTML renders of recorded output and notes, not
screenshots of a YouTube account. The crops remove surrounding padding and do
not change the recorded text. The skill capture uses `~` rather than an absolute
account path; no other redaction was needed.

| README crop | Preserved source | Recorded evidence | Crop size |
| --- | --- | --- | --- |
| [Hook score](../captures/hookscore.png) | [HTML](hookscore.htm), [full PNG](../hookscore.png) | `yt-script/hookscore.py`: revised hook scored 67 (`WORKABLE`); specificity was weakest. | 1104 × 474 |
| [Title and thumbnail lint](../captures/title.png) | [HTML](title.htm), [full PNG](../title.png) | `yt-package/title.py`: the selected pair scored 98/100 and triggered a mobile truncation warning. | 1104 × 390 |
| [Drafting demo](../captures/demo.png) | [HTML](demo.htm), [full PNG](../demo.png) | Recorded real-home Pi run: first pass, revised rankings and title/thumbnail selection. Drafting only. | 1104 × 503 |
| [Pi skill discovery](../captures/skills.png) | [HTML](skills.htm), [full PNG](../skills.png) | The real-home check found all eleven Pi skill paths. | 1104 × 503 |
| [Installer test](../captures/install-test.png) | [HTML](install-test.htm), [full PNG](../install-test.png) | Three checks from the earlier temporary-home test at `29ccc1583e1a0c85e61ea46cd1da76bf4a937cd0`, using local clones without npm. | 1104 × 275 |

The [methodology](../../methodology.md) documents both runs and the original
Chrome render. The original browser and Python versions were not recorded. Each
capture also has a phone version: the same local HTML panel rendered at 358 CSS
px and 2× in Chrome 159. The text wraps instead of shrinking. The current
README's direct Python commands reproduce the hook and title results against the
pinned skill checkout. Neither recorded run authenticated with Google OAuth or
changed a channel.

To regenerate the crops with FFmpeg 7.1.6 from the checkout root:

```bash
free -m # At least 2500 MiB available before starting.
scratch=$(mktemp -d -p /var/tmp)
export TMPDIR="$scratch"
for crop in 'hookscore 474' 'title 390' 'demo 503' 'skills 503' \
    'install-test 275'; do
  set -- $crop
  ffmpeg -nostdin -hide_banner -loglevel error -threads 1 -filter_threads 1 \
    -i "docs/assets/$1.png" -map_metadata -1 -vf "crop=1104:$2:48:46" \
    -frames:v 1 -update 1 "docs/assets/captures/$1.png" || exit
done
```

For the phone variants, open the matching HTML in Chrome with a fresh local
profile and a 358 px viewport at 2× device scale. Add this override and capture
only `main`; leave the panel content untouched:

```css
body { padding: 0; min-height: 0; }
main { border-radius: 8px; }
header { padding: 12px; }
h1 { font-size: 19px; }
p { font-size: 12px; }
pre { padding: 12px 9px; font-size: 12px; line-height: 1.5; }
```
