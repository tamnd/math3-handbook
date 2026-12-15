"""F1, Chapter 12, fig:lean-infoview. The Lean infoview at three points of the proof that a | b and b | c give a | c.

(a) At the start: a b c : N, h1 : a | b, h2 : b | c, and the goal a | c. (b) After rcases on h1 and h2: the
witnesses k and l with hk : b = a * k and hl : c = b * l. (c) After use k * l: the goal c = a * (k * l). The method:
the program checks that the three goals hold for a = 2, k = 3, l = 5, so b = 6 and c = 30.
"""

from mhb.figlib import FULL, figure, tint

a, k, l = 2, 3, 5
b = a * k
c = b * l
assert b % a == 0 and c % b == 0 and c % a == 0 and c == a * (k * l)

ALT = ("Three panels that look like the info panel of the Lean editor. (a) Lines: a b c colon natural numbers; h1 "
       "colon a divides b; h2 colon b divides c; then a turnstile and the goal a divides c. (b) Lines: a b c k "
       "colon natural numbers; hk colon b = a times k; l colon natural number; hl colon c = b times l; then the "
       "goal a divides c. (c) The same lines, and the goal c = a times (k times l).")

LINE = 0.3
NAT = r"\mathbb{N}"
CTX_B = [r"a \; b \; c \; k : " + NAT, r"\mathrm{hk} : b = a * k", r"l : " + NAT, r"\mathrm{hl} : c = b * l"]
STEPS = [
    ([r"a \; b \; c : " + NAT, r"\mathrm{h1} : a \mid b", r"\mathrm{h2} : b \mid c"], r"a \mid c", "at the start"),
    (CTX_B, r"a \mid c", "after rcases"),
    (CTX_B, r"c = a * (k * l)", "after use k * l"),
]


def view(c, hyps, goal):
    n = len(hyps) + 1
    c.rounded_rect(-0.15, -LINE * 4 - 0.2, 1.75, 0.25, 0.08, color="ink", width=0.6, fill=tint("muted", 0.93))
    for j, h in enumerate(hyps):
        c.label((0, -LINE * j), h, pos="right", size="footnotesize")
    y = -LINE * len(hyps)
    c.segment((-0.15, y + LINE / 2), (1.75, y + LINE / 2), color="muted", width=0.4)
    c.label((0, y), r"\vdash \; " + goal, pos="right", size="footnotesize", color="accent")
    return n


@figure("f1-lean-infoview", size=(FULL, 1.75), panels=3, alt=ALT)
def infoview(*cs):
    for cv, (hyps, goal, cap) in zip(cs, STEPS):
        view(cv, hyps, goal)
        cv.caption = cap
