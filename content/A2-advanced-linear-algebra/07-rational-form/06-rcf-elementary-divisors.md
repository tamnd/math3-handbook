---
title: Elementary divisors and the Jordan form again
---

A companion block $C(d)$ can split further when $d$ has coprime factors. This splitting uses the factorization of $d$ into irreducible polynomials (@prop:minp-unique-factorization). It gives a second canonical form, and when $\chi_A$ splits, it gives the Jordan form.

::: proposition prop:rcf-companion-split (A companion matrix splits by coprime factors) {lean="none: Mathlib has no companion matrix of a polynomial"}
Let $p = q_1^{e_1} \cdots q_r^{e_r}$, with $q_1, \dots, q_r$ distinct monic irreducible polynomials. Then
$$ C(p) \sim C(q_1^{e_1}) \oplus \dots \oplus C(q_r^{e_r}). $$
:::

::: proof
Let $R$ be the right side. By @lem:rcf-companion-smith, $xI - R$ is equivalent to a diagonal matrix with the entries $q_1^{e_1}, \dots, q_r^{e_r}$ and ones. A nonzero minor of size $n - 1$ of a diagonal matrix is the product of all but one of the diagonal entries. Leaving out $q_j^{e_j}$ gives a product that $q_j$ does not divide. So no irreducible polynomial divides all these minors, and $D_{n-1} = 1$. Then $D_j = 1$ for $j < n$, and $D_n = p$. So $R$ has the one invariant factor $p$, like $C(p)$, and @thm:rcf-similarity gives $C(p) \sim R$.
:::

Apply this to each block of the rational canonical form.

::: definition def:rcf-elementary-divisors (Elementary divisors)
Let $A$ have the invariant factors $d_1, \dots, d_s$. Write each $d_i$ as a product of powers $q^e$ of distinct monic irreducible polynomials $q$, with $e \geq 1$. The list of all these powers, one entry for each pair $(i, q)$, is the list of **elementary divisors** of $A$.
:::

::: lean def:rcf-elementary-divisors
:::

::: theorem thm:rcf-elementary-form (The elementary divisor form) {lean="none: Mathlib has no companion matrix of a polynomial and no elementary divisors of a matrix"}
Each $A$ is similar to the direct sum of the companion matrices $C(q^e)$ of its elementary divisors. Two matrices are similar exactly when they have the same list of elementary divisors.
:::

::: proof
The first claim is @thm:rcf-rational-form with @prop:rcf-companion-split on each block. For the second, the invariant factors give the elementary divisors by the definition. Conversely, the list of elementary divisors gives the invariant factors. For each $q$, put its powers in order, $e_1 \geq e_2 \geq \dots$. Then $d_s$ is the product of the $q^{e_1}$, $d_{s-1}$ is the product of the $q^{e_2}$, and so on, with $q^0 = 1$ where the list of $q$ ends. This holds because $d_{s-1} \mid d_s$ forces each exponent in $d_{s-1}$ to be at most the one in $d_s$. So two matrices with the same elementary divisors have the same invariant factors, and @thm:rcf-similarity applies.
:::

@fig:rcf-elementary-grid shows the passage both ways for the ladder of @fig:rcf-divisibility-ladder. The rows are the invariant factors, the columns are the irreducible polynomials, and each cell holds an exponent.

::: figure fig:rcf-elementary-grid {fig=a2-rcf-elementary-grid width=0.8}
The exponents of $x - 1$ and $x^2 + 1$ in the invariant factors $d_1, d_2, d_3$ of @fig:rcf-divisibility-ladder. Each nonzero cell is one elementary divisor: $x - 1$, $x - 1$, $(x - 1)^2$, $x^2 + 1$ and $x^2 + 1$. Each column rises from top to bottom. Reading the rows back gives the $d_i$.
:::

## The Jordan form again

When $q = x - \lambda$, the block $C((x - \lambda)^k)$ is similar to the Jordan block of Chapter 6.

::: lemma lem:rcf-jordan-block (A Jordan block is a companion matrix) {lean="none: Mathlib has no companion matrix of a polynomial"}
$J_k(\lambda) \sim C\big((x - \lambda)^k\big)$.
:::

::: proof
In $xI - J_k(\lambda)$, delete the first column and the last row. What remains has $-1$ on its diagonal and zeros above it, so this minor is $(-1)^{k-1}$, and $D_{k-1} = 1$. The determinant is $(x - \lambda)^k$. So $J_k(\lambda)$ has the one invariant factor $(x - \lambda)^k$, like the companion matrix (@lem:rcf-companion-smith), and @thm:rcf-similarity applies.
:::

::: corollary cor:rcf-jordan-again (The Jordan form from the elementary divisors) {lean="none: the proof needs the elementary divisor form, which Mathlib does not have"}
If $\chi_A$ splits over $F$, then each elementary divisor of $A$ is $(x - \lambda)^k$ for an eigenvalue $\lambda$, and
$$ A \sim \bigoplus J_k(\lambda), $$
with one block for each elementary divisor $(x - \lambda)^k$. The Jordan form is unique up to the order of the blocks.
:::

::: proof
If $\chi_A$ splits, then the only monic irreducible factors of $\chi_A = d_1 \cdots d_s$ are the $x - \lambda$. Replace each block $C((x - \lambda)^k)$ of @thm:rcf-elementary-form by $J_k(\lambda)$, with @lem:rcf-jordan-block. The blocks give back the elementary divisors, and these are invariants of similarity, so the form is unique.
:::

This is the theorem of Chapter 6, with a new proof. Chapter 6 built chains of vectors inside each generalized eigenspace. This chapter computed the Smith form over $F[x]$ and then factored. @fig:rcf-two-paths draws the two paths. The second path also gives the dictionary between the two sets of invariants. The number of blocks $J_\cdot(\lambda)$ is the number of invariant factors that $x - \lambda$ divides. The largest block for $\lambda$ has the size of the exponent of $x - \lambda$ in $d_s = m_A$.

::: figure fig:rcf-two-paths {fig=a2-rcf-two-paths width=0.9}
Two paths from a matrix $A$ with split $\chi_A$ to its Jordan form. The path of Chapter 6 (left) goes through the generalized eigenspaces and the ranks of $(A - \lambda I)^k$. The path of this chapter (right) goes through the Smith form of $xI - A$, the invariant factors and the elementary divisors.
:::

::: example ex:rcf-elementary-jordan (From invariant factors to the Jordan form)
Let $A$ have the invariant factors $x - 1$, $(x - 1)(x + 2)$ and $(x - 1)^2 (x + 2)^2$. Its elementary divisors are $x - 1$, $x - 1$, $(x - 1)^2$, $x + 2$ and $(x + 2)^2$. So
$$ A \sim J_1(1) \oplus J_1(1) \oplus J_2(1) \oplus J_1(-2) \oplus J_2(-2). $$
Over $\mathbb{Q}$, the rational canonical form has the three blocks $C(x - 1)$, $C(x^2 + x - 2)$ and $C\big((x - 1)^2 (x + 2)^2\big)$, of sizes $1$, $2$ and $4$.
:::

::: pitfall pit:rcf-elementary-field (Elementary divisors depend on the field)
The invariant factors do not depend on the field (Section 7.7), but the elementary divisors do. The rotation $C(x^2 + 1)$ has the elementary divisor $x^2 + 1$ over $\mathbb{R}$, and the two elementary divisors $x - i$ and $x + i$ over $\mathbb{C}$.
:::

::: check chk:rcf-elementary-divisors
A matrix over $\mathbb{Q}$ has the elementary divisors $x$, $x^2$, $x^2$, $x - 1$ and $x^2 - 2$. Find its invariant factors and its size. What is its Jordan form over $\mathbb{R}$?
:::
