"""C9, Chapter 4, fig:hmsg-cbc-forgery. A forgery of CBC chaining used as a code for messages of different lengths.

The toy block cipher on bytes is E(x) = 167 (x xor 5a) + 13 mod 256, a permutation. The tags of the one-block
messages 41 and 42 are aa and b5. The two-block message (41, 42 xor aa) = (41, e8) gets the tag b5 without a query:
the second step receives aa xor e8 = 42, the input of the second query.
"""

from mhb.figlib import figure, style, tint

K = 0x5A


def E(x):
    return (167 * (x ^ K) + 13) % 256


def cbc(blocks):
    t = 0
    for m in blocks:
        t = E(t ^ m)
    return t


assert sorted(E(x) for x in range(256)) == list(range(256))
T1, T2 = cbc([0x41]), cbc([0x42])
FORGED = [0x41, 0x42 ^ T1]
assert (T1, T2, FORGED[1]) == (0xAA, 0xB5, 0xE8) and cbc(FORGED) == T2

ALT = ("Top row: two queries. The block 41 goes into a box E_k and gives the tag aa; the block 42 goes into another "
       "box E_k and gives the tag b5. Bottom row: the forged message. The block 41 goes into E_k and gives aa; at a "
       "circle with a plus sign the second block e8 is added, which gives 42; a second box E_k, coloured, gives b5, "
       "the tag of the second query.")

W, HT = 0.8, 0.55
X1, XO, X2 = 1.4, 2.8, 4.2
TOP, BOT = 1.75, 0.0
R = 0.16


def hexs(v):
    return r"\mathtt{" + f"{v:02x}" + "}"


def box(c, x, y, hot=False):
    c.rounded_rect(x - W / 2, y - HT / 2, x + W / 2, y + HT / 2, 0.08, color="accent" if hot else "ink",
                   fill="white")
    c.label((x, y), "E_k", pos="center")


def feed(c, x, y, v, color="ink"):
    c.arrow((x, y + 0.85), (x, y + HT / 2 if abs(x - XO) > 1e-9 else y + R), color=color)
    c.label((x, y + 0.85), hexs(v), pos="above", size="footnotesize", color=color)


@figure("c9-hmsg-cbc-forgery", size=(5.0, 2.4), aspect="equal", alt=ALT)
def forgery(c):
    c.text((-0.1, TOP), "queries", pos="left", size="footnotesize", color="muted")
    c.text((-0.1, BOT), "forgery", pos="left", size="footnotesize", color="muted")
    for x, m, t in ((X1, 0x41, T1), (X2, 0x42, T2)):
        box(c, x, TOP)
        feed(c, x, TOP, m)
        c.arrow((x + W / 2, TOP), (x + W / 2 + 0.75, TOP))
        c.label((x + W / 2 + 0.75, TOP), hexs(t), pos="right", size="footnotesize")
    box(c, X1, BOT)
    feed(c, X1, BOT, FORGED[0])
    c.arrow((X1 + W / 2, BOT), (XO - R, BOT))
    c.label(((X1 + W / 2 + XO - R) / 2, BOT), hexs(T1), pos="below", size="footnotesize")
    c.circle((XO, BOT), R, color="ink", width=style.VECTOR)
    c.segment((XO - R, BOT), (XO + R, BOT), width=style.VECTOR)
    c.segment((XO, BOT - R), (XO, BOT + R), width=style.VECTOR)
    feed(c, XO, BOT, FORGED[1], color="accent")
    c.arrow((XO + R, BOT), (X2 - W / 2, BOT))
    c.label(((XO + R + X2 - W / 2) / 2, BOT), hexs(0x42), pos="below", size="footnotesize")
    box(c, X2, BOT, hot=True)
    c.arrow((X2 + W / 2, BOT), (X2 + W / 2 + 0.75, BOT), color="accent")
    c.label((X2 + W / 2 + 0.75, BOT), hexs(cbc(FORGED)), pos="right", size="footnotesize", color="accent")
