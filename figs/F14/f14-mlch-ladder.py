"""F14, Chapter 2, fig:mlch-ladder. The claim Λ(f) φ_v = φ_w for the associator f.

The left column is the recipe for φ_v with v = (a b) c, the right column the one for φ_w with w = a (b c). The
program follows the recursion for a word and lists the products that are joined, and checks that both columns start at
the same object.
"""

from mhb.figlib import FULL, figure

from _f14 import Diagram
from _words14 import leaves

V, W = (("a", "b"), "c"), ("a", ("b", "c"))


def joins(w):
    """The products that the recursion joins, in order."""
    return [] if isinstance(w, str) else joins(w[0]) + joins(w[1]) + [("".join(leaves(w[0])), "".join(leaves(w[1])))]


assert leaves(V) == leaves(W)
assert joins(V) == [("a", "b"), ("ab", "c")] and joins(W) == [("b", "c"), ("a", "bc")]

ALT = ("Two columns of three objects with arrows down. Both begin with N, the product of Lambda a, Lambda b and Lambda "
       "c, and an equality sign joins the two. The left column joins a and b by phi and then ab with c. The right "
       "column joins b and c and then a with bc. The last row is Lambda(alpha), from the left column to the right one.")


@figure("f14-mlch-ladder", size=(FULL, 2.5), alt=ALT)
def ladder(a):
    d = Diagram(a, size="small", label_size="footnotesize")
    x, y = 0.0, 6.0
    d.obj("N", (x, 3.0), r"N = \Lambda(a) \otimes \Lambda(b) \otimes \Lambda(c)", color="accent")
    d.obj("N1", (y, 3.0), r"N = \Lambda(a) \otimes \Lambda(b) \otimes \Lambda(c)", color="accent")
    d.obj("V", (x, 1.5), r"\Lambda(a \otimes b) \otimes \Lambda(c)")
    d.obj("W", (y, 1.5), r"\Lambda(a) \otimes \Lambda(b \otimes c)")
    d.obj("V1", (x, 0.0), r"\Lambda((a \otimes b) \otimes c)")
    d.obj("W1", (y, 0.0), r"\Lambda(a \otimes (b \otimes c))")
    a.label((3.0, 3.0), "=", pos="center", size="normalsize")
    d.arr("N", "V", r"\varphi_{a,b} \otimes 1", side="right")
    d.arr("V", "V1", r"\varphi_{a \otimes b, \, c}", side="right")
    d.arr("N1", "W", r"1 \otimes \varphi_{b,c}")
    d.arr("W", "W1", r"\varphi_{a, \, b \otimes c}")
    d.arr("V1", "W1", r"\Lambda(\alpha_{a,b,c})", color="accent")
