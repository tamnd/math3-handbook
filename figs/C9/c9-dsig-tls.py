"""C9, Chapter 8, fig:dsig-tls. The full handshake of TLS 1.3 with a certificate for the server only.

The messages follow Figure 1 of RFC 8446 (Section 2), without the optional ones. The program asserts that the
messages in braces are exactly those after the ServerHello, as in the figure of the RFC.
"""

from mhb.figlib import figure, tint

# (direction, text, encrypted): direction +1 is client to server.
MESSAGES = [
    (+1, r"\text{ClientHello}, \; g^a", False),
    (-1, r"\text{ServerHello}, \; g^b", False),
    (-1, r"\{\text{EncryptedExtensions}\}", True),
    (-1, r"\{\text{Certificate}\}", True),
    (-1, r"\{\text{CertificateVerify: } \mathrm{Sign}(\text{hash of transcript})\}", True),
    (-1, r"\{\text{Finished: MAC of transcript}\}", True),
    (+1, r"\{\text{Finished: MAC of transcript}\}", True),
]
assert [enc for _, _, enc in MESSAGES] == [False, False, True, True, True, True, True]

ALT = ("Two vertical lines, the client on the left and the server on the right, with seven arrows between them from "
       "top to bottom: ClientHello with g^a to the server; ServerHello with g^b to the client; then, in braces and "
       "encrypted, EncryptedExtensions, Certificate, CertificateVerify with a signature on the hash of the "
       "transcript, and Finished with a MAC of the transcript, all to the client; and last Finished from the client "
       "to the server. A shaded band marks the encrypted messages.")


@figure("c9-dsig-tls", size=(4.6, 2.8), aspect="auto", alt=ALT)
def tls(c):
    xl, xr = 0.0, 10.0
    n = len(MESSAGES)
    top = 0.9 * n + 0.6
    c.view(-1.2, 11.2, 0.1, top + 1.0)
    c.text((xl, top + 0.45), "client", pos="center", size="footnotesize")
    c.text((xr, top + 0.45), "server", pos="center", size="footnotesize")
    band_top = top - 0.9 * 2 + 0.2 - 0.15
    bottom = top - 0.9 * n + 0.2 - 0.3
    c.region([(xl + 0.1, band_top), (xr - 0.1, band_top), (xr - 0.1, bottom), (xl + 0.1, bottom)],
             color="accent", k=0.93)
    c.segment((xl, top), (xl, bottom - 0.1), color="muted", width=0.6)
    c.segment((xr, top), (xr, bottom - 0.1), color="muted", width=0.6)
    for i, (d, text, enc) in enumerate(MESSAGES):
        y = top - 0.9 * (i + 1) + 0.2
        a, b = ((xl, y), (xr, y)) if d > 0 else ((xr, y), (xl, y))
        c.arrow(a, b, color="accent" if enc else "ink", width=0.7)
        c.label((5.0, y + 0.08), text, pos="above", size="scriptsize")
