---
title: Invariant factors and similarity
---

Apply the Smith form to the characteristic matrix $xI - A$ of a square matrix $A$. Its determinant is $\chi_A$, which is not $0$, so the Smith form has no zeros on its diagonal.

::: definition def:rcf-invariant-factors (Invariant factors)
Let $A$ be an $n \times n$ matrix over $F$, and let $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ be the Smith form of $xI - A$, with $\deg d_i \geq 1$. The polynomials $d_1 \mid d_2 \mid \dots \mid d_s$ are the **invariant factors** of $A$. The invariant factors of an operator $T$ are those of its matrix in any basis.
:::

::: lean def:rcf-invariant-factors
:::

The last sentence needs the next proposition: a change of basis does not change them. Since $\det P$ and $\det Q$ in $P(xI - A)Q$ are nonzero constants, and the $d_i$ are monic,
$$ d_1 d_2 \cdots d_s = \det(xI - A) = \chi_A, \qquad \deg d_1 + \dots + \deg d_s = n . $$ {#eq:rcf-product}

::: proposition prop:rcf-similar-same (Similar matrices have the same invariant factors)
If $B = SAS^{-1}$ with $S$ invertible over $F$, then $xI - B \approx xI - A$. So $A$ and $B$ have the same invariant factors.
:::

::: proof
$xI - B = S(xI - A)S^{-1}$. By A1, @thm:invertible-elementary, the invertible matrix $S$ over $F$ is a product of elementary matrices over $F$, and so is $S^{-1}$. These are elementary matrices over $F[x]$ too. So $xI - B$ comes from $xI - A$ by elementary operations, and the uniqueness in @thm:rcf-smith-form gives the same Smith form.
:::

::: lean prop:rcf-similar-same
:::

The converse is the main theorem of the next section. Before it, we find the invariant factors of the blocks that the theorem uses.

::: lemma lem:rcf-companion-smith (The Smith form of a companion matrix) {lean="none: Mathlib has no companion matrix of a polynomial"}
For monic $p$ of degree $d$, $xI - C(p) \approx \operatorname{diag}(1, \dots, 1, p)$. So $C(p)$ has one invariant factor, $p$.
:::

::: proof
Delete row $1$ and column $d$ of $xI - C(p)$. What remains has $-1$ on its diagonal and zeros below it, so this $(d - 1) \times (d - 1)$ minor is $(-1)^{d-1}$. So $D_{d-1} = 1$, and then $D_j = 1$ for each $j < d$. Indeed $D_j$ divides $D_{j+1}$, since a minor of size $j + 1$, expanded along a row, is a combination of minors of size $j$. By @thm:rcf-cyclic-companion, $D_d = \det(xI - C(p)) = p$. @thm:rcf-smith-form gives $d_1 = \dots = d_{d-1} = 1$ and $d_d = p$.
:::

For a block diagonal matrix, the characteristic matrix is block diagonal too, and the operations on one block do not touch the others. The next proposition uses this.

::: proposition prop:rcf-block-companion (Invariant factors of a block companion matrix) {lean="none: Mathlib has no companion matrix of a polynomial"}
Let $d_1 \mid d_2 \mid \dots \mid d_s$ be monic of degree at least $1$. Then the invariant factors of $C(d_1) \oplus \dots \oplus C(d_s)$ are $d_1, \dots, d_s$.
:::

::: proof
Reduce each block of $xI - (C(d_1) \oplus \dots \oplus C(d_s))$ by @lem:rcf-companion-smith. The result is a diagonal matrix with the entries $d_1, \dots, d_s$ and ones. Exchange rows and the same columns to move the ones to the front. The matrix $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ is in Smith form, because $d_1 \mid \dots \mid d_s$.
:::

The divisibility matters. For $p = x$ and $q = x + 1$, the matrix $C(x) \oplus C(x + 1) = \operatorname{diag}(0, -1)$ has the characteristic matrix $\operatorname{diag}(x, x + 1)$. Its Smith form is $\operatorname{diag}(1, x(x + 1))$, by @chk:rcf-smith, and not $\operatorname{diag}(x, x + 1)$. So its one invariant factor is $x^2 + x$, and it is similar to $C(x^2 + x)$.

::: example ex:rcf-invariant-jordan (Invariant factors from a Smith form)
By @ex:rcf-smith-jordan, $J = J_2(2) \oplus J_1(2)$ has the invariant factors $x - 2$ and $(x - 2)^2$. Their product is $(x - 2)^3 = \chi_J$, as @eq:rcf-product says. The last one is $m_J = (x - 2)^2$. @fig:rcf-divisibility-ladder draws the invariant factors of a larger matrix.
:::

::: figure fig:rcf-divisibility-ladder {fig=a2-rcf-divisibility-ladder width=0.85}
The invariant factors $d_1 = x - 1$, $d_2 = (x - 1)(x^2 + 1)$ and $d_3 = (x - 1)^2 (x^2 + 1)$ of an $8 \times 8$ matrix over $\mathbb{Q}$. Each step up the ladder multiplies by a polynomial, so each $d_i$ divides the next. The top is $m_A$, and the product of all three is $\chi_A$.
:::

The invariant factors give $m_A$ and $\chi_A$ at once. The last one is $m_A$: this follows from the rational canonical form in the next section (@thm:rcf-rational-form). The product is $\chi_A$, by @eq:rcf-product. They give more than these two polynomials: $A$ and $B$ in the opening of the chapter have the same $\chi$, and the invariant factors $x^2 + 1, x^2 + 1$ and $(x^2 + 1)^2$ tell them apart.

::: check chk:rcf-invariant-factors
A $7 \times 7$ matrix $A$ has three invariant factors. The first two are $x - 3$ and $(x - 3)(x^2 + 1)$, and $\chi_A = (x - 3)^3 (x^2 + 1)^2$. Find the third one and $m_A$.
:::
