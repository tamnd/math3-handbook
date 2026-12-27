"""F13, Chapter 5, fig:ptot-reflection. Three equivalent sentences and the consistency of PA, which is weaker.
"""

from mhb.figlib import FULL, figure, tint

HI = 2.15
LEFT = [r"reflection: $\mathrm{Rfn}_{\mathsf{PA}}$", "descent principle for $f$", r"$F_{\varepsilon_0}$ is total"]
ALT = ("Three shaded boxes on the left, one above the other, with double arrows between them: reflection for PA at the top, the "
       "descent principle for f in the middle, F epsilon 0 is total at the bottom. A frame holds the three. An arrow leads from "
       "the frame to a box on the right, the consistency of PA. Below it a dashed arrow leads back, and a cross stands on it.")


@figure("f13-ptot-reflection", size=(FULL, HI), alt=ALT)
def reflection(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, x1, h, d = 0.5, 5.7, 0.95, 1.55
    ys = [0.55 + d * (2 - i) for i in range(3)]
    c.rounded_rect(0.1, 0.1, x1 + 0.4, H - 0.1, 0.2, color="muted", width=0.5)
    for s, y in zip(LEFT, ys):
        c.rounded_rect(x0, y, x1, y + h, 0.12, color="accent", width=0.8, fill=tint("accent", 0.85))
        c.text(((x0 + x1) / 2, y + h / 2), s, size="small")
    mid = (x0 + x1) / 2
    for a, b in zip(ys, ys[1:]):
        lo, hi = b + h + 0.05, a - 0.05
        c.arrow((mid - 0.15, lo), (mid - 0.15, hi), width=0.8)
        c.arrow((mid + 0.15, hi), (mid + 0.15, lo), width=0.8)
    y, bx = ys[1] + h / 2, 10.2
    c.rounded_rect(bx, y - 0.5, W - 0.15, y + 0.5, 0.12, color="muted", width=0.8)
    c.label(((bx + W - 0.15) / 2, y), r"\mathrm{Con}_{\mathsf{PA}}", pos="center", size="small")
    a = x1 + 0.45
    c.arrow((a, y + 0.27), (bx - 0.05, y + 0.27), width=1.0)
    c.text(((a + bx) / 2, y + 0.6), "over $\\mathsf{PRA}$", size="footnotesize")
    c.arrow((bx - 0.05, y - 0.27), (a, y - 0.27), color="muted", width=0.8, dash="dashed")
    m, r = (a + bx) / 2, 0.2
    c.segment((m - r, y - 0.27 - r), (m + r, y - 0.27 + r), color="accent", width=1.4)
    c.segment((m - r, y - 0.27 + r), (m + r, y - 0.27 - r), color="accent", width=1.4)
