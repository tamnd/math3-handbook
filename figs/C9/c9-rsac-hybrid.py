"""C9, Chapter 5, fig:rsac-hybrid. The two parts of a hybrid ciphertext.

A diagram with no computed data. The sender locks a fresh key k with the public key, and the message goes under k.
The receiver opens the first part with the secret key and the second part with k.
"""

from mhb.figlib import figure, tint

ALT = ("A diagram in three columns. On the left a box for the sender makes a fresh key k with its encapsulation "
       "c1 under the public key pk, and encrypts m under k. In the middle the ciphertext is a short block c1, then a "
       "long block c2, the message under k. On the right a box for the receiver opens c1 with the secret key sk to get "
       "k, and then opens c2 with k to get m.")


@figure("c9-rsac-hybrid", size=(5.3, 1.9), aspect="auto", alt=ALT)
def hybrid(c):
    c.view(0, 16, -0.4, 5.6)
    # the sender
    c.rounded_rect(0.1, 0.4, 3.9, 5.0, 0.25, fill=tint("accent", 0.85), color="accent")
    c.text((2.0, 4.3), "sender", size="footnotesize")
    c.label((2.0, 3.0), r"(c_1, k) \leftarrow \mathrm{Encaps}(pk)", pos="center", size="scriptsize")
    c.label((2.0, 1.7), r"c_2 \leftarrow \mathrm{Enc}_S(k, m)", pos="center", size="scriptsize")
    # the ciphertext
    c.rounded_rect(5.2, 2.0, 7.2, 3.4, 0.12, fill=tint("accent", 0.6), color="accent")
    c.rounded_rect(7.2, 2.0, 11.0, 3.4, 0.12, color="ink")
    c.label((6.2, 2.7), r"c_1", pos="center", size="footnotesize")
    c.label((9.1, 2.7), r"c_2", pos="center", size="footnotesize")
    c.text((6.2, 3.4), "k locked with pk", pos="above", size="scriptsize", gap=4)
    c.text((9.1, 2.0), "m under k", pos="below", size="scriptsize", gap=4)
    c.arrow((3.9, 2.7), (5.2, 2.7))
    # the receiver
    c.rounded_rect(12.2, 0.4, 15.9, 5.0, 0.25, color="ink")
    c.text((14.05, 4.3), "receiver", size="footnotesize")
    c.label((14.05, 3.0), r"k = \mathrm{Decaps}(sk, c_1)", pos="center", size="scriptsize")
    c.label((14.05, 1.7), r"m = \mathrm{Dec}_S(k, c_2)", pos="center", size="scriptsize")
    c.arrow((11.0, 2.7), (12.2, 2.7))
