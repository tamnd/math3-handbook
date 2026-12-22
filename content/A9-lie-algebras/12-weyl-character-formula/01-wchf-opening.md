---
title: Counting weights
---

How many linearly independent vectors does the irreducible module $L(\lambda)$ have? For $\mathfrak{sl}_2$ the answer is $m + 1$ for the highest weight $m$. We begin with $\mathfrak{sl}_3$.

## A table of dimensions

Write $L(a, b)$ for the irreducible $\mathfrak{sl}_3$-module of highest weight $a\omega_1 + b\omega_2$. Some dimensions are known from Chapter 11. The module $L(a, 0)$ is the [[symmetric-power|symmetric power]] $S^a\mathbb{C}^3$. It has the monomials of degree $a$ in three variables as a basis, so its dimension is $\tfrac12(a + 1)(a + 2)$. The adjoint module is $L(1, 1)$, of dimension $8$, and @ex:hwm-27 found $\dim L(2, 2) = 27$.

These values agree with one formula, which we prove in @sec:wchf-dimension:
$$ \dim L(a, b) = \tfrac12(a + 1)(b + 1)(a + b + 2) . $$ {#eq:wchf-sl3-dimension}

| | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ |
|---|---|---|---|---|
| $a = 0$ | $1$ | $3$ | $6$ | $10$ |
| $a = 1$ | $3$ | $8$ | $15$ | $24$ |
| $a = 2$ | $6$ | $15$ | $27$ | $42$ |
| $a = 3$ | $10$ | $24$ | $42$ | $64$ |

The three factors $a + 1$, $b + 1$ and $a + b + 2$ belong to the three positive roots $\alpha_1$, $\alpha_2$ and $\alpha_1 + \alpha_2$. Each is the value of $\lambda + \rho$ on a coroot, where $\rho = \omega_1 + \omega_2$. The factor $\tfrac12$ makes the value at $\lambda = 0$ equal to $1$.

## Why counting is hard

The set of the weights of $L(\lambda)$ is known from @prop:hwm-weight-set. It is the union of the orbits of the dominant weights $\mu \leq \lambda$. The dimension is not the number of these weights, because a weight can have a multiplicity larger than $1$. The module $L(2, 2)$ has $19$ weights and dimension $27$. Here the multiplicities are $1$, $2$ and $3$ on three shells.

For the multiplicities we have so far only an upper bound. The Verma module $M(\lambda)$ maps onto $L(\lambda)$, so
$$ \dim L(\lambda)_\mu \leq p(\lambda - \mu) $$
by @cor:hwm-verma-dims. For $L(2, 2)$ and $\mu = 0$ the bound is $p(2\alpha_1 + 2\alpha_2) = 3$, and it is reached. For $\mu = -2\alpha_1 - 2\alpha_2$ the bound is $5$, but the multiplicity is $1$.

## Two questions

1. Is there a product formula like @eq:wchf-sl3-dimension for every simple Lie algebra?
2. Is there a formula for the multiplicity of each weight?

Both answers are yes. For $\mathfrak{sl}_2$ we can see the idea. We collect the weights of $V(m)$ in a sum of powers of a variable $x$, one power for each weight. This is a geometric sum:
$$ x^m + x^{m-2} + \dots + x^{-m} = \frac{x^{m+1} - x^{-(m+1)}}{x - x^{-1}} . $$ {#eq:wchf-sl2-quotient}
The left side has $m + 1$ terms, and the numerator on the right has two. The two exponents $m + 1$ and $-(m + 1)$ are exchanged by the reflection of $\mathfrak{sl}_2$, and the signs $+$ and $-$ are its determinants. In general the numerator has one term for each element of $W$. So a module of dimension $10^{10}$ over an algebra with a small Weyl group has a short numerator.

The proof uses three tools from earlier chapters: the symmetry under $W$, the characters of the Verma modules, and the value of the Casimir element on a highest weight module.

::: check chk:wchf-opening
1. Use @eq:wchf-sl3-dimension to find $\dim L(4, 0)$ and $\dim L(1, 4)$.
2. The weights of $L(1, 1)$ are the six roots and $0$. Find the multiplicity of $0$ from the dimension $8$.
3. Put $m = 3$ in @eq:wchf-sl2-quotient and check it by multiplication.
:::
