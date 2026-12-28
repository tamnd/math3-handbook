---
title: Notes
---

## History

Galois studied the groups $\mathrm{PSL}_2(p)$ in connection with the equations for the division of elliptic functions. In his last letter, from 29 May 1832, he says that an equation of degree $p + 1$ can be replaced by one of degree $p$ only for $p = 5, 7, 11$ [@galois1846]. He gives a grouping of the $p + 1$ points into pairs for each case. For $p = 11$ they are the six pairs of opposite corners of the icosahedron in @ex:pslq-eleven. Dickson remarks that Galois stated the theorem without proof, and he names several later proofs [@dickson1901, § 262].

Jordan treated the linear groups over the field $\mathbb{F}_p$ in his book of 1870 [@jordan1870]. Moore announced in 1893 that the groups $\mathrm{PSL}_2(q)$ are simple, and in the same paper he classified the finite fields [@moore1893]. Dickson extended this to all $n$ and $q$. His book of 1901 contains the simplicity of $\mathrm{PSL}_n(q)$, the list of the subgroups of $\mathrm{PSL}_2(q)$ and many isomorphisms [@dickson1901]. The short proof of simplicity in Section 8.4 goes back to a note of Iwasawa from 1941 [@iwasawa1941].

Schottenfels proved around 1899 that two simple groups of order 20160 are not isomorphic [@schottenfels1899]. Artin compared in two papers of 1955 the orders of the simple groups that were known then [@artin1955; @artin1955b]. The isomorphisms and automorphisms of the groups $\mathrm{PSL}_n$ over all fields were found by Schreier and van der Waerden in 1928 [@schreierwaerden1928]. The decomposition of Section 8.5 is named after Bruhat, who studied it for Lie groups in 1956 [@bruhat1956].

We have not read all of these works. For this chapter we opened only the letter [@galois1846] and the book [@dickson1901]. What we say about the other works rests on library records, reviews and what other authors write about them.

## Where it goes

Chapter 9 studies the groups of matrices that preserve a form, and it proves $A_8 \cong \mathrm{PSL}_4(2)$. In Chapter 11 the group $\mathrm{PSL}_3(4)$ is the start of a construction of three Mathieu groups. There the groups $\mathrm{PSL}_n(q)$ also get their place in the list of all finite simple groups. In G6 the group of order 168 appears again as the symmetry group of the Klein quartic. This is a curve of degree 4, and its complex points form a surface with three holes. In A11 the Bruhat decomposition is a tool for algebraic groups over any field, and the subgroups $B$ and $U$ get their general names. A26 studies the characters of $\mathrm{GL}_n(q)$.

## Other books

[@grove2002] is a book on all classical groups at our level. [@rotman1995, Chapters 8 and 9] treats simplicity and the connection with the Mathieu groups. [@aschbacher2000, Chapters 4 and 7] has the linear groups with their transvections, and then the spaces with forms. [@huppert1967, Chapter II] contains a full proof of Dickson's list. [@wilson2009, Chapter 3] is a survey of the structure of all classical groups.

Mathlib contains Iwasawa's lemma as `MulAction.IwasawaStructure`, the matrices $1 + cE_{ij}$ as `Matrix.transvection`, and the simplicity for $n = 2$ over fields with at least four elements as `Matrix.ProjectiveSpecialLinearGroup.rank_two_simple` [@mathlib2026]. We did not find the case $n \ge 3$ there.
