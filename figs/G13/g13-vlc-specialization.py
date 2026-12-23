"""G13, Chapter 6, fig:vlc-specialization. The chain eta, xi, o in the plane and the chain (0), (x), (x, y) of primes."""

from mhb.figlib import FULL, figure, tint

GAP = 4.0
CHAIN = [("\\eta", "(0)", set()), ("\\xi", "(x)", {"x"}), ("o", "(x, y)", {"x", "y"})]
assert all(a[2] < b[2] for a, b in zip(CHAIN, CHAIN[1:]))
BOX = [(-1.25, -0.75), (0.85, -0.75), (1.25, 0.75), (-0.85, 0.75)]

ALT = ("Three copies of a parallelogram in a row, with arrows from left to right. In the first the whole surface is coloured, in the "
       "second one line in it, in the third one point on this line. Below are the primes (0), (x) and (x, y) with inclusion signs.")


@figure("g13-vlc-specialization", size=(FULL, 2.0), alt=ALT)
def specialization(c):
    for n, (name, prime, _) in enumerate(CHAIN):
        x = n * GAP
        c.polygon([(x + p, q) for p, q in BOX], fill=tint("accent", 0.55 if n == 0 else 0.95), color="muted", width=0.6)
        if n:
            c.segment((x - 0.2, -0.75), (x + 0.2, 0.75), color="accent" if n == 1 else "muted", width=1.6 if n == 1 else 0.8)
        if n == 2:
            c.point((x, 0), color="accent", r=2.8)
        c.label((x, 0.75), name, pos="above", gap=6)
        c.label((x, -1.3), prime, pos="center")
        if n < 2:
            c.arrow((x + 1.55, 0), (x + GAP - 1.55, 0), color="ink", width=0.8)
            c.label((x + GAP / 2, -1.3), "\\subset", pos="center")
