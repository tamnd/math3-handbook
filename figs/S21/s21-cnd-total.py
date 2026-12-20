"""S21, Chapter 8, fig:cnd-total (04-cnd-total.md).

The bolts: machines 1, 2, 3 make 0.5, 0.3, 0.2 of the bolts, with faulty shares 0.02, 0.03, 0.05. The paths to
"faulty" have 0.010, 0.009, 0.010, and P(faulty) = 0.029.
"""
from mhb.figlib import FULL, figure

share = [0.5, 0.3, 0.2]
bad = [0.02, 0.03, 0.05]
paths = [round(s * b, 3) for s, b in zip(share, bad)]
assert paths == [0.010, 0.009, 0.010] and round(sum(paths), 3) == 0.029


@figure("s21-cnd-total", size=(FULL * 0.75, 2.6), alt="A tree diagram that grows to the right. From the start, branches go to machine 1 with 0.5, machine 2 with 0.3 and machine 3 with 0.2. From each machine, one branch goes to faulty and one to good. The faulty branches carry 0.02, 0.03 and 0.05, and the faulty leaves show 0.010, 0.009 and 0.010. A note says that the faulty leaves add up to 0.029.")
def total(c):
    root = (0, 0)
    for i in range(3):
        m = (3, 2.4 - 2.4 * i)
        c.segment(root, m)
        c.point(m)
        c.text(m, f"machine {i + 1}", pos="above" if i == 0 else "below", size="footnotesize")
        c.label(((root[0] + m[0]) / 2, (root[1] + m[1]) / 2), f"{share[i]:g}",
                pos=["above left", "above", "below left"][i], size="footnotesize")
        f, g = (6.2, m[1] + 0.45), (6.2, m[1] - 0.45)
        c.segment(m, f, color="accent", width=1.2)
        c.segment(m, g)
        c.label(((m[0] + f[0]) / 2, (m[1] + f[1]) / 2), f"{bad[i]:g}", pos="above", size="scriptsize")
        c.label(((m[0] + g[0]) / 2, (m[1] + g[1]) / 2), f"{1 - bad[i]:g}", pos="below", size="scriptsize")
        c.text(f, f"faulty: {paths[i]:.3f}", pos="right", size="footnotesize", color="accent")
        c.text(g, "good", pos="right", size="footnotesize")
    c.point(root)
    c.text((3.6, -3.6), "faulty in all: 0.010 + 0.009 + 0.010 = 0.029", pos="center", size="footnotesize")
