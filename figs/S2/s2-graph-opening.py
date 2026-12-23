"""S2, Chapter 12, fig:pic-opening. The 21 fruits that the children of Kim's class choose, in a jumble on the board: 7 apples, 5 bananas, 3 oranges and 6 bunches of grapes.

Method: fruit() of the chapter helper s2graph at places on a 7 by 3 grid, shuffled with a fixed seed and moved a little, so that the picture is a jumble but no two fruits touch. The code checks the 21 fruits.
"""
import numpy as np
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2graph import fruit
from s2kit import check

COUNTS = (("apple", 7), ("banana", 5), ("orange", 3), ("grapes", 6))


ALT = ("21 fruits scattered in a jumble over the board, with no order: 7 apples, 5 bananas, 3 oranges and 6 bunches "
       "of grapes.")


@figure("s2-graph-opening", size=(FULL, 1.6), alt=ALT)
def opening(c):
    kid(c)
    kinds = [k for k, n in COUNTS for _ in range(n)]
    check("fruits", len(kinds), 21)
    rng = np.random.default_rng(12)
    rng.shuffle(kinds)
    for i, k in enumerate(kinds):
        col, row = i % 7, i // 7
        dx, dy = rng.uniform(-0.12, 0.12, 2)
        fruit(c, k, (col * 0.8 + dx + 0.4 * (row % 2), -row * 0.65 + dy), s=0.42)
