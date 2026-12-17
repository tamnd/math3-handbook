"""N6, Chapter 2, fig:salg-pi-lambda. The classes in the proof of the pi-lambda theorem.

A pi-system P sits inside every Dynkin system D that contains it, and so inside the smallest one, d(P). The proof
shows in two steps that d(P) is closed under intersections. Step 1: for B in P, the sets A with A n B in d(P) form
a Dynkin system that contains P, so it contains d(P). Step 2: for A in d(P), the sets B with A n B in d(P) form a
Dynkin system that contains P, so it contains d(P). A Dynkin system closed under intersections is a sigma-algebra,
so sigma(P) = d(P), which lies in D.

The program checks that the boxes nest.
"""

from mhb.figlib import FILL, FULL, figure, tint

D = (0.0, 0.0, 6.0, 3.4)
DP = (0.3, 0.3, 3.9, 2.7)
P = (0.6, 0.6, 2.0, 1.7)


def inside(a, b):
    return b[0] <= a[0] and b[1] <= a[1] and a[2] <= b[2] and a[3] <= b[3]


assert inside(P, DP) and inside(DP, D)
ALT = ("Three nested rounded boxes. The smallest is the pi-system P, inside the box d(P) = sigma(P), inside a "
       "large box D, any Dynkin system that contains P. Two notes on the right describe the two steps that show "
       "that d(P) is closed under intersections.")


@figure("n6-salg-pi-lambda", size=(FULL * 0.95, 2.2), aspect="equal", alt=ALT)
def pi_lambda(c):
    c.rounded_rect(*D, 0.4, color="ink", width=0.6)
    c.rounded_rect(*DP, 0.35, color="accent", width=0.8, fill=tint("accent", 0.88), layer=FILL)
    c.rounded_rect(*P, 0.25, color="ink", width=0.6, fill="white", layer=FILL)
    c.label((1.3, 1.15), r"\mathcal{P}", size="small")
    c.label((3.0, 2.35), r"d(\mathcal{P}) = \sigma(\mathcal{P})", size="footnotesize", color="accent")
    c.label((5.0, 3.05), r"\mathcal{D}", size="small")
    c.text((6.3, 2.4), r"step 1: $B \in \mathcal{P}$ gives $A \cap B \in d(\mathcal{P})$ for $A \in d(\mathcal{P})$",
           pos="right", size="footnotesize")
    c.text((6.3, 1.7), r"step 2: $A \cap B \in d(\mathcal{P})$ for $A, B \in d(\mathcal{P})$",
           pos="right", size="footnotesize")
    c.text((6.3, 1.0), r"so $d(\mathcal{P})$ is a $\sigma$-algebra", pos="right", size="footnotesize")
