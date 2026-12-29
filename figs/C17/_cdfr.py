"""C17, Chapter 9: helpers for the figures of cones in space.

A Sketch projects points of space to the page with the orthographic camera of mhb.figlib.space. It draws a curve in
space as visible pieces (solid) and hidden pieces (dashed): a point is hidden when the ray from it toward the eye
passes through the inside of the solid, a bounded convex set given by a test `inside(q)` that is true only for
points strictly inside. hull(pts) is the convex hull of points of the page, for the outline of a solid.
"""

import numpy as np

from mhb.figlib.space import Camera


class Sketch:
    def __init__(self, azimuth, elevation, inside, target=(0.0, 0.0, 0.0), reach=8.0):
        self.cam = Camera(azimuth, elevation, target)
        self.inside = inside
        self.steps = np.linspace(0.01, reach, 800)

    def P(self, p):
        q = self.cam.project(np.asarray(p, float))
        return (float(q[0]), float(q[1]))

    def visible(self, p):
        p = np.asarray(p, float)
        return not any(self.inside(p + s * self.cam.eye) for s in self.steps)

    def faces_eye(self, normal):
        """True if a face with this outward normal turns toward the eye."""
        return float(np.dot(normal, self.cam.eye)) > 0

    def curve(self, canvas, pts, color="ink", width=0.6, hidden=0.4):
        """Draw a curve in space: visible runs solid, hidden runs dashed and thinner."""
        pts = [np.asarray(p, float) for p in pts]
        vis = [self.visible(p) for p in pts]
        start = 0
        for i in range(1, len(pts) + 1):
            if i == len(pts) or vis[i] != vis[start]:
                run = pts[start:i + 1] if i < len(pts) else pts[start:i]
                if len(run) >= 2:
                    canvas.path([self.P(p) for p in run], color=color,
                                width=width if vis[start] else hidden,
                                dash="solid" if vis[start] else "dashed")
                start = i
        return vis

    def segment(self, canvas, p, q, n=60, **kw):
        p, q = np.asarray(p, float), np.asarray(q, float)
        return self.curve(canvas, [p + t * (q - p) for t in np.linspace(0, 1, n)], **kw)


def hull(pts):
    pts = sorted(set((round(x, 9), round(y, 9)) for x, y in pts))

    def half(seq):
        out = []
        for q in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (q[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(q)
        return out

    lower, upper = half(pts), half(pts[::-1])
    return lower[:-1] + upper[:-1]
