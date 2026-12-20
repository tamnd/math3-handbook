"""F5, Chapter 10, fig:ahier-opening. The arithmetical hierarchy with the sets of the chapter at their levels.

Level n has Sigma_n on the left and Pi_n on the right; Delta_n, the sets in both, sits below them, and a line goes
up from each class to the classes that contain it. The program reads the level of each set from the prefix of its
defining formula in the text (Fin after contraction of its two universal quantifiers) with alg:ahier-classify.
"""

from f5ahier import classify

from mhb.figlib import FULL, figure, tint

SETS = {"K": "E", r"\mathrm{Tot}": "AE", r"\mathrm{Fin}": "EA", r"\mathrm{Cof}": "EAE"}
LEVEL = {name: classify(p) for name, p in SETS.items()}
assert LEVEL == {"K": ("Sigma", 1), r"\mathrm{Tot}": ("Pi", 2), r"\mathrm{Fin}": ("Sigma", 2),
                 r"\mathrm{Cof}": ("Sigma", 3)}

ALT = ("An inclusion diagram in three levels. At the bottom is Delta_1, the decidable sets. Above it Sigma_1 on the "
       "left and Pi_1 on the right, both below Delta_2, which is below Sigma_2 and Pi_2, then Delta_3, then Sigma_3 "
       "and Pi_3. Beside the classes: K at Sigma_1, Fin at Sigma_2, Tot at Pi_2 and Cof at Sigma_3.")

DX, DY = 2.2, 1.0


def pos(kind, n):
    if kind == "Delta":
        return (0.0, (n - 1) * 2 * DY)
    return (-DX if kind == "Sigma" else DX, (n - 1) * 2 * DY + DY)


@figure("f5-ahier-opening", size=(FULL * 0.65, 2.3), alt=ALT)
def opening(c):
    c.view(-4.0, 4.1, -0.6, 5.6)
    for n in (1, 2, 3):
        d, s, p = pos("Delta", n), pos("Sigma", n), pos("Pi", n)
        c.segment(d, s, color="muted", width=0.5)
        c.segment(d, p, color="muted", width=0.5)
        if n < 3:
            up = pos("Delta", n + 1)
            c.segment(s, up, color="muted", width=0.5)
            c.segment(p, up, color="muted", width=0.5)
    for n in (1, 2, 3):
        for kind, name in (("Delta", r"\Delta"), ("Sigma", r"\Sigma"), ("Pi", r"\Pi")):
            x, y = pos(kind, n)
            c.rounded_rect(x - 0.42, y - 0.24, x + 0.42, y + 0.24, 0.1, color="ink", width=0.5,
                           fill=tint("accent", 0.88) if kind == "Delta" else "white")
            c.label((x, y), f"{name}_{n}", pos="center", size="footnotesize")
    c.label((0.6, 0.0), r"\text{decidable}", pos="right", size="scriptsize", color="muted")
    for name, (kind, n) in LEVEL.items():
        x, y = pos(kind, n)
        side = -1 if kind == "Sigma" else 1
        c.label((x + side * 0.6, y), name, pos="left" if side < 0 else "right", size="footnotesize",
                color="accent")
