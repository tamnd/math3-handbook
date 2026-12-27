"""C9, Chapter 11, fig:pqcs-sizes. The sizes in bytes of keys, ciphertexts and signatures, old and new, on a
logarithmic scale.

The numbers of the new schemes are copied from the standards: Table 3 of FIPS 203 (encapsulation key and
ciphertext), Table 2 of FIPS 204 (public key and signature) and Table 2 of FIPS 205. The program asserts them, and
for SLH-DSA it also recomputes them from the parameters by eq:pqcs-slh-size. X25519 sends 32 bytes each way (RFC
10024, Section 4), Ed25519 has keys of 32 and signatures of 64 bytes (RFC 8032), and the public key of RSA with a
modulus of 3072 bits is counted as the 384 bytes of the modulus.
"""

import math

from mhb.figlib import figure, style, tint

KEM = [  # name, public value, the value sent back
    ("X25519", 32, 32),
    ("ML-KEM-512", 800, 768),
    ("ML-KEM-768", 1184, 1088),
    ("ML-KEM-1024", 1568, 1568),
]
SIG = [  # name, public key, signature
    ("Ed25519", 32, 64),
    ("RSA-3072", 384, 384),
    ("ML-DSA-44", 1312, 2420),
    ("ML-DSA-65", 1952, 3309),
    ("ML-DSA-87", 2592, 4627),
    ("SLH-DSA-128s", 32, 7856),
    ("SLH-DSA-128f", 32, 17088),
    ("SLH-DSA-256f", 64, 49856),
]

FIPS203 = {"ML-KEM-512": (800, 768), "ML-KEM-768": (1184, 1088), "ML-KEM-1024": (1568, 1568)}
FIPS204 = {"ML-DSA-44": (1312, 2420), "ML-DSA-65": (1952, 3309), "ML-DSA-87": (2592, 4627)}
for name, pk, ct in KEM:
    assert name not in FIPS203 or FIPS203[name] == (pk, ct)
for name, pk, sig in SIG:
    assert name not in FIPS204 or FIPS204[name] == (pk, sig)
# the hybrid shares of RFC 10024: 1184 + 32 and 1088 + 32
assert KEM[2][1] + KEM[0][1] == 1216 and KEM[2][2] + KEM[0][2] == 1120


def slh(n, h, d, a, k):
    return (1 + k * (1 + a) + h + d * (2 * n + 3)) * n


SLH = {"SLH-DSA-128s": (16, 63, 7, 12, 14), "SLH-DSA-128f": (16, 66, 22, 6, 33), "SLH-DSA-256f": (32, 68, 17, 9, 35)}
for name, pk, sig in SIG:
    if name in SLH:
        assert slh(*SLH[name]) == sig and pk == 2 * SLH[name][0]

X0, SCALE = 0.0, 2.6  # x = SCALE * (log10(bytes) - 1)


def xs(b):
    return X0 + SCALE * (math.log10(b) - 1)


ALT = ("Two groups of horizontal bars on a logarithmic scale of bytes from 10 to 100000. Each scheme has two bars, a "
       "light one for the public value or the public key and a dark one for the reply or the signature. In the group "
       "for key exchange, X25519 has 32 bytes each way, and ML-KEM has public values of 800 to 1568 bytes and "
       "replies of 768 to 1568 bytes. In the group for signatures, "
       "Ed25519 and RSA-3072 stay below 400 bytes, ML-DSA has public keys of 1312 to 2592 bytes and signatures of "
       "2420 to 4627, and SLH-DSA has public keys of 32 or 64 bytes and signatures of 7856 to 49856 bytes.")

ROW, BAR = 0.58, 0.21


@figure("c9-pqcs-sizes", size=(5.3, 3.6), aspect="auto", alt=ALT)
def sizes(c):
    c.view(-3.6, 11.4, 0.0, 9.6)
    rows = [("head", "key exchange: public value and reply")] + [("kem", r) for r in KEM]
    rows += [("head", "signatures: public key and signature")] + [("sig", r) for r in SIG]
    top = 9.2
    base = top - len(rows) * ROW + ROW / 2
    for e in range(1, 6):
        x = xs(10 ** e)
        c.segment((x, base), (x, top - ROW / 2), width=style.CTRL / 2, color=tint("ink", 0.8), dash="dotted")
        c.segment((x, base), (x, base - 0.12), width=style.CTRL)
        c.label((x, base - 0.12), f"10^{e}", pos="below", size="scriptsize", gap=1.5)
    c.segment((X0, base), (xs(100000), base), width=style.CTRL)
    c.text((xs(100000) / 2, base - 0.75), "bytes, on a logarithmic scale", pos="below", size="scriptsize")
    y = top
    for kind, r in rows:
        if kind == "head":
            c.text((-3.5, y), r, pos="right", size="footnotesize")
            y -= ROW
            continue
        name, pk, out = r
        c.text((-0.1, y), name, pos="left", size="scriptsize")
        c.polygon([(X0, y), (xs(pk), y), (xs(pk), y + BAR), (X0, y + BAR)],
                  fill=tint("accent", 0.7), color="accent", width=style.CTRL)
        c.polygon([(X0, y - BAR), (xs(out), y - BAR), (xs(out), y), (X0, y)],
                  fill="accent", color="accent", width=style.CTRL)
        c.text((xs(pk) + 0.1, y + BAR / 2), str(pk), pos="right", size="scriptsize")
        c.text((xs(out) + 0.1, y - BAR / 2), str(out), pos="right", size="scriptsize")
        y -= ROW
