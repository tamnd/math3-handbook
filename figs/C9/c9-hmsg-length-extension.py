"""C9, Chapter 4, fig:hmsg-length-extension. The toy code H(k || m) and its extension by the adversary.

The toy hash has blocks and chain values in Z_1019, the compression function h(z, x) = (z + x)^3 + z mod 1019, the
start value 1 and a last block with the number of blocks. The program asserts the chain 1, 406, 637, 100 and the
tag 459 of m = (3, 141) under the key block k = 345, and that the adversary, from the tag alone, gets the value
h(h(459, 500), 5) = 350, which is the true tag of (3, 141, 3, 500).
"""

from mhb.figlib import figure, style, tint

Q = 1019


def h(z, x):
    return ((z + x) ** 3 + z) % Q


def chain(blocks):
    zs = [1]
    for x in blocks:
        zs.append(h(zs[-1], x))
    zs.append(h(zs[-1], len(blocks)))
    return zs


Z = chain([345, 3, 141])
assert Z == [1, 406, 637, 100, 459]
FORGED = h(h(Z[-1], 500), 5)
assert FORGED == 350 == chain([345, 3, 141, 3, 500])[-1] and h(Z[-1], 500) == 487

ALT = ("A chain of six boxes labelled h. The first four belong to the owner of the key: from the start value 1 they "
       "take the key block 345 in grey, then 3, 141 and the length 3, with chain values 406, 637, 100 and the tag "
       "459. The last two boxes are coloured and belong to the adversary: from 459 they take the block 500 and the "
       "new length 5, with chain value 487 and the forged tag 350.")

W, HT = 0.8, 0.55
XS = [1.2 + 1.55 * i for i in range(6)]
BLOCKS = ["k = 345", "3", "141", "3", "500", "5"]
VALUES = ["406", "637", "100", "459", "487", "350"]


@figure("c9-hmsg-length-extension", size=(5.3, 1.7), aspect="equal", alt=ALT)
def extension(c):
    c.rounded_rect(XS[4] - 0.75, -0.75, XS[5] + 1.25, 1.35, 0.12, color=None, fill=tint("accent", 0.88))
    c.label((0.0, 0.0), "1", pos="center", size="footnotesize")
    c.arrow((0.2, 0.0), (XS[0] - W / 2, 0.0))
    for i, x in enumerate(XS):
        hot = i >= 4
        c.rounded_rect(x - W / 2, -HT / 2, x + W / 2, HT / 2, 0.08, color="accent" if hot else "ink",
                       fill="white" if hot else None)
        c.label((x, 0.0), "h", pos="center")
        c.arrow((x, 0.95), (x, HT / 2), color="muted" if i == 0 else "ink")
        c.label((x, 0.95), BLOCKS[i], pos="above", size="footnotesize", color="muted" if i == 0 else "ink")
        end = XS[i + 1] - W / 2 if i < 5 else XS[5] + 1.1
        c.arrow((x + W / 2, 0.0), (end, 0.0))
        c.label(((x + W / 2 + end) / 2, 0.0), VALUES[i], pos="below", size="footnotesize",
                color="accent" if i in (3, 5) else "ink")
