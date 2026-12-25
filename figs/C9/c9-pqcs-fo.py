"""C9, Chapter 11, fig:pqcs-fo. Encapsulation and decapsulation in the transform of Fujisaki and Okamoto.

A diagram with no computed data. The left panel is the encapsulation: the coins come from the message by G, and
the key from the message by H. The right panel is the decapsulation: it decrypts, encrypts again with the coins
G(m'), compares, and on a mismatch returns the key H'(s, c) without saying that it refused.
"""

from mhb.figlib import figure, style, tint

ALT = ("Two flow diagrams. Left, encapsulation: a uniform message m goes into a box G that gives the coins r, and "
       "m and r go into a box Enc that gives the ciphertext c. The message also goes into a box H that gives the "
       "key K. Right, decapsulation: the ciphertext c goes into a box Dec that gives m prime. The box Enc, drawn in "
       "the accent colour, encrypts m prime again with the coins G of m prime and gives c prime. A box compares c "
       "prime with c. On equality the key is H of m prime, otherwise it is H prime of s and c.")


def box(c, x, y, w, h, text, accent=False):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.2,
                   fill=tint("accent", 0.85) if accent else None, color="accent" if accent else "ink")
    c.label((x, y), text, pos="center", size="footnotesize")


@figure("c9-pqcs-fo", size=(5.3, 2.9), panels=2, aspect="auto", alt=ALT)
def fo(enc, dec):
    c = enc
    c.view(0, 10, 0, 10.4)
    c.label((5, 9.8), r"m \leftarrow \mathcal{M}", pos="center", size="footnotesize")
    box(c, 2.2, 7.2, 2.6, 1.2, "G")
    box(c, 7.8, 7.2, 2.6, 1.2, "H")
    box(c, 3.6, 4.3, 5.4, 1.3, r"\mathrm{Enc}(pk, m; r)")
    c.arrow((4.6, 9.3), (2.6, 7.8))
    c.arrow((5.4, 9.3), (7.4, 7.8))
    c.arrow((5.0, 9.3), (5.0, 4.95))
    c.arrow((2.2, 6.6), (2.2, 4.95))
    c.label((2.2, 5.8), "r", pos="left", size="footnotesize", gap=2)
    c.arrow((3.6, 3.65), (3.6, 1.6))
    c.label((3.6, 1.5), "c", pos="below", size="footnotesize", gap=1)
    c.arrow((7.8, 6.6), (7.8, 1.6))
    c.label((7.8, 1.5), "K = H(m)", pos="below", size="footnotesize", gap=1)
    c.caption = "encapsulation"

    c = dec
    c.view(0, 10, 0, 10.4)
    c.label((3.2, 9.9), "c", pos="center", size="footnotesize")
    box(c, 3.2, 8.2, 4.0, 1.2, r"\mathrm{Dec}(sk, c)")
    c.arrow((3.2, 9.6), (3.2, 8.8))
    c.arrow((3.2, 7.6), (3.2, 6.65))
    c.label((3.2, 7.1), "m'", pos="right", size="footnotesize", gap=2)
    box(c, 3.2, 6.0, 6.0, 1.3, r"c' = \mathrm{Enc}(pk, m'; G(m'))", accent=True)
    c.arrow((3.2, 5.35), (3.2, 4.25))
    box(c, 3.2, 3.6, 3.2, 1.3, r"c' = c\,?")
    c.segment((3.7, 9.9), (8.6, 9.9), width=style.CTRL)
    c.segment((8.6, 9.9), (8.6, 3.6), width=style.CTRL)
    c.arrow((8.6, 3.6), (4.8, 3.6))
    c.arrow((2.2, 2.95), (1.5, 1.6))
    c.text((1.6, 2.4), "yes", pos="left", size="scriptsize", gap=2)
    c.label((1.5, 1.5), "H(m')", pos="below", size="footnotesize", gap=1)
    c.arrow((4.2, 2.95), (6.0, 1.6))
    c.text((5.3, 2.4), "no", pos="right", size="scriptsize", gap=2)
    c.label((6.0, 1.5), "H'(s, c)", pos="below", size="footnotesize", gap=1)
    c.caption = "decapsulation"
