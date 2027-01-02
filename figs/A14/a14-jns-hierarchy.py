"""A14, Chapter 9, fig:jns-hierarchy. The conditions of Chapters 8 and 9: Pixley term and arithmetical (both ways),
arithmetical to CP and CD, majority term to near-unanimity term to CD, and CP and CD to CM. The asserts check examples only,
not the arrows: on {0, 1} the lattice median is a majority term and a near-unanimity term of arity 4 after a dummy
variable, and the Boolean term (x ^ z) v (x ^ y' ^ z') v (x' ^ y' ^ z) is a Pixley term."""

from itertools import product

from mhb.figlib import figure


def med(x, y, z):
    return (x & y) | (x & z) | (y & z)


def pix(x, y, z):
    return (x & z) | (x & (1 - y) & (1 - z)) | ((1 - x) & (1 - y) & z)


for x, y in product((0, 1), repeat=2):
    assert med(x, x, y) == med(x, y, x) == med(y, x, x) == x
    assert pix(x, y, y) == x and pix(x, y, x) == x and pix(x, x, y) == y
    assert all(med(*args[:3]) == x for args in ((y, x, x, x), (x, y, x, x), (x, x, y, x), (x, x, x, y)))

ALT = ("Seven boxes joined by arrows. At the top left, Pixley term, with a double arrow to arithmetical. From "
       "arithmetical, arrows go down to CP and to CD. At the top right, majority term has an arrow down to "
       "near-unanimity term, which has an arrow left to CD. At the bottom, CM receives arrows from CP and from CD.")

BOX = {"pix": (0.0, 2.0, "Pixley term"), "ar": (2.4, 2.0, "arithmetical"), "maj": (5.4, 2.0, "majority term"),
       "cp": (1.2, 1.0, "CP"), "cd": (3.6, 1.0, "CD"), "nu": (5.4, 1.0, "near-unanimity term"),
       "cm": (2.4, 0.0, "CM")}
W = {"pix": 0.8, "ar": 0.8, "maj": 0.85, "cp": 0.35, "cd": 0.35, "nu": 1.05, "cm": 0.35}


@figure("a14-jns-hierarchy", size=(5.0, 1.8), alt=ALT)
def hierarchy(c):
    for k, (x, y, t) in BOX.items():
        c.rounded_rect(x - W[k], y - 0.22, x + W[k], y + 0.22, 0.08, color="muted")
        c.text((x, y), t, size="scriptsize")
    c.arrow((0.85, 2.0), (1.55, 2.0), both=True)
    c.arrow((2.2, 1.76), (1.4, 1.24))
    c.arrow((2.6, 1.76), (3.4, 1.24))
    c.arrow((5.4, 1.76), (5.4, 1.24))
    c.arrow((4.3, 1.0), (4.0, 1.0))
    c.arrow((1.4, 0.76), (2.2, 0.24))
    c.arrow((3.4, 0.76), (2.6, 0.24))
