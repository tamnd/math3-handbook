"""Helpers of G24, Chapter 12: long lines through several points, and labels in the widest free sector.

    Lines(cv)                           a record of the segments drawn on the canvas cv
    Lines.span(pts, ..., circles=())    the segment along the line of the collinear points pts, a little longer
                                        at each end that is not on one of the circles
    Lines.seg(P, Q, ...)                the segment PQ, recorded
    Lines.free(P, circles=())           the direction (degrees) of the middle of the widest sector at P that no
                                        recorded segment through P enters; for a circle through P, only the sectors
                                        outside it count, and its tangent at P bounds them

Run `python3 g24pbf.py` for the self-test.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g24kit import dist, orient, pt  # noqa: E402


class Lines:
    def __init__(self, cv):
        self.cv = cv
        self.segs = []

    def seg(self, P, Q, **kw):
        self.segs.append((np.asarray(P, float), np.asarray(Q, float)))
        self.cv.segment(P, Q, **kw)

    def span(self, pts, color="muted", width=0.5, ext=0.12, dash="solid", circles=()):
        p0, p1 = np.asarray(pts[0], float), np.asarray(pts[1], float)
        u = (p1 - p0) / dist(p1, p0)
        ts = [float(np.dot(np.asarray(P, float) - p0, u)) for P in pts]
        lo, hi = min(ts), max(ts)

        def on(t):
            Q = p0 + t * u
            return any(abs(dist(Q, O) - r) < 1e-6 for O, r in circles)

        lo -= 0 if on(lo) else ext
        hi += 0 if on(hi) else ext
        self.seg(p0 + lo * u, p0 + hi * u, color=color, width=width, dash=dash)

    def free(self, P, circles=()):
        P = np.asarray(P, float)
        dirs = []
        for q0, q1 in self.segs:
            if abs(orient(q0, q1, P)) / dist(q0, q1) < 1e-6:
                for q in (q0, q1):
                    if dist(q, P) > 1e-6:
                        dirs.append(np.degrees(np.arctan2(q[1] - P[1], q[0] - P[0])))
        outs = []
        for O, r in circles:
            if abs(dist(P, O) - r) < 1e-6:
                t = np.degrees(np.arctan2(P[1] - O[1], P[0] - O[0]))
                dirs += [t + 90, t - 90]
                outs.append(t)
        if not dirs:
            return 90.0
        dirs = sorted({round(d % 360, 6) for d in dirs})
        if len(dirs) == 1:
            return float((dirs[0] + 180) % 360)
        gaps = [((dirs[(i + 1) % len(dirs)] - dirs[i]) % 360, dirs[i]) for i in range(len(dirs))]
        ok = [(g, d) for g, d in gaps if all(np.cos(np.radians(d + g / 2 - t)) > 0 for t in outs)]
        g, d = max(ok or gaps)
        return float((d + g / 2) % 360)


class _Fake:
    def segment(self, *a, **k):
        pass


if __name__ == "__main__":
    L = Lines(_Fake())
    L.seg(pt(-1, 0), pt(1, 0))
    L.seg(pt(0, -1), pt(0, 1))
    assert abs(L.free(pt(0, 0)) % 90 - 45) < 1e-9
    L2 = Lines(_Fake())
    L2.seg(pt(0, 1), pt(0, -0.5))
    assert abs(L2.free(pt(0, 1), [(pt(0, 0), 1.0)]) - 90) < 1e-9
    L2.seg(pt(0, 1), pt(0, -0.2))
    assert abs(L2.free(pt(0, 1), [(pt(0, 0), 1.0)]) - 90) < 1e-9
    print("g24pbf: self-test passed")
