"""C9, Chapter 3, fig:symc-cbc-ctr. Cipher block chaining and counter mode as diagrams, for a message of three blocks."""

from mhb.figlib import figure, style, tint

ALT = ("Two diagrams with three columns each. On the left a random word enters a circle with a plus sign together with "
       "the first message block, the sum goes down through a box E and comes out as a ciphertext block, and an arrow "
       "leads from this block to the circle of the next column. On the right the nonce with the counter 0, 1, 2 goes "
       "through a box E in each column, and the message block is added below the box. No arrow links the columns.")


def box(c, x, y):
    c.polygon([(x - 0.42, y - 0.28), (x + 0.42, y - 0.28), (x + 0.42, y + 0.28), (x - 0.42, y + 0.28)],
              fill=tint("accent", 0.75), color="accent", width=style.CONSTR)
    c.label((x, y), r"E_k", pos="center")


def plus(c, x, y):
    c.circle((x, y), 0.17, color="ink", width=style.CONSTR)
    c.segment((x - 0.17, y), (x + 0.17, y), width=style.CONSTR)
    c.segment((x, y - 0.17), (x, y + 0.17), width=style.CONSTR)


@figure("c9-symc-cbc-ctr", size=(5.3, 2.3), panels=2, aspect="auto", alt=ALT)
def two(a, b):
    a.view(-0.2, 5.4, -0.35, 4.25)
    a.label((0.25, 0), r"c_0", pos="center")
    a.arrow((0.25, 0.25), (0.25, 2.95), color="muted")
    a.arrow((0.25, 2.95), (1.18, 2.95), color="muted")
    for i in range(1, 4):
        x = 1.4 + 1.6 * (i - 1)
        a.label((x, 4.0), rf"m_{i}", pos="center")
        a.arrow((x, 3.75), (x, 3.14))
        plus(a, x, 2.95)
        a.arrow((x, 2.78), (x, 1.93))
        box(a, x, 1.62)
        a.arrow((x, 1.34), (x, 0.25))
        a.label((x, 0), rf"c_{i}", pos="center")
        if i < 3:
            a.segment((x, 0.75), (x + 0.75, 0.75), color="muted")
            a.segment((x + 0.75, 0.75), (x + 0.75, 2.95), color="muted")
            a.arrow((x + 0.75, 2.95), (x + 1.4, 2.95), color="muted")
    a.caption = "cipher block chaining"
    b.view(-0.2, 5.4, -0.35, 4.25)
    for i in range(1, 4):
        x = 1.0 + 1.75 * (i - 1)
        b.label((x, 4.0), rf"N \,\|\, {i - 1}", pos="center")
        b.arrow((x, 3.75), (x, 2.93))
        box(b, x, 2.62)
        b.arrow((x, 2.34), (x, 1.44))
        plus(b, x, 1.25)
        b.label((x - 0.85, 1.25), rf"m_{i}", pos="center")
        b.arrow((x - 0.6, 1.25), (x - 0.2, 1.25))
        b.arrow((x, 1.08), (x, 0.25))
        b.label((x, 0), rf"c_{i}", pos="center")
    b.caption = "counter mode"
