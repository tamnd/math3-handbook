"""F7, Chapter 12, fig:lkern-opening. The path of a declaration of Lean 4 from the source text to the environment.

STAGES holds the stages of the upper row in the order in which a declaration passes them, as Section 12.1 lists
them: the parser, the elaborator with the tools that it calls, and the kernel. LOWER holds the lower row from right to
left: the environment, to which the kernel adds the declaration, the compiled file and its export, and the independent
checkers of Section 12.6 that read it. The program checks that the kernel is the only stage of the upper row marked
as trusted, that it comes after every stage that may build a term, that the tools listed under the elaborator are the
four that Section 12.1 names, and that the boxes of each row do not overlap.
"""

from mhb.figlib import FULL, figure, tint

TOOLS = ["tactics", "simp", "decide", "type classes"]
# (text, centre x, width, trusted, builds terms); the widths leave room for the Vietnamese labels
STAGES = [
    ("source text", 0.44, 0.78, False, False),
    ("parser", 1.58, 1.0, False, False),
    ("elaborator", 2.73, 0.8, False, True),
    ("kernel", 4.73, 0.8, True, False),
]
# the lower row, from right to left: the environment, the compiled file and the independent checkers
LOWER = [("environment", 4.73, 0.8), (".olean file, export", 3.55, 1.1), ("independent checkers", 1.9, 1.36)]
assert [s for s, *_, t, _ in STAGES if t] == ["kernel"]
assert max(i for i, s in enumerate(STAGES) if s[4]) < [s[0] for s in STAGES].index("kernel")
assert len(TOOLS) == 4
for row in (STAGES, LOWER):
    xs = sorted((x - w / 2, x + w / 2) for _, x, w, *_ in row)
    assert all(a[1] + 0.2 < b[0] for a, b in zip(xs, xs[1:])), xs

H = 1.5
Y1, Y2, BH = 1.0, 0.3, 0.3
ALT = ("A diagram in two rows. In the upper row the source text goes to the parser, then to the elaborator, which calls "
       "the tactics, simp, decide and the type classes, then as a declaration with no metavariables to the kernel, "
       "which is shaded. The kernel adds the declaration to the environment, at the right end of the lower row. In the "
       "lower row the environment is written to the olean file and its export, which go to the independent checkers, "
       "and they answer yes or no for each declaration again. Only the kernel is shaded as the part that must be "
       "trusted.")


def box(c, x, y, w, s, color="ink", fill="white"):
    c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.05, color=color, width=0.5, fill=fill)
    c.text((x, y), s, size="scriptsize", color=color)


@figure("f7-lkern-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    for i, (s, x, w, trusted, _) in enumerate(STAGES):
        box(c, x, Y1, w, s, color="series1" if trusted else "ink", fill=tint("series1", 0.82) if trusted else "white")
        if i:
            px, pw = STAGES[i - 1][1], STAGES[i - 1][2]
            c.arrow((px + pw / 2 + 0.03, Y1), (x - w / 2 - 0.03, Y1), width=0.5, color="ink")
    ex, ew = STAGES[2][1], STAGES[2][2]
    c.text((ex, Y1 - 0.3), ", ".join(TOOLS), size="scriptsize", color="muted")
    kx, kw = STAGES[3][1], STAGES[3][2]
    c.text(((ex + ew / 2 + kx - kw / 2) / 2, Y1 + 0.11), "declaration", size="scriptsize", color="muted")
    c.text(((ex + ew / 2 + kx - kw / 2) / 2, Y1 - 0.11), "no metavariables", size="scriptsize", color="muted")
    c.text((kx, Y1 + 0.3), "trusted", size="scriptsize", color="series1")
    for i, (s, x, w) in enumerate(LOWER):
        box(c, x, Y2, w, s, color="series2" if i == 2 else "ink")
        if i:
            px, pw = LOWER[i - 1][1], LOWER[i - 1][2]
            c.arrow((px - pw / 2 - 0.03, Y2), (x + w / 2 + 0.03, Y2), width=0.5, color="ink" if i == 1 else "series2")
    c.arrow((kx, Y1 - BH / 2 - 0.03), (kx, Y2 + BH / 2 + 0.03), width=0.5, color="ink")
    ix, iw = LOWER[2][1], LOWER[2][2]
    c.arrow((ix - iw / 2 - 0.03, Y2), (ix - iw / 2 - 0.35, Y2), width=0.5, color="series2")
    c.text((ix - iw / 2 - 0.4, Y2), "yes or no", pos="left", size="scriptsize", color="series2")
