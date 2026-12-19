---
title: Similarity does not depend on the field
---

A real matrix is also a complex matrix. Two real matrices may be similar over $\mathbb{C}$, with a complex matrix $S$. Are they similar over $\mathbb{R}$, with a real $S$? The Jordan form cannot answer this directly, since it lives over $\mathbb{C}$. The invariant factors answer it at once.

::: theorem thm:rcf-field-independent (Similarity does not depend on the field)
Let $F \subseteq K$ be fields, and let $A$ and $B$ be $n \times n$ matrices over $F$.

1. The invariant factors of $A$ over $K$ are its invariant factors over $F$.
2. If $A$ and $B$ are similar over $K$, then they are similar over $F$.
3. The minimal polynomial of $A$ is the same over $F$ and over $K$.
:::

::: proof
1. Run @alg:rcf-smith on $xI - A$ over $F[x]$. Each operation is also an elementary operation over $K[x]$, since $F[x] \subseteq K[x]$. The result is a matrix in Smith form, with entries in $F[x]$, that is equivalent to $xI - A$ over $K[x]$. By the uniqueness in @thm:rcf-smith-form over $K$, it is the Smith form over $K$.
2. If $A$ and $B$ are similar over $K$, they have the same invariant factors over $K$ by @thm:rcf-similarity over $K$. By part 1, they have the same invariant factors over $F$. By @thm:rcf-similarity over $F$, they are similar over $F$.
3. $m_A$ is the last invariant factor, by @thm:rcf-rational-form.
:::

::: lean thm:rcf-field-independent
:::

The proof never constructs a matrix $S$ over $F$ from the matrix over $K$. It compares invariants that both fields compute the same way. A direct proof for $F = \mathbb{R}$ and $K = \mathbb{C}$ is also possible: write $S = S_1 + i S_2$ with $S_1, S_2$ real, and find a real $t$ with $S_1 + t S_2$ invertible.

::: example ex:rcf-field-rotation (Two rotations of a quarter turn)
Let $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & -2 \\ 1 & -1 \end{bmatrix}$. Over $\mathbb{C}$, both have the eigenvalues $i$ and $-i$, so both are similar to $\operatorname{diag}(i, -i)$, and to each other. Over $\mathbb{Q}$, both have $\chi = x^2 + 1$ and no eigenvalue. Since $\chi$ has degree $2$ and no root, $m = \chi$, so each has the one invariant factor $x^2 + 1$. So $A$ and $B$ are similar over $\mathbb{Q}$. The cyclic vector $e_1$ of $B$ gives $S = [e_1 \; Be_1] = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ with $S^{-1} B S = C(x^2 + 1) = A$.
:::

So the question "are $A$ and $B$ similar?" has one answer, in the smallest field that holds their entries. For integer matrices this field is $\mathbb{Q}$, where the arithmetic is exact. This is why the package `examples/A2/smith` works over $\mathbb{Q}$ and not over the floating-point numbers. Section 6.6 showed that floating point does not give the Jordan form reliably. The rational canonical form can be computed exactly over $\mathbb{Q}$, from the entries of $A$.

@thm:rcf-field-independent also explains a fact from Chapter 6. A real matrix and its real Jordan form (@def:jor-real-form) are similar over $\mathbb{C}$, since they have the same complex Jordan form. So they are similar over $\mathbb{R}$.

::: example ex:rcf-field-finite (A matrix over $\mathbb{F}_2$)
Over $\mathbb{F}_2$, let $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$. Then $\chi_A = x^2 + x + 1$, which has no root in $\mathbb{F}_2$: $0 + 0 + 1 = 1$ and $1 + 1 + 1 = 1$. So $x^2 + x + 1$ is irreducible, $m_A = \chi_A$, and the rational canonical form is $C(x^2 + x + 1) = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$, since $-1 = 1$ in $\mathbb{F}_2$. The Jordan form of $A$ needs the field $\mathbb{F}_4$, where $x^2 + x + 1$ has two roots. The rational canonical form stays in $\mathbb{F}_2$.
:::

What does change with the field is the factorization of the invariant factors. So the elementary divisors depend on the field (@pit:rcf-elementary-field), and the Jordan form exists only over a field where $\chi_A$ splits. The invariant factors are the part of the structure that each field sees.

::: check chk:rcf-field
1. Two matrices over $\mathbb{Q}$ have the same Jordan form over $\mathbb{C}$. Are they similar over $\mathbb{Q}$?
2. Is $\begin{bmatrix} 0 & 2 \\ 1 & 0 \end{bmatrix}$ similar over $\mathbb{R}$ to $\operatorname{diag}(\sqrt{2}, -\sqrt{2})$? Is it similar over $\mathbb{Q}$ to a diagonal matrix over $\mathbb{Q}$?
:::
