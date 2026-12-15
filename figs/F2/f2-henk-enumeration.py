"""F2, Chapter 7, fig:henk-enumeration. The first five steps of the proof of the Lindenbaum lemma for Henkin theories,
for T = {(exists x) P(x), (exists x) not P(x)} with witnesses a and b, and the list a = b, P(a), P(b),
(forall x) P(x), (exists x)(x = a). The last sentence has the witness d, with witness axiom (exists x)(x = a) -> d = a.

The program decides each step by a search for a model of the finite part of T together with W that matters here (the
two sentences of T, the three witness axioms for a, b and d) and the sentences added so far, over universes of size
1 to 3 with all values of a, b, d and P. It checks that the outcome is the one in the text. A sentence is skipped
when no such model exists.
"""

import itertools

from mhb.figlib import FULL, figure


def models():
    for n in (1, 2, 3):
        U = range(n)
        for a, b, d in itertools.product(U, repeat=3):
            for bits in itertools.product((0, 1), repeat=n):
                P = {u for u in U if bits[u]}
                yield U, P, {"a": a, "b": b, "d": d}


BASE = [
    lambda U, P, k: any(u in P for u in U),
    lambda U, P, k: any(u not in P for u in U),
    lambda U, P, k: (not any(u in P for u in U)) or k["a"] in P,
    lambda U, P, k: (not any(u not in P for u in U)) or k["b"] not in P,
    lambda U, P, k: (not any(u == k["a"] for u in U)) or k["d"] == k["a"],
]
LIST = [
    (r"a = b", lambda U, P, k: k["a"] == k["b"], r"\text{with } P(a), \neg P(b)\text{: } \bot"),
    (r"P(a)", lambda U, P, k: k["a"] in P, r"T_1 \vdash P(a)"),
    (r"P(b)", lambda U, P, k: k["b"] in P, r"T_2 \vdash \neg P(b)"),
    (r"\forall x \, P(x)", lambda U, P, k: all(u in P for u in U), r"{\forall}\mathrm{E} \text{ with } b"),
    (r"\exists x \, (x = a)", lambda U, P, k: any(u == k["a"] for u in U), r"\text{witness } d\text{: } d = a"),
]
cur = list(BASE)
ADDED = []
for _, f, _ in LIST:
    ok = any(all(g(*m) for g in cur + [f]) for m in models())
    ADDED.append(ok)
    if ok:
        cur.append(f)
assert ADDED == [False, True, False, False, True]
assert all(m[2]["d"] == m[2]["a"] for m in models() if all(g(*m) for g in cur))

ALT = ("Five columns, one for each sentence of the list: a equals b, P of a, P of b, for all x P of x, there is x with "
       "x equal to a. Under each sentence is a mark, filled when the sentence is added and hollow when it is skipped, "
       "and the reason. a equals b is skipped: with P of a and not P of b it gives falsum. P of a is added: T 1 "
       "derives it. P of b is skipped: T 2 derives not P of b. For all x P of x is skipped: forall elimination with b. "
       "There is x with x equal to a is added, and its witness d gives d equal to a. A bar at the bottom shows T 0, "
       "equal to T together with W, up to T 5.")

H_IN = 1.45


@figure("f2-henk-enumeration", size=(FULL, H_IN), alt=ALT)
def enumeration(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0 = 1.05
    dx = (W - x0 - 0.1) / 5
    yf, ys, yr, yb = H - 0.35, H - 0.95, H - 1.5, 0.95
    c.text((0.05, yf), "list", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((0.05, ys), "step", pos="right", size="footnotesize", color="muted", gap=0)
    for n, ((f, _, why), ok) in enumerate(zip(LIST, ADDED)):
        x = x0 + (n + 0.5) * dx
        col = "accent" if ok else "muted"
        c.label((x, yf), rf"\varphi_{n} \colon {f}", pos="center", size="small")
        c.point((x - 0.55, ys), hollow=not ok, color=col)
        c.text((x + 0.1, ys), "added" if ok else "skipped", size="footnotesize", color=col)
        c.label((x, yr), why, pos="center", size="footnotesize", color=col)
        c.segment((x0 + n * dx, yb - 0.25), (x0 + n * dx, yb + 0.25), color="ink", width=0.4)
        if ok:
            c.region([(x0 + n * dx, yb - 0.2), (x0 + (n + 1) * dx, yb - 0.2), (x0 + (n + 1) * dx, yb + 0.2),
                      (x0 + n * dx, yb + 0.2)], color="accent")
        c.label((x, yb), rf"T_{n + 1}", pos="center", size="footnotesize")
    c.segment((x0 + 5 * dx, yb - 0.25), (x0 + 5 * dx, yb + 0.25), color="ink", width=0.4)
    c.segment((x0, yb - 0.2), (x0 + 5 * dx, yb - 0.2), color="ink", width=0.4)
    c.segment((x0, yb + 0.2), (x0 + 5 * dx, yb + 0.2), color="ink", width=0.4)
    c.label((0.05, yb), r"T_0 \subseteq", pos="right", size="footnotesize", gap=0)
    c.label((x0, 0.3), r"T_0 = T \cup W", pos="right", size="small", gap=0)
    c.label((x0 + 5 * dx, 0.3), r"T_5 = T_0 \cup \{P(a), \exists x \, (x = a)\}", pos="left", size="small", gap=0,
            color="accent")
