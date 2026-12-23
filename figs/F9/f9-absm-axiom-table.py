"""F9, Chapter 1, fig:absm-axiom-table. The nine axioms of ZFC in five transitive sets.

The column of V_4 is computed here from the codes. The other columns are theorems: V_omega lacks only infinity,
V_(omega+omega) only replacement, H(omega_1) only power set, and V_kappa for an inaccessible kappa lacks nothing.
"""

from itertools import product

from mhb.figlib import FULL, figure

AXIOMS = ["extensionality", "foundation", "separation", "pairing", "union", "power set", "replacement", "infinity",
          "choice"]
M = range(16)                     # V_4 by codes
FULLSET = 0xFFFF


def members(a):
    return [i for i in range(16) if a >> i & 1]


def mask(xs):
    return sum(1 << x for x in set(xs))


UNION = {a: mask(z for y in members(a) for z in members(y)) for a in M}
V4 = {
    "extensionality": len({tuple(members(a)) for a in M}) == 16,
    "foundation": all(any(not y & a for y in members(a)) for a in M if a),
    "separation": all(s in M for a in M for s in M if s & ~a == 0),
    "pairing": all(any(c >> a & 1 and c >> b & 1 for c in M) for a, b in product(M, M)),
    "union": all(any(UNION[a] & ~u == 0 for u in M) for a in M),
    "power set": all(any(all(p >> s & 1 for s in M if s & ~a == 0) for p in M) for a in M),
    "replacement": all(any(b >> y & 1 for b in M) for y in M),    # the images of the set 1 = {0}
    "infinity": False,                                            # an inductive set is infinite
    # The least pair (X, y) with y in X that a choice function can contain is {{X}, {X, y}} with X = 1, y = 0.
    "choice": all(mask([1 << a, 1 << a | 1 << min(members(a))]) < 16 for a in (1, 2, 3, 4)),
}
assert [V4[a] for a in AXIOMS] == [True, True, True, False, True, False, False, False, False]
LACKS = [None, {"infinity"}, {"replacement"}, {"power set"}, set()]
COLUMNS = [V4] + [{a: a not in lack for a in AXIOMS} for lack in LACKS[1:]]
NAMES = ["V_4", r"V_\omega", r"V_{\omega + \omega}", r"H(\omega_1)", r"V_\kappa"]

ALT = ("A table with nine rows, the axioms, and five columns, the sets V_4, V_omega, V_(omega+omega), H(omega_1) and "
       "V_kappa. In V_4 extensionality, foundation, separation and union are true, the other five are false. In "
       "V_omega only infinity is false. In V_(omega+omega) only replacement is false. In H(omega_1) only power set is "
       "false. In V_kappa all nine are true.")


@figure("f9-absm-axiom-table", size=(FULL * 0.95, 2.7), alt=ALT)
def axiom_table(c):
    dx, dy, x0 = 1.5, 0.46, 3.2
    for j, name in enumerate(NAMES):
        c.label((x0 + j * dx, dy), name, pos="center", size="footnotesize")
    c.segment((0, dy / 2), (x0 + 4 * dx + 0.6, dy / 2), color="ink", width=0.6)
    for i, a in enumerate(AXIOMS):
        y = -i * dy
        c.text((0, y), a, pos="right", size="footnotesize")
        c.segment((0, y - dy / 2), (x0 + 4 * dx + 0.6, y - dy / 2), color="light", width=0.4)
        for j, col in enumerate(COLUMNS):
            x = x0 + j * dx
            if col[a]:
                c.point((x, y), r=2.6, color="ink")
            else:
                s = 0.1
                c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="accent", width=1.1)
