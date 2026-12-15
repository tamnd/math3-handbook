"""F2, Chapter 2, fig:bool-ultrafilter. The cube of the subsets of {a, b, c} with the ultrafilter of the sets that contain
a marked.

The program checks that the marked sets form an ultrafilter: they contain the top, not the bottom, they are closed
under meets and upward, and they contain exactly one of each set and its complement. It also checks that they are the
sets above the atom {a}.
"""

import importlib.util
import pathlib

from mhb.figlib import figure

_spec = importlib.util.spec_from_file_location("f2cube", pathlib.Path(__file__).with_name("f2-bool-cube.py"))
_cube = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cube)
SETS, draw = _cube.SETS, _cube.draw
U = frozenset("abc")

F = [A for A in SETS if "a" in A]
assert U in F and frozenset() not in F
assert all(A & B in F for A in F for B in F)
assert all(B in F for A in F for B in SETS if A <= B)
assert all((A in F) != (U - A in F) for A in SETS)
assert F == [A for A in SETS if frozenset("a") <= A]

ALT = ("The cube of the eight subsets of the set of a, b and c, as in the figure of the atoms. The four sets that "
       "contain a are filled: the singleton a, the sets a b and a c, and the whole set. They form the ultrafilter of "
       "the sets above the atom a. The other four sets, the empty set, b, c and b c, are not filled.")


@figure("f2-bool-ultrafilter", size=(2.9, 2.3), alt=ALT)
def ultra(c):
    draw(c, set(F), filled=True)
