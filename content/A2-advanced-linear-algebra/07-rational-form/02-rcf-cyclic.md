---
title: Cyclic subspaces and companion matrices
---

The simplest modules are those that one vector generates. Chapter 4 found the smallest invariant subspace that contains a vector $v$ (@prop:inv-smallest-invariant), and Chapter 5 found the polynomial $m_{T,v}$ that tells when the Krylov sequence $v, Tv, T^2 v, \dots$ stops.

::: definition def:rcf-cyclic-subspace (Cyclic subspace)
The **cyclic subspace** of $v$ under $T$ is
$$ Z(v) = \{ p(T)v : p \in F[x] \} = \operatorname{span}(v, Tv, T^2 v, \dots). $$
The operator $T$ is cyclic if $Z(v) = V$ for some $v$, and such a $v$ is a [cyclic vector]{.idx} of $T$.
:::

::: lean def:rcf-cyclic-subspace
:::

By part 5 of @prop:rcf-dictionary, $Z(v)$ is the submodule of $V_T$ that $v$ generates. In @ex:rcf-module-diagonal, $v = (1, 1)$ is a cyclic vector of $\operatorname{diag}(2, 3)$. The identity $I$ on $F^2$ is not cyclic: $Z(v)$ is the line of $v$ for each $v$.

::: definition def:rcf-companion (Companion matrix)
Let $p = x^d + a_{d-1} x^{d-1} + \dots + a_1 x + a_0$ be monic of degree $d \geq 1$. The **companion matrix** of $p$ is the $d \times d$ matrix
$$ C(p) = \begin{bmatrix} 0 & 0 & \cdots & 0 & -a_0 \\ 1 & 0 & \cdots & 0 & -a_1 \\ 0 & 1 & \cdots & 0 & -a_2 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & 1 & -a_{d-1} \end{bmatrix}. $$
:::

::: lean def:rcf-companion
:::

It has ones directly below the diagonal, the negated coefficients of $p$ in its last column, and zeros elsewhere. For $d = 1$, $C(x - a) = [a]$. @fig:rcf-companion-shape draws the shape. Some books put the coefficients in the last row, or use the transpose. The results of this chapter hold for each of these conventions.

::: figure fig:rcf-companion-shape {fig=a2-rcf-companion-shape width=0.75}
The companion matrix of $p = x^4 + a_3 x^3 + a_2 x^2 + a_1 x + a_0$. The ones below the diagonal move $e_1 \to e_2 \to e_3 \to e_4$. The last column sends $e_4$ to $-a_0 e_1 - a_1 e_2 - a_2 e_3 - a_3 e_4$.
:::

::: theorem thm:rcf-cyclic-companion (Cyclic subspaces and companion matrices) {lean="none: Mathlib has no companion matrix of a polynomial"}
Let $v \neq 0$, and let $d = \deg m_{T,v}$.

1. The vectors $v, Tv, \dots, T^{d-1} v$ are a basis of $Z(v)$, so $\dim Z(v) = d$.
2. In this basis, the matrix of the restriction of $T$ to $Z(v)$ is $C(m_{T,v})$.
3. For each monic $p$ of degree $d \geq 1$, the characteristic polynomial and the minimal polynomial of $C(p)$ are both $p$.
:::

::: proof
1. This is @prop:inv-smallest-invariant: $d$ is the first index with $T^d v$ in the span of the earlier vectors, and $m_{T,v}$ has degree $d$ by its definition.
2. Write $m_{T,v} = x^d + a_{d-1} x^{d-1} + \dots + a_0$ and $b_i = T^{i-1} v$. Then $T b_i = b_{i+1}$ for $i < d$, which gives the ones below the diagonal. For the last vector, $m_{T,v}(T) v = 0$ gives
$$ T b_d = T^d v = -a_0 b_1 - a_1 b_2 - \dots - a_{d-1} b_d , $$
which is the last column of $C(m_{T,v})$.
3. Let $C = C(p)$. In $xI - C$, add $x^{i-1}$ times row $i$ to row $1$, for $i = 2, \dots, d$. In column $j < d$, row $j$ gives $x^{j-1} \cdot x$ and row $j + 1$ gives $x^j \cdot (-1)$, so the new entry is $0$. In column $d$ the new entry is $a_0 + a_1 x + \dots + a_{d-1} x^{d-1} + x^d = p(x)$. Expand the determinant along the new first row. The minor of the entry $(1, d)$ has $-1$ on its diagonal and zeros below it, so
$$ \det(xI - C) = (-1)^{1+d} \, p(x) \, (-1)^{d-1} = p(x). $$
These row operations do not change the determinant (A1, @thm:det-elimination). So $\chi_C = p$. Next, $C e_i = e_{i+1}$ for $i < d$, so $e_1, Ce_1, \dots, C^{d-1} e_1$ are independent. Then $m_{C, e_1}$ has degree $d$, and it divides $m_C$, which divides $\chi_C = p$ (@thm:minp-cayley-hamilton). All three are monic of degree $d$, so $m_C = p$.
:::

So $T$ is cyclic exactly when $V$ has a basis in which the matrix of $T$ is a companion matrix. In that case $m_T = \chi_T$, by part 3. The converse also holds: if $m_T = \chi_T$, then $T$ is cyclic (@cor:rcf-cyclic-test, in Section 7.5).

::: example ex:rcf-cyclic-three (A cyclic vector in R^3)
Let $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$, the matrix of @fig:minp-krylov in Chapter 5. There, $v = (1, 1, 0)$ gave $m_{A,v} = (x - 2)^2$, so $Z(v)$ is a plane. Now take $v = (1, 1, 1)$:
$$ v = (1, 1, 1), \quad Av = (3, 2, 3), \quad A^2 v = (8, 4, 9), \quad A^3 v = (20, 8, 27). $$
The first three are independent: their determinant is $-1$. So $Z(v) = \mathbb{R}^3$, and $v$ is a cyclic vector. The fourth is $A^3 v = 7A^2 v - 16 Av + 12 v$. So $m_{A,v} = x^3 - 7x^2 + 16x - 12 = (x - 2)^2 (x - 3)$. With the basis $v, Av, A^2 v$ as the columns of $S$,
$$ S^{-1} A S = C\big((x - 2)^2 (x - 3)\big) = \begin{bmatrix} 0 & 0 & 12 \\ 1 & 0 & -16 \\ 0 & 1 & 7 \end{bmatrix}. $$
@fig:rcf-cyclic-krylov draws both sequences.
:::

::: figure fig:rcf-cyclic-krylov {fig=a2-rcf-cyclic-krylov width=1.0}
Two Krylov sequences for $A$ of @ex:rcf-cyclic-three. (a) The sequence of $(1, 1, 0)$ stays in the plane $z = 0$, so $Z(v)$ is that plane. (b) The sequence of $(1, 1, 1)$ leaves every plane through $0$ after three steps, so $Z(v) = \mathbb{R}^3$.
:::

A companion matrix is cheap to store: $d$ numbers in place of $d^2$. It is not a good matrix for numerical work. Its eigenvalues are the roots of $p$, and they can move far under a small change of the coefficients. In exact arithmetic, over $\mathbb{Q}$ or a finite field, it has no such problem.

::: check chk:rcf-cyclic
1. Write $C(x^3 - 2x + 5)$, and check that $\chi = x^3 - 2x + 5$ by the row operation of the proof.
2. Is $e_1$ a cyclic vector of $A = \operatorname{diag}(1, 1, 2)$? Is any vector cyclic for $A$?
:::
