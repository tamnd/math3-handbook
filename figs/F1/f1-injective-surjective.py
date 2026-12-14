"""F1, Chapter 5, fig:fun-injective-surjective. The four cases of injective and surjective, as arrow diagrams.

(a) injective, not surjective; (b) surjective, not injective; (c) bijective; (d) neither. The method: the program
tests each list of pairs for the two properties, by the definitions, and checks that the four cases come out as in
the captions.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import is_function, mapping  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def injective(pairs):
    ys = [y for _, y in pairs]
    return len(ys) == len(set(ys))


def surjective(B, pairs):
    return set(B) <= {y for _, y in pairs}


CASES = [
    ([1, 2, 3], ["a", "b", "c", "d"], [(1, "a"), (2, "c"), (3, "d")], (True, False)),
    ([1, 2, 3, 4], ["a", "b", "c"], [(1, "a"), (2, "b"), (3, "b"), (4, "c")], (False, True)),
    ([1, 2, 3], ["a", "b", "c"], [(1, "b"), (2, "c"), (3, "a")], (True, True)),
    ([1, 2, 3], ["a", "b", "c"], [(1, "a"), (2, "a"), (3, "c")], (False, False)),
]
for A, B, P, want in CASES:
    assert is_function(A, B, P) and (injective(P), surjective(B, P)) == want

ALT = ("Four arrow diagrams. (a) {1, 2, 3} to {a, b, c, d}: different arrows end at different dots, and b gets no "
       "arrow. (b) {1, 2, 3, 4} to {a, b, c}: 2 and 3 both go to b, and every dot gets an arrow. (c) {1, 2, 3} to "
       "{a, b, c}: each dot of the right gets exactly one arrow. (d) 1 and 2 go to a, and b gets no arrow.")


@figure("f1-injective-surjective", size=(FULL, 1.9), panels=4, alt=ALT)
def four(*panels):
    names = ["injective only", "surjective only", "bijective", "neither"]
    for c, (A, B, P, _), name in zip(panels, CASES, names):
        mapping(c, A, B, P, xb=1.5, gap=0.42)
        c.caption = name
