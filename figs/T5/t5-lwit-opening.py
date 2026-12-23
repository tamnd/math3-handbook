"""T5, Chapter 9, fig:lwit-opening. The sum 14 + 5 = 19 in Z_3 with ordinary digits and with Teichmüller digits."""

from mhb.figlib import FULL, figure, tint

VALUE = {"ordinary": {0: 0, 1: 1, 2: 2}, "teichmuller": {0: 0, 1: 1, 2: -1}}
N = 4


def digits(x, value):
    """The first N digits of x: classes modulo 3, with the given representatives."""
    out = []
    for _ in range(N):
        a = x % 3
        out.append(a)
        x = (x - value[a]) // 3
    return out


def carries(x, y, value):
    """The class of the carry into each column after the first."""
    out, c = [], 0
    for a, b in list(zip(digits(x, value), digits(y, value)))[:-1]:
        s = value[a] + value[b] + c
        c = (s - value[s % 3]) // 3
        assert c in value.values()
        out.append(c % 3)
    return out


PANELS = [(digits(14, v), digits(5, v), digits(19, v), carries(14, 5, v)) for v in VALUE.values()]
assert PANELS[0] == ([2, 1, 1, 0], [2, 1, 0, 0], [1, 0, 2, 0], [1, 1, 0])
assert PANELS[1] == ([2, 2, 2, 1], [2, 2, 1, 0], [1, 0, 2, 1], [2, 2, 0])

ALT = ("Two sums in columns for 1, 3, 9, 27. " + " ".join(
    f"{name}: 14 is {a}, 5 is {b}, the sum 19 is {s}, and the carries into the columns 3, 9, 27 are {c}."
    for name, (a, b, s, c) in zip(("Left, ordinary digits", "Right, Teichmüller digits"), PANELS)))


@figure("t5-lwit-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.6, 12.6, -4.9, 1.0)
    for x0, title, (a, b, s, k) in zip((0, 7.6), ("ordinary digits", "Teichmüller digits"), PANELS):
        c.text((x0 + 1.8, 0.6), title, pos="center", size="footnotesize")
        for j in range(N):
            c.label((x0 + 1.2 * j, -0.25), str(3 ** j), pos="center", size="scriptsize", color="muted")
        c.text((x0 - 0.75, -1.05), "carry", pos="left", size="scriptsize", color="accent")
        for j, q in enumerate(k):
            x = x0 + 1.2 * (j + 1)
            if q:
                c.rounded_rect(x - 0.3, -1.35, x + 0.3, -0.75, 0.12, color="accent", width=0.8, fill=tint("accent", 0.8))
            c.label((x, -1.05), str(q), pos="center", size="footnotesize", color="accent" if q else "muted")
        for y, name, row in ((-2.05, "14", a), (-2.9, "5", b), (-4.1, "19", s)):
            c.label((x0 - 0.75, y), name, pos="left", size="footnotesize", color="muted")
            for j, q in enumerate(row):
                c.label((x0 + 1.2 * j, y), str(q), pos="center", size="small")
        c.segment((x0 - 1.4, -3.5), (x0 + 4.1, -3.5), color="ink", width=0.8)
