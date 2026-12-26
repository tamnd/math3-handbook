"""C9, Chapter 4, fig:hmsg-aead. Encryption with authentication, the goal of the chapter, seen from outside.

The sender puts the key k, a nonce N, a header A that travels in clear, and the message m into Enc, which outputs
the ciphertext c and the tag t. The values N, A, c and t cross an open channel. The receiver puts them with the
same key into Dec and gets m back, or the sign for rejection when anything was changed on the way.
"""

from mhb.figlib import figure, style, tint

ALT = ("Two boxes, Enc on the left and Dec on the right. Into Enc go, from above, the key k, a nonce N, a header A and "
       "the message m. An arrow labelled N, A, c, t goes from Enc across an open channel to Dec. The same key k goes "
       "into Dec from above. Out of Dec comes either m or the rejection sign.")

BOX = 1.2, 0.9
ENC_X, DEC_X = 0.9, 4.9
Y0 = 0.0
TOP = 1.65
INPUTS = [("k", 1.08, "accent"), ("N", 1.36, "ink"), ("A", 1.64, "ink"), ("m", 1.92, "ink")]

assert all(ENC_X < x < ENC_X + BOX[0] for _, x, _ in INPUTS)


@figure("c9-hmsg-aead", size=(5.3, 1.75), aspect="equal", alt=ALT)
def aead(c):
    w, h = BOX
    for x0, name in ((ENC_X, r"\mathrm{Enc}"), (DEC_X, r"\mathrm{Dec}")):
        c.rounded_rect(x0, Y0, x0 + w, Y0 + h, 0.1, color="ink")
        c.label((x0 + w / 2, Y0 + h / 2), name, pos="center")
    for name, x, col in INPUTS:
        c.arrow((x, TOP), (x, Y0 + h), color=col)
        c.label((x, TOP), name, pos="above", size="footnotesize", color=col)
    kx = DEC_X + w / 2
    c.arrow((kx, TOP), (kx, Y0 + h), color="accent")
    c.label((kx, TOP), "k", pos="above", size="footnotesize", color="accent")
    c.rounded_rect(ENC_X + w + 0.35, -0.35, DEC_X - 0.35, Y0 + h + 0.3, 0.1, color=None,
                   fill=tint("muted", 0.88))
    c.arrow((ENC_X + w, Y0 + h / 2), (DEC_X, Y0 + h / 2))
    c.label(((ENC_X + w + DEC_X) / 2, Y0 + h / 2), "N,\\ A,\\ c,\\ t", pos="above", size="footnotesize")
    c.text(((ENC_X + w + DEC_X) / 2, -0.2), "open channel", size="footnotesize", color="muted")
    c.arrow((DEC_X + w, Y0 + h / 2), (DEC_X + w + 0.75, Y0 + h / 2))
    c.label((DEC_X + w + 0.75, Y0 + h / 2), "m \\text{ or } \\bot", pos="right", size="footnotesize")
