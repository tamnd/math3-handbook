"""F1, Chapter 9, fig:rsa-flow. A message on its way through toy RSA.

Bob chooses the primes 61 and 53, publishes n = 3233 and e = 17, and keeps d = 2753. Alice turns the message 65 into
65^17 mod 3233 = 2790 and sends it. Bob computes 2790^2753 mod 3233 = 65. The method: the program checks e d = 1
modulo (p - 1)(q - 1) and both powers with pow().
"""

from mhb.figlib import FULL, figure

p, q, e, d, m = 61, 53, 17, 2753, 65
n, phi = p * q, (p - 1) * (q - 1)
c_ = pow(m, e, n)
assert n == 3233 and phi == 3120 and e * d % phi == 1
assert c_ == 2790 and pow(c_, d, n) == m

ALT = ("Three boxes in a row. Left, Alice with the message m = 65. Middle, the open channel, carrying c = 2790. Right, "
       "Bob, who recovers 65. An arrow from Alice to the channel is labelled c = m^17 mod 3233, and an arrow from "
       "the channel to Bob is labelled m = c^2753 mod 3233. Above, Bob's public key (3233, 17) goes to Alice; below "
       "Bob's box, the secret 61, 53 and 2753.")


def box(c, x, y, w, h, lines, color="ink", dash="solid"):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=color, width=0.7, dash=dash)
    for i, t in enumerate(lines):
        c.text((x, y + 0.14 * (len(lines) - 1) - 0.28 * i), t, size="footnotesize", color=color)


@figure("f1-rsa-flow", size=(FULL, 1.9), alt=ALT)
def flow(c):
    box(c, 0, 0, 1.4, 0.8, ["Alice", r"$m = 65$"])
    box(c, 2.6, 0, 1.3, 0.8, ["open channel", r"$c = 2790$"], color="muted", dash="dashed")
    box(c, 5.2, 0, 1.4, 0.8, ["Bob", r"$m = 65$"], color="accent")
    c.arrow((0.75, 0), (1.9, 0), color="ink", width=0.7)
    c.arrow((3.3, 0), (4.45, 0), color="accent", width=0.7)
    c.text((1.32, -0.25), r"$m^{17} \bmod 3233$", size="scriptsize")
    c.text((3.88, -0.25), r"$c^{2753} \bmod 3233$", size="scriptsize", color="accent")
    c.path([(5.2, 0.45), (5.2, 0.85), (0, 0.85), (0, 0.45)], color="muted", width=0.6, arrow="->")
    c.text((2.6, 1.02), r"public key $(n, e) = (3233, 17)$", size="scriptsize", color="muted")
    c.text((5.2, -0.62), r"secret: $61, 53$ and $d = 2753$", size="scriptsize", color="accent")
