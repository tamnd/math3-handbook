"""F13, Chapter 7, fig:dial-system-t. Four descriptions of one class of functions, and the theorems that lead from one to the
next.
"""

from mhb.figlib import FULL, figure, tint

NODES = {"PA": ("total by a proof", r"in $\mathsf{PA}$"), "HA": ("total by a proof", r"in $\mathsf{HA}$"),
         "T": ("a closed term", "of System T"), "F": ("time below $F_\\alpha$", r"for an $\alpha < \varepsilon_0$")}
ARROWS = {("PA", "HA"), ("HA", "PA"), ("HA", "T"), ("T", "PA"), ("PA", "F"), ("F", "PA")}


def reach(a):
    out = {a}
    for _ in NODES:
        out |= {q for p, q in ARROWS if p in out}
    return out


assert all(reach(a) == set(NODES) for a in NODES)   # each description leads to each other one

HI = 2.3
ALT = ("Four boxes at the corners of a rectangle. Top left: total by a proof in PA. Top right: total by a proof in HA. Bottom right: a closed "
       "term of System T. Bottom left: time below F alpha for an alpha less than epsilon zero. A double arrow joins the two boxes at the top, "
       "with the words: Friedman, Section 7.4. An arrow goes down on the right, with the words: Gödel, Section 7.7. A diagonal arrow goes from "
       "the bottom right to the top left, with the words: Tait, Section 7.8. A double arrow joins the two boxes on the left, with the words: Chapter 5.")


@figure("f13-dial-system-t", size=(FULL, HI), alt=ALT)
def system_t(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    w, h = 3.3, 1.2
    l, r, t, b = 3.4, W - 3.4, H - 0.65, 0.65
    at = {"PA": (l, t), "HA": (r, t), "T": (r, b), "F": (l, b)}
    for k, (x, y) in at.items():
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, fill=tint("accent", 0.85), color="accent", width=0.7)
        c.text((x, y + 0.24), NODES[k][0], size="small")
        c.text((x, y - 0.26), NODES[k][1], size="small")
    c.polyline([(l + w / 2 + 0.1, t), (r - w / 2 - 0.1, t)], width=0.9, arrow="<->")
    c.text((W / 2, t + 0.45), "Friedman, 7.4", size="footnotesize")
    c.arrow((r, t - h / 2 - 0.1), (r, b + h / 2 + 0.1), width=0.9)
    c.text((r + 0.2, H / 2), "Gödel, 7.7", pos="right", size="footnotesize", gap=0)
    c.polyline([(l, t - h / 2 - 0.1), (l, b + h / 2 + 0.1)], width=0.9, arrow="<->")
    c.text((l - 0.2, H / 2), "Chapter 5", pos="left", size="footnotesize", gap=0)
    c.arrow((r - w / 2 - 0.1, b + 0.45), (l + w / 2 + 0.1, t - 0.45), width=0.9)
    c.text((W / 2 + 0.35, H / 2 + 0.35), "Tait, 7.8", pos="right", size="footnotesize", gap=0)
