#!/usr/bin/env python3
"""Dev-only artwork generator (Pillow). The shipped entrypoint is main.py,
which is stdlib-only and copies the committed artwork.png to /output.
Scene: a focused Shiba barista pouring a milk stream into a big cup;
the latte art is a tiny self-portrait of the Shiba, winking back."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample
W = 1024 * S
img = Image.new("RGB", (W, W), (246, 226, 196))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]
def ell(x0, y0, x1, y1, fill, outline=None, w=1):
    d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline, width=int(sc(w)))
def poly(p, fill, outline=None, w=1):
    d.polygon(pts(p), fill=fill)
    if outline: d.line(pts(p + [p[0]]), fill=outline, width=int(sc(w)), joint="curve")
def line(p, fill, w=4):
    d.line(pts(p), fill=fill, width=int(sc(w)), joint="curve")
def rrect(x0, y0, x1, y1, r, fill, outline=None, w=1):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=int(sc(w)))
def arc(x0, y0, x1, y1, a0, a1, fill, w=4):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=int(sc(w)))
def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return out
def heart(cx, cy, s, fill):
    p = []
    for i in range(41):
        t = i / 40 * 2 * math.pi
        x = 16 * math.sin(t)**3
        y = 13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t)
        p.append((cx + x*s/16, cy - y*s/16))
    poly(p, fill)

INK = (74, 44, 28)
# ---- wall: warm gradient + teal tile band ----
for y in range(1024):
    t = y / 1024
    c = tuple(int(a + (b - a) * t) for a, b in zip((250, 232, 203), (240, 205, 164)))
    d.line([(0, sc(y)), (W, sc(y))], fill=c, width=S)
for x in range(0, 1024, 64):  # subtle tile grout upper-right area
    line([(x, 0), (x, 300)], (233, 205, 168, 90), 2)
for y in range(0, 320, 64):
    line([(0, y), (1024, y)], (233, 205, 168, 90), 2)

# arched window left with morning light
rrect(38, 70, 300, 470, 120, (255, 243, 214), INK, 6)
rrect(58, 90, 280, 450, 100, (173, 216, 222))
ell(180, 120, 262, 202, (255, 205, 92))                    # sun
poly([(66, 442), (66, 345), (150, 288), (238, 356), (272, 334), (272, 442)], (120, 178, 160))
line([(169, 92), (169, 448)], INK, 6); line([(60, 270), (278, 270)], INK, 6)
d.rounded_rectangle(box(38, 70, 300, 470), radius=sc(120), outline=(255, 243, 214), width=int(sc(20)))
d.rounded_rectangle(box(38, 70, 300, 470), radius=sc(120), outline=INK, width=int(sc(6)))
for i in range(5):  # light rays
    line([(300, 150 + i*70), (430, 210 + i*70)], (255, 230, 170, 70), 16)

# shelf right with jars & cups
for sy in (150, 262):
    rrect(700, sy, 990, sy + 16, 6, (140, 92, 58), INK, 4)
for i, (jx, col) in enumerate([(720, (196, 90, 60)), (795, (90, 140, 140)), (870, (222, 168, 80))]):
    rrect(jx, 82, jx + 58, 150, 10, col, INK, 4)
    rrect(jx + 6, 70, jx + 52, 86, 6, (110, 70, 44), INK, 3)
    ell(jx + 14, 104, jx + 44, 134, (255, 240, 214))
for i, cx in enumerate((735, 815, 895)):
    poly([(cx, 222), (cx + 56, 222), (cx + 48, 262), (cx + 8, 262)],
         [(240, 240, 235), (205, 90, 70), (90, 150, 150)][i], INK, 4)
    arc(cx + 44, 228, cx + 74, 254, -80, 80, INK, 5)

# hanging lamps
for lx in (430, 640):
    line([(lx, 0), (lx, 78)], INK, 5)
    poly([(lx - 52, 128), (lx + 52, 128), (lx + 24, 76), (lx - 24, 76)], (52, 110, 112), INK, 5)
    ell(lx - 18, 122, lx + 18, 152, (255, 214, 110))
    ell(lx - 70, 110, lx + 70, 210, (255, 220, 140, 46))

# (menu board removed: it read as a second hat)

# ---- counter ----
poly([(0, 792), (1024, 792), (1024, 1024), (0, 1024)], (146, 94, 58))
poly([(0, 792), (1024, 792), (1024, 838), (0, 838)], (176, 118, 72))
line([(0, 792), (1024, 792)], INK, 6)
for x in range(40, 1024, 150):
    line([(x, 850), (x - 30, 1024)], (124, 78, 46, 160), 5)
ell(60, 880, 960, 1010, (0, 0, 0, 36))  # soft floor shadow band

# ================= SHIBA =================
# tail curl behind, right side
# tail hidden behind the counter in this framing
# body: cream shirt
poly([(300, 800), (315, 600), (380, 520), (500, 520), (565, 600), (580, 800)],
     (250, 242, 226), INK, 6)
# apron teal with straps, pocket, paw badge
poly([(345, 800), (360, 610), (520, 610), (535, 800)], (46, 122, 124), INK, 6)
line([(372, 612), (398, 540)], (46, 122, 124), 22); line([(508, 612), (482, 540)], (46, 122, 124), 22)
line([(360, 660), (520, 660)], (36, 98, 100), 6)
rrect(392, 712, 488, 786, 12, (38, 106, 108), (240, 230, 205), 4)
ell(425, 728, 455, 758, (255, 240, 214))  # paw badge on pocket
for dx, dy in [(-16, -8), (0, -14), (16, -8)]:
    ell(440 + dx - 7, 730 + dy - 7, 440 + dx + 7, 730 + dy + 7, (255, 240, 214))
# red neckerchief
poly([(392, 528), (488, 528), (440, 592)], (198, 70, 58), INK, 5)
ell(426, 522, 454, 550, (170, 52, 44), INK, 4)

# ears (behind head)
poly([(292, 330), (268, 168), (392, 238)], (214, 128, 62), INK, 6)
poly([(588, 330), (612, 168), (488, 238)], (214, 128, 62), INK, 6)
poly([(300, 300), (292, 208), (362, 252)], (244, 178, 140))
poly([(580, 300), (588, 208), (518, 252)], (244, 178, 140))
# head
ell(258, 218, 622, 562, (226, 144, 70), INK, 7)
# cream cheeks / muzzle mask (classic shiba urajiro)
ell(300, 360, 580, 562, (252, 240, 220))
ell(258, 300, 400, 500, (252, 240, 220))
ell(480, 300, 622, 500, (252, 240, 220))
ell(330, 400, 550, 562, (252, 240, 220))
# forehead blaze
poly([(408, 232), (472, 232), (458, 330), (422, 330)], (252, 240, 220))
# barista cap, tilted with concentration
poly([(322, 262), (352, 214), (528, 214), (558, 262)], (52, 110, 112), INK, 6)
rrect(300, 250, 580, 284, 16, (40, 92, 94), INK, 5)
ell(426, 200, 454, 224, (198, 70, 58), INK, 4)  # cap button
heart(440, 244, 13, (255, 240, 214))
# brows: raised, focused
line(bez((330, 356), (362, 338), (396, 338), (420, 354)), INK, 9)
line(bez((462, 354), (486, 338), (520, 338), (552, 356)), INK, 9)
# eyes looking down-right at the pour
for ex in (376, 506):
    ell(ex - 30, 368, ex + 30, 424, (255, 255, 255), INK, 5)
    ell(ex - 2, 390, ex + 30, 424, (52, 32, 22))
    ell(ex + 8, 394, ex + 20, 406, (255, 255, 255))
# nose + mouth + tongue tip of concentration
ell(414, 452, 466, 492, (52, 32, 26), INK, 4)
ell(424, 458, 444, 470, (255, 255, 255, 170))
line(bez((440, 492), (440, 510), (418, 520), (398, 512)), INK, 7)
line(bez((440, 492), (442, 510), (464, 520), (484, 512)), INK, 7)
poly([(472, 508), (506, 500), (512, 534), (484, 544), (470, 528)], (240, 130, 140), INK, 5)
line([(490, 508), (492, 534)], (205, 95, 108), 5)
# blush + sweat drop of effort
ell(306, 440, 366, 476, (244, 160, 130, 150)); ell(514, 440, 574, 476, (244, 160, 130, 150))
poly(bez((614,322),(636,356),(634,384),(614,388))+bez((614,388),(594,384),(592,356),(614,322)), (140,205,235), INK, 4)

# left arm resting on counter, paw flat (capsule of circles: no joint spikes)
def capsule(p, fill, w):
    for x, y in p[::2]:
        ell(x - w/2, y - w/2, x + w/2, y + w/2, fill)
capsule(bez((330, 620), (268, 690), (238, 740), (232, 792)), INK, 68)
capsule(bez((330, 620), (268, 690), (238, 740), (232, 792)), (226, 144, 70), 54)
ell(186, 762, 292, 822, (252, 240, 220), INK, 6)
for tx in (214, 240, 266):
    line([(tx, 786), (tx, 808)], INK, 5)

# right arm reaching up-right holding pitcher
capsule(bez((548, 616), (612, 596), (648, 562), (664, 534)), INK, 68)
capsule(bez((548, 616), (612, 596), (648, 562), (664, 534)), (226, 144, 70), 54)
capsule(bez((540, 612), (578, 602), (600, 588), (612, 572)), (250, 242, 226), 58)  # shirt sleeve

# ================= PITCHER + STREAM =================
# tilted stainless milk pitcher, spout at ~(742, 512)
poly([(660, 470), (748, 512), (724, 628), (648, 612), (636, 520)],
     (196, 206, 214), INK, 6)
poly([(660, 470), (700, 488), (688, 616), (648, 612), (636, 520)], (226, 234, 240))
poly([(700, 488), (748, 512), (724, 628), (688, 616)], (160, 174, 186))
ell(648, 452, 752, 500, (240, 246, 250), INK, 6)       # rim
ell(662, 460, 738, 492, (255, 252, 244))               # milk surface
arc(596, 486, 676, 590, 95, 275, INK, 16)              # handle
arc(596, 486, 676, 590, 95, 275, (170, 184, 196), 8)
poly([(724, 466), (772, 500), (742, 522), (716, 500)], (196, 206, 214), INK, 5)  # spout
# paw gripping handle
ell(606, 506, 678, 566, (252, 240, 220), INK, 6)
for tx in (626, 646):
    line([(tx, 520), (tx, 546)], INK, 5)
# milk stream: graceful curve from spout to cup centre
stream = bez((766, 504), (790, 580), (760, 660), (728, 722))
line(stream, (255, 252, 244), 13)
line(stream, (255, 255, 255), 6)
for sx, sy, sr in [(762, 596, 7), (744, 664, 6), (730, 706, 5)]:
    ell(sx - sr, sy - sr, sx + sr, sy + sr, (255, 255, 255))

# ================= BIG CUP foreground =================
ell(548, 872, 928, 936, (0, 0, 0, 60))                 # shadow
ell(540, 856, 936, 928, (250, 246, 238), INK, 6)       # saucer
ell(596, 872, 880, 918, (228, 218, 200))
arc(856, 742, 972, 862, -75, 75, INK, 30)              # handle
arc(856, 742, 972, 862, -75, 75, (198, 70, 58), 18)
poly([(566, 716), (910, 716), (876, 884), (600, 884)], (214, 84, 66), INK, 7)
poly([(566, 716), (650, 716), (640, 884), (600, 884)], (232, 110, 88))
# cup band with paw print
poly([(578, 800), (898, 800), (890, 844), (586, 844)], (250, 240, 220))
ell(716, 808, 760, 838, (198, 70, 58))
for dx in (-30, -10, 10, 30):
    ell(738 + dx - 8, 800, 738 + dx + 8, 818, (198, 70, 58))
# coffee surface
ell(566, 668, 910, 764, (122, 72, 40), INK, 7)
ell(586, 680, 890, 752, (146, 90, 50))
# latte art: rosetta leaves around a tiny winking shiba self-portrait
for i in range(7):
    a = math.radians(200 + i * 23)
    lx, ly = 738 + 104 * math.cos(a), 716 + 26 * math.sin(a)
    ell(lx - 17, ly - 7, lx + 17, ly + 7, (250, 232, 200, 235))
for i in range(7):
    a = math.radians(-20 - i * 23)
    lx, ly = 738 + 104 * math.cos(a), 716 + 26 * math.sin(a)
    ell(lx - 17, ly - 7, lx + 17, ly + 7, (250, 232, 200, 235))
# mini shiba face in foam
poly([(694, 700), (688, 672), (716, 686)], (255, 246, 226))
poly([(782, 700), (788, 672), (760, 686)], (255, 246, 226))
ell(690, 684, 786, 750, (255, 246, 226))
ell(706, 712, 770, 750, (240, 214, 178))
arc(706, 700, 736, 724, 15, 165, (122, 72, 40), 6)     # happy closed eye
ell(748, 706, 762, 720, (122, 72, 40))                 # wink dot eye
ell(730, 724, 748, 736, (122, 72, 40))                 # nose
arc(724, 730, 754, 748, 10, 170, (122, 72, 40), 5)     # smile
heart(738, 664, 13, (255, 246, 226))
# steam hearts rising
for hx, hy, hs, al in [(660, 620, 20, 200), (806, 600, 26, 170), (724, 548, 16, 140)]:
    heart(hx, hy, hs, (255, 252, 246, al))

# croissant plate left on counter
ell(52, 842, 300, 902, (250, 246, 238), INK, 5)
for i, (cx, cy, r) in enumerate([(110, 848, 34), (152, 836, 42), (198, 836, 42), (238, 848, 34)]):
    ell(cx - r, cy - r * 0.72, cx + r, cy + r * 0.72, (216, 150, 76), INK, 5)
    arc(cx - r * 0.6, cy - r * 0.5, cx + r * 0.6, cy + r * 0.5, 200, 340, (176, 112, 52), 5)
# scattered coffee beans
for bx, by, ang in [(420, 900, 20), (478, 936, -30), (380, 952, 50), (940, 952, 15), (120, 958, -20)]:
    ell(bx - 22, by - 14, bx + 22, by + 14, (96, 58, 34), INK, 4)
    line(bez((bx - 16, by), (bx - 4, by - 8), (bx + 4, by + 8), (bx + 16, by)), (60, 36, 22), 5)
# sparkle accents
for sx, sy in [(618, 430), (838, 470), (150, 540)]:
    poly([(sx, sy - 22), (sx + 6, sy - 6), (sx + 22, sy), (sx + 6, sy + 6),
          (sx, sy + 22), (sx - 6, sy + 6), (sx - 22, sy), (sx - 6, sy - 6)],
         (255, 205, 92), INK, 3)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("artwork.png", optimize=True)
print("artwork.png written")
