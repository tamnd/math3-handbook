"""F13, Chapter 10, fig:soar-low-basis. Two steps of the proof of the low basis theorem, for the tree of the eight programs.
"""

from mhb.figlib import FULL, figure

HALTS = {0: (3, 1), 2: (2, 0), 3: (7, 0), 5: (5, 4)}   # program: (steps, output); all other programs never halt
FULL_TO, HIGH = 7, 10   # the whole tree is drawn up to level 7, the dark nodes up to level 10


def node(s):
    return all(not (e < len(s) and t <= len(s) and o in (0, 1)) or s[e] == str(1 - o) for e, (t, o) in HALTS.items())


def stays(s, first):
    """The oracle program that asks for the digits first, first + 1, ... one in each step has found no 1 in s."""
    return "1" not in s[first:]


LEVEL = [[s for s in (f"{k:0{n}b}" if n else "" for k in range(2 ** n)) if node(s)] for n in range(HIGH + 1)]
assert [len(v) for v in LEVEL[:8]] == [1, 2, 4, 2, 4, 8, 16, 16]
DARK = {f: [[s for s in v if stays(s, f)] for v in LEVEL] for f in (3, 4)}
COUNT = {f: [len(v) for v in DARK[f]] for f in DARK}
assert COUNT[3] == [1, 2, 4, 2, 2, 2, 2, 0, 0, 0, 0] and COUNT[4] == [1, 2, 4, 2, 4, 4, 4, 2, 2, 2, 2]

LOW = [s for v in LEVEL[:FULL_TO + 1] for s in v]
KIDS = {s: [t for t in (s + "0", s + "1") if t in set(LOW)] for s in LOW}
LEAVES = sorted((s for s in LOW if not KIDS[s]), key=lambda s: s.ljust(FULL_TO, "0"))
PLACE = {s: float(i) for i, s in enumerate(LEAVES)}
for v in reversed(LEVEL[:FULL_TO + 1]):
    for s in v:
        if KIDS[s]:
            PLACE[s] = sum(PLACE[t] for t in KIDS[s]) / len(KIDS[s])

HI = 3.45
ALT = ("The same tree is drawn twice, side by side. It grows upward, with the levels 0 to 10 at the left. In both pictures the nodes on which the program does not halt "
       "are dark, and the others are light gray. In the left picture the dark nodes end at level 6. Level 7 has no dark node, and the words below say that we keep the whole tree. "
       "In the right picture two dark branches go on from level 7 to level 10, with dots above. The words below say that we keep the dark part.")


@figure("f13-soar-low-basis", size=(FULL, HI), alt=ALT)
def low_basis(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y0, dy, w = 1.15, 0.62, 5.5
    for n in range(HIGH + 1):
        c.label((0.25, y0 + dy * n), str(n), pos="center", size="footnotesize", color="muted")
    c.text((0.25, y0 + dy * HIGH + 0.42), "level", size="footnotesize", color="muted")
    for f, x0, one, two in ((3, 0.85, "first program: finite", "we keep the whole tree"),
                            (4, W - w - 0.15, "second program: infinite", "we keep the dark part")):
        def at(s):
            return x0 + w * PLACE[s[:FULL_TO]] / (len(LEAVES) - 1), y0 + dy * len(s)

        dark = {s for v in DARK[f] for s in v}
        for on in (False, True):
            for s in LOW:
                for t in KIDS[s]:
                    if (t in dark) == on:
                        c.segment(at(s), at(t), color="accent" if on else "light", width=1.2 if on else 0.6)
        for v in DARK[f][FULL_TO + 1:]:
            for t in v:
                c.segment(at(t[:-1]), at(t), color="accent", width=1.2)
        for s in LOW:
            if s not in dark:
                c.point(at(s), color="light", r=1.1)
        for s in dark:
            c.point(at(s), color="accent", r=1.6)
        for s in DARK[f][HIGH]:
            x, y = at(s)
            c.label((x, y + 0.4), r"\vdots", pos="center", size="small", color="accent")
        c.text((x0 + w / 2, 0.58), one, size="small")
        c.text((x0 + w / 2, 0.16), two, size="small", color="muted")
