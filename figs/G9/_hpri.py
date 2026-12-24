"""Shaded surfaces for the figures of G9, Chapter 11: a depth buffer filled with many points of the surface.

paint() draws a map of a rectangle of parameters into space. One side of the surface gets tints of the third colour of
the series and the other side tints of the second one. A line of parameters is a little darker, and the
curve where the surface is cut open is drawn in ink. show() draws the picture as regions: the boundary of each tone is
found as a level line of the blurred mask, so that the SVG holds paths and no pixels.
"""

import numpy as np

from mhb.figlib import FILL, tint

TAU = 2 * np.pi
LIGHT = np.array([0.45, 0.35, 0.82]) / np.linalg.norm([0.45, 0.35, 0.82])     # right, up, toward the eye


def paint(f, camera, us, vs, cut=None, lines=(0, 0), pixels=460, tones=6, jump=0.05):
    """f(u, v) gives the three coordinates for a row u and a column v; us and vs are the parameters of a grid. Each cell of
    the grid is divided until its points are nearer than a pixel. cut = (n, c) leaves out the points with n . x > c. Gives
    back four pictures of numbers: the side (0 where there is no surface, 1 or 2), the tone (0 is the lightest), the lines
    of parameters, and the ink. A jump of the depth by more than the part jump of the size is an outline."""
    frame = np.stack([camera.right, camera.up, camera.eye])
    x = np.concatenate([np.asarray(f(us[None, :], v[:, None])) for v in np.array_split(vs, len(vs) // 100 + 1)], axis=1)
    over = np.tensordot(cut[0], x, 1) - cut[1] if cut is not None else np.full(x.shape[1:], -np.inf)
    x = np.tensordot(frame, x, 1)
    low, high = x[:2, over <= 0].min(axis=1), x[:2, over <= 0].max(axis=1)
    size = (high - low).max() * 1.03
    middle = (high + low) / 2
    w, h = (int(np.ceil(pixels * (high - low)[i] / size)) + 12 for i in (0, 1))
    depth = np.full(w * h, -np.inf)
    side, tone = np.zeros(w * h, int), np.zeros(w * h, int)
    line, ink = np.zeros(w * h, bool), np.zeros(w * h, bool)
    normal = np.cross(np.gradient(x, axis=2), np.gradient(x, axis=1), axis=0)                    # differences on the grid
    normal /= np.linalg.norm(normal, axis=0) + 1e-300
    along, down = (np.linalg.norm(np.diff(x[:2], axis=i), axis=0) * pixels / size / 0.7 for i in (2, 1))
    step = np.maximum(np.maximum(along[1:], along[:-1]), np.maximum(down[:, 1:], down[:, :-1]))
    parts = 2 ** np.ceil(np.log2(np.maximum(step, 1))).astype(int)
    parts[np.minimum(np.minimum(over[1:, 1:], over[1:, :-1]), np.minimum(over[:-1, 1:], over[:-1, :-1])) > 0] = 0
    for m in np.unique(parts[parts > 0]):
        a, b = (g.ravel() for g in np.meshgrid((np.arange(m) + 0.5) / m, (np.arange(m) + 0.5) / m))
        weights = np.stack([(1 - a) * (1 - b), a * (1 - b), (1 - a) * b, a * b])
        cells = np.argwhere(parts == m)
        for block in np.array_split(cells, len(cells) * m * m // 400_000 + 1):
            j, i = block.T
            p, n = (sum(q[:, j + r, i + c, None] * weights[2 * r + c] for r in (0, 1) for c in (0, 1)).reshape(3, -1)
                    for q in (x, normal))
            u, v = us[i, None] + a * (us[i + 1] - us[i])[:, None], vs[j, None] + b * (vs[j + 1] - vs[j])[:, None]
            dark = np.zeros(u.shape, bool)
            for z, k in ((u / TAU, lines[0]), (v, lines[1])):
                if k:
                    dark |= np.abs((z * k + 0.5) % 1 - 0.5) < 0.035
            dark = dark.ravel()
            if cut is not None:
                d = sum(over[j + r, i + c, None] * weights[2 * r + c] for r in (0, 1) for c in (0, 1)).ravel()
                p, n, dark, d = p[:, d <= 0], n[:, d <= 0], dark[d <= 0], d[d <= 0]
            i = np.clip(((p[0] - middle[0]) / size * pixels + w / 2).astype(int), 0, w - 1)
            j = np.clip((h / 2 - (p[1] - middle[1]) / size * pixels).astype(int), 0, h - 1)
            k = j * w + i
            order = np.lexsort((p[2], k))
            last = np.ones(len(order), bool)
            last[:-1] = k[order][1:] != k[order][:-1]
            best = order[last]
            best = best[p[2][best] > depth[k[best]]]
            k = k[best]
            depth[k] = p[2][best]
            front = n[2][best] > 0
            bright = np.clip(np.where(front, 1, -1) * (LIGHT @ n[:, best]) / np.linalg.norm(n[:, best], axis=0), 0, 1)
            side[k] = np.where(front, 1, 2)
            tone[k] = np.round((1 - bright) * (tones - 1))
            line[k] = dark[best]
            ink[k] = d[best] > -1.3 * size / pixels if cut is not None else False
    side, tone, line, ink, depth = (a.reshape(h, w) for a in (side, tone, line, ink, depth))
    d = np.where(side == 0, depth[side > 0].min() - size, depth)
    for axis in (0, 1):                                                    # the outline of the parts in front
        for shift in (1, -1):
            ink |= (d - np.roll(d, shift, axis) > jump * size) & (side > 0)
    return side, tone, line, ink


def blur(a, sigma):
    x = np.arange(-4, 5)
    k = np.exp(-(x / sigma) ** 2 / 2)
    for axis in (0, 1):
        a = np.apply_along_axis(np.convolve, axis, a, k / k.sum(), mode="same")
    return a


def thin(p, tol):
    """Douglas and Peucker: leave out points that are nearer than tol to the polygon."""
    keep, todo = np.zeros(len(p), bool), [(0, len(p) - 1)]
    keep[[0, -1]] = True
    while todo:
        i, j = todo.pop()
        if j < i + 2:
            continue
        q, d = p[i + 1:j] - p[i], p[j] - p[i]
        length = np.hypot(*d)
        far = np.abs(q[:, 0] * d[1] - q[:, 1] * d[0]) / length if length > 1e-9 else np.hypot(*q.T)
        k = far.argmax()
        if far[k] > tol:
            keep[i + 1 + k] = True
            todo += [(i, i + 1 + k), (i + 1 + k, j)]
    return p[keep]


def loops(mask, sigma=1.2, level=0.5, tol=0.4, area=14):
    """The level lines of the blurred mask, by marching squares, with the region on the left: outer lines and holes have
    opposite directions."""
    g = np.pad(blur(np.pad(mask.astype(float), 5), sigma), 1)
    up = g > level
    code = up[:-1, :-1] + 2 * up[:-1, 1:] + 4 * up[1:, 1:] + 8 * up[1:, :-1]
    # the four corners of a cell are 0 = (j, i), 1 = (j, i+1), 2 = (j+1, i+1), 3 = (j+1, i); side e joins e and e + 1
    corners = ((0, 0), (0, 1), (1, 1), (1, 0))
    after = {}
    for j, i in np.argwhere((code > 0) & (code < 15)):
        c = code[j, i]
        on = [c >> e & 1 for e in range(4)]
        out = [e for e in range(4) if on[e] and not on[(e + 1) % 4]]       # the level line enters here and leaves at the next side
        into = [e for e in range(4) if not on[e] and on[(e + 1) % 4]]
        turn = -1 if g[j:j + 2, i:i + 2].mean() > level else 1             # two opposite corners: joined, or not
        for e in out:
            f = min(into, key=lambda x: turn * (e - x) % 4)
            after[side_name(j, i, e, corners)] = side_name(j, i, f, corners)
    found = []
    while after:
        first, q = after.popitem()
        chain = [first, q]
        while q in after:
            q = after.pop(q)
            chain.append(q)
        p = []
        for (j0, i0), (j1, i1) in chain:
            a, b = g[j0, i0], g[j1, i1]
            t = (level - a) / (b - a)
            p.append((i0 + t * (i1 - i0) - 6, -(j0 + t * (j1 - j0) - 6)))
        p = np.array(p)
        x, y = p[:-1].T
        if abs((x * np.roll(y, -1) - y * np.roll(x, -1)).sum()) / 2 > area:
            half = len(p) // 2
            found.append(np.concatenate([thin(p[:half + 1], tol), thin(p[half:], tol)[1:]]))
    return found


def side_name(j, i, e, corners):
    a, b = corners[e], corners[(e + 1) % 4]
    return tuple(sorted(((int(j + a[0]), int(i + a[1])), (int(j + b[0]), int(i + b[1])))))


def area_of(p):
    x, y = p.T
    return (x * np.roll(y, -1) - y * np.roll(x, -1)).sum() / 2


def inside(q, p):
    """Is the point q inside the closed polygon p? This counts the edges to the right of q."""
    (x0, y0), (x1, y1) = p[:-1].T, p[1:].T
    cross = (y0 > q[1]) != (y1 > q[1])
    return (x0 + (q[1] - y0) * (x1 - x0) / np.where(cross, y1 - y0, 1) > q[0])[cross].sum() % 2 == 1


def region(ax, mask, colour, white, **kw):
    """Fill a mask. Each outer line is one path. A hole is joined to the line around it by the shortest way, which is used
    forth and back and lies in the region."""
    found = sorted(loops(mask, **kw), key=lambda p: -abs(area_of(p)))
    parts = []
    for p in found:
        if area_of(p) * area_of(found[0]) > 0:
            parts.append([p, p])
            continue
        home = [part for part in parts if inside(p[0], part[0])]
        if home:
            q = home[-1][1]                                                # the smallest line around the hole
            i, k = divmod(((q[:, None] - p[None]) ** 2).sum(axis=2).argmin(), len(p))
            home[-1][1] = np.concatenate([q[:i + 1], p[k:], p[1:k + 1], q[i:]])
    for _, p in parts:
        ax.path(p, color=None, closed=True, fill=tint(colour, white) if white else colour, layer=FILL)


def grown(mask):
    """The mask with a border of two points."""
    for _ in range(2):
        mask = mask | np.roll(mask, 1, 0) | np.roll(mask, -1, 0) | np.roll(mask, 1, 1) | np.roll(mask, -1, 1)
    return mask


def show(ax, picture, colours=("series5", "series1")):
    side, tone, line, ink = picture
    share = 0.86 - 0.58 * np.arange(tone.max() + 1) / tone.max()
    region(ax, side > 0, colours[0], share[0])
    for s, colour in ((1, colours[0]), (2, colours[1])):
        for k in range(s == 1, tone.max() + 1):
            part = (side == s) & (tone >= k)
            region(ax, part | grown(part) & (side > s), colour, share[k])  # a little under the other side, to leave no gap
        region(ax, (side == s) & line, colour, 0.25, sigma=0.8, level=0.36)
    region(ax, ink, "ink", 0, sigma=0.7, level=0.28, tol=0.3)
