"""Export the Agent-Youtube README artwork from the supplied Flow collage."""
import json
import math
import os
from pathlib import Path
import random
import subprocess
import sys
import tempfile

import cairo

SOURCE = Path(__file__).resolve().parent
ART = SOURCE.parents[1] / 'art'
BRAND = ART.parents[1] / 'brand'
WIDTH, HEIGHT = 1200, 675
FPS, FRAMES = 10, 50
LOGO_SIZE = 248

# The floating coral cutout below the TV and the interior of the play triangle.
SCRAP = [(840, 589), (851, 584), (861, 582), (863, 590), (866, 596),
         (867, 604), (874, 615), (878, 628), (857, 623), (853, 615), (850, 604)]
TRIANGLE = [(854, 129), (859, 123), (866, 125), (944, 166),
            (951, 173), (946, 179), (860, 230), (855, 227)]


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-hide_banner', '-loglevel', 'error',
                    '-filter_threads', '1', '-filter_complex_threads', '1', *map(str, args)], check=True)


def webp(source, output, quality, resize=False):
    scale = ('-vf', 'scale=1200:-1:flags=lanczos') if resize else ()
    ffmpeg('-threads', 1, '-i', source, *scale, '-map_metadata', -1, '-frames:v', 1,
           '-c:v', 'libwebp', '-preset', 'picture', '-quality', quality, '-update', 1, output)


def surface():
    return cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)


def trace(ctx, points):
    ctx.move_to(*points[0])
    for point in points[1:]:
        ctx.line_to(*point)
    ctx.close_path()


def paint(ctx, layer, x=0, y=0):
    ctx.set_source_surface(layer, x, y)
    ctx.paint()


def ink(ctx, points, color):
    trace(ctx, points)
    ctx.set_source_rgba(*color)
    ctx.fill()


def text(ctx, value, x, y, size, color, width=None):
    ctx.set_font_size(size)
    if width:
        advance = ctx.text_extents(value).x_advance
        ctx.set_font_size(size * min(1, width / advance))
    ctx.set_source_rgb(*color)
    ctx.move_to(x, y)
    ctx.show_text(value)


def lettering(base, tile, logo):
    layer = surface()
    ctx = cairo.Context(layer)
    paint(ctx, tile, 61, 29)
    ctx.select_font_face('Noto Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    charcoal = (.10, .085, .09)
    text(ctx, 'Agent-', 60, 181, 89, charcoal)
    text(ctx, 'Youtube', 60, 262, 94, (.71, .115, .18))
    for i, line in enumerate(('Draft and check your', 'YouTube content', 'before you publish.')):
        text(ctx, line, 62, 311 + i * 38, 35, charcoal, width=421)

    # Two torn edges and cream fibers from the empty part of the base paper.
    patch = [(104, 455), (110, 432), (127, 429), (133, 417), (157, 419),
             (174, 409), (199, 411), (211, 405), (241, 408), (268, 402),
             (293, 408), (320, 404), (362, 412), (385, 407), (401, 419),
             (427, 419), (445, 431), (442, 450), (454, 472), (447, 498),
             (457, 517), (452, 541), (458, 558), (444, 582), (447, 604),
             (430, 619), (426, 638), (402, 641), (391, 651), (366, 647),
             (346, 657), (315, 655), (299, 661), (273, 656), (241, 662),
             (216, 657), (188, 661), (169, 650), (151, 652), (140, 639),
             (119, 634), (113, 615), (99, 604), (104, 583), (93, 565),
             (98, 539), (90, 513), (101, 494), (95, 473)]
    ink(ctx, [(x + 3, y + 5) for x, y in patch], (.31, .19, .14, .30))
    ink(ctx, [(x - 6, y + 3) for x, y in patch], (.77, .255, .22, .92))
    ctx.save()
    trace(ctx, patch)
    ctx.clip()
    paint(ctx, base, 78, 401)
    ctx.set_source_rgba(.20, .14, .15, .91)
    ctx.paint()
    rng = random.Random(32)
    for _ in range(2200):
        x, y = rng.uniform(90, 458), rng.uniform(400, 664)
        if (x - 274)**2 + (y - 532)**2 > 129**2:
            ctx.set_source_rgba(.95, .69, .51, rng.uniform(.04, .25))
            ctx.rectangle(x, y, rng.uniform(.6, 2.1), rng.uniform(.5, 1.1))
            ctx.fill()
    ctx.restore()
    ctx.set_source_rgb(.16, .115, .11)
    ctx.arc(274, 532, 128, 0, math.tau)
    ctx.fill()
    ctx.save()
    ctx.translate(274 - LOGO_SIZE / 2, 532 - LOGO_SIZE / 2)
    ctx.scale(LOGO_SIZE / logo.get_width(), LOGO_SIZE / logo.get_height())
    paint(ctx, logo)
    ctx.restore()
    return layer


def render(scratch):
    ffmpeg('-threads', 1, '-i', SOURCE / 'cover-base.webp', '-frames:v', 1,
           '-update', 1, scratch / 'base.png')
    ffmpeg('-threads', 1, '-c:v', 'librsvg', '-i', BRAND / 'agent-youtube-icon.svg',
           '-vf', 'scale=72:72:flags=lanczos', '-frames:v', 1, '-update', 1, scratch / 'tile.png')
    load = cairo.ImageSurface.create_from_png
    base = load(str(scratch / 'base.png'))
    overlay = lettering(base, load(str(scratch / 'tile.png')), load(str(BRAND / 'calvodev-logo.png')))

    scrap = surface()
    ctx = cairo.Context(scrap)
    trace(ctx, SCRAP)
    ctx.clip()
    paint(ctx, base)
    backing = surface()
    ctx = cairo.Context(backing)
    paint(ctx, base)
    trace(ctx, SCRAP)
    ctx.set_line_width(5)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_surface(base, 445, 0)  # Clean cream from the same original.
    ctx.stroke_preserve()
    ctx.fill()

    for i in range(FRAMES):
        frame = surface()
        ctx = cairo.Context(frame)
        # Slow out-and-back with a pause at both ends of the loop.
        beat = max(0, min(1, (i - 4) / 38))
        flutter = math.sin(math.pi * beat)**2
        paint(ctx, backing if flutter > .0001 else base)
        if flutter > .0001:
            ctx.save()
            ctx.translate(857 - 43 * flutter, 606 - 29 * flutter)
            ctx.rotate(-.5 * flutter)
            paint(ctx, scrap, -857, -606)
            ctx.restore()
            ctx.save()
            trace(ctx, TRIANGLE)
            ctx.clip()
            # A soft diagonal glint travels only through the existing red ink.
            x = 762 + 263 * beat
            glint = cairo.LinearGradient(x, 144, x + 55, 166)
            for at, alpha in ((0, 0), (.44, .22), (.65, .64), (1, 0)):
                glint.add_color_stop_rgba(at, 1, .87, .57, alpha)
            ctx.set_source(glint)
            ctx.paint()
            ctx.restore()
        paint(ctx, overlay)
        frame.write_to_png(str(scratch / f'frame-{i:02}.png'))

    sequence = scratch / 'frame-%02d.png'
    palette = scratch / 'palette.png'
    ffmpeg('-framerate', FPS, '-i', sequence, '-vf', 'palettegen=stats_mode=full',
           '-frames:v', 1, '-update', 1, palette)
    ffmpeg('-framerate', FPS, '-i', sequence, '-i', palette,
           '-lavfi', 'paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle',
           '-gifflags', '+offsetting+transdiff', '-map_metadata', -1, '-loop', 0, ART / 'cover.gif')
    webp(scratch / 'frame-00.png', ART / 'cover-still.webp', 91)


if __name__ == '__main__':
    tmp = Path(os.environ.get('TMPDIR', '/var/tmp')).resolve()
    if not tmp.is_relative_to('/var/tmp'):
        raise SystemExit('Set TMPDIR to a scratch directory under /var/tmp.')
    ART.mkdir(exist_ok=True)
    if len(sys.argv) > 1:
        originals = Path(sys.argv[1])
        for item in json.loads((SOURCE / 'flow.json').read_text()):
            cover = item['name'] == 'cover'
            output = SOURCE / 'cover-base.webp' if cover else ART / item['output'][0]
            webp(originals / item['source'], output, 94 if cover else 83, resize=True)
    with tempfile.TemporaryDirectory(prefix='agent-youtube-cover-', dir=tmp) as folder:
        render(Path(folder))
