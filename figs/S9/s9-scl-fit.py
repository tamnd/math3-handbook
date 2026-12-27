"""S9, Chapter 10, fig:scl-fit. A garden 12 m by 8 m in a space 20 cm by 15 cm: at 1 : 50 it is 24 cm by 16 cm
and does not fit; at 1 : 100 it is 12 cm by 8 cm; at 1 : 200 it is 6 cm by 4 cm."""

from mhb.figlib import FULL, figure, tint
from s9kit_scl import rect

S = 0.3


@figure("s9-scl-fit", size=(FULL, 2.4), panels=3, share=True, alt="Three copies of a space 20 cm by 15 cm. Left: a garden of 24 cm by 16 cm at 1 to 50 sticks out of the space. Middle: a garden of 12 cm by 8 cm at 1 to 100 fits. Right: a garden of 6 cm by 4 cm at 1 to 200 fits but is small.")
def fit(a, b, c):
    for p, n, ok in ((a, 50, False), (b, 100, True), (c, 200, True)):
        w, h = 1200 / n, 800 / n
        assert (w <= 20 and h <= 15) == ok
        if ok:
            rect(p, 0, 0, 20 * S, 15 * S, color="muted", dash="dashed", width=0.6)
        rect(p, 0, 0, w * S, h * S, f"{w:g} cm", f"{h:g} cm", fill=tint("accent", 0.6 if ok else 0.85),
             color="ink" if ok else "accent", dash="solid" if ok else "dashed")
        if not ok:  # the space over the fill, so that one sees what sticks out
            rect(p, 0, 0, 20 * S, 15 * S, color="muted", dash="dashed", width=0.9)
        p.text((20 * S / 2, 15 * S + 0.1), "space 20 cm by 15 cm", pos="above", size="footnotesize", color="muted")
        p.caption = f"$1 : {n}$, " + ("fits" if ok else "does not fit")
