"""F5, Chapter 8, fig:cenum-theory. The theorems of the MIU system listed by the length of their derivation.

The program runs a breadth-first search from the axiom MI with the four rules of Hofstadter's MIU system and keeps
the first rule that reaches each word. It checks the levels 0 to 3 drawn in the figure, that level 4 adds 14 new
theorems, and that MU is not reached within 6 steps. It also checks on all words reached that the number of letters
I is never a multiple of 3, the invariant that rules MU out.
"""

from mhb.figlib import FULL, figure, tint


def successors(w):
    out = []
    if w.endswith("I"):
        out.append((1, w + "U"))
    out.append((2, w + w[1:]))
    out += [(3, w[:i] + "U" + w[i + 3:]) for i in range(len(w) - 2) if w[i:i + 3] == "III"]
    out += [(4, w[:i] + w[i + 2:]) for i in range(len(w) - 1) if w[i:i + 2] == "UU"]
    return out


LEVELS, PARENT, SEEN = [["MI"]], {}, {"MI"}
for n in range(6):
    new = []
    for w in LEVELS[-1]:
        for r, v in successors(w):
            if v not in SEEN:
                SEEN.add(v)
                PARENT[v] = (w, r)
                new.append(v)
    LEVELS.append(new)
assert LEVELS[1] == ["MIU", "MII"] and LEVELS[2] == ["MIUIU", "MIIU", "MIIII"]
assert LEVELS[3] == ["MIUIUIUIU", "MIIUIIU", "MIIIIU", "MIIIIIIII", "MUI"]
assert len(LEVELS[4]) == 14
assert "MU" not in SEEN and all(w.count("I") % 3 != 0 for w in SEEN)

ALT = ("A tree of words in four columns, the derivation lengths 0 to 3. Column 0 holds MI. Column 1 holds MIU (rule "
       "1) and MII (rule 2), both from MI. Column 2 holds MIUIU from MIU by rule 2, and MIIU (rule 1) and MIIII "
       "(rule 2) from MII. Column 3 holds MIUIUIUIU from MIUIU, MIIUIIU from MIIU, and MIIIIU, MIIIIIIII and MUI "
       "from MIIII. A note says that level 4 adds 14 theorems and that MU never appears.")

COL = [0.0, 1.9, 4.0, 6.6]


def word(w):
    return r"\mathrm{" + w + "}"


@figure("f5-cenum-theory", size=(FULL, 2.0), alt=ALT)
def theory(c):
    c.view(-0.5, 10.4, -2.7, 0.5)
    pos = {}
    rows = {3: [0.0, -0.55, -1.1, -1.65, -2.2]}
    rows[2] = [rows[3][0], rows[3][1], rows[3][3]]
    rows[1] = [rows[2][0], (rows[2][1] + rows[2][2]) / 2]
    rows[0] = [(rows[1][0] + rows[1][1]) / 2]
    for n in range(4):
        c.label((COL[n], 0.42), str(n), pos="center", size="scriptsize", color="muted")
        for w, y in zip(LEVELS[n], rows[n]):
            pos[w] = (COL[n], y)
            c.label((COL[n], y), word(w), pos="right", size="scriptsize", gap=1.0)
    for n in range(1, 4):
        for w in LEVELS[n]:
            u, r = PARENT[w]
            (x0, y0), (x1, y1) = pos[u], pos[w]
            x0 += 0.25 * len(u) + 0.15
            c.arrow((x0, y0), (x1 - 0.05, y1), color="muted", width=0.4)
            c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(r), pos="above", size="tiny", color="accent")
    c.rounded_rect(7.9, -1.55, 10.3, -0.65, 0.1, color="accent", width=0.5, fill=tint("accent", 0.9))
    c.label((9.1, -0.88), r"\text{step 4: } 14 \text{ more}", pos="center", size="scriptsize")
    c.label((9.1, -1.3), r"\mathrm{MU}: \text{ never}", pos="center", size="scriptsize")
