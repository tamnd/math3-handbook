"""D14, Chapter 6, fig:ckts-barrington. Five tokens in the program for x and y, for two inputs."""

from mhb.figlib import FULL, figure

A = {1: 2, 2: 3, 3: 4, 4: 5, 5: 1}
B = {1: 3, 3: 5, 5: 4, 4: 2, 2: 1}
INV = [{v: k for k, v in p.items()} for p in (A, B)]
STEPS = [("x", A, r"\alpha"), ("y", B, r"\beta"), ("x", INV[0], r"\alpha^{-1}"), ("y", INV[1], r"\beta^{-1}")]


def ways(bits):
    """The states of the five tokens before the first step and after each step."""
    out = {t: [t] for t in A}
    for v, p, _ in STEPS:
        for w in out.values():
            w.append(p[w[-1]] if bits[v] else w[-1])
    return out


BOTH, ONE = ways({"x": 1, "y": 1}), ways({"x": 1, "y": 0})
assert {t: w[-1] for t, w in BOTH.items()} == {1: 3, 3: 2, 2: 5, 5: 4, 4: 1}
assert all(w[-1] == t for t, w in ONE.items())
assert BOTH[1] == [1, 2, 1, 5, 3]

ALT = ("Two diagrams side by side. Each has five rows for the states 1 to 5, with 1 at the top, and five columns of "
       "dots, before the first step and after each of the four steps. Lines show the ways of five tokens, and the way "
       "of token 1 is thick and colored. In the left diagram, for x = y = 1, the steps are alpha, beta, alpha inverse "
       "and beta inverse. Token 1 goes through 1, 2, 1, 5, 3. The tokens 2, 3, 4, 5 end at 5, 2, 1, 4. In the right "
       "diagram, for x = 1 and y = 0, the steps are alpha, e, alpha inverse and e. Token 1 goes through 1, 2, 2, 1, "
       "1, and each token ends where it starts. The numbers of the states stand at the left and at the right.")


@figure("d14-ckts-barrington", size=(FULL, 2.7), alt=ALT)
def barrington(c):
    dx, dy = 1.0, 0.5
    for x0, way, bits, title in ((0.0, BOTH, (1, 1, 1, 1), "x = y = 1"), (5.6, ONE, (1, 0, 1, 0), "x = 1, \\; y = 0")):
        for t in (2, 3, 4, 5, 1):
            pts = [(x0 + k * dx, -dy * s) for k, s in enumerate(way[t])]
            for p, q in zip(pts, pts[1:]):
                c.segment(p, q, color="accent" if t == 1 else "muted", width=2.0 if t == 1 else 0.8)
        c.points([(x0 + k * dx, -dy * s) for k in range(5) for s in range(1, 6)], color="ink", r=1.4)
        for s in range(1, 6):
            c.label((x0 - 0.12, -dy * s), str(s), pos="left", size="footnotesize")
            c.label((x0 + 4 * dx + 0.12, -dy * s), str(s), pos="right", size="footnotesize")
        for k, (_, _, name) in enumerate(STEPS):
            c.label((x0 + (k + 0.5) * dx, -0.32), name if bits[k] else "e", pos="above")
        c.label((x0 + 2 * dx, 0.2), title, pos="above")
    c.view(-0.45, 10.05, -2.7, 0.65)
