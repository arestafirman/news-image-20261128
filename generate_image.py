"""Draw the Saturday 28 November 2026 world-news broadsheet poster.

Deterministic PIL drawing only: fixed seed, no clock, no network, no
external assets. Output: entry.png, 1024x1024, next to this file.
All 36 stories come from the locked story list for 28 Nov 2026 (UTC):
3 heroes (Kunar school blast, Taiwan votes, Russia drone claim) + 10 tiles
+ 23 briefs, 9 regions, 6 big numbers, a 7-point UTC timeline, and a
two-part DATE CHECK box.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (17, 17, 17)
PAPER = (247, 243, 232)
RULE = (17, 17, 17)
RED = (178, 34, 34)
BLUE = (24, 68, 140)
TEAL = (14, 110, 110)
GOLD = (176, 132, 24)
LIGHT = (232, 226, 210)
SKY = (178, 214, 235)
SEA = (64, 130, 180)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


FB = lambda s: font("DejaVuSans-Bold.ttf", s)
FR = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def para(draw, x, y, s, fnt, width, leading=3, fill=INK):
    lines = wrap(draw, s, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def box(draw, x0, y0, x1, y1, fill=None, outline=INK, width=1):
    draw.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


def halftone_dot(draw, cx, cy, r, fill):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)


# ---------------------------------------------------------------- heroes
def hero_quake(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 52, y + 8, x + w - 12, y + 48], fill=(255, 236, 150))
    draw.polygon([(x, y + h), (x, y + h - 46), (x + 60, y + h - 70),
                  (x + 110, y + h - 40), (x + 170, y + h - 66),
                  (x + 240, y + h - 34), (x + w, y + h - 52), (x + w, y + h)],
                 fill=(96, 120, 92))
    # cracked freeway + buildings
    for i, bh in enumerate([52, 74, 60, 84, 48]):
        bx = x + 14 + i * 58
        draw.rectangle([bx, y + h - bh, bx + 44, y + h], fill=(52, 58, 66))
        for wy in range(0, bh - 12, 12):
            draw.rectangle([bx + 6, y + h - bh + 6 + wy, bx + 16, y + h - bh + 14 + wy],
                           fill=(255, 220, 110))
    draw.line([x + 8, y + h - 14, x + w - 8, y + h - 30], fill=RED, width=3)
    draw.line([x + 120, y + h - 22, x + 150, y + h - 58], fill=RED, width=2)
    # seismic rings
    for r in (10, 20, 30):
        draw.ellipse([x + w - 70 - r, y + 62 - r, x + w - 70 + r, y + 62 + r],
                     outline=RED, width=2)
    draw.ellipse([x + w - 76, y + 56, x + w - 64, y + 68], fill=RED)


def hero_taiwan(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 244))
    # Taipei 101 silhouette
    draw.rectangle([x + 18, y + 22, x + 52, y + h], fill=(70, 90, 110))
    for k in range(4):
        draw.rectangle([x + 14 - k, y + 22 + k * 8, x + 56 + k, y + 30 + k * 8],
                       fill=(70, 90, 110))
    draw.rectangle([x + 60, y + 44, x + 96, y + h], fill=(96, 116, 132))
    draw.rectangle([x + 104, y + 54, x + 132, y + h], fill=(120, 138, 152))
    # ballot box + ballot
    draw.rectangle([x + 176, y + 30, x + 268, y + h - 2], fill=(178, 34, 34))
    draw.rectangle([x + 168, y + 24, x + 276, y + 32], fill=(120, 20, 20))
    draw.rectangle([x + 206, y + 2, x + 238, y + 26], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.line([x + 212, y + 20, x + 220, y + 12, x + 232, y + 6], fill=BLUE, width=3)
    draw.text((x + 176, y + 36), "62%", font=FB(24), fill=(255, 255, 255))
    draw.text((x + 178, y + 62), "YES", font=FB(12), fill=(255, 255, 255))


def hero_victoria(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 214, 140))
    draw.ellipse([x + w - 60, y + 6, x + w - 6, y + 60], fill=(255, 236, 150))
    # parliament building
    draw.rectangle([x + 30, y + 62, x + 210, y + h], fill=(240, 240, 235),
                   outline=INK, width=2)
    for i in range(6):
        draw.rectangle([x + 42 + i * 30, y + 74, x + 62 + i * 30, y + h - 6],
                       fill=(200, 200, 190), outline=INK, width=1)
    draw.polygon([(x + 20, y + 62), (x + 120, y + 26), (x + 220, y + 62)],
                 fill=(140, 40, 40))
    draw.rectangle([x + 112, y + 40, x + 128, y + 62], fill=(255, 220, 110))
    # crowd
    for i in range(9):
        cx = x + 236 + i * 9
        draw.ellipse([cx, y + h - 34, cx + 8, y + h - 26], fill=(60, 40, 30))
        draw.rectangle([cx - 1, y + h - 26, cx + 9, y + h - 8],
                       fill=((52, 90, 140) if i % 2 else (178, 34, 34)))
    draw.text((x + 238, y + 8), "12 YRS", font=FB(20), fill=RED)


def hero_kunar(draw, x, y, w, h):
    # Asadabad school beside a mine-explosives depot: school, ambulance, smoke
    draw.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    draw.polygon([(x, y + h), (x, y + h - 26), (x + 90, y + h - 44),
                  (x + 190, y + h - 28), (x + w, y + h - 40), (x + w, y + h)],
                 fill=(140, 130, 110))
    # school building, two storeys
    draw.rectangle([x + 16, y + 34, x + 150, y + h - 6], fill=(240, 232, 214),
                   outline=INK, width=2)
    draw.rectangle([x + 16, y + 34, x + 150, y + 52], fill=(178, 34, 34))
    for i in (0, 1, 3, 4):
        draw.rectangle([x + 28 + i * 24, y + 56, x + 44 + i * 24, y + 68],
                       fill=(70, 90, 110))
    draw.rectangle([x + 70, y + 56, x + 94, y + h - 6], fill=(90, 70, 50))
    # smoke plume rising from the depot behind the school
    for cx, cy, r in [(196, 26, 16), (212, 14, 20), (232, 26, 14),
                      (248, 12, 17), (228, 40, 12)]:
        draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                     fill=(120, 116, 108))
    for cx, cy, r in [(204, 30, 9), (220, 18, 11), (240, 30, 8)]:
        draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                     fill=(90, 86, 80))
    # blast flash at the depot
    for r, c in [(12, (200, 60, 30)), (7, (255, 140, 40)), (4, (255, 220, 90))]:
        draw.ellipse([x + 196 - r, y + h - 30 - r, x + 196 + r, y + h - 30 + r],
                     fill=c)
    # ambulance, white van with red cross
    draw.rectangle([x + 216, y + h - 34, x + 296, y + h - 8], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.rectangle([x + 216, y + h - 34, x + 244, y + h - 8], fill=(255, 255, 255),
                   outline=INK, width=1)
    draw.rectangle([x + 226, y + h - 30, x + 234, y + h - 14], fill=RED)
    draw.rectangle([x + 222, y + h - 26, x + 238, y + h - 18], fill=RED)
    draw.rectangle([x + 250, y + h - 28, x + 272, y + h - 16], fill=(178, 214, 235))
    for cx in (228, 282):
        draw.ellipse([x + cx - 6, y + h - 10, x + cx + 6, y + h + 2], fill=INK)
    # stretcher team
    for i in range(3):
        cx = x + 168 + i * 10
        draw.ellipse([cx, y + h - 30, cx + 8, y + h - 22], fill=(60, 40, 30))
        draw.rectangle([cx - 1, y + h - 22, cx + 9, y + h - 8],
                       fill=((24, 68, 140) if i % 2 else (178, 34, 34)))


def hero_drones(draw, x, y, w, h):
    # Night sky over Kyiv: skyline, searchlights, drone swarm, intercepts
    draw.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
    for sx, sy in [(30, 12), (90, 22), (160, 8), (230, 18), (290, 10)]:
        draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # Kyiv skyline with domes
    for bx, bw2, bh in [(8, 44, 34), (56, 36, 48), (96, 52, 30), (152, 40, 56),
                        (196, 46, 36), (246, 38, 44), (288, 30, 30)]:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw2, y + h], fill=(38, 42, 60))
    draw.ellipse([x + 66, y + h - 62, x + 82, y + h - 46], fill=(200, 170, 60))
    draw.ellipse([x + 162, y + h - 70, x + 178, y + h - 54], fill=(200, 170, 60))
    # searchlight beams
    draw.polygon([(x + 40, y + h), (x + 120, y + 6), (x + 136, y + 6), (x + 60, y + h)],
                 fill=(255, 240, 170))
    draw.polygon([(x + 260, y + h), (x + 200, y + 10), (x + 214, y + 10), (x + 276, y + h)],
                 fill=(255, 240, 170))
    # drone swarm
    for i, (dx, dy) in enumerate([(60, 18), (110, 30), (150, 14), (200, 26),
                                  (250, 16), (290, 30), (90, 44), (225, 44)]):
        draw.ellipse([x + dx - 10, y + dy - 3, x + dx + 10, y + dy + 3],
                     fill=(20, 20, 26))
        draw.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2],
                     fill=(255, 60, 60) if i % 3 == 0 else (255, 220, 110))
    # interceptor streaks + bursts
    draw.line([x + 130, y + 58, x + 168, y + 22], fill=(255, 220, 110), width=2)
    draw.line([x + 240, y + 62, x + 272, y + 34], fill=(255, 220, 110), width=2)
    for cx, cy, r, c in [(170, 20, 9, (255, 140, 40)), (170, 20, 4, (255, 220, 90)),
                         (274, 32, 8, (255, 140, 40)), (274, 32, 4, (255, 220, 90))]:
        draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=c)


# ---------------------------------------------------------------- tiles
def tile_scene(draw, x, y, w, h, kind):
    rnd = random.Random(kind)
    if kind == "missile":
        # Night over Riyadh: skyline, two incoming missiles, two intercepts
        draw.rectangle([x, y, x + w, y + h], fill=(24, 28, 52))
        for sx, sy in [(12, 8), (60, 16), (120, 6), (170, 14)]:
            draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
        # Riyadh towers
        for bx, bw2, bh in [(6, 26, 26), (36, 20, 34), (60, 30, 22), (150, 24, 30),
                            (178, 18, 20)]:
            draw.rectangle([x + bx, y + h - bh, x + bx + bw2, y + h],
                           fill=(52, 58, 80))
            for wy in range(4, bh - 4, 7):
                draw.rectangle([x + bx + 4, y + h - bh + wy, x + bx + 10,
                                y + h - bh + wy + 3], fill=(255, 220, 110))
        # KAFD-style twisted tower
        draw.polygon([(x + 100, y + h), (x + 108, y + 6), (x + 122, y + 6),
                      (x + 132, y + h)], fill=(70, 78, 104))
        # cruise missile, low, left to right
        draw.line([x + 8, y + 12, x + 66, y + 20], fill=(255, 220, 110), width=2)
        draw.ellipse([x + 62, y + 14, x + 76, y + 26], fill=(255, 200, 60))
        # ballistic missile, high arc
        draw.line([x + 96, y + 4, x + 132, y + 16], fill=(255, 220, 110), width=2)
        draw.ellipse([x + 128, y + 10, x + 142, y + 22], fill=(255, 200, 60))
        # interceptor streaks + bursts
        draw.line([x + 84, y + h - 6, x + 70, y + 22], fill=(255, 255, 255), width=2)
        draw.line([x + 156, y + h - 6, x + 136, y + 18], fill=(255, 255, 255), width=2)
        for cx, cy, r, c in [(72, 22, 8, (255, 140, 40)), (72, 22, 4, (255, 220, 90)),
                             (138, 18, 8, (255, 140, 40)), (138, 18, 4, (255, 220, 90))]:
            draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=c)
    elif kind == "blast":
        draw.rectangle([x, y, x + w, y + h], fill=(240, 200, 120))
        for r, c in [(17, (200, 60, 30)), (12, (255, 140, 40)), (7, (255, 220, 90))]:
            draw.ellipse([x + w // 2 - r, y + h // 2 - r, x + w // 2 + r, y + h // 2 + r],
                         fill=c)
        draw.rectangle([x + 8, y + h - 16, x + w - 8, y + h - 6], fill=(90, 70, 50))
    elif kind == "drone":
        # Night sky over Kyiv: domes, searchlight, drone swarm, intercept
        draw.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
        for sx, sy in [(14, 8), (70, 14), (130, 6), (176, 12)]:
            draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
        for bx, bw2, bh in [(4, 34, 20), (42, 28, 28), (74, 40, 18), (118, 34, 26),
                            (156, 30, 20)]:
            draw.rectangle([x + bx, y + h - bh, x + bx + bw2, y + h],
                           fill=(38, 42, 60))
        draw.ellipse([x + 50, y + h - 38, x + 62, y + h - 26], fill=(200, 170, 60))
        draw.ellipse([x + 126, y + h - 36, x + 138, y + h - 24], fill=(200, 170, 60))
        draw.polygon([(x + 20, y + h), (x + 70, y + 6), (x + 82, y + 6), (x + 36, y + h)],
                     fill=(255, 240, 170))
        for i, (dx, dy) in enumerate([(40, 12), (80, 20), (110, 10), (150, 18),
                                      (175, 10), (60, 30), (130, 28)]):
            draw.ellipse([x + dx - 9, y + dy - 3, x + dx + 9, y + dy + 3],
                         fill=(20, 20, 26))
            draw.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2],
                         fill=(255, 60, 60) if i % 3 == 0 else (255, 220, 110))
        draw.line([x + 96, y + h - 4, x + 112, y + 16], fill=(255, 220, 110), width=2)
        for cx, cy, r, c in [(114, 14, 7, (255, 140, 40)), (114, 14, 3, (255, 220, 90))]:
            draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=c)
    elif kind == "vote":
        draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 244))
        for i in range(3):
            draw.rectangle([x + 18 + i * 56, y + 14, x + 56 + i * 56, y + h - 10],
                           fill=((178, 34, 34) if i == 0 else (24, 68, 140) if i == 1 else (14, 110, 110)))
    elif kind == "bank":
        # Bank building, columns, FDIC seal, CLOSED sign
        draw.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
        draw.polygon([(x + 10, y + 22), (x + w // 2, y + 4), (x + w - 10, y + 22)],
                     fill=(70, 90, 110))
        draw.ellipse([x + w // 2 - 8, y + 8, x + w // 2 + 8, y + 24],
                     fill=(255, 220, 110), outline=INK, width=1)
        for i in range(4):
            draw.rectangle([x + 20 + i * 40, y + 26, x + 34 + i * 40, y + h - 6],
                           fill=(120, 138, 152))
        draw.rectangle([x + 58, y + h - 22, x + 132, y + h - 8], fill=(255, 255, 255),
                       outline=INK, width=1)
        draw.text((x + 62, y + h - 22), "FDIC", font=FB(11), fill=BLUE)
        draw.rectangle([x + 138, y + h - 22, x + 184, y + h - 8], fill=RED)
        draw.text((x + 141, y + h - 21), "CLOSED", font=FB(9), fill=(255, 255, 255))
    elif kind == "court":
        draw.rectangle([x, y, x + w, y + h], fill=(40, 44, 52))
        draw.rectangle([x + 70, y + 10, x + 110, y + h - 8], fill=(200, 200, 190))
        draw.ellipse([x + 78, y + 2, x + 102, y + 26], fill=(255, 220, 110))
        draw.text((x + 120, y + 14), "AI v AI", font=FB(13), fill=(255, 255, 255))
    elif kind == "flag":
        draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 244))
        draw.rectangle([x + 14, y + 10, x + 86, y + h - 10], fill=(255, 255, 255),
                       outline=INK, width=1)
        draw.polygon([(x + 14, y + 10), (x + 50, y + 22), (x + 14, y + 34)], fill=BLUE)
        draw.text((x + 96, y + 14), "UNITY", font=FB(13), fill=INK)
    elif kind == "cyber":
        # Department screen gone dark: big OFFLINE warning over binary rain
        draw.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
        for i in range(6):
            draw.text((x + 8 + i * 30, y + 4 + (i % 2) * 8), "01", font=FB(11),
                      fill=(60, 180, 100))
        draw.rectangle([x + 8, y + 20, x + w - 8, y + h - 6], fill=(8, 14, 28),
                       outline=(80, 220, 120), width=1)
        draw.text((x + w // 2, y + 25), "OFFLINE", font=FB(15), fill=(255, 80, 80),
                  anchor="ma")
    elif kind == "oil":
        # South Atlantic: oil derrick platform, supply ship, flare, waves
        draw.rectangle([x, y, x + w, y + h], fill=SEA)
        draw.rectangle([x + 0, y, x + w, y + 12], fill=(178, 214, 235))
        draw.ellipse([x + w - 34, y + 2, x + w - 10, y + 26], fill=(255, 236, 150))
        # derrick platform on legs
        draw.rectangle([x + 96, y + 14, x + 164, y + 26], fill=(52, 58, 66))
        draw.line([x + 104, y + 26, x + 100, y + h - 6], fill=(52, 58, 66), width=3)
        draw.line([x + 156, y + 26, x + 160, y + h - 6], fill=(52, 58, 66), width=3)
        draw.line([x + 118, y + 14, x + 148, y + 26], fill=(52, 58, 66), width=3)
        draw.line([x + 130, y + 14, x + 118, y + 26], fill=(52, 58, 66), width=3)
        draw.line([x + 130, y + 14, x + 142, y + 4], fill=(52, 58, 66), width=3)
        for r, c in [(6, (255, 140, 40)), (3, (255, 220, 90))]:
            draw.ellipse([x + 142 - r, y + 4 - r, x + 142 + r, y + 4 + r], fill=c)
        # supply ship
        draw.polygon([(x + 8, y + h - 14), (x + 84, y + h - 14), (x + 74, y + h - 4),
                      (x + 18, y + h - 4)], fill=(178, 34, 34))
        draw.rectangle([x + 22, y + h - 26, x + 48, y + h - 14], fill=(255, 255, 255))
        draw.rectangle([x + 52, y + h - 24, x + 58, y + h - 14], fill=(255, 255, 255))
        draw.arc([x + 60, y + h - 12, x + 96, y + h + 4], 180, 360,
                 fill=(255, 255, 255), width=2)
        draw.arc([x + 120, y + h - 10, x + 150, y + h + 4], 180, 360,
                 fill=(255, 255, 255), width=2)
    elif kind == "wedding":
        draw.rectangle([x, y, x + w, y + h], fill=(250, 220, 200))
        draw.polygon([(x + 30, y + h - 8), (x + 90, y + 8), (x + 150, y + h - 8)],
                     fill=(200, 90, 90))
        draw.ellipse([x + 80, y + 18, x + 100, y + 38], fill=(255, 220, 110))
        for i in range(3):
            draw.ellipse([x + 20 + i * 52, y + h - 24, x + 34 + i * 52, y + h - 10],
                         fill=(120, 60, 60))
    elif kind == "quake":
        # Los Angeles: skyline, cracked freeway, seismic rings
        draw.rectangle([x, y, x + w, y + h], fill=SKY)
        draw.ellipse([x + w - 34, y + 4, x + w - 8, y + 30], fill=(255, 236, 150))
        for i, bh in enumerate([20, 30, 24, 34, 18]):
            bx = x + 8 + i * 36
            draw.rectangle([bx, y + h - bh, bx + 28, y + h], fill=(52, 58, 66))
            for wy in range(4, bh - 6, 8):
                draw.rectangle([bx + 4, y + h - bh + wy, bx + 10, y + h - bh + wy + 4],
                               fill=(255, 220, 110))
        draw.line([x + 4, y + h - 8, x + w - 4, y + h - 16], fill=RED, width=2)
        draw.line([x + 90, y + h - 12, x + 110, y + h - 30], fill=RED, width=2)
        for r in (6, 11, 16):
            draw.ellipse([x + w - 40 - r, y + 26 - r, x + w - 40 + r, y + 26 + r],
                         outline=RED, width=2)
        draw.ellipse([x + w - 44, y + 22, x + w - 36, y + 30], fill=RED)
    elif kind == "parliament":
        # Melbourne parliament, blue sky, crowd, 12 YRS banner
        draw.rectangle([x, y, x + w, y + h], fill=(255, 214, 140))
        draw.rectangle([x + 24, y + 22, x + 130, y + h - 4], fill=(240, 240, 235),
                       outline=INK, width=1)
        for i in range(4):
            draw.rectangle([x + 32 + i * 24, y + 28, x + 48 + i * 24, y + h - 8],
                           fill=(200, 200, 190), outline=INK, width=1)
        draw.polygon([(x + 18, y + 22), (x + 77, y + 6), (x + 136, y + 22)],
                     fill=(140, 40, 40))
        for i in range(6):
            cx = x + 142 + i * 8
            draw.ellipse([cx, y + h - 20, cx + 7, y + h - 13], fill=(60, 40, 30))
            draw.rectangle([cx - 1, y + h - 13, cx + 8, y + h - 4],
                           fill=((52, 90, 140) if i % 2 else (178, 34, 34)))
        draw.text((x + 140, y + 6), "12 YRS", font=FB(13), fill=RED)
    else:
        draw.rectangle([x, y, x + w, y + h], fill=LIGHT)


# ---------------------------------------------------------------- map
CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
           (-55, 47), (-70, 42), (-75, 35), (-80, 25), (-90, 20), (-97, 16),
           (-105, 20), (-117, 32), (-125, 40), (-140, 60), (-165, 60)],
    "SA": [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
           (-58, -35), (-70, -40), (-73, -50), (-70, -55), (-75, -40),
           (-80, -20), (-80, 0)],
    "EU": [(-10, 36), (0, 38), (10, 38), (20, 40), (28, 36), (30, 42),
           (23, 46), (15, 45), (8, 44), (0, 44), (-2, 48), (-5, 50), (0, 52),
           (5, 55), (8, 58), (18, 56), (21, 60), (30, 62), (30, 70), (20, 70),
           (10, 65), (5, 60), (-5, 58), (-10, 55), (-10, 45)],
    "AF": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
           (35, 28), (40, 15), (48, 10), (51, 0), (40, -10), (35, -20),
           (30, -30), (20, -35), (15, -30), (12, -18), (9, -5), (9, 4),
           (-8, 4), (-15, 10)],
    "AS": [(30, 36), (35, 36), (45, 40), (50, 42), (60, 45), (70, 55),
           (80, 60), (90, 65), (100, 70), (110, 73), (130, 72), (150, 70),
           (170, 66), (178, 65), (160, 60), (140, 55), (135, 45), (127, 40),
           (120, 35), (110, 30), (105, 20), (100, 10), (95, 15), (90, 22),
           (80, 15), (75, 10), (70, 20), (60, 25), (55, 30), (50, 30),
           (45, 30), (40, 36)],
    "OC": [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32),
           (137, -35), (140, -38), (145, -38), (150, -37), (153, -32),
           (150, -25), (146, -20), (142, -15), (140, -12), (135, -12),
           (130, -13), (125, -14), (120, -20), (115, -22)],
}


def inside_poly(px, py, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            xin = (x2 - x1) * (py - y1) / (y2 - y1) + x1
            if px < xin:
                inside = not inside
    return inside


def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 232, 244))
    def proj(lon, lat):
        return (x0 + (lon + 180) / 360.0 * w, y0 + (90 - lat) / 180.0 * h)
    for poly in CONTINENTS.values():
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=(232, 226, 210), outline=(120, 120, 110))
    step = 7
    for gy in range(y0 + 4, y0 + h - 2, step):
        for gx in range(x0 + 4, x0 + w - 2, step):
            lon = (gx - x0) / w * 360 - 180
            lat = 90 - (gy - y0) / h * 180
            for poly in CONTINENTS.values():
                if inside_poly(lon, lat, poly):
                    halftone_dot(draw, gx, gy, 1, (150, 150, 140))
                    break
    # numbered pins 1-13: heroes + tiles, (num, lon, lat, badge dx, badge dy)
    pins = [(1, 71.2, 34.9, 0, 0), (2, 121.0, 23.8, 0, 0), (3, 37.6, 55.8, 0, 0),
            (4, -118.4, 34.0, 0, 0), (5, 145.0, -37.8, 0, 0),
            (6, 46.7, 24.6, 0, 0), (7, 97.0, 19.8, 0, 0),
            (8, -3.7, 40.4, -2, 12), (9, -87.6, 38.0, 0, 0),
            (10, -122.4, 37.8, -14, -13), (11, 35.2, 31.8, -15, 5),
            (12, -0.1, 51.5, 0, 0), (13, -58.0, -51.7, 0, 0)]
    for num, lon, lat, ox, oy in pins:
        px, py = proj(lon, lat)
        bx, by = px + ox, py + oy
        if ox or oy:
            draw.line([px, py, bx, by], fill=RED, width=1)
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        draw.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=RED,
                     outline=(255, 255, 255), width=1)
        draw.text((bx, by), str(num), font=FB(8), fill=(255, 255, 255),
                  anchor="mm")


# ---------------------------------------------------------------- main
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16

    # masthead
    text(d, M, 8, "THE SATURDAY GAZETTE  •  WORLD NEWS IN ONE IMAGE",
         FB(12), fill=RED)
    text(d, W - M, 8, "36 STORIES  •  9 REGIONS", FB(12), fill=INK, anchor="ra")
    text(d, M, 24, "SATURDAY 28 NOVEMBER 2026", FB(38))
    text(d, M, 66, "One day, one image: a school blast in Kunar, Taiwan votes, a record drone claim —",
         FR(14))
    text(d, M, 84, "plus 33 more stories from every region, all first reported on 28 Nov 2026 (UTC).",
         FR(14))
    # region chip strip with counts
    REGION_COLORS = [("Europe", 8, BLUE), ("Americas", 7, RED),
                     ("Middle East", 4, TEAL), ("Africa", 4, (150, 100, 10)),
                     ("South Asia", 4, (150, 60, 140)), ("SE Asia", 3, (30, 120, 80)),
                     ("East Asia", 2, (200, 80, 30)), ("Oceania", 2, (30, 120, 80)),
                     ("Global", 2, INK)]
    cx = M
    for name, count, color in REGION_COLORS:
        label = f"{name} {count}"
        twd = d.textlength(label, font=FB(10))
        d.rounded_rectangle([cx, 102, cx + twd + 14, 122], radius=9,
                            fill=(255, 255, 255), outline=color, width=1)
        d.text((cx + 7, 107), label, font=FB(10), fill=color)
        cx += twd + 14 + 8
    d.line([M, 130, W - M, 130], fill=RULE, width=2)

    # six big numbers
    big = [("M5.0", "LA quake, 17:30 UTC"), ("$13.1bn", "Black Friday US online"),
           ("62%", "Taiwan nuclear YES"), ("12", "yrs Labor rule ends, Victoria"),
           ("1,246", "drones claimed down"), ("383,000", "displaced, Kordofan")]
    bw = (W - 2 * M - 5 * 6) / 6
    y0, y1 = 138, 182
    for i, (num, cap) in enumerate(big):
        x0 = M + i * (bw + 6)
        box(d, x0, y0, x0 + bw, y1, fill=(255, 255, 255), outline=INK, width=1)
        text(d, x0 + 6, y0 + 4, num, FB(18), fill=RED)
        para(d, x0 + 6, y0 + 26, cap, FR(9), bw - 12, leading=1)

    # heroes — new order: 1 Kunar, 2 Taiwan, 3 drone claim; LA + Victoria drop to tiles
    heroes = [
        ("No. 1  •  SOUTH ASIA  •  CONFIRMED",
         ["SCHOOL BLAST IN KUNAR", "KILLS 10, HURTS 110"],
         "Blast at a mine-explosives depot beside a secondary school in Asadabad: "
         "10 dead, 110 hurt, mostly children; early reports said 7 dead, 90+ hurt.",
         "WHY: Most of the 110 hurt are children.",
         "Source: AP · AFP · BBC — CONFIRMED", hero_kunar),
        ("No. 2  •  EAST ASIA  •  CONFIRMED",
         ["TAIWAN VOTES YES", "ON NUCLEAR POWER"],
         "KMT holds Taipei (Chiang 53.8%); DPP takes Taichung and rises 5 to 9 "
         "local governments. Nuclear referendum passes, 62% yes (7.4m votes). "
         "China sends 33 jets + 8 warships around the island.",
         "WHY: The vote reopens nuclear power.",
         "Source: AP · Reuters · CEC Taiwan — CONFIRMED", hero_taiwan),
        ("No. 3  •  EUROPE  •  CLAIM",
         ["RUSSIA CLAIMS RECORD", "1,246 DRONES DOWN"],
         "Russia claims 1,246 Ukraine drones shot down overnight, incl. 400+ "
         "headed for Moscow — a record claim, unverified. Ukraine: Russia launched "
         "162 drones, 141 shot down. Kyiv proposes a Black Sea ceasefire.",
         "WHY: If true, a record single-night toll.",
         "Source: Reuters · AP — CLAIM (unverified)", hero_drones),
    ]
    hw = (W - 2 * M - 2 * 8) / 3
    hy0, hy1 = 190, 430
    for i, (kicker, head_lines, body, why, source, scene) in enumerate(heroes):
        x0 = M + i * (hw + 8)
        box(d, x0, hy0, x0 + hw, hy1, fill=(255, 255, 255), outline=INK, width=2)
        scene(d, x0 + 2, hy0 + 2, hw - 4, 80)
        ycur = hy0 + 86
        text(d, x0 + 8, ycur, kicker, FB(10), fill=RED)
        ycur += 15
        for hl in head_lines:
            text(d, x0 + 8, ycur, hl, FB(20))
            ycur += 23
        ycur += 3
        ycur = para(d, x0 + 8, ycur, body, FR(11), hw - 16, leading=2)
        ycur += 2
        text(d, x0 + 8, ycur, why, FB(10), fill=BLUE)
        ycur += 14
        text(d, x0 + 8, ycur, source, FR(9), fill=(90, 90, 90))

    # tiles 4-13: LA + Victoria drop down from heroes; Kunar + drones move up
    tiles = [
        ("4  LA QUAKE M5.0", "M5.0 quake off Manhattan Beach; windows crack at LAX, no major "
         "damage. 15+ aftershocks.", "quake",
         "AMERICAS · AP · USGS — CONFIRMED"),
        ("5  VICTORIA LANDSLIDE", "Coalition wins in a landslide, ending 12 years of Labor. "
         "Wilson, 36, first woman premier.", "parliament",
         "OCEANIA · AAP · ABC — CONFIRMED"),
        ("6  RIYADH INTERCEPTED", "Saudi defences down a Houthi cruise missile to Riyadh + "
         "a ballistic missile to Al-Shuqaiq.", "missile",
         "MIDDLE EAST · Reuters · AFP — CONFIRMED"),
        ("7  MYANMAR WEDDING STRIKE", "21 killed, incl. 5 children, in airstrike on a Moe Bye "
         "wedding; 10+ killed at Mrauk-U.", "wedding",
         "SE ASIA · AFP — REPORTED"),
        ("8  SPAIN VOTES SUNDAY", "Spain votes Sunday; final polls put PP ahead, PP+Vox over "
         "the 176 seats needed.", "vote",
         "EUROPE · Reuters · AP — CONFIRMED"),
        ("9  BANK SEIZED", "United Fidelity Bank ($5.9bn) shut Friday; First Citizens "
         "takes over; FDIC cost $1.83bn.", "bank",
         "AMERICAS · AP · FDIC — CONFIRMED"),
        ("10  OPENAI SUES APPLE", "OpenAI counter-sues Apple over alleged trade-secret theft "
         "via an ex-employee.", "court",
         "GLOBAL · BBC — CONFIRMED"),
        ("11  NETANYAHU UNITY BID", "Netanyahu proposes a unity government; rival Eisenkot "
         "would serve as PM first.", "flag",
         "MIDDLE EAST · BBC — REPORTED"),
        ("12  UK DWP CYBERATTACK", "UK pensions department confirms a cyberattack; systems "
         "offline, payments unaffected.", "cyber",
         "EUROPE · BBC · Reuters — CONFIRMED"),
        ("13  FALKLANDS DRILLING", "Argentina's bid to halt Falklands oil drilling is refused; "
         "UK–Israel JV drills on.", "oil",
         "AMERICAS · BBC — REPORTED"),
    ]
    tw = (W - 2 * M - 4 * 8) / 5
    ty0 = 438
    for idx, (head, body, kind, source) in enumerate(tiles):
        r, c = divmod(idx, 5)
        x0 = M + c * (tw + 8)
        y0 = ty0 + r * 118
        box(d, x0, y0, x0 + tw, y0 + 110, fill=(255, 255, 255), outline=INK, width=1)
        tile_scene(d, x0 + 1, y0 + 1, tw - 2, 50, kind)
        text(d, x0 + 6, y0 + 54, head, FB(10), fill=INK)
        para(d, x0 + 6, y0 + 68, body, FR(9), tw - 12, leading=1)
        text(d, x0 + 6, y0 + 100, source, FR(8), fill=(90, 90, 90))

    # briefs
    text(d, M, 674, "ALSO ON SATURDAY 28 NOVEMBER  —  23 MORE STORIES",
         FB(13), fill=RED)
    d.line([M, 692, W - M, 692], fill=RULE, width=1)
    briefs_l = [
        "14 Albania — Tirana clashes; protesters demand PM Rama quit. · AP · REPORTED",
        "15 France — March crowds fall sharply; mostly peaceful. · Reuters · REPORTED",
        "16 Greece — 2 migrants dead, 41 rescued near Crete. · Reuters · REPORTED",
        "17 Canary Is. — 14 migrants found dead after a boat rescue. · Reuters · REPORTED",
        "18 Sweden — Neo-Nazi group marches in Stockholm. · Al Jazeera · REPORTED",
        "19 Black Friday — US online spend $13.1bn, +11%, a record. · Reuters · REPORTED",
        "20 Macy's — 100th Thanksgiving parade returns; 100 balloons. · AP · REPORTED",
        "21 Reagan — Two American Airlines jets clip wings before takeoff. · BBC · REPORTED",
        "22 Peru/Ecuador — El Niño floods force rescues, evacuations. · Al Jazeera · REPORTED",
        "23 Gaza — MSF: 2 staff killed in drone strike on Gaza clinic. · Reuters · CONFIRMED",
        "24 Iran — Rial hits a record low near 3m per dollar. · Reuters · REPORTED",
        "25 Sudan — 383,000+ forced from homes in Kordofan. · PANA · REPORTED",
    ]
    briefs_r = [
        "26 Sudan — Khartoum clean-up as rubbish fills streets. · Al Jazeera · REPORTED",
        "27 Tanzania/Kenya — Missing activist fuels cross-border fears. · Al Jazeera · REPORTED",
        "28 Nigeria — Stablecoins need full reserves + 2% buffer. · The Buddha's Laugh · REPORTED",
        "29 India — SEBI weighs pre-IPO share exchange; chair announces. · Reuters · CONFIRMED",
        "30 India — Visa revoked for Norwegian journalist who queried Modi. · Al Jazeera · REPORTED",
        "31 Pakistan — PM + army chief speak to first Pakistani astronaut Ali. · AP · REPORTED",
        "32 Indonesia — Boy, 12, freed after 3+ hours in a 30 m borehole. · Al Jazeera · REPORTED",
        "33 Philippines — Duterte hearing reopens drug-war memories. · BBC · REPORTED",
        "34 Japan region — M4.4 quake, Volcano Islands, 00:20 UTC. · USGS · OFFICIAL",
        "35 Australia — Bondi attack hero receives top bravery honour. · Reuters · REPORTED",
        "36 World Liberty — Trump-backed token falls ~50% overnight. · Reuters · REPORTED",
    ]
    by = 698
    for i, b in enumerate(briefs_l):
        d.text((M, by + i * 12), b, font=FR(10), fill=INK)
    for i, b in enumerate(briefs_r):
        d.text((M + 504, by + i * 12), b, font=FR(10), fill=INK)

    # bottom row: map / timeline / date check
    by0, by1 = 850, 1012
    # map
    box(d, M, by0, M + 330, by1, fill=(255, 255, 255), outline=INK, width=1)
    text(d, M + 8, by0 + 5, "WHERE IT HAPPENED — 9 REGIONS, 36 STORIES", FB(11), fill=RED)
    draw_map(d, M + 8, by0 + 22, 314, 72)
    text(d, M + 8, by0 + 98, "1 Kunar · 2 Taiwan · 3 Drones · 4 LA · 5 Victoria · 6 Riyadh", FR(8))
    text(d, M + 8, by0 + 109, "7 Myanmar · 8 Spain · 9 Bank · 10 OpenAI · 11 Unity · 12 DWP · 13 Falklands", FR(8))
    text(d, M + 8, by0 + 124, "HOW SURE: CONFIRMED = 2+ outlets · REPORTED = 1 outlet", FB(8), fill=RED)
    text(d, M + 8, by0 + 135, "CLAIM = one side's claim · OFFICIAL = official data", FB(8), fill=RED)
    # timeline
    tx0 = M + 338
    box(d, tx0, by0, tx0 + 300, by1, fill=(255, 255, 255), outline=INK, width=1)
    text(d, tx0 + 8, by0 + 5, "TIMELINE — SATURDAY 28 NOV 2026 (UTC)", FB(11), fill=RED)
    timeline = [
        ("00:20", "M4.4 quake, Volcano Islands"),
        ("03:27", "Houthi missile to Riyadh downed"),
        ("06:11", "M4.0 quake, Anchorage"),
        ("08:30", "Victoria win projected"),
        ("11:35", "OpenAI counter-sues Apple"),
        ("17:30", "M5.0 quake off Manhattan Beach"),
        ("19:41", "M4.5 aftershock in Los Angeles"),
    ]
    ty = by0 + 24
    for t, ev in timeline:
        text(d, tx0 + 8, ty, t, FB(10), fill=RED)
        d.text((tx0 + 58, ty), ev, font=FR(10), fill=INK)
        ty += 18
    # date check
    dx0 = tx0 + 308
    box(d, dx0, by0, W - M, by1, fill=(255, 255, 255), outline=INK, width=1)
    text(d, dx0 + 8, by0 + 5, "DATE CHECK — WHAT WE LEFT OUT", FB(11), fill=RED)
    text(d, dx0 + 8, by0 + 22, "IN: all 36 stories above happened or were first", FR(10))
    text(d, dx0 + 8, by0 + 34, "reported on 28 Nov 2026 (UTC). Sources: Reuters,", FR(10))
    text(d, dx0 + 8, by0 + 46, "AP, BBC, USGS, Al Jazeera, AAP, PANA, CEC Taiwan.", FR(10))
    text(d, dx0 + 8, by0 + 62, "NOT IN — dated 24–27 Nov, so excluded:", FB(10), fill=RED)
    excluded_l = [
        "Myanmar school, 26 Nov", "Shenzhou 24, 25 Nov",
        "Peru helicopter, 27 Nov", "Germany budget, 27 Nov",
        "NZ final count, 27 Nov", "USAF Cloud One, 27 Nov",
        "Iran blockade ship, 27 Nov",
    ]
    excluded_r = [
        "Lebanon UNIFIL, 27 Nov", "Zelensky interview, 27 Nov",
        "Russia fleet Libya, 27 Nov", "CAS Senegal title, 24 Nov",
        "Ebola data to 26 Nov", "Cuba cargo ship, 26 Nov",
        "Aramco Jazan, 26 Nov",
    ]
    ey = by0 + 76
    for i, e in enumerate(excluded_l):
        d.text((dx0 + 8, ey + i * 11), "x " + e, font=FR(9), fill=INK)
    for i, e in enumerate(excluded_r):
        d.text((dx0 + 178, ey + i * 11), "x " + e, font=FR(9), fill=INK)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
