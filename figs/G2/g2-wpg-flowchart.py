"""G2, Chapter 4, fig:wpg-flowchart. A chart that names the wallpaper group of a pattern.

The chart asks first for the largest order n of a rotation, then whether there is a mirror, then at most two more
questions about glide axes, the directions of the mirrors and the rotation centres on mirrors. The program builds each
of the seventeen groups from its generators (wpgkit), answers the questions from the group itself, walks the chart and
checks that it ends at the right name, and that each name is a leaf of the chart exactly once.
"""

import glob
import os

import numpy as np
import yaml

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size
from wpgkit import EPS, WALLPAPER, order, wallpaper

# (question, [(answer, subtree)]); a leaf is the name of a group
CHART = ("rotation order n", [
    ("1", ("mirror?", [
        ("no", ("glide reflection?", [("no", "p1"), ("yes", "pg")])),
        ("yes", ("glide axis off mirrors?", [("no", "pm"), ("yes", "cm")]))])),
    ("2", ("mirror?", [
        ("no", ("glide reflection?", [("no", "p2"), ("yes", "pgg")])),
        ("yes", ("mirrors in two directions?", [
            ("no", "pmg"),
            ("yes", ("each 2-centre on a mirror?", [("yes", "pmm"), ("no", "cmm")]))]))])),
    ("3", ("mirror?", [("no", "p3"), ("yes", ("each 3-centre on a mirror?", [("yes", "p3m1"), ("no", "p31m")]))])),
    ("4", ("mirror?", [("no", "p4"), ("yes", ("each 4-centre on a mirror?", [("yes", "p4m"), ("no", "p4g")]))])),
    ("6", ("mirror?", [("no", "p6"), ("yes", "p6m")])),
])


def answers(g):
    """The answer of the group g to each question of the chart."""
    n = max(order(A) for A, _ in g.reps if np.linalg.det(A) > 0)
    mirrors, glides = g.axes()
    dirs = {round(float(np.degrees(np.arctan2(d[1], d[0]))) % 180, 3) for _, d in mirrors}
    near = []
    for (x, y), k in g.centres().items():
        c = np.linalg.solve(np.column_stack([g.u, g.v]), np.array([x, y]))
        if k == n and np.all(c > -EPS) and np.all(c < 1 - EPS):
            near.append(np.array([x, y]))
    assert near or n == 1, "each group with n > 1 has an n-centre in the cell at 0"
    on = all(g.has_mirror_through(p) for p in near) if n > 1 else None
    reflections = [A for A, _ in g.reps if np.linalg.det(A) < 0]
    return {"rotation order n": str(n), "mirror?": bool(mirrors),
            "glide reflection?": bool(reflections),
            "glide axis off mirrors?": bool(glides),
            "mirrors in two directions?": len(dirs) >= 2,
            f"each {n}-centre on a mirror?": on}


def walk(tree, ans):
    while not isinstance(tree, str):
        q, branches = tree
        a = ans[q]
        a = a if isinstance(a, str) else ("yes" if a else "no")
        tree = dict(branches)[a]
    return tree


def leaves(tree):
    return [tree] if isinstance(tree, str) else [x for _, t in tree[1] for x in leaves(t)]


for name in WALLPAPER:
    assert walk(CHART, answers(wallpaper(name))) == name, name
assert sorted(leaves(CHART)) == sorted(WALLPAPER)

SIZE = "scriptsize"
ROW = 0.5                       # cm between two leaves
COLS = [0.0, 2.55, 4.3, 7.9, 11.75]   # the left edge of the boxes at each depth; the leaves are in the last column
LEAF = 1.6                      # cm, the width of a leaf box


def _translations():
    """The labels of this program in each language that has a sidecar (i18n/<lang>/figs/G2/<program>.yaml)."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    maps = []
    for path in glob.glob(os.path.join(root, "i18n", "*", "figs", "G2", "g2-wpg-flowchart.yaml")):
        data = yaml.load(open(path, encoding="utf-8").read(), Loader=yaml.BaseLoader) or {}
        maps.append({k: v for k, v in data.items() if isinstance(v, str) and v.strip()})
    return maps


TRANSLATIONS = _translations()


def width(text, size=SIZE):
    """The width of a box of words: the estimate of figlib, with a margin. The box fits the longest of the label and
    its translations, so that the translated figures keep their words inside the boxes."""
    words = [text] + [m[text] for m in TRANSLATIONS if text in m]
    return 0.97 * max(text_size(w, size)[0] for w in words) + 0.2


def leaf_text(name):
    sig = WALLPAPER[name][2].replace("*", "{*}").replace("x", r"{\times}").replace("o", r"\mathrm{o}")
    return rf"\mathrm{{{name}}}\ ({sig})"


def place(tree, depth, rows, out):
    """Give each node a row (the mean of the rows of its leaves); out collects (node text, depth, y, leaf, edges)."""
    if isinstance(tree, str):
        y = -ROW * len(rows)
        rows.append(tree)
        out.append((tree, len(COLS) - 1, y, True, []))
        return y
    q, branches = tree
    kids = [(a, place(t, depth + 1, rows, out), t) for a, t in branches]
    y = sum(k[1] for k in kids) / len(kids)
    out.append((q, depth, y, False, kids))
    return y


def node_width(text, leaf):
    return LEAF if leaf else width(text)


ALT = ("A flowchart that names a wallpaper group. The first box asks for the rotation order n, the largest order of a rotation, with five "
       "branches 1, 2, 3, 4 and 6. Each branch asks whether there is a mirror. For n = 1: no mirror, then a glide "
       "reflection gives pg and none gives p1; a mirror, then a glide axis off the mirrors gives cm and none gives "
       "pm. For n = 2: no mirror, then a glide reflection gives pgg and none gives p2; a mirror, then mirrors in only "
       "one direction give pmg, and mirrors in two directions give pmm if each 2-centre is on a mirror and cmm if "
       "not. For n = 3, 4 and 6: no mirror gives p3, p4 and p6. With a mirror, n = 3 gives p3m1 if each 3-centre is "
       "on a mirror and p31m if not, n = 4 gives p4m if each 4-centre is on a mirror and p4g if not, and n = 6 gives "
       "p6m. Each leaf shows the orbifold signature after the name.")


@figure("g2-wpg-flowchart", size=(FULL, 3.4), alt=ALT)
def flowchart(c):
    out = []
    place(CHART, 0, [], out)
    c.view(-0.1, 13.36, -ROW * 16 - 0.35, 0.35)
    h = 0.38
    pos = {}
    for text, depth, y, leaf, _ in out:
        x0 = COLS[depth]
        w = node_width(text, leaf)
        col = "series1" if leaf else "muted"
        c.rounded_rect(x0, y - h / 2, x0 + w, y + h / 2, 0.06, color=col, width=0.5,
                       fill=tint(col, 0.85) if leaf else None)
        if leaf:
            c.label((x0 + w / 2, y), leaf_text(text), pos="center", size=SIZE)
        else:
            c.text((x0 + w / 2, y), text, size=SIZE)
        pos[(text, round(y, 6), depth)] = (x0 + w, y)
    for text, depth, y, leaf, kids in out:
        if leaf:
            continue
        xr, _ = pos[(text, round(y, 6), depth)]
        for a, yk, t in kids:
            dk = len(COLS) - 1 if isinstance(t, str) else depth + 1
            xl = COLS[dk]
            xm = xr + 0.18
            c.path([(xr, y), (xm, y), (xm, yk), (xl, yk)], color="muted", width=0.45)
            room = xl - xm - 0.08
            if all(text_size(w, "tiny")[0] + 0.05 < room for w in [a] + [m[a] for m in TRANSLATIONS if a in m]):
                c.text((xm + 0.08, yk), a, pos="above right", size="tiny", gap=0.8)
            else:
                # The edge into the box is too short for the answer: put it on the outer side of the vertical line.
                c.text((xm - 0.04, yk), a, pos="above left" if yk > y else "below left", size="tiny", gap=0.8)
