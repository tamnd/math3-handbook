"""G13, Chapter 3, fig:schm-communication. The two steps of the lemma of affine communication, with intervals as open sets.

The program checks that each small set lies in V and in one of the sets U_i, and that the small sets cover V.
"""

from mhb.figlib import FULL, figure, tint

V = (0.0, 10.0)
U = [(-1.6, 3.9), (3.0, 7.4), (6.6, 11.6)]
SMALL = [(0.0, 2.1), (1.7, 3.7), (3.2, 5.4), (5.0, 7.2), (6.8, 8.7), (8.3, 10.0)]
HOME = [next(i for i, u in enumerate(U) if u[0] <= s[0] and s[1] <= u[1]) for s in SMALL]
assert sorted(set(HOME)) == [0, 1, 2]
assert all(V[0] <= s[0] and s[1] <= V[1] for s in SMALL)
assert SMALL[0][0] == V[0] and SMALL[-1][1] == V[1] and all(s[1] > t[0] for s, t in zip(SMALL, SMALL[1:]))

ALT = ("Two pictures with intervals as open sets. Left, three long intervals U_1, U_2 and U_3 are above, and six short intervals "
       "are below them. An arrow goes down from each U_i to the short intervals inside it. Right, the interval V is above and the "
       "same six short intervals are below it. They cover V, and an arrow goes up from each of them to V.")


def bar(c, s, y, h=0.22, k=0.6):
    c.polygon([(s[0], y - h), (s[1], y - h), (s[1], y + h), (s[0], y + h)], color="ink", width=0.7,
              fill=tint("accent", k))


@figure("g13-schm-communication", size=(FULL, 1.9), panels=2, alt=ALT)
def steps(a, b):
    for c in (a, b):
        for i, s in enumerate(SMALL):
            bar(c, s, 0.7 * (i % 2), k=0.8)
        for x in V:
            c.segment((x, -0.7), (x, 4.6 if c is b else 1.5), color="muted", width=0.6, dash="dashed")
    for i, u in enumerate(U):
        y = 3.6 + 0.75 * (i % 2)
        bar(a, u, y, k=0.55)
        a.label((sum(u) / 2, y + 0.22), f"U_{i + 1}", pos="above", size="small", gap=3)
    for i, s in enumerate(SMALL):
        x = sum(s) / 2
        a.arrow((x, 3.3 + 0.75 * (HOME[i] % 2)), (x, 0.7 * (i % 2) + 0.32), color="ink", width=0.7)
        b.arrow((x, 0.7 * (i % 2) + 0.32), (x, 3.3), color="ink", width=0.7)
    bar(b, V, 3.6, k=0.55)
    b.label((5, 3.82), "V", pos="above", size="small", gap=3)
    a.label((5, -0.35), r"V_{f_1}, \dots, V_{f_n}", pos="below", size="small", gap=4)
    b.label((5, -0.35), r"V_{f_1}, \dots, V_{f_n}", pos="below", size="small", gap=4)
