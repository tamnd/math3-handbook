---
title: The representations of sl_2
---

The operator $y\, \partial/\partial x$ sends $x^3$ to $3x^2y$, then to $6xy^2$, then to $6y^3$ and then to $0$. The operator $x\, \partial/\partial y$ goes back up, and the commutator of the two scales each monomial (@fig:sltw-opening). These three operators satisfy the rules of the matrices $f$, $e$ and $h$ of $\mathfrak{sl}_2$. So the polynomials of degree $3$ form a module of dimension $4$.

::: figure fig:sltw-opening {fig=a9-sltw-opening width=0.95}
The ladder of the monomials of degree $3$. The operator $f = y\, \partial/\partial x$ moves one step to the right and $e = x\, \partial/\partial y$ one step to the left, with the coefficients on the arrows. The number under each monomial is its eigenvalue for $h = x\, \partial/\partial x - y\, \partial/\partial y$.
:::

This chapter shows that over $\mathbb{C}$ there are no other irreducible modules of finite dimension: one ladder for each degree $m \ge 0$. Every module of finite dimension is a direct sum of ladders, and counting eigenvalues finds them. The later chapters study a semisimple Lie algebra through the copies of $\mathfrak{sl}_2$ inside it.

## Goals

After this chapter you can:

- find the weights and the primitive vectors of a module of $\mathfrak{sl}_2$, and use the rule for $[e, f^k]$;
- prove that the irreducible modules of finite dimension over $\mathbb{C}$ are the modules $V(m)$, one for each integer $m \ge 0$, and write down their matrices;
- read the irreducible summands of a module from the multiplicities of its weights;
- recognize an sl2-triple in a Lie algebra, and decompose the adjoint module of $\mathfrak{sl}_3$ under two of them;
- decompose the tensor products $V(m) \otimes V(n)$ and the symmetric powers of $V(1)$;
- prove, with the central operator $ef + fe + \tfrac12 h^2$, that every module of finite dimension over $\mathbb{C}$ is semisimple;
- show by examples what fails in characteristic $3$, in infinite dimension and over $\mathbb{R}$.

## Prerequisites

From Chapter 1 you need the basis $e, h, f$ of $\mathfrak{sl}_2$ and its brackets, [[lie-module|modules]] and [[irreducible-lie-module|irreducible modules]], the [[adjoint-representation|adjoint representation]], and quotients, direct sums and tensor products of modules. From A1 you need [[eigenvector|eigenvectors]] and the characteristic polynomial. From A2 you need the [[tensor-product|tensor product]] (Chapter 11), the [[symmetric-power|symmetric powers]] and [[exterior-power|exterior powers]] (Chapter 12), and the decomposition of a space into [[generalized-eigenspace|generalized eigenspaces]] (Chapter 6). From A6, Chapter 10, you need [[schur-lemma|Schur's lemma]] and [[semisimple-module|semisimple modules]]. Only Section 2.9 uses D2, Chapter 4.
