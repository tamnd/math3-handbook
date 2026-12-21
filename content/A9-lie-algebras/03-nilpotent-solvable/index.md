---
title: Nilpotent and solvable algebras, Engel's and Lie's theorems
---

Take two upper triangular $3 \times 3$ matrices $x$ and $y$. Their diagonals multiply entry by entry in either order, so $xy - yx$ has zeros on the diagonal. Brackets of strictly upper triangular matrices push the nonzero entries further up, and three steps of brackets reach $0$. So the upper triangular matrices form a Lie algebra in which repeated brackets die out (@fig:nsol-opening). This chapter turns that pattern into two definitions and asks whether the pattern has to come from triangular matrices.

::: figure fig:nsol-opening {fig=a9-nsol-opening width=0.95}
The shapes of $\mathfrak{b}_3$ and of the terms of its derived series. The shaded cells are the entries that may be nonzero: $6$ cells for $\mathfrak{b}_3$, $3$ cells above the diagonal for $[\mathfrak{b}_3, \mathfrak{b}_3]$, the corner cell for the next term, and no cell at the end.
:::

The answer has two parts. Engel's theorem says that a Lie algebra in which every map $\operatorname{ad} x$ is nilpotent is nilpotent, and that a Lie algebra of nilpotent matrices is strictly upper triangular in a suitable basis. Lie's theorem says that over $\mathbb{C}$ every solvable Lie algebra of matrices is upper triangular in a suitable basis. Its proof needs characteristic $0$ in one line, and examples in characteristic $p$ and over $\mathbb{R}$ show that both hypotheses are needed. At the end, the radical, the largest solvable ideal, splits every Lie algebra of finite dimension into a solvable part and a semisimple quotient, the subject of the rest of the volume.

## Goals

After this chapter you can:

- compute the derived series and the lower central series of a Lie algebra of matrices, and decide whether it is solvable or nilpotent;
- prove that solvable Lie algebras are closed under subalgebras, quotients and extensions, and that a Lie algebra of finite dimension has a radical;
- prove Engel's theorem and use it to show that a Lie algebra of nilpotent matrices is strictly upper triangular in some basis;
- prove Lie's theorem over $\mathbb{C}$ with the invariance lemma, and find a common eigenvector of a solvable algebra by the steps of the proof;
- give the examples that show where Lie's theorem fails in characteristic $p$ and over $\mathbb{R}$;
- list the Lie algebras of dimension $3$ over $\mathbb{C}$ by the dimension of the derived algebra;
- prove that $L/\operatorname{Rad} L$ is semisimple and that a semisimple Lie algebra has no nonzero abelian ideal.

## Prerequisites

From Chapter 1 you need Lie algebras over a field, subalgebras, ideals and quotients, homomorphisms with the isomorphism theorems, the center $Z(L)$ and the derived algebra $[L, L]$, the map $\operatorname{ad} x$, representations and modules, the algebras $\mathfrak{gl}(V)$, $\mathfrak{sl}_2$, $\mathfrak{b}_n$ and $\mathfrak{n}_n$, the two Lie algebras of dimension $2$, and the fact that $\mathfrak{sl}_2$ is simple when the characteristic is not $2$. From A3, Chapter 10, you need the [[derived-series|derived series]] and [[solvable-group|solvable groups]], and the [[lower-central-series|lower central series]] and [[nilpotent-group|nilpotent groups]]. This chapter follows the same plan for Lie algebras. From A2 you need [[flag|flags]], [[invariant-subspace|invariant subspaces]] and [[triangularizable|triangularizable operators]] (Chapter 4), [[quotient-space|quotient spaces]] (Chapter 2) and [[nilpotent-operator|nilpotent operators]] (Chapter 5). From A1 you need [[eigenvector|eigenvectors]] and the [[trace|trace]].
