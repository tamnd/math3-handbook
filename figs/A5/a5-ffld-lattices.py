"""A5, Chapter 5, fig:ffld-lattices. The subfields of F_4096 beside the divisors of 12.

4096 = 2^12. The subfields of F_{2^12} are the fields F_{2^d} for the divisors d of 12, and F_{2^m} lies in F_{2^n}
exactly when m divides n. So the lattice of subfields (left) and the lattice of divisors of 12 under divisibility
(right) have the same shape: six nodes and seven edges, each edge an extension of prime degree 2 or 3. The program
lists the divisors, the edges (m below n when n/m is prime) and the field sizes 2^d.
"""

from mhb.figlib import figure

D = [d for d in range(1, 13) if 12 % d == 0]
assert D == [1, 2, 3, 4, 6, 12]
EDGES = [(m, n) for m in D for n in D if n % m == 0 and n // m in (2, 3)]
assert sorted(EDGES) == [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)]
SIZE = {d: 2 ** d for d in D}
assert SIZE[12] == 4096 and SIZE[6] == 64


def pos(d):
    a = {1: 0, 2: 1, 3: 0, 4: 2, 6: 1, 12: 2}[d]  # the power of 2 in d
    b = 1 if d % 3 == 0 else 0  # the power of 3 in d
    return (-0.85 * a + 0.95 * b, 1.0 * a + 1.25 * b)


ALT = ("Two diagrams of the same shape side by side. Left: the subfields of F 4096, with F 2 at the bottom; above it "
       "F 4 and F 8; above those F 16 and F 64; and F 4096 at the top. Lines join F 2 to F 4 and F 8, F 4 to F 16 and "
       "F 64, F 8 to F 64, and F 16 and F 64 to F 4096. Right: the divisors 1, 2, 3, 4, 6 and 12 of 12, joined in the "
       "same way, each line labelled 2 or 3, the quotient of its ends.")


def draw(c, name, label_degree):
    for m, n in EDGES:
        (x0, y0), (x1, y1) = pos(m), pos(n)
        c.segment((x0, y0), (x1, y1), color="ink", width=0.6)
        if label_degree:
            c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(n // m), pos=("left" if n // m == 2 else "right"),
                    size="footnotesize", color="accent")
    for d in D:
        x, y = pos(d)
        c.rounded_rect(x - 0.42, y - 0.2, x + 0.42, y + 0.2, 0.08, color="ink", width=0.6, fill="white")
        c.label((x, y), name(d), pos="center", size="footnotesize")
    c.view(-2.2, 1.5, -0.35, 3.6)


@figure("a5-ffld-lattices", size=(5.3, 2.9), panels=2, share=True, alt=ALT)
def lattices(a, b):
    draw(a, lambda d: rf"\mathbb{{F}}_{{{SIZE[d]}}}", False)
    draw(b, lambda d: str(d), True)
