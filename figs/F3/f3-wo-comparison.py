"""F3, Chapter 3, fig:wo-comparison. Two well-orders matched from below until one runs out.

Top: a well-order A of type omega + 2. Bottom: a well-order B of type omega + 5. The least element of A goes to the
least element of B, the next to the next, and so on through the copy of omega and the two points after it. Then A
runs out, and A is isomorphic to the initial segment of B below the third point after its copy of omega. The program
checks that the matching keeps the order.
"""

from mhb.figlib import FULL, figure

L, R, N = 6.5, 0.72, 12


def row(extra):
    return [L * (1 - R ** k) for k in range(N)] + [L + 0.55 * j for j in range(extra)]


A, B = row(2), row(5)
F = list(zip(A, B))          # the matching: the i-th element of A goes to the i-th element of B
assert len(F) == len(A) < len(B)
assert all(p[1] < q[1] for p, q in zip(F, F[1:]))

ALT = ("Two rows of dots, A above and B below, each a copy of omega crowding toward a point and then some more dots: "
       "two more in A and five more in B. Thin lines join each dot of A to the dot of B below it. The dots of B after "
       "the last joined dot are in colour, and a brace marks the part of B that matches A.")


@figure("f3-wo-comparison", size=(FULL * 0.8, 1.45), alt=ALT)
def comparison(c):
    ya, yb = 0.0, -1.3
    c.label((-0.3, ya), "A", pos="left")
    c.label((-0.3, yb), "B", pos="left")
    for x, z in F:
        if x > L * 0.25:
            c.segment((x, ya), (z, yb), color="muted")
    c.segment((A[0], ya), (B[0], yb), color="muted")
    for x in A:
        c.point((x, ya), r=1.4 if x > L - 0.3 or x < L * 0.6 else 1.0)
    for i, z in enumerate(B):
        c.point((z, yb), color="accent" if i >= len(A) else "ink", r=1.4 if z > L - 0.3 or z < L * 0.6 else 1.0)
    c.brace((B[len(A) - 1] + 0.1, yb - 0.25), (0, yb - 0.25), label=r"\cong A")
    c.text((B[len(A)], yb), "B runs on", pos="above right", color="accent", size="small")
