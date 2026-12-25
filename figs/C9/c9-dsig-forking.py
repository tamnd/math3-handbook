"""C9, Chapter 8, fig:dsig-forking. The two runs of the forking algorithm, which part at the query J.

The runs share the coins and the answers h_1, ..., h_{J-1}. At query J = (R, m) they get the answers 5 and 9. The
program uses the numbers of Section 8.4 in the running group (g = 4 of order 1019 modulo 2039, x = 123, k = 77),
asserts that both forgeries pass the check, and asserts that the extraction gives 123.
"""

from mhb.figlib import figure

P, Q, G = 2039, 1019, 4
X, K = 123, 77
Y, R = pow(G, X, P), pow(G, K, P)
E1, E2 = 5, 9
S1, S2 = (K + E1 * X) % Q, (K + E2 * X) % Q
assert (Y, R, S1, S2) == (572, 360, 692, 165)
assert pow(G, S1, P) == R * pow(Y, E1, P) % P and pow(G, S2, P) == R * pow(Y, E2, P) % P
assert (S1 - S2) * pow(E1 - E2, -1, Q) % Q == X

ALT = ("A path of dots from the left, labelled h_1 up to h_{J-1}, shared by two runs. At the query J, the query (R, m) "
       "with R = 360, the path splits in two. The upper branch gets the answer h_J = 5 and ends with the forgery "
       "s = 692; the lower branch gets the answer h'_J = 9 and ends with s' = 165. On the right: x = (692 - 165)/(5 - 9) "
       "= 123 modulo 1019.")


@figure("c9-dsig-forking", size=(4.6, 2.3), aspect="auto", alt=ALT)
def forking(c):
    c.view(-0.6, 13.2, -0.9, 5.0)
    y0 = 2.2
    trunk = [0.0, 1.2, 2.4, 3.6]
    c.segment((0.0, y0), (4.8, y0), color="muted", width=0.8)
    for x, lab in zip(trunk, ["h_1", "h_2", r"\cdots", "h_{J-1}"]):
        c.point((x, y0), lab, pos="below", color="ink", size="footnotesize")
    c.point((4.8, y0), r"\text{query } J = (R, m)", pos="above left", color="accent", size="footnotesize")
    for sign, e, s, tag in [(1, E1, S1, "h_J"), (-1, E2, S2, "h'_J")]:
        y1 = y0 + 1.5 * sign
        c.segment((4.8, y0), (6.4, y1), color="accent", width=0.8)
        c.segment((6.4, y1), (8.8, y1), color="accent", width=0.8)
        c.point((6.4, y1), rf"{tag} = {e}", pos="above" if sign > 0 else "below", color="accent", size="footnotesize")
        c.point((7.6, y1), color="accent")
        c.label((8.9, y1), rf"s{'' if sign > 0 else chr(39)} = {s}", pos="right", size="footnotesize")
    c.label((11.6, y0), r"x = \frac{%d - %d}{%d - %d} = %d" % (S1, S2, E1, E2, X), pos="center", size="footnotesize")
    c.text((6.2, -0.6), f"R = {R}; both forgeries pass the check", pos="center", size="scriptsize", color="muted")
