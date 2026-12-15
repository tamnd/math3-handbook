---
title: Solutions
---

## Check yourself

::: answer chk:rcf-module
$A^2 = 0$, so $(x^2 + 3x + 5) \cdot (a, b) = (3A + 5I)(a, b) = (5a + 3b, 5b)$. The polynomials that kill each vector are the multiples of $m_A = x^2$. The submodules are the invariant subspaces (@prop:rcf-dictionary): $\{0\}$, the line of $e_1$ and $\mathbb{Q}^2$. An invariant line is an eigenline, and the only eigenline is $\ker A$.
:::

::: answer chk:rcf-cyclic
1. $C = \begin{bmatrix} 0 & 0 & -5 \\ 1 & 0 & 2 \\ 0 & 1 & 0 \end{bmatrix}$. Row $1$ plus $x$ times row $2$ plus $x^2$ times row $3$ of $xI - C$ is $(0, 0, x^3 - 2x + 5)$. The minor of rows $2, 3$ and columns $1, 2$ is $\det \begin{bmatrix} -1 & x \\ 0 & -1 \end{bmatrix} = 1$, so $\chi_C = x^3 - 2x + 5$.
2. No: $e_1$ is an eigenvector, so $Z(e_1)$ is a line. No vector is cyclic, because $m_A = (x - 1)(x - 2)$ has degree $2$, so $\dim Z(v) = \deg m_{A,v} \leq 2$ for each $v$.
:::

::: answer chk:rcf-smith
For $\operatorname{diag}(x, x + 1)$: $D_1 = \gcd(x, x + 1) = 1$ and $D_2 = x(x + 1)$, so the Smith form is $\operatorname{diag}(1, x^2 + x)$. For $\operatorname{diag}(x - 1, x - 1)$: $D_1 = x - 1$ and $D_2 = (x - 1)^2$, so the matrix is already in Smith form.
:::

::: answer chk:rcf-invariant-factors
The product of the three is $\chi_A$, so $d_3 = (x - 3)^3 (x^2 + 1)^2 / \big((x - 3) \cdot (x - 3)(x^2 + 1)\big) = (x - 3)(x^2 + 1)$. The degrees add to $1 + 3 + 3 = 7$, and $m_A = d_3 = (x - 3)(x^2 + 1)$.
:::

::: answer chk:rcf-rational-form
$xI - A = \operatorname{diag}(x - 1, x - 1, x - 2)$ gives $D_1 = 1$, $D_2 = x - 1$ and $D_3 = (x - 1)^2 (x - 2)$. The invariant factors are $x - 1$ and $(x - 1)(x - 2) = x^2 - 3x + 2$, and the rational canonical form is $[1] \oplus \begin{bmatrix} 0 & -2 \\ 1 & 3 \end{bmatrix}$. It is not cyclic, since it has two invariant factors.
:::

::: answer chk:rcf-elementary-divisors
The exponents of $x$ are $2, 2, 1$, and $x - 1$ and $x^2 - 2$ occur once. So $d_3 = x^2 (x - 1)(x^2 - 2)$, $d_2 = x^2$ and $d_1 = x$, and the size is $5 + 2 + 1 = 8$. Over $\mathbb{R}$, $x^2 - 2 = (x - \sqrt{2})(x + \sqrt{2})$, and the Jordan form is $J_1(0) \oplus J_2(0) \oplus J_2(0) \oplus J_1(1) \oplus J_1(\sqrt{2}) \oplus J_1(-\sqrt{2})$.
:::

::: answer chk:rcf-field
1. Yes. They are similar over $\mathbb{C}$, so they are similar over $\mathbb{Q}$ by @thm:rcf-field-independent.
2. Over $\mathbb{R}$, yes: $\chi = x^2 - 2$ has the two real roots $\pm\sqrt{2}$, so the matrix is diagonalizable over $\mathbb{R}$. Over $\mathbb{Q}$, no: a diagonal matrix over $\mathbb{Q}$ has rational eigenvalues, and $\pm\sqrt{2}$ are not rational.
:::

## Exercises

::: solution exr:rcf-companion
$C(x^2 - 3x + 2) = \begin{bmatrix} 0 & -2 \\ 1 & 3 \end{bmatrix}$, with trace $3$ and determinant $2$. $C(x^3 + 1) = \begin{bmatrix} 0 & 0 & -1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. Since $(x - 1)^3 = x^3 - 3x^2 + 3x - 1$, $C((x - 1)^3) = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & -3 \\ 0 & 1 & 3 \end{bmatrix}$. In each case the row operation in the proof of @thm:rcf-cyclic-companion gives $\chi$.
:::

::: solution exr:rcf-three-by-three
1. $xI - 2I = (x - 2) I$ has $D_j = (x - 2)^j$. The invariant factors are $x - 2$ three times, and the form is $2I$ itself.
2. The matrix $P$ maps $e_1 \to e_2 \to e_3 \to e_1$, so $e_1$ is a cyclic vector with $m_{P, e_1} = x^3 - 1$. The one invariant factor is $x^3 - 1$, and $C(x^3 - 1) = P$.
3. $m = \chi = (x - 1)^2 (x - 2) = x^3 - 4x^2 + 5x - 2$, so there is one invariant factor, and the form is $\begin{bmatrix} 0 & 0 & 2 \\ 1 & 0 & -5 \\ 0 & 1 & 4 \end{bmatrix}$.
:::

::: solution exr:rcf-cyclic-vector
$Ae_1 = e_1$, so $Z(e_1)$ is a line. For $v = (0, 1, 1)$: $Av = (1, 1, 2)$ and $A^2 v = (2, 1, 4)$. The matrix $S$ with these three columns has $\det S = -1$, so they are a basis and $v$ is cyclic. By @thm:rcf-cyclic-companion, $S^{-1} A S = C(x^3 - 4x^2 + 5x - 2)$.
:::

::: solution exr:rcf-smith-forms
1. The pivot $x$ divides the other entries. Subtract $x^2$ times row $1$ from row $2$, and $x$ times column $1$ from column $2$. This gives $\operatorname{diag}(x, x^5 - x^4)$, and $x$ divides $x^4(x - 1)$. As a check, $D_1 = x$ and $D_2 = x^6 - x^5$.
2. $D_1 = 1$. The minor of rows $1, 2$ and columns $2, 3$ is $\det \begin{bmatrix} 1 & 0 \\ x & 1 \end{bmatrix} = 1$, so $D_2 = 1$. Expansion along row $1$ gives $D_3 = x \cdot x^2 - 1 \cdot (0 - 1) = x^3 + 1$. The Smith form is $\operatorname{diag}(1, 1, x^3 + 1)$.
:::

::: solution exr:rcf-similar-pairs
All four have $\chi = (x - 1)^2$. $B = I$ has the invariant factors $x - 1, x - 1$. $A$, $C$ and $D$ are not scalar, so $m = (x - 1)^2 = \chi$, and each has the one invariant factor $(x - 1)^2$. So $A$, $C$ and $D$ are similar to each other, and none of them is similar to $B$.
:::

::: solution exr:rcf-dictionary
1. There is $v \neq 0$ in $V_T$ with $(x - \lambda) \cdot v = 0$.
2. $V_T$ is the direct sum of the submodules $W_1$ and $W_2$.
3. Some power $x^k$ kills each element of $V_T$.
4. $S$ is a module map $V_T \to V_T$ (part 2 of @prop:rcf-dictionary).
:::

::: solution exr:rcf-min-char
The size is $1 + 2 + 3 = 6$. $\chi_A = (x + 1)^3 (x - 2)^3$ and $m_A = (x + 1)(x - 2)^2$. The elementary divisors are $x + 1$ three times, $x - 2$ and $(x - 2)^2$. The Jordan form is $J_1(-1) \oplus J_1(-1) \oplus J_1(-1) \oplus J_1(2) \oplus J_2(2)$.
:::

::: solution exr:rcf-count-classes
1. Two. Since $x^2 + 1$ is irreducible over $\mathbb{Q}$, the lists are the single polynomial $(x^2 + 1)^2$, with the form $C(x^4 + 2x^2 + 1)$ (the matrix $B$ of the opening), and $x^2 + 1, x^2 + 1$, with the form $C(x^2 + 1) \oplus C(x^2 + 1)$ (the matrix $A$).
2. Four. The elementary divisors for $x$ are $x^2$ or $x, x$, and for $x - 1$ they are $(x - 1)^2$ or $x - 1, x - 1$. The four lists of invariant factors are $x^2 (x - 1)^2$; $x$ and $x(x - 1)^2$; $x - 1$ and $x^2 (x - 1)$; and $x(x - 1)$ twice.
:::

::: solution exr:rcf-compute-similar
1. All three have $\chi = x^4 - 2x^3 - x^2 + 4x - 2 = (x - 1)^2 (x^2 - 2)$.
2. $A$ and $B$ have the invariant factors $x - 1$ and $x^3 - x^2 - 2x + 2 = (x - 1)(x^2 - 2)$. $C$ has the one invariant factor $\chi$, so it is cyclic. So $A \sim B$, and $C$ is similar to neither.
3. $x^2 - 2$ has no rational root, so $\chi$ does not split over $\mathbb{Q}$. Over $\mathbb{R}$ the same pairs are similar, by @thm:rcf-field-independent. The Jordan forms over $\mathbb{R}$ are $\operatorname{diag}(1, 1, \sqrt{2}, -\sqrt{2})$ for $A$ and $B$, and $J_2(1) \oplus \operatorname{diag}(\sqrt{2}, -\sqrt{2})$ for $C$.
:::

::: solution exr:rcf-lean
Rewrite with the formula $\chi_M = x^2 - (\operatorname{tr} M) x + \det M$ for a $2 \times 2$ matrix, then compute the trace and the determinant:

```lean
open Polynomial Matrix

example (a₀ a₁ : ℚ) :
    (!![0, -a₀; 1, -a₁] : Matrix (Fin 2) (Fin 2) ℚ).charpoly = X ^ 2 + C a₁ * X + C a₀ := by
  rw [Matrix.charpoly_fin_two]
  simp [Matrix.trace_fin_two, Matrix.det_fin_two]
```

The trace is $-a_1$ and the determinant is $0 \cdot (-a_1) - (-a_0) \cdot 1 = a_0$.
:::

::: hint exr:rcf-transpose
$xI - A^{\mathsf T} = (xI - A)^{\mathsf T}$. If $P(xI - A)Q = D$ is diagonal, transpose this. The transpose of an elementary matrix is elementary, and $D^{\mathsf T} = D$.
:::

::: hint exr:rcf-f2-classes
Count the lists of invariant factors over $\mathbb{F}_2$ whose degrees add to $3$. One factor of degree $3$: $8$ monic cubics. A factor $d_1$ of degree $1$ that divides $d_2$ of degree $2$: $2 \cdot 2 = 4$. Three equal factors of degree $1$: $2$.
:::

::: hint exr:rcf-commutant
Let $v$ be cyclic. Then $Sv = p(T)v$ for some $p$. Show that $S T^k v = p(T) T^k v$ for each $k$. For the second part, take $T = I$ on $F^2$.
:::

::: hint exr:rcf-max-vector
Factor $m_T = q_1^{e_1} \cdots q_r^{e_r}$. Since $(m_T / q_j)(T) \neq 0$, some $u_j$ has $(m_T / q_j)(T) u_j \neq 0$. Show that $w_j = (m_T / q_j^{e_j})(T) u_j$ has $m_{T, w_j} = q_j^{e_j}$. Then show that $w = w_1 + \dots + w_r$ has $m_{T,w} = m_T$, with @lem:minp-coprime-kernels.
:::

::: hint exr:rcf-cancellation
By @thm:rcf-elementary-form, the elementary divisors of a block diagonal matrix are those of the blocks, put together. Remove those of $C$ from both lists.
:::

::: hint exr:rcf-frobenius
After the two divisions, $(xI - B)(P_1 - Q_1)(xI - A) = (xI - B)R - S(xI - A)$. The right side has degree at most $1$ in $x$. So $P_1 = Q_1$, and the coefficients of $x$ and $1$ give $R = S$ and $BS = SA$. For a matrix polynomial $W(x) = \sum_k W_k x^k$, let $W_\ell(B) = \sum_k B^k W_k$; then $S = P_\ell(B)$. Do the same for $P(x)^{-1}$, with $A$ and $B$ exchanged, to get $S'$. Take the value at $B$ of $I = P(x) P(x)^{-1}$, and use $B^k S = S A^k$, to get $S S' = I$.
:::

::: hint exr:rcf-smith-integers
1. Subtract $3$ times row $1$ from row $2$, then $2$ times column $1$ from column $2$, and change a sign: $\operatorname{diag}(2, 4)$. The gcds are $D_1 = 2$ and $D_2 = |\det M| = 8$.
2. If $PMQ = D$ with $P$ and $Q$ invertible over $\mathbb{Z}$, then $v \mapsto Pv$ maps $M \mathbb{Z}^2$ onto $D \mathbb{Z}^2 = 2\mathbb{Z} \oplus 4\mathbb{Z}$, as in the proof of @thm:rcf-rational-form.
:::
