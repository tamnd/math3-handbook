---
title: Notes
---

## History

Švarc in 1955 and Milnor in 1968 studied the growth of fundamental groups, for questions on curvature [@svarc1955; @milnor1968]. In the same year Milnor and Wolf treated solvable groups [@milnor1968b; @wolf1968]. Bass and Guivarc'h found the degree for nilpotent groups [@bass1972; @guivarch1973]. The question if there is anything between polynomial and exponential growth is due to Milnor. Grigorchuk answered it in 1983 [@grigorchuk2012, Section 3]. He published the groups of this kind with proofs in [@grigorchuk1985]. @lem:grow-kronecker goes back to Kronecker [@kronecker1857].

Gromov proved his theorem in 1981 [@gromov1981b]. His proof takes a limit of the spaces $(G, \frac1n d)$, as in Section 2.7. Polynomial growth makes this limit a space of finite dimension. A theorem on the group of isometries of such a space then gives the action by matrices that we found with harmonic functions. Van den Dries and Wilkie simplified the construction of the limit with ultrafilters [@vandendrieswilkie1984]. In 2010 Kleiner gave the proof by harmonic functions [@kleiner2010], with ideas of Colding and Minicozzi on harmonic functions on manifolds. Shalom and Tao made it finite [@shalomtao2010].

## Where it goes

Chapter 4 studies hyperbolic groups. They have exponential growth, or they are finite or virtually $\mathbb{Z}$. Chapter 7 uses the inequality in the proof of @lem:grow-laplacian: a group of subexponential growth is amenable. The operator $A$ describes a random walk on $G$, and P4 treats random walks. N43 treats approximate groups and the theorem of Breuillard, Green and Tao.

## Other books

Tao proves Gromov's theorem in the way of this chapter and by approximate groups in [@tao2014]. Druţu and Kapovich prove it with asymptotic cones [@drutukapovich2018]. De la Harpe writes about growth and Grigorchuk's group in [@delaharpe2000, Chapters VI to VIII], and Mann has a book on growth only [@mann2011].

Mathlib has Fekete's lemma as `Subadditive.tendsto_lim` and virtually nilpotent groups as `Group.IsVirtuallyNilpotent` [@mathlib2026]. We found no proof of Gromov's theorem there.
