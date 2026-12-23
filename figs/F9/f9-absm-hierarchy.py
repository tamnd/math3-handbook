"""F9, Chapter 1, fig:absm-hierarchy. The classes Delta_0, Delta_1, Sigma_1 and Pi_1 with the direction of truth."""

from mhb.figlib import FULL, figure, tint

UP = {"Delta0": True, "Delta1": True, "Sigma1": True, "Pi1": False}      # true in M implies true in V
DOWN = {"Delta0": True, "Delta1": True, "Sigma1": False, "Pi1": True}    # true in V implies true in M
INSIDE = [("Delta0", "Delta1"), ("Delta1", "Sigma1"), ("Delta1", "Pi1")]
assert all(UP[a] >= UP[b] and DOWN[a] >= DOWN[b] for a, b in INSIDE)     # a smaller class passes truth at least as well
POS = {"Delta0": (0, 0), "Delta1": (0, 1.3), "Sigma1": (-2.6, 2.6), "Pi1": (2.6, 2.6)}
TEX = {"Delta0": r"\Delta_0", "Delta1": r"\Delta_1 \text{ in } T", "Sigma1": r"\Sigma_1", "Pi1": r"\Pi_1"}
W, H = 1.55, 0.34

ALT = ("Four boxes. Delta_0 is at the bottom, Delta_1 in T above it, and above that Sigma_1 to the left and Pi_1 to the "
       "right. Lines join Delta_0 to Delta_1, and Delta_1 to Sigma_1 and to Pi_1. The boxes say: Delta_0 and Delta_1, "
       "M if and only if V; Sigma_1, from M to V; Pi_1, from V to M.")


@figure("f9-absm-hierarchy", size=(FULL * 0.85, 1.9), alt=ALT)
def hierarchy(c):
    for a, b in INSIDE:
        (x0, y0), (x1, y1) = POS[a], POS[b]
        c.segment((x0 + (0.8 if x1 > 0 else -0.8 if x1 < 0 else 0), y0 + H), (x1 - (0.6 if x1 > 0 else -0.6 if x1 < 0 else 0), y1 - H),
                  color="muted", width=0.7)
    for k, (x, y) in POS.items():
        both = UP[k] and DOWN[k]
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.12, color="ink", width=0.7,
                       fill=tint("accent", 0.9) if both else None)
        way = r"M \Leftrightarrow \mathbf{V}" if both else r"M \Rightarrow \mathbf{V}" if UP[k] else r"\mathbf{V} \Rightarrow M"
        c.label((x - W + 0.12, y), TEX[k], pos="right", size="footnotesize")
        c.label((x + W - 0.12, y), way, pos="left", size="footnotesize", color="accent")
