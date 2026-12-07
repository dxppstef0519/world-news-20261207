"""make.fun entry: sum up 7 December 2026 world news in one image.

Pure standard-library program. It draws a newspaper front page with a
small bitmap font and writes it as a PNG to /output/entry.png.
No network, no randomness, no clock: two runs write identical bytes.

Stories (all verified on 7 Dec 2026, see README.md):
  - Israel: Gadi Eisenkot told the president he has formed a government;
    a confidence vote within days could unseat Netanyahu (Reuters).
  - SIPRI: the 100 biggest arms makers took in a record $766 billion
    in 2025; data released 7 Dec 2026 (Defense News / SIPRI).
  - Malaysia: a second round of repatriations of Myanmar detainees
    began on 7 Dec 2026, about 1,450 people (AFP).
  - Saudi Arabia: a Houthi drone struck Riyadh's Faisaliah Tower
    on 6 Dec 2026; no injuries (AP / Reuters).
  - Gambia: President Adama Barrow won a third term with 39% of the
    vote; results announced 6 Dec 2026 (Reuters).
  - Nigeria: the death toll in the Plateau State attacks rose to 80
    (Reuters, 6 Dec 2026).
"""

import struct
import zlib

W = 1024
H = 1024
PAPER = (247, 243, 234)
INK = (20, 16, 12)
RED = (179, 35, 42)
GREY = (96, 90, 80)
SKY = (174, 198, 216)
NAVY = (36, 64, 120)
STEEL = (84, 120, 158)
SAND = (214, 190, 140)
STONE = (198, 188, 168)
GOLD = (226, 190, 92)
GREEN = (46, 110, 60)
SEA = (52, 110, 150)
DUSK = (232, 176, 120)
BROWN = (122, 84, 52)

FONT = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "2": (".###.", "#...#", "....#", "..##.", ".#...", "#....", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#####", "...#.", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    "-": (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    "·": (".....", ".....", ".....", ".##..", ".##..", ".....", "....."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    "%": ("##..#", "##.#.", "...#.", "..#..", ".#...", "#..##", "#..##"),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    "$": ("..#..", ".###.", "#.#.#", ".###.", "..#.#", ".###.", "..#.."),
}


def new_canvas():
    return bytearray(bytes(PAPER) * (W * H))


def rect(px, x, y, w, h, color):
    r, g, b = color
    for yy in range(y, y + h):
        if yy < 0 or yy >= H:
            continue
        base = yy * W * 3
        for xx in range(x, x + w):
            if xx < 0 or xx >= W:
                continue
            i = base + xx * 3
            px[i] = r
            px[i + 1] = g
            px[i + 2] = b


def rectc(px, x, y, w, h, color, clip):
    x0, y0, x1, y1 = clip
    r, g, b = color
    for yy in range(max(y, y0), min(y + h, y1)):
        if yy < 0 or yy >= H:
            continue
        base = yy * W * 3
        for xx in range(max(x, x0), min(x + w, x1)):
            if xx < 0 or xx >= W:
                continue
            i = base + xx * 3
            px[i] = r
            px[i + 1] = g
            px[i + 2] = b


def circle(px, cx, cy, r, color, clip=None):
    x0, y0, x1, y1 = clip if clip else (0, 0, W, H)
    r0, g0, b0 = color
    for yy in range(cy - r, cy + r + 1):
        if yy < y0 or yy >= y1 or yy < 0 or yy >= H:
            continue
        dx = int((r * r - (yy - cy) * (yy - cy)) ** 0.5)
        base = yy * W * 3
        for xx in range(cx - dx, cx + dx + 1):
            if xx < x0 or xx >= x1 or xx < 0 or xx >= W:
                continue
            i = base + xx * 3
            px[i] = r0
            px[i + 1] = g0
            px[i + 2] = b0


def tri(px, x0, y0, x1, y1, x2, y2, color, clip=None):
    """Filled triangle, scanline fill."""
    pts = sorted([(x0, y0), (x1, y1), (x2, y2)], key=lambda p: p[1])
    (ax, ay), (bx, by), (cx, cy) = pts
    for yy in range(ay, cy + 1):
        xs = []
        for p, q in ((pts[0], pts[1]), (pts[1], pts[2]), (pts[0], pts[2])):
            if p[1] == q[1]:
                continue
            if min(p[1], q[1]) <= yy <= max(p[1], q[1]):
                xs.append(p[0] + (q[0] - p[0]) * (yy - p[1]) / (q[1] - p[1]))
        if len(xs) >= 2:
            xa = int(min(xs))
            xb = int(max(xs))
            if clip:
                rectc(px, xa, yy, xb - xa + 1, 1, color, clip)
            else:
                rect(px, xa, yy, xb - xa + 1, 1, color)


def text_width(text, scale):
    if not text:
        return 0
    return (len(text) * 6 - 1) * scale


def draw_text(px, x, y, text, scale, color):
    cx = x
    for ch in text:
        glyph = FONT.get(ch, FONT[" "])
        for row in range(7):
            line = glyph[row]
            for col in range(5):
                if line[col] == "#":
                    rect(px, cx + col * scale, y + row * scale, scale, scale, color)
        cx += 6 * scale
    return cx - x


def draw_centered(px, y, text, scale, color):
    return draw_text(px, (W - text_width(text, scale)) // 2, y, text, scale, color)


def wrap_text(text, scale, max_width):
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if text_width(trial, scale) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def save_png(px, path):
    raw = bytearray()
    row_bytes = W * 3
    for yy in range(H):
        raw.append(0)
        raw += px[yy * row_bytes:(yy + 1) * row_bytes]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)

MARGIN = 52
CW = W - 2 * MARGIN  # content width


def frame(px, x, y, w, h):
    rect(px, x, y, w, 4, INK)
    rect(px, x, y + h - 4, w, 4, INK)
    rect(px, x, y, 4, h, INK)
    rect(px, x + w - 4, y, 4, h, INK)


def para(px, x, y, text, scale, color, width, leading):
    lines = wrap_text(text, scale, width)
    for line in lines:
        draw_text(px, x, y, line, scale, color)
        y += 7 * scale + leading
    return y


def draw_flag(px, x, y, w, h):
    """Small Israeli flag: white field, two blue stripes, blue star."""
    rect(px, x, y, w, h, (255, 255, 255))
    rect(px, x, y + 2, w, 4, NAVY)
    rect(px, x, y + h - 6, w, 4, NAVY)
    cx, cy = x + w // 2, y + h // 2
    r = h // 4
    tri(px, cx - r, cy + r, cx + r, cy + r, cx, cy - r, NAVY)
    tri(px, cx - r, cy - r, cx + r, cy - r, cx, cy + r, NAVY)


def draw_person(px, x, y, h, suit, skin=(214, 178, 140)):
    """Simple standing figure, h pixels tall, feet at y + h."""
    head_r = max(4, h // 9)
    cx = x
    circle(px, cx, y + head_r, head_r, skin)
    bw = max(8, h // 4)
    rect(px, cx - bw // 2, y + 2 * head_r, bw, h - 2 * head_r - h // 6, suit)
    leg = h // 6
    rect(px, cx - bw // 2, y + h - leg, bw // 2 - 1, leg, INK)
    rect(px, cx + 1, y + h - leg, bw // 2 - 1, leg, INK)


def draw_knesset_scene(px, x, y, w, h):
    """Parliament building with dome and flag, two figures shaking hands.

    All geometry is relative to the panel height h (80 in the poster).
    """
    clip = (x, y, x + w, y + h)
    rectc(px, x, y, w, h, SKY, clip)
    ground = y + h - 10
    rectc(px, x, ground, w, 10, SAND, clip)
    # Sun
    circle(px, x + 56, y + 18, 11, GOLD, clip)
    # Dome first, so the main block covers its lower half
    bx, bw = x + 46, 520
    base = ground
    dcx = bx + bw // 2
    circle(px, dcx, base - 38, 18, (240, 238, 230), clip)
    rectc(px, dcx - 3, base - 62, 6, 7, GOLD, clip)
    circle(px, dcx, base - 63, 4, GOLD, clip)
    # Main block, roof band, plinth
    rectc(px, bx + 10, base - 38, bw - 20, 28, (198, 188, 168), clip)
    rectc(px, bx + 10, base - 42, bw - 20, 4, (176, 166, 146), clip)
    rectc(px, bx, base - 10, bw, 10, (176, 166, 146), clip)
    # Columns
    for i in range(6):
        cx0 = bx + 34 + i * 78
        rectc(px, cx0, base - 36, 14, 26, (240, 238, 230), clip)
    # Flag on a pole at the left of the building
    rectc(px, bx - 18, base - 52, 3, 52, INK, clip)
    draw_flag(px, bx - 15, base - 52, 34, 22)
    # Two figures shaking hands, right of the building
    fx = x + w - 200
    draw_person(px, fx, base - 44, 44, (40, 44, 60))
    draw_person(px, fx + 52, base - 44, 44, (88, 40, 44))
    # Joined hands between them
    rectc(px, fx + 20, base - 24, 14, 5, (214, 178, 140), clip)
    frame(px, x, y, w, h)


def draw_arms_scene(px, x, y, w, h):
    """Rising bar chart with an arrow: arms makers' record year."""
    clip = (x, y, x + w, y + h)
    rectc(px, x, y, w, h, (232, 238, 244), clip)
    base = y + h - 10
    rectc(px, x, base, w, 3, INK, clip)
    bars = [12, 16, 22, 28, 36]
    bw, gap = 56, 26
    bx = x + 30
    for i, bh in enumerate(bars):
        color = RED if i == len(bars) - 1 else STEEL
        rectc(px, bx + i * (bw + gap), base - bh, bw, bh, color, clip)
    # Arrow above the bars, pointing right
    ax0 = bx + 8
    ax1 = bx + 5 * (bw + gap) - gap
    rectc(px, ax0, y + 8, ax1 - ax0 - 12, 4, NAVY, clip)
    tri(px, ax1 - 14, y + 4, ax1 + 4, y + 10, ax1 - 14, y + 16, NAVY, clip)
    # The record figure, right of the chart
    draw_text(px, x + 520, y + 6, "$766BN", 4, NAVY)
    draw_text(px, x + 520, y + 36, "RECORD YEAR", 3, RED)
    frame(px, x, y, w, h)


def draw_ship_scene(px, x, y, w, h):
    """Ship carrying containers on the sea."""
    clip = (x, y, x + w, y + h)
    rectc(px, x, y, w, h, SKY, clip)
    circle(px, x + 40, y + 16, 11, GOLD, clip)
    sea = y + h // 2
    rectc(px, x, sea, w, h - h // 2, SEA, clip)
    # Hull
    hx, hw = x + 90, 300
    rectc(px, hx, sea + 4, hw, 18, (52, 52, 60), clip)
    tri(px, hx + hw, sea + 4, hx + hw, sea + 22, hx + hw + 34, sea + 22,
        (52, 52, 60), clip)
    # Containers
    rectc(px, hx + 18, sea - 12, 52, 16, RED, clip)
    rectc(px, hx + 76, sea - 12, 52, 16, GOLD, clip)
    rectc(px, hx + 134, sea - 12, 52, 16, GREEN, clip)
    # Bridge
    rectc(px, hx + 196, sea - 20, 44, 24, (232, 232, 228), clip)
    rectc(px, hx + 204, sea - 14, 28, 8, NAVY, clip)
    # Waves beside the hull
    rectc(px, x + 24, sea + 6, 30, 3, (255, 255, 255), clip)
    rectc(px, x + w - 56, sea + 6, 30, 3, (255, 255, 255), clip)
    frame(px, x, y, w, h)


def draw_tower_scene(px, x, y, w, h):
    """Riyadh's Faisaliah Tower with its glass globe, and a small drone."""
    clip = (x, y, x + w, y + h)
    rectc(px, x, y, w, h, DUSK, clip)
    ground = y + h - 8
    rectc(px, x, ground, w, 8, SAND, clip)
    # Tower: tapering stack, centred
    cx = x + w // 2 - 35
    rectc(px, cx, ground - 9, 70, 9, (120, 118, 128), clip)
    rectc(px, cx + 5, ground - 17, 60, 8, (140, 138, 148), clip)
    rectc(px, cx + 10, ground - 24, 50, 7, (160, 158, 168), clip)
    # Glass globe on top
    circle(px, cx + 35, ground - 30, 7, (190, 214, 228), clip)
    circle(px, cx + 35, ground - 30, 4, (120, 160, 190), clip)
    # Small drone upper right with smoke puff
    dx, dy = x + w - 92, y + 8
    rectc(px, dx, dy, 16, 6, INK, clip)
    rectc(px, dx - 6, dy - 2, 28, 2, INK, clip)
    circle(px, dx + 30, dy + 12, 6, (150, 148, 144), clip)
    circle(px, dx + 40, dy + 6, 4, (150, 148, 144), clip)
    # City blocks at the base
    rectc(px, x + 26, ground - 10, 60, 10, (96, 94, 100), clip)
    rectc(px, x + w - 90, ground - 10, 60, 10, (96, 94, 100), clip)
    frame(px, x, y, w, h)


def draw_ballot_scene(px, x, y, w, h):
    """Ballot box over the green, red and blue stripes of Gambia's flag."""
    clip = (x, y, x + w, y + h)
    rectc(px, x, y, w, h // 3, (30, 110, 60), clip)
    rectc(px, x, y + h // 3, w, h // 3, (200, 40, 40), clip)
    rectc(px, x, y + 2 * h // 3, w, h - 2 * h // 3, (30, 60, 160), clip)
    rectc(px, x, y + h // 3 - 3, w, 6, PAPER, clip)
    rectc(px, x, y + 2 * h // 3 - 3, w, 6, PAPER, clip)
    # Ballot box
    bx, by, bw, bh = x + w // 2 - 56, y + h - 28, 112, 26
    rectc(px, bx, by, bw, bh, (240, 236, 226), clip)
    rectc(px, bx + 30, by + 4, 52, 5, INK, clip)
    # Ballot paper going in, and a hand
    rectc(px, bx + 40, by - 16, 32, 20, (255, 255, 255), clip)
    rectc(px, bx + 47, by - 11, 18, 3, RED, clip)
    rectc(px, bx + 47, by - 5, 18, 3, INK, clip)
    rectc(px, bx + 68, by - 20, 16, 8, (214, 178, 140), clip)
    frame(px, x, y, w, h)


def draw_village_scene(px, x, y, w, h):
    """Three village huts under the sun."""
    clip = (x, y, x + w, y + h)
    rectc(px, x, y, w, h, SKY, clip)
    circle(px, x + 42, y + 14, 11, GOLD, clip)
    ground = y + h - 10
    rectc(px, x, ground, w, 10, SAND, clip)
    # Tree
    rectc(px, x + 26, ground - 16, 6, 16, BROWN, clip)
    circle(px, x + 29, ground - 22, 9, GREEN, clip)
    # Huts: wall + conical roof, sized to the panel
    for hx, hw in ((x + 110, 90), (x + 230, 110), (x + 360, 80)):
        rectc(px, hx, ground - 16, hw, 16, (196, 164, 120), clip)
        tri(px, hx - 8, ground - 16, hx + hw + 8, ground - 16,
            hx + hw // 2, ground - 34, BROWN, clip)
        rectc(px, hx + hw // 2 - 6, ground - 11, 12, 11, INK, clip)
    frame(px, x, y, w, h)


def rule(px, y, h=3):
    rect(px, MARGIN, y, CW, h, INK)


def build_poster():
    px = new_canvas()
    y = 24

    # Masthead
    draw_centered(px, y, "THE WORLD IN ONE DAY", 5, INK)
    y += 42
    rule(px, y, 4)
    y += 10
    draw_centered(px, y, "MONDAY · 7 DECEMBER 2026", 3, INK)
    y += 28
    rule(px, y, 2)
    y += 12

    # Lead story: Eisenkot ready to form a government
    draw_text(px, MARGIN, y, "ISRAEL", 4, RED)
    y += 28
    draw_knesset_scene(px, MARGIN, y, CW, 80)
    y += 86
    for line in ("EISENKOT READY TO FORM", "A GOVERNMENT"):
        draw_text(px, MARGIN, y, line, 6, INK)
        y += 42
    y += 2
    y = para(px, MARGIN, y,
             "EISENKOT TOLD ISRAEL'S PRESIDENT HE HAS FORMED A "
             "GOVERNMENT. A VOTE IN DAYS COULD UNSEAT NETANYAHU.",
             3, INK, CW, 7)
    y += 2
    rule(px, y, 2)
    y += 12

    # Second story: record arms sales (SIPRI, released 7 December)
    draw_text(px, MARGIN, y, "WORLD · ARMS TRADE", 3, RED)
    y += 24
    draw_arms_scene(px, MARGIN, y, CW, 56)
    y += 62
    for line in ("ARMS SALES HIT A RECORD", "$766 BILLION IN 2025"):
        draw_text(px, MARGIN, y, line, 6, INK)
        y += 42
    y += 2
    y = para(px, MARGIN, y,
             "THE TOP 100 ARMS MAKERS TOOK IN $766 BILLION IN 2025, "
             "UP 7.7%. ANDURIL AND PALANTIR JOINED.",
             3, INK, CW, 7)
    y += 2
    rule(px, y, 2)
    y += 12

    # Briefs, two columns
    col_w = (CW - 28) // 2
    briefs = [
        ("MALAYSIA", "1,450 SENT HOME",
         "ROUND TWO OF MYANMAR REPATRIATIONS BEGAN.",
         draw_ship_scene),
        ("SAUDI ARABIA", "DRONE HITS RIYADH",
         "FAISALIAH TOWER HIT BY A DRONE.",
         draw_tower_scene),
        ("GAMBIA", "BARROW WINS AGAIN",
         "BARROW TOOK 39%, BEATING SIX RIVALS.",
         draw_ballot_scene),
        ("NIGERIA", "PLATEAU TOLL: 80",
         "GUNMEN RAIDED PLATEAU VILLAGES FOR THREE DAYS.",
         draw_village_scene),
    ]
    row_y = y
    for row in range(2):
        bottoms = []
        for col in range(2):
            kicker, head, text, scene = briefs[row * 2 + col]
            bx = MARGIN + col * (col_w + 28)
            scene(px, bx, row_y, col_w, 48)
            by = row_y + 52
            draw_text(px, bx, by, kicker, 3, RED)
            by += 24
            draw_text(px, bx, by, head, 4, INK)
            by += 32
            bottoms.append(para(px, bx, by, text, 3, INK, col_w, 5))
        row_y = max(bottoms) + 8

    # Also line + footer
    draw_text(px, MARGIN, row_y + 2,
              "ALSO: WORLD CHESS - SINDAROV LEADS GUKESH 6-4 AFTER A "
              "GAME 10 DRAW.", 2, GREY)
    draw_centered(px, H - 16, "SOURCES: REUTERS · AP · SIPRI · AFP · CHESS.COM",
                  2, GREY)
    print("poster bottom:", row_y)
    return px


def main():
    px = build_poster()
    try:
        size = save_png(px, "/output/entry.png")
    except OSError:
        size = save_png(px, "entry.png")
    print("wrote entry.png", size, "bytes")


if __name__ == "__main__":
    main()
