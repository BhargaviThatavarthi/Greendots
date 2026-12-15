"""3D model of the GreenDots Rainbow Nagar apartment, turning slowly
(seamless loop) for the website's background video.

python tools/house_video.py preview <outdir> t1 t2 ...
python tools/house_video.py video <out.mp4> <poster.jpg>
"""
import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, SS = 1600, 900, 2
WS, HS = W * SS, H * SS
FPS, T = 30, 16.0

# ------------------------------------------------------------ palette
SKY_TOP, SKY_HZ = np.array([104, 150, 196]), np.array([214, 228, 236])
FRAME = (180, 182, 180)       # light-grey balcony frames
BODY = (108, 110, 110)        # dark grey walls
WHITE = (238, 238, 234)
INNER = (226, 226, 222)
CEIL = (120, 122, 124)
WIN = (34, 34, 36)
GLASSIN = (78, 92, 104)
RAILG = (206, 222, 224)
WOOD = (204, 128, 40)
WOODDK = (96, 58, 26)
PILLAR = (150, 150, 148)
GOLD = (206, 160, 60)
SIGN = (24, 110, 48)
PLANT = (74, 128, 60)
ROAD, WALK, PAVE = (88, 90, 92), (196, 194, 186), (170, 170, 164)
LAMP = (30, 30, 32)
LIGHT = (255, 250, 228)

SUN = np.array([-0.35, 0.72, -0.6]); SUN /= np.linalg.norm(SUN)


class Box:
    __slots__ = ("lo", "hi", "col", "em")

    def __init__(self, lo, hi, col, em=False):
        self.lo, self.hi, self.col, self.em = np.array(lo, float), np.array(hi, float), col, em


B = []


def box(lo, hi, col, em=False):
    B.append(Box(lo, hi, col, em))


# ------------------------------------------------------------ the house
FLOOR0, FH, N_FLOORS = 3.2, 3.1, 5
TOP = FLOOR0 + FH * N_FLOORS

# stilt floor: slab, white columns, paving
box((0.6, 2.9, -0.6), (15.4, 3.2, 15.0), WHITE)
for x in (0.8, 5.2, 8.4, 11.6, 14.9):
    for z in (-0.4, 5.0, 10.0, 14.4):
        box((x, 0.0, z), (x + 0.5, 2.9, z + 0.5), WHITE)
box((0.4, 0.0, -1.0), (15.6, 0.12, 15.2), PAVE)
box((5.6, 0.12, 9.0), (8.0, 2.9, 14.6), WHITE)            # lift / stair core

# main dark-grey body behind the frames, rear white block, roof
box((0.6, FLOOR0, 1.6), (15.4, TOP + 0.4, 7.2), BODY)
box((1.4, FLOOR0, 7.2), (15.0, TOP + 0.9, 15.0), WHITE)
box((5.4, TOP + 0.9, 9.0), (8.4, TOP + 3.4, 13.0), WHITE)  # stair room
for k in range(N_FLOORS):                                   # rear ledges + windows on the right side
    y = FLOOR0 + FH * k
    box((15.0, y + 2.9, 7.6), (15.6, y + 3.1, 14.6), WHITE)
    box((15.0, y + 0.9, 9.0), (15.08, y + 2.3, 10.6), WIN)
    box((15.0, y + 0.9, 12.0), (15.08, y + 2.3, 13.4), WIN)
    box((15.4, y + 0.9, 4.0), (15.48, y + 2.4, 5.4), WIN)   # small window on dark side wall
box((15.4, FLOOR0, 2.0), (15.7, TOP + 0.4, 2.9), WOOD)       # tall wooden strip on the corner
box((15.0, FLOOR0, 14.4), (15.3, TOP + 0.9, 15.2), WOOD)


def balcony_frame(x0, x1, k, slat_left):
    yb = FLOOR0 + FH * k + 0.05
    yt = yb + FH - 0.1
    z0, z1, t = -1.3, 1.6, 0.42
    box((x0, yt - t, z0), (x1, yt, z1), FRAME)               # top
    box((x0, yb, z0), (x1, yb + t, z1), FRAME)               # bottom
    box((x0, yb, z0), (x0 + t, yt, z1), FRAME)               # left
    box((x1 - t, yb, z0), (x1, yt, z1), FRAME)               # right
    ix0, ix1, iy0, iy1 = x0 + t, x1 - t, yb + t, yt - t
    box((ix0, iy0, 1.42), (ix1, iy1, 1.6), INNER)            # back wall
    box((ix0, iy1 - 0.02, -1.25), (ix1, iy1, 1.42), CEIL)    # ceiling
    for i in range(3):                                       # star lights in the ceiling
        lx = ix0 + (ix1 - ix0) * (0.22 + 0.28 * i)
        box((lx - 0.09, iy1 - 0.06, -0.35), (lx + 0.09, iy1 - 0.02, -0.17), LIGHT, em=True)
    xm = ix0 + (ix1 - ix0) * 0.48                            # white partition
    box((xm, iy0, -0.5), (xm + 0.32, iy1, 1.42), WHITE)
    for a, b in ((ix0, xm), (xm + 0.32, ix1)):               # sliding windows on the back wall
        wa, wb = a + (b - a) * 0.3, a + (b - a) * 0.85
        box((wa, iy0 + 0.25, 1.36), (wb, iy0 + 1.95, 1.42), WIN)
        box((wa + 0.07, iy0 + 0.32, 1.33), (wb - 0.07, iy0 + 1.88, 1.36), GLASSIN)
        box(((wa + wb) / 2 - 0.03, iy0 + 0.3, 1.31), ((wa + wb) / 2 + 0.03, iy0 + 1.9, 1.33), WIN)
    # wooden slat screen on one side
    pw = 1.75
    sa, sb = (ix0, ix0 + pw) if slat_left else (ix1 - pw, ix1)
    box((sa, iy0, -1.0), (sb, iy1, -0.95), WOODDK)
    n = 9
    for i in range(n):
        sx = sa + 0.03 + i * (pw - 0.06) / n
        box((sx, iy0, -1.14), (sx + 0.12, iy1, -1.0), WOOD)
    # glass railing across the rest
    ra, rb = (sb, ix1) if slat_left else (ix0, sa)
    box((ra, iy0, -1.12), (rb, iy0 + 1.05, -1.06), RAILG)
    box((ra, iy0 + 1.05, -1.14), (rb, iy0 + 1.1, -1.04), WIN)


for k in range(N_FLOORS):
    shift = 0.45 if k % 2 else 0.0
    balcony_frame(0.9 + shift, 7.6 + shift, k, slat_left=(k % 2 == 0))
    rx0 = 8.25 + (0.0 if k % 2 else 0.45)
    balcony_frame(rx0, rx0 + 6.95, k, slat_left=(k % 2 == 1))

# compound: wooden gates, pillar with gold number plate + round green sign, white wall
GZ = -5.0
box((0.4, 0, GZ), (7.1, 0.25, GZ + 0.3), PILLAR)
box((8.9, 0, GZ), (15.6, 0.25, GZ + 0.3), PILLAR)
for a, b in ((0.4, 7.1), (8.9, 15.6)):
    box((a, 0.25, GZ + 0.12), (b, 1.95, GZ + 0.18), WOODDK)
    x = a + 0.05
    while x < b - 0.12:
        box((x, 0.25, GZ + 0.02), (x + 0.1, 1.95, GZ + 0.12), WOOD)
        x += 0.19
box((7.1, 0, GZ - 0.2), (8.9, 2.7, GZ + 0.4), PILLAR)
box((7.25, 1.0, GZ - 0.26), (7.6, 2.45, GZ - 0.2), GOLD)
cx_, cy_, r_ = 8.25, 1.65, 0.6
for i in range(12):                                          # disc made of thin rows
    y0 = cy_ - r_ + i * (2 * r_ / 12)
    yc = y0 + r_ / 12
    half = math.sqrt(max(r_ * r_ - (yc - cy_) ** 2, 0))
    box((cx_ - half, y0, GZ - 0.3), (cx_ + half, y0 + 2 * r_ / 12 + 0.01, GZ - 0.2), SIGN)
box((cx_ - 0.3, cy_ + 0.05, GZ - 0.32), (cx_ + 0.3, cy_ + 0.14, GZ - 0.3), WHITE)   # "GREEN"
box((cx_ - 0.24, cy_ - 0.2, GZ - 0.32), (cx_ + 0.24, cy_ - 0.11, GZ - 0.3), WHITE)  # "DOTS"
box((15.6, 0, GZ), (27.0, 2.3, GZ + 0.3), WHITE)
box((-8.0, 0, GZ), (0.4, 2.3, GZ + 0.3), WHITE)
for x in (1.0, 4.5, 9.5, 13.0, 17.0, 21.0):                   # planters
    box((x, 0, GZ - 1.0), (x + 1.6, 0.45, GZ - 0.3), PILLAR)
    box((x + 0.1, 0.45, GZ - 0.95), (x + 1.5, 0.95, GZ - 0.35), PLANT)
# street lamp
LX, LZ = 17.3, GZ - 1.6
box((LX, 0, LZ), (LX + 0.16, 8.2, LZ + 0.16), LAMP)
box((LX - 1.2, 8.0, LZ - 0.45), (LX + 0.3, 8.25, LZ + 0.6), LAMP)
box((LX - 1.1, 7.96, LZ - 0.35), (LX + 0.2, 8.0, LZ + 0.5), LIGHT, em=True)
# ground: sidewalk + road + garden strip
box((-30, -0.05, GZ - 2.2), (40, 0.05, GZ), WALK)
box((-30, -0.06, GZ - 14), (40, 0.0, GZ - 2.2), ROAD)
for x in range(-28, 40, 6):
    box((x, 0.0, GZ - 8.2), (x + 3, 0.02, GZ - 8.0), (230, 230, 225))

# trees (sprites, depth-tested): (x, z, height, radius)
TREES = [(-4.5, 1.0, 7.5, 2.6), (-6.5, 7.0, 9.0, 3.0), (-3.0, 12.0, 6.5, 2.4), (19.0, 4.0, 6.8, 2.5),
         (21.5, 10.0, 8.5, 3.0), (18.5, 15.0, 7.0, 2.6), (3.0, 20.0, 9.0, 3.2), (11.0, 21.0, 10.0, 3.4),
         (-8.0, 18.0, 8.0, 3.0), (26.0, 18.0, 9.0, 3.2), (-12.0, 2.0, 6.0, 2.4)]
PALMS = []
_r = np.random.default_rng(5)
TREES += [(float(x), float(z), float(h), float(r)) for x, z, h, r in
          zip(_r.uniform(-60, 70, 40), _r.uniform(32, 60, 40), _r.uniform(7, 12, 40), _r.uniform(2.6, 4.2, 40))]

# ------------------------------------------------------------ camera
TARGET = np.array([8.2, 10.2, 3.0])
CX, CY = 0.66, 0.53
FOCAL = 1.12 * HS


def camera(t):
    ph = 2 * math.pi * t / T
    az = math.radians(16 + 24 * math.sin(ph))
    el = math.radians(-9.0 + 2.5 * math.sin(ph + 1.3))
    dist = 33 + 2.0 * math.cos(ph)
    eye = TARGET + dist * np.array([math.sin(az) * math.cos(el), math.sin(el), -math.cos(az) * math.cos(el)])
    fwd = TARGET - eye; fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, [0, 1, 0]); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    return eye, fwd, right, up


# ------------------------------------------------------------ raster
FACES = [([0, 4, 6, 2], (0, 0, -1)), ([1, 3, 7, 5], (0, 0, 1)), ([0, 2, 3, 1], (-1, 0, 0)),
         ([4, 5, 7, 6], (1, 0, 0)), ([2, 6, 7, 3], (0, 1, 0)), ([0, 1, 5, 4], (0, -1, 0))]


def corners(lo, hi):
    return np.array([[(lo, hi)[i][0], (lo, hi)[j][1], (lo, hi)[k][2]]
                     for i in (0, 1) for j in (0, 1) for k in (0, 1)])


def raster_tri(img, zb, gl, p, iz, col, em):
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
    gl[y0:y1, x0:x1][m] = 1.0 if em else 0.0


def shade(col, n, em):
    if em:
        return np.array(col, float)
    k = 0.66 + 0.42 * max(0.0, float(np.dot(n, SUN)))
    if n[1] < 0:
        k = 0.62                      # undersides
    return np.clip(np.array(col) * k, 0, 255)


def sprite(img, zb, cx, cy, rx, ry, depth, col):
    x0, x1 = max(int(cx - rx), 0), min(int(cx + rx) + 1, WS)
    y0, y1 = max(int(cy - ry), 0), min(int(cy + ry) + 1, HS)
    if x0 >= x1 or y0 >= y1:
        return
    xs = (np.arange(x0, x1) + 0.5 - cx) / rx
    ys = (np.arange(y0, y1)[:, None] + 0.5 - cy) / ry
    inside = xs * xs + ys * ys <= 1.0
    zr = zb[y0:y1, x0:x1]
    m = inside & (1.0 / depth > zr)
    zr[m] = 1.0 / depth
    # simple shading: lighter on the upper-left
    k = (0.85 + 0.25 * np.clip(-(xs * 0.5 + ys * 0.8), -1, 1))[..., None]
    shaded = np.clip(np.array(col, np.float32) * k, 0, 255)
    img[y0:y1, x0:x1][m] = np.broadcast_to(shaded, inside.shape + (3,))[m]


# static sky with soft clouds
def make_sky():
    rows = np.linspace(0, 1, HS, dtype=np.float32)[:, None, None]
    sky = (SKY_TOP * (1 - rows) + SKY_HZ * rows).repeat(WS, axis=1)
    im = Image.fromarray(sky.astype(np.uint8))
    cl = Image.new("L", im.size, 0); d = ImageDraw.Draw(cl)
    rng = np.random.default_rng(11)
    for _ in range(14):
        x, y = rng.uniform(0, WS), rng.uniform(0.05, 0.45) * HS
        w, h = rng.uniform(250, 600) * SS, rng.uniform(40, 90) * SS
        d.ellipse([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=int(rng.uniform(90, 170)))
    cl = cl.filter(ImageFilter.GaussianBlur(40 * SS))
    return Image.composite(Image.new("RGB", im.size, (250, 252, 255)), im, cl)


SKY = None


def render(t):
    global SKY
    if SKY is None:
        SKY = np.asarray(make_sky()).astype(np.float32)
    eye, fwd, right, up = camera(t)

    def proj(pts):
        dd = np.asarray(pts, float) - eye
        z = dd @ fwd
        return np.stack([WS * CX + FOCAL * (dd @ right) / z, HS * CY - FOCAL * (dd @ up) / z], -1), z

    img = SKY.copy()
    # distant ground below the horizon
    hd = np.array([fwd[0], 0, fwd[2]]); hd /= np.linalg.norm(hd)
    hy = int(HS * CY - FOCAL * (hd @ up) / (hd @ fwd))
    if hy < HS:
        g = np.linspace(0, 1, HS - max(hy, 0), dtype=np.float32)[:, None, None]
        img[max(hy, 0):] = np.array([150, 166, 140]) * (1 - g) + np.array([92, 104, 86]) * g

    zb = np.zeros((HS, WS), np.float32)
    gl = np.zeros((HS, WS), np.float32)
    for bx in B:
        cs = corners(bx.lo, bx.hi)
        p2, z = proj(cs)
        if (z <= 0.5).any():
            continue
        iz = 1.0 / z
        for idx, n in FACES:
            n = np.array(n, float)
            if np.dot(n, eye - cs[idx].mean(0)) <= 0:
                continue
            col = shade(bx.col, n, bx.em)
            a, b_, c, d = idx
            raster_tri(img, zb, gl, p2[[a, b_, c]], iz[[a, b_, c]], col, bx.em)
            raster_tri(img, zb, gl, p2[[a, c, d]], iz[[a, c, d]], col, bx.em)

    # trees: trunk + three canopy blobs, depth-tested
    for x, z, h, r in TREES:
        (b2, bz) = proj([(x, 0, z)]); (t2, tz) = proj([(x, h * 0.62, z)])
        if bz[0] < 1:
            continue
        dep = bz[0]
        rad = FOCAL * r / dep
        tw = max(2.0, rad * 0.09)
        sprite(img, zb, b2[0][0], (b2[0][1] + t2[0][1]) / 2, tw, abs(b2[0][1] - t2[0][1]) / 2, dep + 0.2, (96, 74, 52))
        for ox, oy, rr, col in ((0, 0, 1.0, (64, 104, 56)), (-0.45, 0.35, 0.72, (74, 118, 62)),
                                (0.5, 0.3, 0.7, (58, 94, 50)), (0.05, -0.55, 0.62, (84, 128, 68))):
            sprite(img, zb, t2[0][0] + ox * rad, t2[0][1] + oy * rad, rad * rr, rad * rr * 0.92, dep - r * 0.3, col)
    for x, z, h in PALMS:
        (b2, bz) = proj([(x, 0, z)]); (t2, tz) = proj([(x, h, z)])
        if bz[0] < 1:
            continue
        dep = bz[0]
        sprite(img, zb, b2[0][0], (b2[0][1] + t2[0][1]) / 2, FOCAL * 0.18 / dep, abs(b2[0][1] - t2[0][1]) / 2, dep, (120, 100, 70))
        for k in range(7):
            a = k / 7 * 2 * math.pi
            rad = FOCAL * 1.5 / dep
            sprite(img, zb, t2[0][0] + math.cos(a) * rad, t2[0][1] + abs(math.sin(a)) * rad * 0.35, rad * 0.95, rad * 0.22, dep - 0.5, (70, 118, 60))

    # glow for the ceiling star lights and the lamp
    glow = Image.fromarray((gl * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5 * SS))
    g = np.asarray(glow).astype(np.float32)[..., None] / 255.0
    img = np.clip(img + g * np.array([255, 245, 210]) * 1.6, 0, 255)

    out = Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.LANCZOS)
    return out


def main():
    mode = sys.argv[1]
    if mode == "preview":
        out = sys.argv[2]
        for ts in sys.argv[3:]:
            render(float(ts)).save(f"{out}/h_{float(ts):05.1f}.jpg", quality=86)
        return
    import imageio_ffmpeg
    out_mp4, poster = sys.argv[2], sys.argv[3]
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [ff, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", "-an", out_mp4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    n = int(T * FPS)
    for f in range(n):
        im = render(f / FPS)
        if f == 0:
            im.save(poster, quality=84)
        p.stdin.write(im.tobytes())
        if f % 60 == 0:
            print(f"frame {f}/{n}", flush=True)
    p.stdin.close(); p.wait()
    print("done", p.returncode)


if __name__ == "__main__":
    main()
