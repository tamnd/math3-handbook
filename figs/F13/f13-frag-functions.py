"""F13, Chapter 8, fig:frag-functions. The fast-growing hierarchy with borders at the towers.
"""

from mhb.figlib import FULL, figure, tint

ROWS = [
    (r"\mathsf{I}\Sigma_1", r"F_0, \; F_1, \; F_2, \; \dots, \; F_k, \; \dots", r"e_0 = \omega"),
    (r"\mathsf{I}\Sigma_2", r"F_\omega, \; F_{\omega + 1}, \; F_{\omega \cdot 2}, \; F_{\omega^2}, \; \dots, \; F_{\omega^k}, \; \dots",
     r"e_1 = \omega^\omega"),
    (r"\mathsf{I}\Sigma_3", r"F_{\omega^\omega}, \; F_{\omega^{\omega + 1}}, \; \dots, \; F_{\omega^{\omega^k}}, \; \dots",
     r"e_2 = \omega^{\omega^\omega}"),
]
assert len(ROWS) == 3

HI = 2.4
ALT = ("Boxes one above the other, slower functions at the bottom. Beside each box stands a theory on the left. "
       "The lowest box, for I sigma 1, holds the functions F with a number as index. Its upper border has the "
       "label e 0, which is omega. The next box, for I sigma 2, begins with F omega and holds the powers of "
       "omega as indices. Its border has the label e 1, which is omega to the omega. The box for I sigma 3 "
       "begins with F of omega to the omega. Its border has the label e 2. Dots follow. At the top is a thick "
       "line with the label epsilon 0. A bracket on the far left says that PA covers all below this line. Above "
       "the line stands F epsilon 0 with the words in none of these theories.")


@figure("f13-frag-functions", size=(FULL, HI), alt=ALT)
def functions(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, x1, high, y0 = 2.3, W - 2.4, 1.2, 0.15
    for i, (theory, funs, border) in enumerate(ROWS):
        a, b = y0 + i * high, y0 + (i + 1) * high
        c.polygon([(x0, a), (x1, a), (x1, b), (x0, b)], fill=tint("accent", 0.93 - 0.1 * i), color="muted", width=0.5)
        c.label((x0 - 0.65, (a + b) / 2), theory, pos="center", size="small")
        c.label((x0 + 0.25, (a + b) / 2), funs, pos="right", size="small", gap=0)
        c.segment((x0, b), (x1 + 0.2, b), width=1.1, color="accent")
        c.label((x1 + 0.3, b), border, pos="right", size="small", color="accent", gap=0)
    dots = y0 + 3 * high
    c.label(((x0 + x1) / 2, dots + 0.55), r"\vdots", pos="center", size="small", color="muted")
    top = dots + 1.05
    c.segment((0.1, top), (x1 + 0.2, top), width=1.8, color="ink")
    c.label((x1 + 0.3, top), r"\varepsilon_0", pos="right", size="small", gap=0)
    c.label((x0 + 0.25, top + 0.5), r"F_{\varepsilon_0}", pos="right", size="small", gap=0)
    c.text((x0 + 1.2, top + 0.5), "in none of these theories", pos="right", size="footnotesize", color="muted", gap=0)
    c.path([(0.95, top - 0.08), (0.75, top - 0.08), (0.75, y0), (0.95, y0)], width=0.8, color="ink")
    c.label((0.35, (top + y0) / 2), r"\mathsf{PA}", pos="center", size="small")
