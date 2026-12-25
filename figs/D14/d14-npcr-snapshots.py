"""D14, Chapter 2, fig:npcr-snapshots. The head positions and the snapshots of the machine that tests d * y = x.

The program runs the machine of the example on x = 110, finds all accepting paths, and computes the arrows from the
positions of the head only.
"""

from itertools import product

from mhb.figlib import FULL, figure

N, X = 3, "110"
POS = [1, 2, 3, 4, 3, 2, 1, 0]            # the cell of both heads before each step
assert len(POS) == 2 * N + 2 and all(abs(p - q) == 1 for p, q in zip(POS, POS[1:]))


def run(x, y, d):
    """The snapshots (state, input symbol, work symbol, choice) of one path, or None if it rejects."""
    n, work, snaps, carry = len(x), {}, [], 0
    for i in range(n):
        snaps.append(("guess", x[i], "b", y[i]))
        work[i + 1] = y[i]
    snaps.append(("guess", "b", "b", "0" if d == 3 else "1"))
    for i in range(n, 0, -1):
        snaps.append((f"{d},{carry}", x[i - 1], work[i], "0"))
        v = d * int(work[i]) + carry
        if v % 2 != int(x[i - 1]):
            return None
        carry = v // 2
    snaps.append((f"{d},{carry}", "b", "b", "0"))
    return snaps if carry == 0 else None


def paths(x):
    runs = {(y, d): run(x, "".join(y), d) for y in product("01", repeat=len(x)) for d in (3, 5)}
    return {("".join(y), d): s for (y, d), s in runs.items() if s}


ACC = paths(X)
assert list(ACC) == [("010", 3)] and len(paths("1111")) == 2 and not paths("111")
SNAPS = ACC["010", 3]
assert [s[0] for s in SNAPS] == ["guess"] * 4 + ["3,0", "3,0", "3,1", "3,0"]
LAST = {s: max(r for r in range(1, s) if POS[r - 1] == POS[s - 1]) for s in range(1, 9) if POS[s - 1] in POS[:s - 1]}
assert LAST == {5: 3, 6: 2, 7: 1}
assert all(SNAPS[s - 1][2] == SNAPS[r - 1][3] for s, r in LAST.items())   # it reads what it wrote there

ALT = ("Above, a graph of the head position over the steps 1 to 8: 1, 2, 3, 4, 3, 2, 1, 0. Below, eight boxes in a "
       "row, one under each step, with four rows: state, input, work and choice. States: four times guess, then 3 with "
       "the carries 0, 0, 1 and 0. Input: 1, 1, 0, blank, 0, 1, 1, blank. Work: four blanks, 0, 1, 0, blank. Choice: "
       "0, 1, 0, 0, 0, 0, 0, 0. Three curved arrows below the boxes go from box 5 to box 3, from box 6 to box 2 and "
       "from box 7 to box 1.")

W, ROW = 0.43, 1.0                        # half the width of a box, the height of a row
TOP = -2.2


@figure("d14-npcr-snapshots", size=(FULL, 3.3), aspect="auto", alt=ALT)
def snapshots(c):
    c.axes(0.45, 8.4, 0, 4, xlabel="", ylabel="", xticks=range(1, 9), yticks=range(5), origin=(0.45, 0), zero="",
           over=0.25)
    for p in range(1, 5):
        c.segment((0.45, p), (8.4, p), color="light", width=0.4)
    c.path(list(zip(range(1, 9), POS)), color="accent", width=1.1)
    c.points(list(zip(range(1, 9), POS)), color="accent")
    c.text((0.3, 2.0), "head", pos="left", size="footnotesize", gap=9)
    for j, name in enumerate(("state", "input", "work", "choice")):
        c.text((0.45, TOP - (j + 0.5) * ROW), name, pos="left", size="footnotesize")
    for s, snap in enumerate(SNAPS, 1):
        y0, y1 = TOP - 4 * ROW, TOP
        c.polygon([(s - W, y0), (s + W, y0), (s + W, y1), (s - W, y1)], color="ink", width=0.7)
        if s in LAST:
            c.region([(s - W, y0 + ROW), (s + W, y0 + ROW), (s + W, y0 + 2 * ROW), (s - W, y0 + 2 * ROW)])
        for j, word in enumerate(snap):
            t = {"b": "blank"}.get(word, word if word == "guess" else f"${word}$")
            c.text((s, TOP - (j + 0.5) * ROW), t, size="footnotesize", color="accent" if s in LAST and j == 2 else "ink")
    for s, r in LAST.items():
        a, b, y = s - 0.12, r + 0.12, TOP - 4 * ROW - 0.12
        h = 0.95 * (s - r) / 2
        pts = [(a + (b - a) * k / 40, y - h * 4 * (k / 40) * (1 - k / 40)) for k in range(41)]
        c.path(pts, color="accent", width=0.9, arrow="->")
