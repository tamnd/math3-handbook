"""C9, Chapter 6, fig:dlgc-middle. The exchange with an adversary between the parties.

A diagram. Alice sends A = 4^123 = 572 and Bob sends B = 4^456 = 1777 in the running group modulo 2039. The adversary
with the exponent e = 789 stops both values and sends E = 4^789 = 1332 to each party. The program asserts the values
and the two keys: Alice computes E^123 = 386 and Bob computes E^456 = 360, and the adversary computes the same keys as
A^789 and B^789.
"""

from mhb.figlib import figure, tint

P, Q, G = 2039, 1019, 4
a, b, e = 123, 456, 789
A, B, E = pow(G, a, P), pow(G, b, P), pow(G, e, P)
assert (A, B, E) == (572, 1777, 1332)
KA, KB = pow(E, a, P), pow(E, b, P)
assert (KA, KB) == (386, 360)
assert pow(A, e, P) == KA and pow(B, e, P) == KB
assert pow(A, b, P) == 348 and KA != KB

ALT = ("Three boxes in a row: Alice on the left, the adversary in the middle, Bob on the right. Alice sends 572 to the "
       "right, and the adversary keeps it. The adversary sends 1332 to Bob. Bob sends 1777 to the left, and the "
       "adversary keeps it and sends 1332 to Alice. Under Alice: key 1332 to the 123 = 386. Under Bob: key 1332 to "
       "the 456 = 360. Under the adversary: both keys, 572 to the 789 = 386 and 1777 to the 789 = 360. A dashed line "
       "at the top shows the key 348 that Alice and Bob think they share.")


@figure("c9-dlgc-middle", size=(5.3, 2.2), aspect="auto", alt=ALT)
def middle(c):
    c.view(-0.3, 16.3, -2.6, 4.6)
    boxes = [(0.0, "Alice", "ink"), (6.0, "adversary", "accent"), (12.0, "Bob", "ink")]
    w = 4.0
    for x0, name, col in boxes:
        fill = tint("accent", 0.9) if col == "accent" else None
        c.rounded_rect(x0, 0.0, x0 + w, 2.2, 0.3, color=col, fill=fill)
        c.text((x0 + w / 2, 1.1), name, size="footnotesize")
    # top lane: messages to the right
    c.arrow((4.15, 1.7), (5.85, 1.7))
    c.label((5.0, 1.7), "572", pos="above", size="scriptsize")
    c.arrow((10.15, 1.7), (11.85, 1.7))
    c.label((11.0, 1.7), "1332", pos="above", size="scriptsize")
    # bottom lane: messages to the left
    c.arrow((11.85, 0.5), (10.15, 0.5))
    c.label((11.0, 0.5), "1777", pos="below", size="scriptsize")
    c.arrow((5.85, 0.5), (4.15, 0.5))
    c.label((5.0, 0.5), "1332", pos="below", size="scriptsize")
    # keys
    c.label((2.0, -0.9), r"1332^{123} = 386", pos="center", size="footnotesize")
    c.label((14.0, -0.9), r"1332^{456} = 360", pos="center", size="footnotesize")
    c.label((8.0, -0.75), r"572^{789} = 386", pos="center", size="footnotesize", color="accent")
    c.label((8.0, -1.75), r"1777^{789} = 360", pos="center", size="footnotesize", color="accent")
    # what the parties believe
    c.segment((2.0, 2.35), (2.0, 3.4), dash="dashed")
    c.segment((14.0, 2.35), (14.0, 3.4), dash="dashed")
    c.segment((2.0, 3.4), (14.0, 3.4), dash="dashed")
    c.label((8.0, 3.4), r"\text{believed shared key } 348", pos="above", size="footnotesize")
