"""Widens the hero video so the house sits on the right and natural scenery
(sky, trees, lawn, fence, road) continues on the left, behind the text.

    pip install opencv-python-headless imageio-ffmpeg
    python tools/extend_hero_video.py

Reads  video/greendots-hero.mp4   (1280x720)
Writes video/greendots-hero-wide.mp4 and its poster (1600x720)

The added part is built from the video's own first and last frames. Camera
movement is tracked on every frame so the added scenery moves with the house.
The fence measurements below are specific to this video.
"""
import subprocess
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np

VIDEO = Path(__file__).resolve().parent.parent / "video"
EXT, KEEP, FEATHER = 500, 1100, 30          # added width, original width kept, blend width
POST, PERIOD, RISE = 5, 115, 2.2            # fence in last frame: first post x, repeat, slope per repeat
F_TOP, F_BASE = 541, 651                    # fence top / kerb bottom in last frame
KERB0 = 496                                 # kerb bottom in first frame
REVEAL = (9, 26)                            # frames over which the added fence builds leftwards

cap = cv2.VideoCapture(str(VIDEO / "greendots-hero.mp4"))
fps = cap.get(cv2.CAP_PROP_FPS)
frames = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    frames.append(f)
N, H = len(frames), frames[0].shape[0]

# ---------------------------------------------------------------- camera tracking
sift = cv2.SIFT_create(6000, contrastThreshold=.01)


def feats(im, x1, y0, y1):
    mask = np.zeros(im.shape[:2], np.uint8)
    mask[y0:y1, :x1] = 255
    return sift.detectAndCompute(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), mask)


def fit(a, b):
    pairs = cv2.BFMatcher().knnMatch(a[1], b[1], k=2)
    good = [m[0] for m in pairs if len(m) == 2 and m[0].distance < .78 * m[1].distance]
    if len(good) < 8:
        return None
    p = np.float32([a[0][m.queryIdx].pt for m in good])
    q = np.float32([b[0][m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(p, q, ransacReprojThreshold=3)
    return None if M is None or inl.sum() < 8 else (M[0, 0], M[1, 0], M[0, 2], M[1, 2])


def track(ref, box_ref, box, start):
    """(scale, rotation, tx, ty) from ref to every frame, gaps filled and smoothed."""
    a = feats(ref, *box_ref)
    ks, vals = [], []
    for k in range(start, N):
        v = fit(a, feats(frames[k], *box))
        if v and .85 < v[0] < 1.3 and abs(v[1]) < .15:
            ks.append(k); vals.append(v)
    vals = np.array(vals)
    full = np.stack([np.interp(np.arange(N), ks, vals[:, i]) for i in range(4)], 1)
    med = np.stack([np.median(full[max(0, k - 4):k + 5], axis=0) for k in range(N)])
    pad = np.pad(med, ((9, 9), (0, 0)), mode="edge")
    g = np.exp(-.5 * (np.arange(-9, 10) / 3.5) ** 2); g /= g.sum()
    return np.stack([np.convolve(pad[:, i], g, "valid") for i in range(4)], 1)


far_t = track(frames[0], (330, 0, 400), (185, 0, 640), 0)
fence_t = track(frames[-1], (137, 545, 655), (180, 380, 720), 12)

# ---------------------------------------------------------------- source plates
# First frame with the dirt plot and ramp replaced by the clean lawn at its left
plate = frames[0].astype(np.float32)
u = np.arange(plate.shape[1])
tri = np.abs((u + 150) % 300 - 150)
lawn = plate[:, tri]
w = np.interp(np.arange(H), [392, 404, 506, 512], [0, 1, 1, 0])[:, None, None]
w = w * np.interp(u, [120, 150], [0, 1])[None, :, None]
plate = (plate * (1 - w) + lawn * w).astype(np.float32)
last = frames[-1].astype(np.float32)

X, Y = np.meshgrid(np.arange(-EXT, FEATHER, dtype=np.float32), np.arange(H, dtype=np.float32))


def inverse(t, damp=1.0):
    a, b, tx, ty = t
    b *= damp
    d = a * a + b * b
    dx, dy = X - tx, Y - ty
    return (a * dx + b * dy) / d, (a * dy - b * dx) / d


def sample(im, mx, my):
    return cv2.remap(im, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)


def smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def render(k):
    frame = frames[k].astype(np.float32)
    # sky, trees and lawn
    mx, my = inverse(far_t[k], .35)
    out = sample(plate, np.abs(mx), np.abs(my))
    # near the join, continue the clouds of this exact frame
    sky = smooth((165 - my) / 45) * smooth((X + 150) / 90)
    out += (sample(frame, np.abs(X), Y) - out) * sky[..., None]
    # fence and road, repeated post by post
    fx, fy = inverse(fence_t[k])
    reps = np.floor((fx - POST) / PERIOD)
    reps = np.minimum(reps, 0)
    sx, sy = fx - reps * PERIOD, fy - reps * RISE
    road = sample(plate, np.abs(fx), np.maximum(KERB0 + (sy - F_BASE), KERB0 + 1))
    fence = sample(last, sx, np.minimum(sy, F_BASE + 2))
    a_road = smooth((sy - F_BASE + 1) / 2)[..., None]
    a_fence = smooth((sy - F_TOP + 1) / 2)[..., None]
    layer = fence * (1 - a_road) + road * a_road
    edge = np.interp(k, REVEAL, (FEATHER + 40, -EXT - 60))
    shown = smooth((X - edge) / 40)[..., None] if k < REVEAL[1] else 1.0
    out = out * (1 - a_fence * shown) + layer * a_fence * shown
    # match brightness and colour to the original at the join, row by row
    ref = frame[:, :FEATHER].mean(1)
    own = out[:, EXT:].mean(1)
    g = cv2.GaussianBlur(ref[None], (0, 0), 18) / (cv2.GaussianBlur(own[None], (0, 0), 18) + 1e-3)
    g = np.clip(g[0], .8, 1.25)[:, None]
    overall = g.mean(axis=(0, 2), keepdims=True)
    near = smooth((X + 170) / 170)[..., None]      # exact match at the join, even tone further out
    out = out * (overall + (g - overall) * near)
    # join
    a = smooth(np.arange(FEATHER) / (FEATHER - 1))[None, :, None]
    frame[:, :FEATHER] = out[:, EXT:] * (1 - a) + frame[:, :FEATHER] * a
    return np.clip(np.hstack([out[:, :EXT], frame[:, :KEEP]]), 0, 255).astype(np.uint8)


if __name__ == "__main__":
    dst = VIDEO / "greendots-hero-wide.mp4"
    enc = subprocess.Popen(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
         "-s", f"{EXT + KEEP}x{H}", "-r", str(fps), "-i", "-", "-an", "-c:v", "libx264", "-preset", "slow",
         "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dst)], stdin=subprocess.PIPE)
    for k in range(N):
        im = render(k)
        if k == 0:
            cv2.imwrite(str(VIDEO / "greendots-hero-wide-poster.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 85])
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg failed")
    print("wrote", dst.name, f"{dst.stat().st_size / 1e6:.1f} MB")
