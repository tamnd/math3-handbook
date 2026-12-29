"""A14, Chapter 3, fig:stn-opening. Left: a few elements of the finite-cofinite algebra FC(N), ordered by inclusion.
Right: the space N* = N with a point at infinity. Checked: each set shown is finite or cofinite, and the evens are
neither; the solid lines are covers among the shown finite sets; the dashed lines join a pair {i, j} to the cofinite
set N minus {k} with k outside it, and these pairs are not covers; the points n sit at 3(1 - 2^-n), so they tend to
the point at 3 that stands for infinity."""

from mhb.figlib import figure

FIN = {r"\varnothing": set(), r"\{0\}": {0}, r"\{1\}": {1}, r"\{2\}": {2},
       r"\{0, 1\}": {0, 1}, r"\{0, 2\}": {0, 2}, r"\{1, 2\}": {1, 2}}
COF = {r"\mathbb{N} \setminus \{2\}": {2}, r"\mathbb{N} \setminus \{1\}": {1}, r"\mathbb{N} \setminus \{0\}": {0}}
ROWS = [[r"\varnothing"], [r"\{0\}", r"\{1\}", r"\{2\}"], [r"\{0, 1\}", r"\{0, 2\}", r"\{1, 2\}"], list(COF),
        [r"\mathbb{N}"]]
AT = {}
for k, row in enumerate(ROWS):
    for i, n in enumerate(row):
        AT[n] = ((i - (len(row) - 1) / 2) * 1.15, 0.62 * k)
COVER = [(a, b) for a in FIN for b in FIN if FIN[a] < FIN[b] and len(FIN[b]) == len(FIN[a]) + 1]
DASH = [(a, b) for a in ROWS[2] for b in COF if not FIN[a] & COF[b]]
assert len(COVER) == 9 and len(DASH) == 3
TOP = [(b, r"\mathbb{N}") for b in COF]

ALT = ("Left: a diagram of sets ordered by inclusion. From the bottom: the empty set; the sets {0}, {1}, {2}; the "
       "sets {0, 1}, {0, 2}, {1, 2}; the sets N minus {2}, N minus {1}, N minus {0}; and N at the top. The even "
       "numbers stand below the diagram, marked as no element. Right: dots for 0, 1, 2, 3 and more, closer and closer to a "
       "last dot for infinity; a brace over the dots from 3 on and infinity marks a neighbourhood of infinity.")


@figure("a14-stn-opening", size=(4.6, 2.0), panels=2, cols=2, alt=ALT)
def opening(c1, c2):
    for a, b in COVER + TOP:
        c1.segment(AT[a], AT[b], color="ink", width=0.5)
    for a, b in DASH:
        c1.segment(AT[a], AT[b], color="muted", width=0.5, dash="dashed")
    for n, p in AT.items():
        c1.label(p, n, pos="center", size="scriptsize", color="accent" if n in ROWS[1] else "ink", halo=True)
    c1.label((0, -0.42), r"\{0, 2, 4, \dots\} \notin \operatorname{FC}(\mathbb{N})", pos="center",
             size="scriptsize", color="muted")
    xs = [3 * (1 - 2 ** -n) for n in range(9)]
    c2.segment((0, 0), (3, 0), color="muted", width=0.4)
    for n, x in enumerate(xs):
        c2.point((x, 0), str(n) if n < 4 else None, pos="below", size="scriptsize", r=1.3)
    c2.point((3, 0), r"\infty", pos="below", size="scriptsize", color="accent", r=1.7)
    c2.brace((xs[3] - 0.05, 0.12), (3.05, 0.12), r"\text{a neighbourhood of } \infty", size="scriptsize")
