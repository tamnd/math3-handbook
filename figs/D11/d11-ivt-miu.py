"""D11, Chapter 2, fig:ivt-miu. The first levels of the derivations of the MIU puzzle, with the count of I modulo 3.

The root is MI. The children of a string are the strings that one rule makes from it. The number under each string
is its count of the letter I modulo 3. The method: the program applies the four rules of Hofstadter's puzzle to each
string, keeps the distinct children in the order the rules make them, and checks that no count is 0 modulo 3.
"""

from mhb.figlib import FULL, figure, tint


def children(s):
    x = s[1:]
    out = []
    if x.endswith("I"):
        out.append(s + "U")
    out.append("M" + x + x)
    for i in range(len(x) - 2):
        if x[i:i + 3] == "III":
            out.append("M" + x[:i] + "U" + x[i + 3:])
    for i in range(len(x) - 1):
        if x[i:i + 2] == "UU":
            out.append("M" + x[:i] + x[i + 2:])
    return list(dict.fromkeys(out))


LEVELS = [[("MI", None)]]
for _ in range(3):
    LEVELS.append([(t, k) for k, (s, _) in enumerate(LEVELS[-1]) for t in children(s)])
assert [len(lv) for lv in LEVELS] == [1, 2, 3, 6]
assert [s for s, _ in LEVELS[3]] == ["MIUIUIUIU", "MIIUIIU", "MIIIIU", "MIIIIIIII", "MUI", "MIU"]
assert all(s.count("I") % 3 for lv in LEVELS for s, _ in lv)

ALT = ("A tree with four levels. MI at the top has the children MIU and MII. MIU has the child MIUIU; MII has the "
       "children MIIU and MIIII. On the last level MIUIU has the child MIUIUIUIU, MIIU has MIIUIIU, and MIIII has "
       "MIIIIU, MIIIIIIII, MUI and MIU. Under each string is its count of I modulo 3, always 1 or 2, never 0.")

YS = [3.0, 2.0, 1.0, 0.0]


@figure("d11-ivt-miu", size=(FULL, 2.3), alt=ALT)
def miu(c):
    pos = []
    for d, lv in enumerate(LEVELS):
        n = len(lv)
        xs = [(k + 0.5) * 7.0 / n for k in range(n)]
        pos.append(xs)
        for k, (s, parent) in enumerate(lv):
            p = (xs[k], YS[d])
            if parent is not None:
                c.segment((pos[d - 1][parent], YS[d - 1] - 0.45), (p[0], p[1] + 0.2), color="muted", width=0.5)
            w = 0.09 * len(s) + 0.12
            r = s.count("I") % 3
            c.rounded_rect(p[0] - w / 2, p[1] - 0.15, p[0] + w / 2, p[1] + 0.15, 0.06, color="ink", width=0.5,
                           fill=tint("accent", 0.85 if r == 1 else 0.6))
            c.text(p, r"\texttt{" + s + "}", size="footnotesize")
            c.label((p[0], p[1] - 0.17), str(r), pos="below", size="scriptsize", color="accent", gap=0.8)
