---
title: Notes
---

## History

Covering spaces come from the Riemann surfaces of multivalued functions, such as $\sqrt{z}$ and $\log z$, which lie above the plane in sheets. Poincaré defined the fundamental group in 1895 [@poincare1895], and he used the link between the group and these surfaces in his work on uniformization. Weyl's book on Riemann surfaces of 1913 gave the first careful definition of a covering surface, and of the universal covering surface of @thm:covr-universal.

Tietze described the lens spaces in 1908 [@tietze1908], as spaces of dimension $3$ glued from a solid lens, and asked whether two closed manifolds with the same fundamental group must be homeomorphic. Alexander showed in 1919 that $L(5, 1)$ and $L(5, 2)$ are not homeomorphic, although both have the group $\mathbb{Z}/5$. Reidemeister's classification of 1935 used a new invariant, the torsion. Whitehead classified them up to homotopy equivalence in 1941.

Nielsen proved in 1921 that the finitely generated subgroups of a free group are free [@nielsen1921], and Schreier extended this to all subgroups in 1927 [@schreier1927], with the cosets and the graph of @prop:covr-schreier. Baer and Levi gave the proof by covering spaces in 1936. Hall counted the subgroups of finite index of a free group in 1949 [@hall1949], by the transitive actions on $n$ points. Artin introduced the braid groups in 1925 [@artin1925], and Fox and Neuwirth showed in 1962 that they are the fundamental groups of the configuration spaces. Stallings introduced foldings in 1983 [@stallings1983], and he reproved with them the theorems of Howson and Marshall Hall of @exr:covr-stallings-howson. Foldings are now a standard algorithm of combinatorial group theory.

## Where it goes

Chapter 5 builds $\mathbb{R}P^n$ and the lens spaces as CW complexes, with one cell in each dimension. Chapter 8 computes their homology from these cells, and the homology does not tell $L(7, 1)$ from $L(7, 2)$ either. Chapter 9 computes their cohomology. Chapter 10 proves the Borsuk-Ulam theorem in all dimensions, with the double cover $S^n \to \mathbb{R}P^n$ and the cohomology ring of $\mathbb{R}P^n$. The covering graphs of @sec:covr-graphs lead to the theory of groups acting on trees.

In Mathlib [@mathlib2026], a covering map is `IsCoveringMap`. The uniqueness of lifts is `IsCoveringMap.eq_of_comp_eq`, the lifting of homotopies is `IsCoveringMap.liftHomotopy`, and the lifting criterion is `IsCoveringMap.existsUnique_continuousMap_lifts_of_range_le`. The action on a fiber is `IsCoveringMap.monodromy`, and the deck group is `deck p`. Part 3 of @thm:covr-orbit is `IsQuotientCoveringMap.fundamentalGroupEquiv`, stated with the opposite group $G^{\mathrm{op}} \cong G$. Mathlib does not have the universal cover or the classification.

## Other books

Hatcher [@hatcher2002, Section 1.3] proves the lifting criterion and the classification with the same construction of the universal cover, and draws the covering spaces of the figure eight with $2$ and $3$ sheets. Massey [@massey1991] gives a full account of covering spaces and of their deck groups, with many exercises. Fulton [@fulton1995] starts from the covering spaces of the plane without a point and from Riemann surfaces, the source of the theory. Stillwell [@stillwell1993] treats the covering graphs, the Nielsen-Schreier theorem and the lens spaces with their history.
