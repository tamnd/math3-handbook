---
title: Notes
---

## History

A bound for the largest cut from eigenvalues was studied by Delorme and Poljak. They allow a correction on the diagonal of the Laplacian, choose the best one, and prove many properties of the bound [@delormepoljak1993]. This is the dual program of Section 11.2 in other words. It was the bound in search of a rounding.

Sahni and Gonzalez gave a method with the ratio $\frac12$ in 1976 [@sahnigonzalez1976]. The random plane is from Goemans and Williamson. They found it in 1994 and published it in full in 1995, together with the result on clauses with two literals [@goemanswilliamson1995]. It was the first use of a semidefinite program for the ratio of an approximation algorithm, and many others followed. Mahajan and Ramesh showed how to replace the random plane by a computation [@mahajanramesh1999].

The lemma on products of entries is from Schur [@schur1911]. Nesterov used it with the arcsine to get $\frac2\pi$ for all positive semidefinite matrices [@nesterov1998]. Alon and Naor gave examples for which this rounding gets no more in the limit, see @exr:sdpr-two-over-pi, and they went on to general matrices [@alonnaor2006]. The bound on the rank was found by Barvinok [@barvinok1995] and by Pataki [@pataki1998], in work on the shape of the feasible sets. Karger, Motwani and Sudan introduced vector colorings [@kargermotwanisudan1998].

The graphs that make the bound as bad as possible are from Feige and Schechtman [@feigeschechtman2002]. The limits for all algorithms are from Håstad [@hastad2001] and, under the conjecture of Khot [@khot2002], from Khot, Kindler, Mossel and O'Donnell [@khotkindlermosselodonnell2007].

## Where it goes

Chapter 12 returns to linear programs, for the travelling salesman problem. The volume C32 goes on with semidefinite programs, and D14 has the theory of the limits.

Three texts of OpenAI from September 2026 belong to this subject. We looked at them on December 27, 2026. All three are claims without a referee, and no theorem of this chapter uses them. A text of September 23 claims a proof of the unique games conjecture [@openai2026av]. A second one of the same day claims that no polynomial algorithm for the largest cut has a better constant than $\alpha_{\mathrm{GW}}$ if P $\neq$ NP, without the conjecture [@openai2026ay]. A text of September 24 claims that it is NP-hard to color a graph that has a coloring with three colors, for each fixed number of allowed colors [@openai2026ax]. This would not contradict @thm:sdpr-coloring, whose number of colors grows with the graph.

## Other books

[@williamsonshmoys2011, Chapter 6] treats the largest cut, quadratic forms, correlation clustering and colorings with random planes. [@vazirani2001, Chapter 26] has the largest cut and the clauses with two literals. For semidefinite programs as a part of convex optimization see [@boyd2004] and the survey [@vandenberghe1996].

Mathlib has positive semidefinite matrices as `Matrix.PosSemidef`, tables of inner products as `Matrix.gram` and the angle between two vectors as `InnerProductGeometry.angle` [@mathlib2026]. As far as we found, it has no semidefinite programs and no random hyperplanes. @exr:sdpr-lean-gram proves the first half of @prop:sdpr-gram.
