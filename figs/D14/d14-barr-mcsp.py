"""D14, Chapter 9, fig:barr-mcsp. The functions of three variables by size, cut at s = 2.

The Go package examples/D14/barriers computes the five numbers in a test.
"""

from mhb.figlib import figure, tint

COUNT = [5, 33, 114, 80, 24]
assert sum(COUNT) == 256 and sum(COUNT[:3]) == 152 and sum(COUNT[3:]) == 104

ALT = ("Five bars for the sizes 0 to 4 with the heights 5, 33, 114, 80 and 24. A dashed vertical line stands between the sizes 2 and 3 and has the label s = 2. "
       "The bars left of it are shaded, with the words yes, 152 above them; right of the line are the words no, 104.")


@figure("d14-barr-mcsp", size=(3.9, 2.1), alt=ALT)
def draw(c):
    for k, v in enumerate(COUNT):
        h = v / 30
        c.polygon([(k * 1.5 + 0.2, 0), (k * 1.5 + 1.3, 0), (k * 1.5 + 1.3, h), (k * 1.5 + 0.2, h)], color="ink",
                  fill=tint("accent", 0.6) if k <= 2 else "light")
        c.label((k * 1.5 + 0.75, h), str(v), pos="above", size="footnotesize")
        c.label((k * 1.5 + 0.75, 0), str(k), pos="below", size="footnotesize")
    c.segment((0, 0), (7.5, 0), width=0.9)
    c.segment((4.5, 0), (4.5, 4.6), width=0.9, dash="dashed")
    c.label((4.5, 4.6), "s = 2", pos="above", size="small")
    c.text((1.4, 3.7), "yes, 152", size="small")
    c.text((6.3, 3.7), "no, 104", size="small")
    c.text((3.75, -0.95), "least number of gates", size="footnotesize")
    c.view(-0.1, 7.7, -1.25, 5.2)
