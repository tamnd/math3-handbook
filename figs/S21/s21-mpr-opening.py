"""S21, Chapter 1, fig:mpr-opening. The tree of the meals of the café: 2 starters, then 3 main dishes, then 2
desserts. Each path from the root to a leaf is one meal, and the tree has 2 * 3 * 2 = 12 leaves."""

from itertools import product

from mhb.figlib import FULL, figure

STAGES = [["soup", "salad"], ["fish", "chicken", "rice"], ["fruit", "cake"]]


def tree(c, stages, dx=1.55, dy=0.24):
    paths = list(product(*[range(len(s)) for s in stages]))
    top = (len(paths) - 1) * dy / 2
    leaf = {p: (len(stages) * dx, top - i * dy) for i, p in enumerate(paths)}

    def place(prefix):
        ys = [leaf[p][1] for p in paths if p[:len(prefix)] == prefix]
        return (len(prefix) * dx, sum(ys) / len(ys))

    c.point(place(()), r=1.6)
    for depth, names in enumerate(stages):
        for prefix in sorted({p[:depth] for p in paths}):
            a = place(prefix)
            for j, name in enumerate(names):
                b = place(prefix + (j,))
                c.path([a, b], color="accent", width=0.8)
                if depth < len(stages) - 1:
                    c.point(b, r=1.2)
                c.text(b, name, pos="right" if depth == len(stages) - 1 else "above", size="scriptsize",
                       gap=3.5 if depth == 0 else 1.5)  # the first branches are steep: lift their names clear
    return paths, leaf


@figure("s21-mpr-opening", size=(FULL, 3.1), alt="A tree that grows to the right. From the root, two branches lead to soup and salad. From each of them, three branches lead to fish, chicken and rice. From each of these six, two branches lead to fruit and cake. The twelve leaves are numbered 1 to 12, and each path is one meal.")
def opening(c):
    paths, leaf = tree(c, STAGES)
    assert len(paths) == 2 * 3 * 2 == 12
    for i, p in enumerate(paths):
        x, y = leaf[p]
        c.label((x + 0.95, y), str(i + 1), pos="right", size="scriptsize", gap=1)
    for k, name in enumerate(["starter", "main dish", "dessert"]):
        c.text(((k + 0.5) * 1.55, 1.7), name, pos="center", size="footnotesize")
