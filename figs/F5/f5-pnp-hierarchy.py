"""F5, Chapter 14, fig:pnp-hierarchy. The machine N of the proof that BH_2 is not in P, drawn as fig:halt-diagonal.

N writes z(u) = u # u # 1 0^|u| and runs the supposed decider D of BH_2; it loops when D answers 1 and halts when
D answers 0. The two lines below are the two cases at the code u of N. The program checks the length 3|u| + 3 of
z(u) that the proof uses, and that 1 0^|u| is 2^|u| in binary.
"""

from f5kit import box

from mhb.figlib import FULL, figure


def z(u):
    return u + "#" + u + "#1" + "0" * len(u)


assert all(len(z(u)) == 3 * len(u) + 3 and int(z(u).split("#")[2], 2) == 2 ** len(u)
           for u in ("", "0", "1", "0110", "10111"))

ALT = ("A diagram of N. The input u goes into a box: write z(u). An arrow leads to a box: D, is z(u) in BH_2? "
       "An arrow 1 leads to a box Loop, never halt; an arrow 0 leads to a box halt. A dashed frame around the "
       "boxes is labelled N. Below, two lines: at the code u of N, on 1, z(u) is in BH_2, so N halts on u, but N "
       "loops; on 0, N halts within p(|u|) < 2 to the |u| steps, so z(u) is in BH_2, but D said no.")


@figure("f5-pnp-hierarchy", size=(FULL, 2.0), alt=ALT)
def hierarchy(c):
    c.view(-0.75, 7.4, -0.45, 2.2)
    c.text((0.06, 1.2), "input $u$", pos="left", size="footnotesize")
    c.arrow((0.1, 1.2), (0.4, 1.2), width=0.6)
    box(c, 0.4, 0.95, 1.9, 1.45, r"write $z(u)$", size="footnotesize")
    c.arrow((1.9, 1.2), (2.2, 1.2), width=0.6)
    box(c, 2.2, 0.85, 4.6, 1.55, r"$D$: is $z(u) \in \mathrm{BH}_2$?", accent=True,
        size="footnotesize")
    c.arrow((4.6, 1.38), (5.3, 1.6), width=0.6)
    c.text((4.95, 1.6), "$1$", pos="above", size="scriptsize")
    box(c, 5.3, 1.4, 7.0, 1.8, "Loop: never halt", size="footnotesize")
    c.arrow((4.6, 1.02), (5.3, 0.8), width=0.6)
    c.text((4.95, 0.8), "$0$", pos="below", size="scriptsize")
    box(c, 5.3, 0.6, 7.0, 1.0, "halt", size="footnotesize")
    c.rounded_rect(0.25, 0.45, 7.15, 1.95, 0.12, color="muted", width=0.5, dash="dashed")
    c.label((7.15, 1.95), r"N", pos="above left", size="footnotesize", color="muted")
    c.text((3.3, 0.12), "at the code $u$ of $N$, on $1$: $z(u) \\in \\mathrm{BH}_2$, so $N$ halts on $u$, but $N$ loops",
           size="footnotesize")
    c.text((3.3, -0.25), "on $0$: $N$ halts within $p(|u|) < 2^{|u|}$ steps, so $z(u) \\in \\mathrm{BH}_2$, but $D$ said no",
           size="footnotesize")
