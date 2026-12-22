"""C9, Chapter 1, fig:secd-game. The one-message game: the challenger, the adversary and their messages.

A diagram with no computed data. The left panel is the world b = 0 and the right panel the world b = 1. The
adversary sees the same kind of messages in both.
"""

from mhb.figlib import figure, style, tint

ALT = ("Two diagrams side by side, one for each value of the hidden bit b. In each, a box for the challenger stands "
       "left of a box for the adversary. The adversary sends the messages m0 and m1. The challenger draws a key and "
       "sends back the encryption of m0 in the first diagram and of m1 in the second. The adversary outputs b prime.")


@figure("c9-secd-game", size=(5.3, 2.1), panels=2, aspect="auto", alt=ALT)
def game(*cs):
    for b, c in enumerate(cs):
        c.view(0, 10, -1.3, 6.2)
        c.rounded_rect(0.1, 0.4, 3.1, 5.2, 0.25, fill=tint("accent", 0.85), color="accent")
        c.rounded_rect(7.4, 0.4, 9.7, 5.2, 0.25, color="ink")
        c.label((1.6, 4.6), r"\mathcal{C}", pos="center")
        c.label((8.55, 4.6), r"\mathcal{A}", pos="center")
        c.label((1.6, 2.7), r"k \leftarrow \mathrm{Gen}", pos="center", size="footnotesize")
        c.arrow((7.4, 3.7), (3.1, 3.7))
        c.label((5.25, 3.7), "m_0, m_1", pos="above", size="footnotesize")
        c.arrow((3.1, 1.7), (7.4, 1.7))
        c.label((5.25, 1.7), rf"\mathrm{{Enc}}(k, m_{b})", pos="above", size="footnotesize", color="accent")
        c.arrow((8.55, 0.4), (8.55, -0.7))
        c.label((8.55, -0.75), "b'", pos="below", size="footnotesize", gap=1)
        c.caption = f"the world b = {b}"
