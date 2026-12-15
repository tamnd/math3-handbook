"""S9, Chapter 1, fig:rat-opening. The recipe of the chapter: (a) one batch, 3 cups of flour and 2 eggs; (b) three
batches, 9 cups and 6 eggs, in three dashed groups. The counts of (b) are computed from the batches."""

from mhb.figlib import FULL, figure
from s9kit_rat import batch

CUPS, EGGS, BATCHES = 3, 2, 3


@figure("s9-rat-opening", size=(FULL, 1.7), panels=2, ratios=(1, 3.2), share=True, alt="One batch of 3 cups of flour and 2 eggs, and three batches with 9 cups and 6 eggs in three groups.")
def opening(a, b):
    batch(a, cups=CUPS, eggs=EGGS)
    a.caption = f"one batch: {CUPS} cups, {EGGS} eggs"
    x = 0.0
    for _ in range(BATCHES):
        x += batch(b, at=(x, 0), cups=CUPS, eggs=EGGS, frame=True) + 0.45
    cups, eggs = BATCHES * CUPS, BATCHES * EGGS
    assert (cups, eggs) == (9, 6)
    b.caption = f"three batches: {cups} cups, {eggs} eggs"
