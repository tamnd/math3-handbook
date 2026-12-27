"""S10, Chapter 7, fig:prm-world. A world with only the numbers 1, 4, 7, 10, 13, ..., one more than a multiple of
3. In that world 4, 10 and 25 cannot be split, so they are its primes, and 100 = 4 x 25 = 10 x 10 are two
different factorizations into its primes."""

from mhb.figlib import FULL, figure, tint

WORLD = [n for n in range(1, 101) if n % 3 == 1]


def world_prime(n):
    """n > 1 in the world, and no two world numbers larger than 1 multiply to n."""
    return n > 1 and not any(a * b == n for a in WORLD if a > 1 for b in WORLD if b > 1)


def node(c, p, n, leaf):
    if leaf:
        c.circle(p, 0.27, fill=tint("accent", 0.75), color="accent", width=0.8)
    c.label(p, str(n), pos="center", size="small")


def tree(c, at, a, b):
    x, y = at
    assert a * b == 100 and a in WORLD and b in WORLD and world_prime(a) and world_prime(b)
    node(c, (x, y), 100, False)
    for k, f in ((-1, a), (1, b)):
        q = (x + k * 0.55, y - 0.85)
        c.path([(x + k * 0.12, y - 0.22), (q[0] - k * 0.1, q[1] + 0.25)], color="ink", width=0.6)
        node(c, q, f, True)


@figure("s10-prm-world", size=(FULL, 1.9), alt="Top: the numbers 1, 4, 7, 10, 13, 16, 19, 22, 25, 28 and so on, with 4, 7, 10, 13, 19, 22 and 25 circled. Bottom: two trees of 100 in that world. The left tree splits 100 into 4 and 25. The right tree splits 100 into 10 and 10. The numbers 4, 25 and 10 are circled, because in that world they cannot be split.")
def world(c):
    shown = WORLD[:10]
    for k, n in enumerate(shown):
        p = (k * 0.42, 0.8)
        if world_prime(n):
            c.circle(p, 0.17, fill=tint("accent", 0.75), color="accent", width=0.5)
        c.label(p, str(n), pos="center", size="footnotesize")
    c.label((len(shown) * 0.42, 0.8), r"\dots", pos="center", size="footnotesize")
    assert [n for n in shown if world_prime(n)] == [4, 7, 10, 13, 19, 22, 25]
    tree(c, (1.0, 0.0), 4, 25)
    tree(c, (3.4, 0.0), 10, 10)
    assert not world_prime(100) and 4 * 25 == 10 * 10
