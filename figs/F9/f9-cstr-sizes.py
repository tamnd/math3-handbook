"""F9, Chapter 2, fig:cstr-sizes. The sizes of V_alpha and L_alpha near omega."""

from mhb.figlib import FULL, figure, tint

finite = [0]
for _ in range(5):
    finite.append(2 ** finite[-1])
assert finite == [0, 1, 2, 4, 16, 65536]
ALEPH = r"\aleph_0"
COLUMNS = [(str(n), str(finite[n]), str(finite[n])) for n in range(3, 6)] + [
    (r"\omega", ALEPH, ALEPH),
    (r"\omega + 1", r"2^{\aleph_0}", ALEPH),
    (r"\omega + 2", r"2^{2^{\aleph_0}}", ALEPH),
    (r"\omega_1", r"\beth_{\omega_1}", r"\aleph_1"),
]
assert [v == el for _, v, el in COLUMNS] == [True] * 4 + [False] * 3

ALT = ("A table with the columns 3, 4, 5, omega, omega + 1, omega + 2 and omega_1. The upper row, the size of V_alpha, "
       "is 4, 16, 65536, aleph_0, 2 to the aleph_0, 2 to the power 2 to the aleph_0, and beth_omega_1. The lower row, "
       "the size of L_alpha, is 4, 16, 65536, and then aleph_0 three times, and aleph_1. In the first four columns "
       "the two boxes are joined.")


@figure("f9-cstr-sizes", size=(FULL * 0.95, 1.5), alt=ALT)
def sizes(c):
    dx, w, h = 1.32, 0.54, 0.3
    top, low = 0.95, 0.0
    c.label((-0.75, top), r"|V_\alpha|", pos="left", size="footnotesize")
    c.label((-0.75, low), r"|L_\alpha|", pos="left", size="footnotesize", color="accent")
    c.label((-0.75, 1.75), r"\alpha", pos="left", size="footnotesize", color="muted")
    x = 0.0
    for i, (name, v, el) in enumerate(COLUMNS):
        if i in (4, 6):
            x += 0.25
        c.label((x, 1.75), name, pos="center", size="footnotesize", color="muted")
        if v == el:
            c.rounded_rect(x - w, low - h, x + w, top + h, 0.12, color="muted", width=0.7)
        else:
            c.rounded_rect(x - w, top - h, x + w, top + h, 0.12, color="ink", width=0.8)
            c.rounded_rect(x - w, low - h, x + w, low + h, 0.12, color="accent", width=0.8, fill=tint("accent", 0.9))
        c.label((x, top), v, pos="center", size="footnotesize")
        c.label((x, low), el, pos="center", size="footnotesize", color="accent" if v != el else "ink")
        if i == 5:
            c.label((x + dx / 2 + 0.125, 0.475), r"\cdots", pos="center", size="footnotesize", color="muted")
        x += dx
