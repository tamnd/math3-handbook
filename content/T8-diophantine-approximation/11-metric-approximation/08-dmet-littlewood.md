---
title: Multiplicative questions
---

For two numbers $\alpha$ and $\beta$ Dirichlet's theorem makes both $\lVert q\alpha\rVert$ and $\lVert q\beta\rVert$ less than $q^{-1/2}$ for infinitely many $q$. Then $q\lVert q\alpha\rVert\lVert q\beta\rVert < 1$. Can this product be as small as we like?

**Littlewood's conjecture** says yes: for all real $\alpha$ and $\beta$
$$ \liminf_{q\to\infty}q\,\lVert q\alpha\rVert\,\lVert q\beta\rVert = 0 . $$ {#eq:dmet-littlewood}
On 2026-12-25 no proof and no counterexample is known in the refereed literature that we know. If $\alpha$ is not badly approximable, @eq:dmet-littlewood holds for every $\beta$, since $q\lVert q\alpha\rVert$ has the lower limit $0$. So the conjecture is true for almost all pairs, and only pairs of badly approximable numbers matter (@exr:dmet-littlewood-half).

For $\alpha = \sqrt2$ and $\beta = \sqrt3$ the product has a new smallest value at $q = 1, 4, 7, 12, 15, 41$ and $10864$. At $q = 41$ it is $0.0099\ldots$, and at $q = 10864$ it is $0.0046\ldots$. No other $q \leq 200000$ gives a smaller value.

::: theorem thm:dmet-littlewood-exceptions (Einsiedler, Katok and Lindenstrauss, stated) {lean="none: the proof is not in Mathlib"}
The set of the pairs $(\alpha, \beta) \in \mathbb{R}^2$ for which @eq:dmet-littlewood is false has the Hausdorff dimension $0$.
:::

The proof of 2006 [@einsiedlerkatoklindenstrauss2006] is about the measures on the space of lattices $SL(3, \mathbb{R})/SL(3, \mathbb{Z})$ that all diagonal matrices leave invariant. Compare with @thm:dmet-winning-dimension: the badly approximable numbers form a set of dimension $1$, so there are many pairs of them. Nearly all these pairs satisfy the conjecture.

## Weights

Let $i, j > 0$ with $i + j = 1$. Let $\mathrm{Bad}(i, j)$ be the set of the pairs $(\alpha, \beta)$ with a number $c > 0$ such that
$$ \max\bigl(\lVert q\alpha\rVert^{1/i}, \lVert q\beta\rVert^{1/j}\bigr) \geq \frac cq \quad \text{for all } q \geq 1 . $$ {#eq:dmet-weights}
For $i = j = \frac12$ these are the badly approximable vectors of the plane. Schmidt conjectured that $\mathrm{Bad}(\frac13, \frac23)$ and $\mathrm{Bad}(\frac23, \frac13)$ have a common point. If they had none, Littlewood's conjecture would be true.

::: proposition prop:dmet-weights (A counterexample lies in every set) {lean="none: Mathlib has no weighted sets of this kind"}
If $\liminf_{q\to\infty}q\lVert q\alpha\rVert\lVert q\beta\rVert > 0$, then $(\alpha, \beta) \in \mathrm{Bad}(i, j)$ for all $i, j > 0$ with $i + j = 1$.
:::

::: proof
No $\lVert q\alpha\rVert$ or $\lVert q\beta\rVert$ is $0$, for else the product would be $0$ for all multiples of $q$. So there is $c > 0$ with $q\lVert q\alpha\rVert\lVert q\beta\rVert \geq c$ for all $q \geq 1$. If $\lVert q\alpha\rVert < (\frac cq)^i$ and $\lVert q\beta\rVert < (\frac cq)^j$, then the product $\lVert q\alpha\rVert\lVert q\beta\rVert$ would be less than $\frac cq$, a contradiction.
:::

::: theorem thm:dmet-schmidt-weights (Badziahin, Pollington and Velani, stated) {lean="none: the proof is not in Mathlib"}
For finitely many pairs of weights $(i_1, j_1), \dots, (i_k, j_k)$ the sets $\mathrm{Bad}(i_1, j_1), \dots, \mathrm{Bad}(i_k, j_k)$ have an intersection of Hausdorff dimension $2$.
:::

This is from 2011 [@badziahinpollingtonvelani2011]. So this way to a proof of Littlewood's conjecture is closed.

## Numbers on a curve

In @thm:dmet-groshev all entries of $A$ are chosen freely. If they depend on each other, for example if the point is $(\xi, \xi^2, \dots, \xi^n)$, the measure of the curve in $\mathbb{R}^n$ is $0$, and the theorem says nothing.

::: theorem thm:dmet-curve (Kleinbock and Margulis, stated) {lean="none: the proof is not in Mathlib"}
Let $n \geq 1$ and $\varepsilon > 0$. For almost all real $\xi$ only finitely many $q \geq 1$ satisfy $\prod_{i=1}^n\lVert q\xi^i\rVert < q^{-1-\varepsilon}$.
:::

For $\max_i\lVert q\xi^i\rVert < q^{-1/n-\varepsilon}$ this was a problem of Mahler, and Sprindžuk solved it [@sprindzuk1969]. Kleinbock and Margulis proved the statement with the product in 1998, for a large class of curves and surfaces [@kleinbockmargulis1998].

::: check chk:dmet-littlewood
1. Show @eq:dmet-littlewood for $\alpha = \beta$.
2. Is $(\sqrt2, 0)$ in some $\mathrm{Bad}(i, j)$?
3. What does @thm:dmet-curve say for $n = 1$, and which result of this chapter proves it?
:::
