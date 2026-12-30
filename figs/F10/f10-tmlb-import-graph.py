"""F10, Chapter 12, fig:tmlb-import-graph. The files of Mathlib that the chapter reads, and how they depend on each
other.

The edges are the transitive reduction of the relation "the second file imports the first, directly or through other
files", computed on our test machine from the import lines of Mathlib at commit fc4f59e5 (16 November 2026). The
program keeps that list, checks that no edge follows from two others, and checks the layout: each arrow goes down.
"""

from mhb.figlib import FULL, figure

from _gtop import Diagram

EDGES = [
    ("Sieves/Basic", "Grothendieck"), ("Sieves/Basic", "IsSheafFor"),
    ("Grothendieck", "Sheaf"), ("IsSheafFor", "Sheaf"),
    ("Sheaf", "Plus"), ("Sheaf", "Sheafification"),
    ("Sheafification", "LeftExact"), ("Plus", "LeftExact"),
    ("Subobject/Classifier/Defs", "Topos/Sheaf"), ("DenseSubsite/SheafEquiv", "Topos/Sheaf"),
    ("LeftExact", "Point/Basic"), ("Point/Basic", "Point/Conservative"),
    ("Sheafification", "Continuous"), ("Plus", "Continuous"),
    ("Continuous", "CoverPreserving"), ("CoverPreserving", "CoverLifting"),
    ("CoverLifting", "DenseSubsite/SheafEquiv"), ("LeftExact", "DenseSubsite/SheafEquiv"),
    ("Sheafification", "CartesianClosed"),
]

AT = {
    "Sieves/Basic": (2.5, 5.0),
    "Grothendieck": (1.3, 4.25), "IsSheafFor": (3.7, 4.25),
    "Sheaf": (2.5, 3.5),
    "Plus": (1.3, 2.75), "Sheafification": (3.7, 2.75),
    "LeftExact": (0.6, 2.0), "Continuous": (3.0, 2.0), "CartesianClosed": (5.6, 2.0),
    "Point/Basic": (-0.6, 1.25), "CoverPreserving": (3.0, 1.25),
    "Point/Conservative": (-0.6, 0.5), "CoverLifting": (3.0, 0.5),
    "DenseSubsite/SheafEquiv": (2.0, -0.25), "Subobject/Classifier/Defs": (6.0, -0.25),
    "Topos/Sheaf": (4.0, -1.0),
}
OUTSIDE = {"Subobject/Classifier/Defs", "Topos/Sheaf"}      # not in the folder Sites


def reach(edges, a, b, skip):
    """True when b can be reached from a by the edges other than skip."""
    todo, seen = [a], {a}
    while todo:
        x = todo.pop()
        for s, t in edges:
            if s == x and (s, t) != skip and t not in seen:
                if t == b:
                    return True
                seen.add(t)
                todo.append(t)
    return False


assert set(AT) == {x for e in EDGES for x in e} and len(AT) == 16
assert not any(reach(EDGES, s, t, (s, t)) for s, t in EDGES)          # a transitive reduction
assert all(AT[s][1] > AT[t][1] for s, t in EDGES)                       # each arrow goes down
assert not any(s == "Subobject/Classifier/Defs" for s, t in EDGES if t != "Topos/Sheaf")

ALT = ("A graph of sixteen file names with arrows that go down. Sieves Basic is at the top; it leads to Grothendieck "
       "and IsSheafFor, both lead to Sheaf, and Sheaf leads to Plus and Sheafification. These two lead to LeftExact "
       "and Continuous, and Sheafification also leads to CartesianClosed. LeftExact leads to Point Basic and then "
       "Point Conservative. Continuous leads to CoverPreserving, CoverLifting and DenseSubsite SheafEquiv, which "
       "LeftExact also reaches. At the bottom, Topos Sheaf has arrows from DenseSubsite SheafEquiv and from "
       "Subobject Classifier Defs, which has no arrow into it.")


@figure("f10-tmlb-import-graph", size=(FULL, 3.4), alt=ALT)
def import_graph(a):
    d = Diagram(a, size="footnotesize")
    for k, p in AT.items():
        d.obj(k, p, r"\texttt{" + k + "}", color="accent" if k in OUTSIDE else "ink")
    for s, t in EDGES:
        d.arr(s, t, color="accent" if s in OUTSIDE or t in OUTSIDE else "ink")
