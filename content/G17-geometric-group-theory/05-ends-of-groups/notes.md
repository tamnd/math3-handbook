---
title: Notes
---

## History

Freudenthal defined the ends of a topological space in 1931 and studied the ends of topological groups [@freudenthal1931]. Hopf treated discrete groups that act on spaces in a paper of 1943 [@hopf1943]. Stallings proved the structure theorem for groups with more than one end, first for groups without torsion [@stallings1968] and then for all finitely generated groups [@stallings1971].

Dunwoody found the proof by nested cuts and extended it to graphs that are not Cayley graphs [@dunwoody1982]. The short proof of @thm:gend-nested, by the least number of crossings, is due to Krön [@kron2010]. It goes back to his work with Dunwoody on cuts that remove vertices. We follow his paper in Sections 5.5 and 5.6, and he credits the short proof of @lem:gend-finitely-many to Thomassen and Woess. For the tree Krön uses blocks of vertices, and we use classes of cuts. Wall had conjectured in 1971 that all finitely generated groups are accessible [@wall1971]. Dunwoody proved it for finitely presented groups [@dunwoody1985] and found a counterexample for the general case [@dunwoody1993].

## Where it goes

Chapter 6 reads the structure of $G$ from the tree of @thm:gend-structure-tree and proves the theorem of Stallings. Chapter 4 has a boundary for hyperbolic groups, which is finer than the space of ends. D3 treats cuts in finite graphs, D12 treats flows, and G27 studies Cantor sets.

## Other books

Bridson and Haefliger treat ends in [@bridsonhaefliger1999, Chapter I.8], Löh in [@loh2017, Chapter 8], and Druţu and Kapovich in [@drutukapovich2018, Chapters 9 and 20].

Mathlib has the ends of a graph as `SimpleGraph.end` [@mathlib2026], and `SimpleGraph.nonempty_ends_of_infinite` is a part of @prop:gend-topology. We found no nested cuts and no structure tree there.
