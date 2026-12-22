---
title: "Unbounded, closed and closable operators"
---

In quantum mechanics the position $Q$ and the momentum $P$ of a particle on a line satisfy $PQ - QP = -iI$. Bounded operators cannot do this. If they did, then $P Q^n - Q^n P = -in Q^{n-1}$ for every $n$, and the norm of the left side is at most $2 \lVert P \rVert \lVert Q \rVert \lVert Q^{n-1} \rVert$. So $n$ would stay below $2 \lVert P \rVert \lVert Q \rVert$ for all $n$ (@fig:ubd-opening).

::: figure fig:ubd-opening {fig=n12-ubd-opening width=0.95}
The truncations $P_m$ and $Q_m$ of momentum and position to the first $m$ Hermite functions satisfy $P_m Q_m - Q_m P_m = -iI$ except in one corner. The dots show $\lVert P_m Q_m^n - Q_m^n P_m \rVert / \lVert Q_m^{n-1} \rVert$ for $m = 10$ and $20$, which the relation would make equal to $n$. They stay below $2 \lVert P_m \rVert \lVert Q_m \rVert$, dashed: $23.6$ for $m = 10$ and $58.0$ for $m = 20$.
:::

The way out is to give up boundedness. The operators of physics act on a dense subspace, their domain, which is part of the operator. This chapter sets up the language of operators with a domain, closed and closable operators, cores and the spectrum, which can be empty or all of $\mathbb{C}$.

## Goals

After this chapter you can:

- prove that $PQ - QP = -iI$ has no solution in bounded operators, and say why the operators of physics have domains;
- work with an operator as a pair of a domain and a linear map, and find the domains of sums, products and inverses;
- decide whether an operator is closed or closable, and compute its closure;
- show that a subspace is a core, as $C_c^\infty(\mathbb{R}^n)$ is for $-\Delta$ on $H^2(\mathbb{R}^n)$;
- find the spectrum and the resolvent of derivatives with boundary conditions and of multiplication operators;
- compute the eigenvalues and resolvent norms of difference matrices, and say what they do and do not tell about the operator.

## Prerequisites

From N7 you need closed operators (@def:omap-closed-operator), the closed graph and bounded inverse theorems (@thm:omap-closed-graph, @thm:omap-bounded-inverse), the Hellinger-Toeplitz theorem (@thm:omap-hellinger-toeplitz) and the Volterra operator (@def:bop-volterra). You also need the spectrum of a bounded operator (@def:sptr-spectrum, @def:sptr-parts, @def:sptr-approximate, @prop:sptr-resolvent-identity, @thm:sptr-closed-bounded) and that of a multiplication (@def:bop-multiplication, @cor:gelf-multiplication). From N6 you need $L^2$ and its dense classes (@thm:lsp-riesz-fischer, @thm:lsp-dense), dominated convergence (@thm:mct-dominated) and absolutely continuous functions (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc). From N8 you need @prop:ftr-schwartz-dense, Plancherel's theorem (@thm:plch-plancherel), the Sobolev spaces (@def:tdis-sobolev, @prop:tdis-sobolev-integer) and $-\Delta$ as a multiplier (@prop:fpde-laplacian-multiplier).

$\mathcal{H}$ is a complex Hilbert space with the inner product $\langle x, y \rangle$, linear in $y$ and conjugate linear in $x$. On $L^2$ the inner product is $\langle f, g \rangle = \int \overline{f} g$.
