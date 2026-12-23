---
title: Semisimple plus nilpotent
---

The shear $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ is $I + N$ with $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$: a diagonalizable part and a nilpotent part that commute. This section shows that each complex operator splits in this way, and in one way only.

::: definition def:minp-semisimple (Semisimple operator)
An operator $S$ on a finite-dimensional space over $F$ is a **semisimple operator** when its minimal polynomial is a product of distinct monic irreducible polynomials over $F$.
:::

::: lean def:minp-semisimple
:::

Over $\mathbb{C}$ the irreducible polynomials have degree $1$, so by @thm:minp-diagonalizable an operator on a complex space is semisimple exactly when it is diagonalizable. Over $\mathbb{R}$ the rotation by a right angle is semisimple, with $m = x^2 + 1$, but it is not diagonalizable. A real matrix is semisimple exactly when it is diagonalizable over $\mathbb{C}$ (@exr:minp-semisimple-real). The name comes from the theory of modules in Chapter 7: an operator is semisimple exactly when each invariant subspace has an invariant complement.

::: theorem thm:minp-jordan-chevalley (Jordan-Chevalley decomposition) {lean="none: Mathlib has the Jordan-Chevalley decomposition with S semisimple over a perfect field, but not the form with S diagonalizable for a split characteristic polynomial"}
Let $T$ be an operator on a finite-dimensional space $V$ over $F$ whose characteristic polynomial splits over $F$. There are unique operators $S$ and $N$ with

1. $T = S + N$;
2. $S$ diagonalizable and $N$ nilpotent;
3. $SN = NS$.

Both $S$ and $N$ are polynomials in $T$.
:::

::: proof
Existence. Let $m_T = (x - \lambda_1)^{e_1} \cdots (x - \lambda_k)^{e_k}$ with distinct $\lambda_i$, and let $V_1, \dots, V_k$ and $E_1, \dots, E_k$ be the primary components and the projections of @thm:minp-primary-decomposition. Put
$$ S = \lambda_1 E_1 + \dots + \lambda_k E_k, \qquad N = T - S. $$
Both are polynomials in $T$, because the $E_i$ are, so they commute. On $V_i$, $S$ acts as $\lambda_i I$. So a basis made of bases of the $V_i$ consists of eigenvectors of $S$, and $S$ is diagonalizable. On $V_i$, $N$ acts as $T - \lambda_i I$, and $(T - \lambda_i I)^{e_i}$ is zero on $V_i$. With $e = \max e_i$, $N^e$ is zero on each $V_i$, so $N^e = 0$.

Uniqueness. Let $T = S' + N'$ be a second such pair. Then $S'$ commutes with $T = S' + N'$, so it commutes with each polynomial in $T$, in particular with $S$ and $N$. In the same way $N'$ commutes with $S$ and $N$. Now $S - S' = N' - N$. The left side is diagonalizable, since $S$ and $S'$ are diagonalizable and commute, so they have a common basis of eigenvectors (Chapter 4, @thm:inv-simultaneous-diagonal). The right side is nilpotent: if $N^a = 0$ and $N'^b = 0$, the binomial formula for the commuting $N'$ and $-N$ shows that $(N' - N)^{a + b} = 0$. A diagonalizable operator whose only eigenvalue is $0$ is $0$. So $S = S'$ and $N = N'$.
:::

The pair $(S, N)$ is the **Jordan-Chevalley decomposition** of $T$, and $S$ and $N$ are its semisimple part and its nilpotent part. On each primary component $V_i$, the semisimple part stretches by $\lambda_i$, and the nilpotent part shears (@fig:minp-stretch-shear).

::: figure fig:minp-stretch-shear {fig=a2-minp-stretch-shear width=0.95}
The matrix $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$, with $m_A = (x - 2)^2$, is $S + N$ with $S = 2I$ and $N = A - 2I$, where $N^2 = 0$. A unit square and its images: under $S$ (a stretch by $2$), under $N$ (a map onto the line of $(1, -1)$, with $N^2 = 0$), and under $A = S + N$.
:::

::: example ex:minp-jordan-chevalley (A 3 by 3 decomposition)
Let $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$, with $m_A = (x - 2)^2 (x - 3)$. Bézout for $(x - 2)^2$ and $x - 3$ is $(x - 2)^2 - (x - 1)(x - 3) = 1$. So $E_1 = -(A - I)(A - 3I) = \operatorname{diag}(1, 1, 0)$ and $E_2 = (A - 2I)^2 = \operatorname{diag}(0, 0, 1)$. Then $S = 2E_1 + 3E_2 = \operatorname{diag}(2, 2, 3)$ and $N = A - S$, which has a single $1$ in row $1$ and column $2$.
:::

::: pitfall pit:minp-diagonal-part (The diagonal is not the semisimple part)
For a triangular matrix, the diagonal part and the part above the diagonal need not commute. For $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$, the diagonal $D = \operatorname{diag}(1, 2)$ and $A - D = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ do not commute. Here $m_A = (x - 1)(x - 2)$, so $A$ is diagonalizable: $S = A$ and $N = 0$. In @ex:minp-jordan-chevalley the two parts commute because the off-diagonal $1$ sits inside the block of the eigenvalue $2$.
:::

## The exponential

A1 computed $e^{tA}$ for diagonalizable $A$ (A1, @thm:exp-diagonal). The decomposition gives it for all complex $A$. Since $S$ and $N$ commute, $e^{t(S + N)} = e^{tS} e^{tN}$, by the same proof as for numbers. And with $N^e = 0$ the series for $e^{tN}$ stops:
$$ e^{tA} = e^{tS} \left( I + tN + \frac{t^2}{2!} N^2 + \dots + \frac{t^{e-1}}{(e-1)!} N^{e-1} \right). $$
For the shear, $S = I$ and $N^2 = 0$, so $e^{tA} = e^t (I + tN) = \begin{bmatrix} e^t & t e^t \\ 0 & e^t \end{bmatrix}$. The factor $t e^t$ is new: it cannot come from a diagonalizable matrix. Chapter 6 writes $N$ in its simplest form, a sum of shifts, and reads all solutions of $x' = Ax$ from it.

::: check chk:minp-jordan-chevalley
Find the Jordan-Chevalley decomposition of $\begin{bmatrix} 5 & 4 \\ -1 & 1 \end{bmatrix}$. Its characteristic polynomial is $(x - 3)^2$.
:::
