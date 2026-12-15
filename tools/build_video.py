"""GreenDots construction video: an apartment building rises from an empty plot,
floor by floor, then dissolves into the real Rainbow Nagar render.

python tools/build_video.py preview <outdir> t1 t2 ...   -> PNG stills at times (s)
python tools/build_video.py video <out.mp4> <poster.jpg> <photo.jpg>
"""
import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, SS = 1600, 900, 2
WS, HS = W * SS, H * SS
FPS = 30
T_TOTAL = 20.0
T_BUILD_END = 16.0

# ---------------------------------------------------------------- colours
SKY_TOP, SKY_HZ = np.array([118, 164, 198]), np.array([222, 232, 230])
GRASS_FAR, GRASS_NEAR = np.array([176, 192, 160]), np.array([74, 114, 60])
EARTH, PAVED = np.array([152, 120, 86]), np.array([196, 192, 182])
CONCRETE = (182, 182, 176)
FOOTING = (160, 160, 154)
REBAR = (130, 66, 36)
WALL = (238, 234, 225)
DARK = (96, 90, 86)
GLASS = (58, 84, 104)
WOOD = (186, 110, 52)
RAIL = (40, 44, 48)
CRANE = (238, 186, 32)
CRANE_DARK = (60, 60, 60)
COMPOUND = (226, 220, 206)
GATE = (60, 60, 60)

SUN = np.array([-0.45, 0.70, -0.55]); SUN /= np.linalg.norm(SUN)


def ease(x):  # ease-out cubic
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_back(x):
    x = min(max(x, 0.0), 1.0)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- scene
class Box:
    __slots__ = ("lo", "hi", "col", "start", "dur", "mode", "end", "enddur")

    def __init__(self, lo, hi, col, start, dur=0.6, mode="y", end=None, enddur=0.5):
        self.lo, self.hi, self.col = np.array(lo, float), np.array(hi, float), col
        self.start, self.dur, self.mode, self.end, self.enddur = start, dur, mode, end, enddur

    def at(self, t):
        """Return (lo, hi) at time t, or None if not visible."""
        if t < self.start:
            return None
        p = (t - self.start) / self.dur
        s = ease_back(p) if self.mode == "pop" else ease(p)
        if self.end is not None and t > self.end:
            s *= 1 - ease((t - self.end) / self.enddur)
        if s <= 0.002:
            return None
        lo, hi = self.lo.copy(), self.hi.copy()
        if self.mode == "y":
            hi[1] = lo[1] + (hi[1] - lo[1]) * s
        elif self.mode == "x":
            hi[0] = lo[0] + (hi[0] - lo[0]) * s
        elif self.mode == "z":
            hi[2] = lo[2] + (hi[2] - lo[2]) * s
        elif self.mode == "pop":
            c = (lo + hi) / 2
            size = (hi - lo) * s
            lo = np.array([c[0] - size[0] / 2, lo[1], c[2] - size[2] / 2])
            hi = np.array([c[0] + size[0] / 2, lo[1] + size[1], c[2] + size[2] / 2])
        return lo, hi


FH = 3.2          # floor height
SLAB = 0.25
XS = [0, 3, 6, 9, 12]
ZS = [0, 3, 6, 9]
CW = 0.6          # column width
BW, BD = 12.6, 9.6  # building footprint
LEVELS = 5        # stilt + 4 floors
BOXES = []
add = BOXES.append

# 1. footings + rebar (t 1.4 - 3.0)
for zi, z in enumerate(ZS):
    for xi, x in enumerate(XS):
        st = 1.4 + 0.05 * (xi + zi * 2)
        add(Box((x - 0.5, 0, z - 0.5), (x + 1.1, 0.45, z + 1.1), FOOTING, st, 0.5, "pop"))
        for dx in (0.12, 0.42):
            for dz in (0.12, 0.42):
                add(Box((x + dx, 0.45, z + dz), (x + dx + 0.06, 1.9, z + dz + 0.06), REBAR, st + 0.35, 0.45, "y", end=4.3, enddur=0.3))

# 2. plinth beams (t 3.0 - 4.0)
for z in ZS:
    for x0, x1 in zip(XS, XS[1:]):
        add(Box((x0, 0.3, z + 0.1), (x1 + CW, 0.8, z + 0.5), CONCRETE, 3.0 + 0.04 * x0, 0.5, "x"))
for x in XS:
    for z0, z1 in zip(ZS, ZS[1:]):
        add(Box((x + 0.1, 0.3, z0), (x + 0.5, 0.8, z1 + CW), CONCRETE, 3.3 + 0.03 * z0, 0.5, "z"))

# ground-floor (stilt) slab over the plinth
add(Box((0, 0.8, 0), (BW, 1.0, BD), (170, 168, 160), 3.8, 0.6, "x"))

# 3. columns + slabs, level by level (t 4.0 - 11.5)
for L in range(LEVELS):
    t0 = 4.0 + 1.5 * L
    for zi, z in enumerate(ZS):
        for xi, x in enumerate(XS):
            add(Box((x, FH * L, z), (x + CW, FH * (L + 1), z + CW), CONCRETE, t0 + 0.03 * (xi + zi), 0.6, "y"))
    y = FH * (L + 1)
    add(Box((0, y - SLAB, 0), (BW, y, BD), CONCRETE, t0 + 0.7, 0.7, "x"))
    if L < LEVELS - 1:  # balcony slab on the front for floors above
        add(Box((0, y - SLAB, -1.4), (BW, y, 0), DARK, t0 + 0.95, 0.6, "x"))

# 4. walls, windows, balconies, wood slats (t 11.0 - 14.2)
def bay_walls(L, t0):
    yb, yt = FH * L, FH * (L + 1) - SLAB
    # front (z = 0)
    for i, x in enumerate(XS[:-1]):
        add(Box((x + CW, yb, 0.0), (x + 3, yt, 0.25), WALL, t0 + 0.05 * i, 0.5, "y"))
        add(Box((x + 0.95, yb + 0.55, -0.06), (x + 2.65, yb + 2.45, 0.0), GLASS, t0 + 0.6 + 0.05 * i, 0.4, "pop"))
    # back (z = BD)
    for i, x in enumerate(XS[:-1]):
        add(Box((x + CW, yb, BD - 0.25), (x + 3, yt, BD), WALL, t0 + 0.1 + 0.05 * i, 0.5, "y"))
        add(Box((x + 1.0, yb + 0.8, BD), (x + 2.6, yb + 2.2, BD + 0.06), GLASS, t0 + 0.6, 0.4, "pop"))
    # sides (x = 0 and x = BW)
    for j, z in enumerate(ZS[:-1]):
        add(Box((0.0, yb, z + CW), (0.25, yt, z + 3), WALL, t0 + 0.15 + 0.05 * j, 0.5, "y"))
        add(Box((-0.06, yb + 0.8, z + 1.0), (0.0, yb + 2.2, z + 2.6), GLASS, t0 + 0.65, 0.4, "pop"))
        add(Box((BW - 0.25, yb, z + CW), (BW, yt, z + 3), WALL, t0 + 0.15 + 0.05 * j, 0.5, "y"))
        add(Box((BW, yb + 0.8, z + 1.0), (BW + 0.06, yb + 2.2, z + 2.6), GLASS, t0 + 0.65, 0.4, "pop"))
    # balcony: black railing, wooden slat screens at both ends, dark frame posts
    add(Box((0.9, yb + 0.98, -1.4), (BW - 0.9, yb + 1.05, -1.32), RAIL, t0 + 0.7, 0.5, "x"))
    add(Box((0.9, yb + 0.45, -1.39), (BW - 0.9, yb + 0.5, -1.33), RAIL, t0 + 0.7, 0.5, "x"))
    for k in range(13):
        bx = 1.0 + k * (BW - 2.0) / 12
        add(Box((bx, yb, -1.4), (bx + 0.05, yb + 1.0, -1.34), RAIL, t0 + 0.7 + 0.02 * k, 0.3, "y"))
    for x0 in (0.0, BW - 0.9):
        for k in range(4):
            sx = x0 + 0.05 + k * 0.22
            add(Box((sx, yb, -1.4), (sx + 0.14, yt, -1.22), WOOD, t0 + 0.8 + 0.04 * k, 0.5, "y"))
    for x in (6.0,):
        add(Box((x, yb, -1.4), (x + CW, yt, -0.8), DARK, t0 + 0.75, 0.5, "y"))


for L in range(1, LEVELS):
    bay_walls(L, 11.0 + 0.55 * (L - 1))

# stilt floor: lift/stair core, parking open
add(Box((5.0, 0, 6.4), (7.6, FH - SLAB, BD), WALL, 11.0, 0.6, "y"))
# roof: parapet + stair room with dark band
yr = FH * LEVELS
for lo, hi in (((0, yr, 0), (BW, yr + 1.0, 0.2)), ((0, yr, BD - 0.2), (BW, yr + 1.0, BD)),
               ((0, yr, 0), (0.2, yr + 1.0, BD)), ((BW - 0.2, yr, 0), (BW, yr + 1.0, BD))):
    add(Box(lo, hi, WALL, 13.4, 0.5, "y"))
add(Box((5.0, yr, 6.4), (7.6, yr + 2.8, BD), WALL, 13.6, 0.6, "y"))
add(Box((4.8, yr + 2.8, 6.2), (7.8, yr + 3.1, BD + 0.2), DARK, 14.0, 0.4, "x"))
# dark vertical frame on the front corners (like the render)
for x0 in (-0.15, BW - 0.25):
    add(Box((x0, FH, -1.5), (x0 + 0.4, yr + 1.0, -1.1), DARK, 13.0, 0.9, "y"))

# 5. compound wall + gate (t 14.2 - 15.2)
PLOT = (-4.0, -6.5, 17.0, 14.0)  # x0, z0, x1, z1
px0, pz0, px1, pz1 = PLOT
add(Box((px0, 0, pz0), (4.0, 1.4, pz0 + 0.25), COMPOUND, 14.2, 0.5, "x"))
add(Box((8.6, 0, pz0), (px1, 1.4, pz0 + 0.25), COMPOUND, 14.4, 0.5, "x"))
add(Box((4.0, 0, pz0 + 0.05), (8.6, 1.5, pz0 + 0.15), GATE, 14.8, 0.4, "x"))
add(Box((px0, 0, pz0), (px0 + 0.25, 1.4, pz1), COMPOUND, 14.3, 0.6, "z"))
add(Box((px1 - 0.25, 0, pz0), (px1, 1.4, pz1), COMPOUND, 14.3, 0.6, "z"))
add(Box((px0, 0, pz1 - 0.25), (px1, 1.4, pz1), COMPOUND, 14.5, 0.6, "x"))


_rng = np.random.default_rng(3)
TREES = [(x, z, r) for x, z, r in zip(_rng.uniform(-30, 45, 26), _rng.uniform(22, 40, 26), _rng.uniform(1.6, 2.6, 26))]

# tower crane: rises at the start, swings, lowers away near the end
CRANE_X, CRANE_Z, CRANE_H = 16.0, 12.0, 22.0


def crane_boxes(t):
    up = ease((t - 0.3) / 1.4) * (1 - ease((t - 13.6) / 1.0))
    if up <= 0.002:
        return []
    h = CRANE_H * up
    out = [((CRANE_X, 0, CRANE_Z), (CRANE_X + 1.0, h, CRANE_Z + 1.0), CRANE)]
    # rails on the mast for a lattice look
    for k in range(int(h // 2.5)):
        y = k * 2.5 + 1.2
        out.append(((CRANE_X - 0.05, y, CRANE_Z - 0.05), (CRANE_X + 1.05, y + 0.18, CRANE_Z + 1.05), CRANE_DARK))
    if up > 0.6:
        a = math.radians(205 + 25 * math.sin(t * 0.55))
        cx, cz = CRANE_X + 0.5, CRANE_Z + 0.5
        dx, dz = math.cos(a), math.sin(a)
        # jib as a chain of small boxes along the swing direction
        for k in range(-6, 36):
            x, z = cx + dx * k * 0.6, cz + dz * k * 0.6
            col = CRANE_DARK if k < 0 else CRANE
            out.append(((x - 0.35, h, z - 0.35), (x + 0.35, h + 0.7, z + 0.35), col))
        out.append(((cx - 0.8, h + 0.7, cz - 0.8), (cx + 0.8, h + 2.2, cz + 0.8), CRANE))  # cab top
        hx, hz = cx + dx * 13, cz + dz * 13
        hook_y = max(h - 9 - 3 * math.sin(t * 0.8), 3)
        out.append(((hx - 0.04, hook_y, hz - 0.04), (hx + 0.04, h, hz + 0.04), RAIL))
        out.append(((hx - 0.6, hook_y - 0.6, hz - 0.6), (hx + 0.6, hook_y, hz + 0.6), CONCRETE))
    return out


# ---------------------------------------------------------------- camera
TARGET = np.array([7.0, 9.5, 4.8])
CX, CY = 0.66, 0.50
FOCAL = 1.30 * HS


def camera(t):
    k = smooth(t / T_BUILD_END)
    az = math.radians(-42 + 58 * k)        # swings from front-left to front-right
    el = math.radians(6 + 5 * k)
    dist = 47 - 8 * k
    eye = TARGET + dist * np.array([math.sin(az) * math.cos(el), math.sin(el), -math.cos(az) * math.cos(el)])
    fwd = TARGET - eye; fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, [0, 1, 0]); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    return eye, fwd, right, up


def projector(t):
    eye, fwd, right, up = camera(t)

    def proj(pts):
        d = np.asarray(pts, float) - eye
        z = d @ fwd
        return np.stack([WS * CX + FOCAL * (d @ right) / z, HS * CY - FOCAL * (d @ up) / z], -1), z
    return proj, eye, fwd, up


# ---------------------------------------------------------------- raster
FACES = [([0, 2, 6, 4], (0, 0, -1)), ([1, 5, 7, 3], (0, 0, 1)), ([0, 1, 3, 2], (-1, 0, 0)),
         ([4, 6, 7, 5], (1, 0, 0)), ([2, 3, 7, 6], (0, 1, 0)), ([0, 4, 5, 1], (0, -1, 0))]


def corners(lo, hi):
    return np.array([[(lo, hi)[i][0], (lo, hi)[j][1], (lo, hi)[k][2]]
                     for i in (0, 1) for j in (0, 1) for k in (0, 1)])
# index = i*4 + j*2 + k  (x,y,z bits)


def fix_faces():
    # map face index lists (x bit 4, y bit 2, z bit 1)
    return [([0, 4, 6, 2], (0, 0, -1)), ([1, 3, 7, 5], (0, 0, 1)), ([0, 2, 3, 1], (-1, 0, 0)),
            ([4, 5, 7, 6], (1, 0, 0)), ([2, 6, 7, 3], (0, 1, 0)), ([0, 1, 5, 4], (0, -1, 0))]


FACES = fix_faces()


def raster_tri(img, zb, p, iz, col):
    x0 = max(int(math.floor(p[:, 0].min())), 0); x1 = min(int(math.ceil(p[:, 0].max())) + 1, WS)
    y0 = max(int(math.floor(p[:, 1].min())), 0); y1 = min(int(math.ceil(p[:, 1].max())) + 1, HS)
    if x0 >= x1 or y0 >= y1:
        return
    xs = np.arange(x0, x1, dtype=np.float32) + 0.5
    ys = np.arange(y0, y1, dtype=np.float32)[:, None] + 0.5
    (ax, ay), (bx, by), (cx, cy) = p
    area = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
    if abs(area) < 1e-6:
        return
    w0 = ((bx - xs) * (cy - ys) - (by - ys) * (cx - xs)) / area
    w1 = ((cx - xs) * (ay - ys) - (cy - ys) * (ax - xs)) / area
    w2 = 1 - w0 - w1
    inside = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
    if not inside.any():
        return
    d = w0 * iz[0] + w1 * iz[1] + w2 * iz[2]
    zr = zb[y0:y1, x0:x1]
    m = inside & (d > zr)
    zr[m] = d[m]
    img[y0:y1, x0:x1][m] = col


def shade(col, n):
    k = 0.70 + 0.38 * max(0.0, float(np.dot(n, SUN)))
    return np.clip(np.array(col) * k, 0, 255)


# ---------------------------------------------------------------- frame
def render(t):
    proj, eye, fwd, up = projector(t)
    # sky + ground gradient split at the horizon
    hd = np.array([fwd[0], 0, fwd[2]]); hd /= np.linalg.norm(hd)
    right = np.cross(fwd, [0, 1, 0]); right /= np.linalg.norm(right)
    hy = HS * CY - FOCAL * (hd @ up) / (hd @ fwd)
    rows = np.arange(HS, dtype=np.float32)[:, None]
    sky_k = np.clip(rows / max(hy, 1), 0, 1)[..., None]
    sky = SKY_TOP * (1 - sky_k) + SKY_HZ * sky_k
    g_k = np.clip((rows - hy) / (HS - hy), 0, 1)[..., None] ** 0.6
    ground = GRASS_FAR * (1 - g_k) + GRASS_NEAR * g_k
    bg = np.where(rows[..., None] < hy, sky, ground)
    img = np.repeat(bg, WS, axis=1).astype(np.float32)

    pil = Image.fromarray(img.astype(np.uint8))
    dr = ImageDraw.Draw(pil)
    # plot: earth turning into paving + lawn once the building is done
    pave = smooth((t - 14.2) / 1.4)
    plot_col = tuple(int(v) for v in EARTH * (1 - pave) + PAVED * pave)
    pts, _ = proj([(px0, 0, pz0), (px1, 0, pz0), (px1, 0, pz1), (px0, 0, pz1)])
    dr.polygon([tuple(q) for q in pts], fill=plot_col)
    if pave > 0:
        lawn = tuple(int(v) for v in EARTH * (1 - pave) + np.array([96, 140, 72]) * pave)
        for lx0, lx1 in ((px0 + 0.6, -1.2), (13.8, px1 - 0.6)):
            pts, _ = proj([(lx0, 0, pz0 + 0.8), (lx1, 0, pz0 + 0.8), (lx1, 0, -2.2), (lx0, 0, -2.2)])
            dr.polygon([tuple(q) for q in pts], fill=lawn)
    # a line of trees behind the plot (drawn far to near)
    trees = []
    for x, z, r in TREES:
        (b, _z) = proj([(x, 0, z)]); (tp, _) = proj([(x, r * 2.6, z)])
        if _z[0] > 1:
            trees.append((_z[0], b[0], tp[0], r))
    for _z, b, tp, r in sorted(trees, key=lambda q: -q[0]):
        rad = FOCAL * r / _z
        dr.line([tuple(b), tuple(tp)], fill=(92, 70, 50), width=max(2, int(rad * 0.18)))
        for ox, oy, rr, col in ((0, 0, 1.0, (58, 96, 52)), (-0.35, 0.25, 0.7, (66, 108, 58)), (0.3, 0.3, 0.65, (52, 88, 46))):
            cx_, cy_ = tp[0] + ox * rad, tp[1] + oy * rad
            dr.ellipse([cx_ - rad * rr, cy_ - rad * rr * 1.1, cx_ + rad * rr, cy_ + rad * rr * 0.9], fill=col)

    # survey pegs/strings before the footings
    if t < 2.4:
        a = 1 - smooth((t - 1.6) / 0.8)
        for z in (-0.5, 9.6 + 0.5):
            pts, _ = proj([(-0.5, 0.02, z), (BW + 0.5, 0.02, z)])
            dr.line([tuple(q) for q in pts], fill=(250, 250, 250) if a > 0.5 else plot_col, width=2 * SS)
        for x in (-0.5, BW + 0.5):
            pts, _ = proj([(x, 0.02, -0.5), (x, 0.02, BD + 0.5)])
            dr.line([tuple(q) for q in pts], fill=(250, 250, 250) if a > 0.5 else plot_col, width=2 * SS)

    # gather visible boxes
    boxes = []
    for b in BOXES:
        r = b.at(t)
        if r:
            boxes.append((r[0], r[1], b.col))
    for lo, hi, c in crane_boxes(t):
        boxes.append((np.array(lo, float), np.array(hi, float), c))

    # shadows on the ground (project along the sun)
    sh = Image.new("L", pil.size, 0); sd = ImageDraw.Draw(sh)
    for lo, hi, c in boxes:
        cs = corners(lo, hi)
        g = cs - np.outer(cs[:, 1] / SUN[1], SUN)
        p2, z = proj(g)
        if (z <= 1).any():
            continue
        try:
            from scipy.spatial import ConvexHull  # noqa
        except Exception:
            pass
        hull = convex_hull([tuple(q) for q in p2])
        sd.polygon(hull, fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(3 * SS))
    pil = Image.composite(Image.new("RGB", pil.size, (40, 46, 40)), pil, sh.point(lambda v: int(v * 0.55)))
    img = np.asarray(pil).astype(np.float32).copy()

    zb = np.zeros((HS, WS), np.float32)
    for lo, hi, c in boxes:
        cs = corners(lo, hi)
        p2, z = proj(cs)
        if (z <= 0.5).any():
            continue
        iz = 1.0 / z
        for idx, n in FACES:
            n = np.array(n, float)
            fc = cs[idx].mean(0)
            if np.dot(n, eye - fc) <= 0:
                continue
            col = shade(c, n)
            a, b, cc, d = idx
            raster_tri(img, zb, p2[[a, b, cc]], iz[[a, b, cc]], col)
            raster_tri(img, zb, p2[[a, cc, d]], iz[[a, cc, d]], col)

    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
    return out


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


# ---------------------------------------------------------------- photo ending
def photo_frame(photo, k):
    """Real render, cover-fit to 16:9 with a slow zoom (k: 0..1)."""
    s = 1.0 + 0.07 * k
    pw, ph = photo.size
    scale = max(W / pw, H / ph) * s
    im = photo.resize((int(pw * scale), int(ph * scale)), Image.LANCZOS)
    x = (im.width - W) // 2
    y = int((im.height - H) * 0.45)
    return im.crop((x, y, x + W, y + H))


def main():
    mode = sys.argv[1]
    if mode == "preview":
        out = sys.argv[2]
        for ts in sys.argv[3:]:
            render(float(ts)).save(f"{out}/b_{float(ts):05.1f}.jpg", quality=85)
        return
    import imageio_ffmpeg
    out_mp4, poster, photo_path = sys.argv[2], sys.argv[3], sys.argv[4]
    photo = Image.open(photo_path).convert("RGB")
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [ff, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", "-an", out_mp4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    n = int(T_TOTAL * FPS)
    first = render(0.0)
    last_build = None
    for f in range(n):
        t = f / FPS
        if t <= T_BUILD_END:
            frame = render(t)
            last_build = frame
            if abs(t - 15.6) < 0.5 / FPS:
                frame.save(poster, quality=84)
            if t > 15.0:  # start dissolving into the real render
                a = smooth((t - 15.0) / 1.0)
                frame = Image.blend(frame, photo_frame(photo, (t - 15.0) / 5.0), a)
        else:
            ph = photo_frame(photo, (t - 15.0) / 5.0)
            if t > 19.0:  # back to the empty plot for a smooth loop
                ph = Image.blend(ph, first, smooth((t - 19.0) / 1.0))
            frame = ph
        p.stdin.write(frame.tobytes())
        if f % 60 == 0:
            print(f"frame {f}/{n}", flush=True)
    p.stdin.close(); p.wait()
    print("done", p.returncode)


if __name__ == "__main__":
    main()
