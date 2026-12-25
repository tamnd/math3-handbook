"""D14, Chapter 2, fig:npcr-pruning. The pruning algorithm on the example with five variables and three labels.

The program runs the algorithm and checks the lists of the table, the 24 labels and the 62 nodes.
"""

from mhb.figlib import FULL, figure

M, B = 5, 3
CLAUSES = [(1, 2), (1, 3), (1, 4, 5), (-1, -3), (-4, -5)]


def satisfies(a):
    x = [int(b) for b in format(a, f"0{M}b")]
    return all(any(x[abs(v) - 1] == (v > 0) for v in cl) for cl in CLAUSES)


FIRST = min(a for a in range(2**M) if satisfies(a))
assert format(FIRST, "05b") == "01101"


def interval(u):
    k = M - len(u)
    return int(u, 2) << k, ((int(u, 2) + 1) << k) - 1


def label(a):
    return f"s_{a % 3}" if a >= FIRST else f"t_{a % 5}"


def rounds():
    out, words = [], [""]
    for _ in range(M):
        split, seen, left = [u + b for u in words for b in "01"], set(), []
        for u in split:
            name = label(interval(u)[1])
            if name not in seen:
                seen.add(name)
                left.append(u)
        words = left[-B:]
        out.append([(u, "kept" if u in words else "many" if u in left else "equal") for u in split])
    return out


ROUNDS = rounds()
OUT = [{k: [u for u, s in r if s == k] for k in ("kept", "equal", "many")} for r in ROUNDS]
assert [o["equal"] for o in OUT] == [[], [], ["110", "111"], ["1001", "1010", "1011"], ["10000", "10001"]]
assert [o["many"] for o in OUT] == [[], ["00"], ["010"], [], ["01100"]]
assert OUT[-1]["kept"] == ["01101", "01110", "01111"]
assert sum(len(r) for r in ROUNDS) == 24 and sum(2**k for k in range(1, M + 1)) == 62
assert all(any(interval(u)[0] <= FIRST <= interval(u)[1] for u in o["kept"]) for o in OUT)

ALT = ("Five rows of boxes over the numbers 0 to 32, one row for each round, from top to bottom. Each box is the "
       "interval of a word, and the boxes of a row are half as wide as those of the row above. Row 1: two filled boxes "
       "with the labels s0 and s1. Row 2: an empty box t2 and three filled boxes. Row 3: an empty box, three filled "
       "boxes and two boxes with stripes. Row 4: three filled boxes and three with stripes. Row 5: an empty box, three "
       "filled boxes and two with stripes. A dashed vertical line at 13 goes through a filled box in each row.")

H = 0.72


def stripes(x0, x1, y0, y1, step=0.62, slope=1.35):
    """Segments with the given slope that fill the box."""
    out, x = [], x0 - (y1 - y0) / slope + step / 2
    while x < x1:
        lo, hi = max(x, x0), min(x + (y1 - y0) / slope, x1)
        if hi > lo:
            out.append(((lo, y0 + (lo - x) * slope), (hi, y0 + (hi - x) * slope)))
        x += step
    return out


@figure("d14-npcr-pruning", size=(FULL, 3.0), aspect="auto", alt=ALT)
def pruning(c):
    for k, row in enumerate(ROUNDS):
        y0, y1 = -k - H, -k
        c.segment((0, y0), (32, y0), color="light", width=0.4)
        c.text((-0.4, (y0 + y1) / 2), f"round {k + 1}", pos="left", size="footnotesize")
        for u, state in row:
            a, b = interval(u)
            x0, x1 = a + 0.06, b + 0.94
            if state == "kept":
                c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], k=0.7)
            if state == "equal":
                for p, q in stripes(x0, x1, y0, y1):
                    c.segment(p, q, color="light", width=0.6)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent" if state == "kept" else "muted",
                      width=0.8)
            if len(u) < M:
                c.label(((x0 + x1) / 2, (y0 + y1) / 2), label(b), pos="center", size="footnotesize",
                        halo=state == "equal")
    c.segment((FIRST + 0.5, 0.25), (FIRST + 0.5, -M + 0.1), color="ink", width=0.8, dash="dashed")
    c.label((FIRST + 0.5, 0.2), "a^*", pos="above")
    for x in (0, 8, 16, 24, 32):
        c.label((x, -M + 0.1), str(x), pos="below", size="footnotesize")
