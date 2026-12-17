#!/usr/bin/env python3
"""Draw 'First Pour, Crooked Heart' - a sleepy owl barista, flat illustration.

Original artwork drawn with Pillow primitives at 2x, downscaled to 1024x1024.
"""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (250, 226, 190))
d = ImageDraw.Draw(img, "RGBA")

INK = (74, 44, 32)
CREAM = (255, 246, 226)


def P(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def ell(b, fill, outline=None, width=1):
    d.ellipse(box(*b), fill=fill, outline=outline, width=int(width * S))


def poly(pts, fill, outline=None, width=1):
    p = [P(x, y) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=int(width * S), joint="curve")


def line(pts, fill, width=1):
    d.line([P(x, y) for x, y in pts], fill=fill, width=int(width * S), joint="curve")


def rrect(b, r, fill, outline=None, width=1):
    d.rounded_rectangle(box(*b), radius=r * S, fill=fill,
                        outline=outline, width=int(width * S))


def font(size, bold=True):
    names = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for n in (names if bold else names[::-1]):
        try:
            return ImageFont.truetype(n, int(size * S))
        except OSError:
            pass
    return ImageFont.load_default()


def text(xy, s, size, fill, anchor="mm"):
    d.text(P(*xy), s, font=font(size), fill=fill, anchor=anchor)


# ---------- cafe background ----------
for i in range(64):  # warm morning gradient
    t = i / 63
    c = tuple(int(a + (b - a) * t) for a, b in
              zip((255, 233, 196), (244, 196, 150)))
    d.rectangle([0, i * W // 64, W, (i + 1) * W // 64 + 1], fill=c)

# arched window with sunrise, left
rrect((56, 84, 356, 520), 140, (255, 214, 150), INK, 7)
ell((96, 150, 316, 370), (255, 183, 102))
ell((150, 205, 262, 317), (255, 214, 120))
line([(206, 96), (206, 512)], INK, 6)
line([(64, 330), (348, 330)], INK, 6)
for x, y in [(120, 150), (292, 180), (150, 430), (300, 440)]:
    ell((x - 16, y - 10, x + 16, y + 10), (255, 246, 226, 200))

# shelf with jars, right
rrect((690, 196, 972, 220), 10, (150, 96, 62), INK, 5)
for x, c, h in [(716, (214, 120, 92), 92), (792, (110, 168, 156), 74),
                (862, (238, 190, 96), 100)]:
    rrect((x, 196 - h, x + 56, 196), 12, c, INK, 5)
    rrect((x + 6, 196 - h - 16, x + 50, 196 - h + 4), 8, (120, 76, 50), INK, 4)
    ell((x + 14, 196 - h + 22, x + 42, 196 - h + 50), CREAM)

# bunting across the top
cols = [(214, 120, 92), (110, 168, 156), (238, 190, 96), (196, 130, 170)]
for i in range(9):
    x = 60 + i * 112
    y = 44 + 26 * math.sin(i / 8 * math.pi)
    poly([(x, y), (x + 64, y + 6), (x + 32, y + 62)], cols[i % 4], INK, 4)
line([(40, 40), (512, 86), (984, 40)], INK, 4)

# hanging lamp, clear of the shelf
line([(648, 0), (648, 108)], INK, 6)
poly([(592, 182), (704, 182), (672, 106), (624, 106)], (90, 140, 132), INK, 6)
ell((624, 168, 672, 208), (255, 220, 140), INK, 4)

# counter
d.rectangle(box(0, 806, 1024, 1024), fill=(150, 96, 62))
d.rectangle(box(0, 806, 1024, 846), fill=(178, 118, 76))
line([(0, 806), (1024, 806)], INK, 7)
for x in range(70, 1024, 150):
    line([(x, 870), (x - 26, 1024)], (128, 80, 50), 5)
ell((430, 884, 960, 976), (120, 76, 50, 120))  # soft shadow under mug

# ---------- owl body ----------
# tail feathers peeking left, soft and low
for dx, dy in [(0, 0), (26, 30)]:
    poly([(210 + dx, 742 + dy), (128 + dx, 812 + dy), (176 + dx, 826 + dy),
          (232 + dx, 800 + dy)], (128, 92, 66), INK, 6)
# body
ell((196, 238, 620, 862), (168, 118, 82), INK, 8)
# belly
ell((282, 520, 548, 848), (244, 222, 188))
for r in range(3):
    for cix in range(3):
        x = 348 + cix * 66 + (r % 2) * 30
        y = 606 + r * 62
        d.arc(box(x - 24, y - 16, x + 24, y + 20), 15, 165,
              fill=(206, 172, 128), width=int(5 * S))

# ruffled ear tufts (uneven, sleepy, feather-curved)
poly([(262, 312), (216, 222), (214, 168), (262, 206), (306, 196),
      (292, 262), (310, 300)], (146, 100, 70), INK, 7)
poly([(512, 282), (548, 196), (584, 158), (588, 238), (566, 306),
      (532, 316)], (146, 100, 70), INK, 7)
# ruffled feather strokes on top of the head
for pts in [[(366, 252), (352, 214)], [(408, 244), (406, 204)],
            [(448, 250), (462, 214)]]:
    line(pts, (116, 78, 52), 8)

# apron neck straps (drawn before the face so they tuck behind the cheeks)
poly([(316, 580), (354, 580), (386, 462), (350, 446)], (88, 148, 140), INK, 5)
poly([(468, 580), (506, 580), (472, 446), (436, 462)], (88, 148, 140), INK, 5)
# face disc
ell((248, 276, 574, 580), (250, 234, 204), INK, 6)
# stray ruffled feather strokes on cheeks
for pts in [[(262, 470), (224, 492)], [(268, 516), (232, 546)],
            [(556, 462), (592, 482)], [(552, 512), (586, 540)]]:
    line(pts, (146, 100, 70), 7)

# eyes: left half-shut (heavy lid), right wide but droopy, glancing at mug
ell((292, 368, 392, 468), (255, 255, 255), INK, 6)
ell((318, 404, 368, 456), INK)
ell((330, 412, 346, 428), (255, 255, 255))
d.pieslice(box(288, 360, 396, 472), 180, 360, fill=(196, 148, 104))
d.arc(box(288, 360, 396, 472), 180, 360, fill=INK, width=int(6 * S))
line([(292, 418), (392, 418)], INK, 7)          # lid line across pupil
for x in (312, 342, 372):                        # lashes drooping
    line([(x, 420), (x - 4, 440)], INK, 5)
ell((432, 360, 536, 476), (255, 255, 255), INK, 6)
ell((466, 402, 520, 462), INK)                   # pupil low, watching pour
ell((480, 410, 498, 428), (255, 255, 255))
d.pieslice(box(428, 352, 540, 480), 180, 360, fill=(196, 148, 104))
d.arc(box(428, 352, 540, 480), 180, 360, fill=INK, width=int(6 * S))
line([(432, 398), (536, 398)], INK, 6)
# sleepy brows
line([(296, 344), (388, 332)], INK, 8)
line([(440, 330), (532, 344)], INK, 8)
# blush + tiny beak, slightly open with effort
ell((272, 478, 336, 516), (240, 150, 130, 170))
ell((492, 478, 556, 516), (240, 150, 130, 170))
poly([(384, 462), (440, 462), (412, 512)], (242, 158, 62), INK, 6)
ell((398, 486, 426, 506), (146, 74, 52))

# floating Zzz
text((168, 300), "z", 54, (120, 96, 140))
text((118, 238), "z", 76, (120, 96, 140))
text((78, 158), "Z", 96, (120, 96, 140))

# ---------- apron ----------
poly([(300, 560), (530, 560), (574, 856), (262, 856)], (88, 148, 140), INK, 7)
rrect((300, 556, 532, 606), 16, (70, 126, 118), INK, 5)  # bib band
rrect((352, 700, 480, 812), 18, (70, 126, 118), INK, 6)  # pocket
line([(352, 736), (480, 736)], CREAM, 5)
# little heart pin on bib
hx, hy = 416, 640
poly([(hx, hy + 34), (hx - 30, hy - 2), (hx - 14, hy - 24), (hx, hy - 8),
      (hx + 14, hy - 24), (hx + 30, hy - 2)], (232, 110, 110), INK, 4)
# bow at side
poly([(548, 640), (612, 606), (614, 676)], (238, 190, 96), INK, 5)
poly([(548, 640), (606, 700), (560, 716)], (238, 190, 96), INK, 5)
ell((532, 624, 568, 660), (214, 120, 92), INK, 5)

# left wing resting against the apron, teardrop-shaped
poly([(252, 576), (196, 640), (178, 736), (214, 810), (262, 776),
      (288, 668)], (146, 100, 70), INK, 7)
for i in range(3):
    line([(222 + i * 20, 684), (216 + i * 20, 764)], (116, 78, 52), 5)

# ---------- big mug (foreground) ----------
# handle ring behind body of mug (mug body covers its left half)
d.ellipse(box(826, 696, 968, 880), outline=(196, 84, 72), width=int(36 * S))
d.arc(box(808, 678, 986, 898), -78, 78, fill=INK, width=int(4 * S))
d.arc(box(844, 714, 950, 862), -78, 78, fill=INK, width=int(4 * S))
# mug body (top edge low, so the coffee surface reads almost top-down)
poly([(512, 716), (880, 716), (852, 924), (540, 924)], (214, 96, 80), INK, 8)
poly([(512, 716), (880, 716), (874, 776), (518, 776)], (196, 84, 72))
# stripes + dots on mug
for i, x in enumerate(range(580, 850, 54)):
    ell((x, 806 + (i % 2) * 34, x + 22, 828 + (i % 2) * 34), CREAM)
# coffee surface, tall ellipse so the latte art can actually read
ell((500, 606, 892, 762), (104, 62, 40), INK, 8)
ell((526, 622, 866, 746), (128, 80, 50))

# THE crooked heart: parametric heart, left lobe ballooned, right lobe
# shrivelled, whole thing tipped over and squashed to the coffee's ellipse
heart = []
for i in range(140):
    t = i / 140 * 2 * math.pi
    hx = 16 * math.sin(t) ** 3
    hy = (13 * math.cos(t) - 5 * math.cos(2 * t)
          - 2 * math.cos(3 * t) - math.cos(4 * t))
    hx *= 1.28 if hx < 0 else 0.72          # hilariously lopsided lobes
    hx += max(0.0, -hy) * 0.18              # tail flops sideways
    ang = math.radians(14)                  # tipped, not upright
    rx = hx * math.cos(ang) - hy * math.sin(ang)
    ry = hx * math.sin(ang) + hy * math.cos(ang)
    heart.append((684 + rx * 6.4, 682 - ry * 4.25))
poly(heart, (255, 240, 214), (166, 116, 74), 5)
# inner foam swirl echoing the heart, reinforcing the shape
swirl = [(684 + (x - 684) * 0.62, 682 + (y - 682) * 0.62) for x, y in heart]
line(swirl + [swirl[0]], (232, 204, 164), 5)
# foam drips / splodge escaping the heart
ell((538, 700, 576, 720), (255, 240, 214))
ell((798, 652, 832, 672), (255, 240, 214))
ell((636, 730, 670, 746), (255, 240, 214))


# ---------- milk pitcher + pouring wing ----------
# tapered wing reaching from the body to grip the pitcher
poly([(560, 606), (648, 516), (744, 488), (764, 532), (682, 584),
      (600, 644)], (146, 100, 70), INK, 7)
for i in range(3):
    line([(676 + i * 26, 532 - i * 12), (702 + i * 24, 564 - i * 10)],
         (116, 78, 52), 5)
# pitcher drawn upright on its own layer, then tipped toward the mug
jug = Image.new("RGBA", (420 * S, 420 * S), (0, 0, 0, 0))
j = ImageDraw.Draw(jug)
j.ellipse([286 * S, 96 * S, 404 * S, 252 * S], outline=(150, 164, 174),
          width=int(22 * S))                                   # handle
j.polygon([(96 * S, 84 * S), (300 * S, 84 * S), (322 * S, 300 * S),
           (286 * S, 348 * S), (120 * S, 348 * S), (84 * S, 300 * S)],
          fill=(196, 208, 216), outline=INK, width=int(8 * S))
j.polygon([(100 * S, 76 * S), (30 * S, 138 * S), (96 * S, 186 * S)],
          fill=(196, 208, 216), outline=INK, width=int(7 * S))  # spout
j.ellipse([92 * S, 58 * S, 304 * S, 112 * S], fill=(255, 250, 240),
          outline=INK, width=int(6 * S))                       # milk surface
j.polygon([(128 * S, 130 * S), (176 * S, 130 * S), (188 * S, 320 * S),
           (140 * S, 320 * S)], fill=(226, 236, 242))           # shine
jug = jug.rotate(32, resample=Image.BICUBIC, center=(210 * S, 210 * S))
img.paste(jug, (596 * S, 268 * S), jug)
d = ImageDraw.Draw(img, "RGBA")
# milk stream from spout to coffee, wobbly with effort
stream = [(640, 508), (656, 552), (648, 596), (676, 632), (692, 664)]
line(stream, (255, 250, 240), 14)
line(stream, (240, 228, 204), 4)
ell((668, 654, 718, 676), (255, 250, 240))
# effort droplets + motion ticks
for x, y in [(614, 556), (700, 576), (630, 620)]:
    ell((x - 8, y - 12, x + 8, y + 12), (255, 250, 240), INK, 3)
for pts in [[(946, 392), (976, 368)], [(966, 448), (1000, 440)],
            [(930, 340), (948, 306)]]:
    line(pts, INK, 7)
# steam curls rising off the coffee, left of the stream
for x0 in (548, 612):
    pts = [(x0 + 18 * math.sin(t / 8), 606 - t * 4.0) for t in range(0, 26, 3)]
    line(pts, (196, 162, 136, 200), 9)

# scattered coffee beans on counter
for x, y, a in [(120, 902, 0.4), (196, 946, -0.5), (300, 916, 0.9),
                (940, 952, 0.3)]:
    ell((x - 26, y - 17, x + 26, y + 17), (104, 62, 40), INK, 4)
    line([(x - 20 * math.cos(a), y - 20 * math.sin(a)),
          (x + 20 * math.cos(a), y + 20 * math.sin(a))], (70, 40, 26), 5)

# warm vignette corners
for r in range(90, 0, -6):
    d.ellipse(box(-r * 6, -r * 6, 1024 + r * 6, 1024 + r * 6),
              outline=(120, 70, 40, 10), width=int(6 * S))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png", out.size)
