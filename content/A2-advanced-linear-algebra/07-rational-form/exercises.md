---
title: Exercises
---

::: exercise exr:rcf-companion {level=1}
Write the companion matrix of each polynomial, and check that its characteristic polynomial is the polynomial: $x^2 - 3x + 2$, $x^3 + 1$ and $(x - 1)^3$.
:::

::: exercise exr:rcf-three-by-three {level=1}
Find the invariant factors and the rational canonical form of each matrix over $\mathbb{Q}$.
$$ \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}, \quad \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}. $$
:::

::: exercise exr:rcf-cyclic-vector {level=1}
Let $A$ be the third matrix of @exr:rcf-three-by-three. Show that $e_1$ is not a cyclic vector of $A$, and that $v = (0, 1, 1)$ is one. Find $S$ with $S^{-1} A S = C(\chi_A)$.
:::

::: exercise exr:rcf-smith-forms {level=2}
Find the Smith form of each matrix over $\mathbb{Q}[x]$, by @alg:rcf-smith and by the gcds of the minors.
$$ \begin{bmatrix} x & x^2 \\ x^3 & x^5 \end{bmatrix}, \qquad \begin{bmatrix} x & 1 & 0 \\ 0 & x & 1 \\ 1 & 0 & x \end{bmatrix}. $$
:::

::: exercise exr:rcf-similar-pairs {level=2}
Which of these matrices are similar over $\mathbb{Q}$?
$$ A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \quad B = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad C = \begin{bmatrix} 2 & 1 \\ -1 & 0 \end{bmatrix}, \quad D = \begin{bmatrix} 0 & -1 \\ 1 & 2 \end{bmatrix}. $$
:::

::: exercise exr:rcf-dictionary {level=2}
Say each statement about an operator $T$ on $V$ in the language of the module $V_T$.

1. $T$ has an eigenvector with the eigenvalue $\lambda$.
2. $V = W_1 \oplus W_2$, with $W_1$ and $W_2$ invariant under $T$.
3. $T$ is nilpotent.
4. The operator $S$ on $V$ commutes with $T$.
:::

::: exercise exr:rcf-min-char {level=2}
A matrix $A$ over $\mathbb{Q}$ has the invariant factors $x + 1$, $(x + 1)(x - 2)$ and $(x + 1)(x - 2)^2$. Find its size, $\chi_A$, $m_A$, its elementary divisors and its Jordan form.
:::

::: exercise exr:rcf-count-classes {level=2}
1. How many similarity classes of $4 \times 4$ matrices over $\mathbb{Q}$ have $\chi = (x^2 + 1)^2$? Give the rational canonical form of each.
2. The same for $\chi = x^2 (x - 1)^2$.
:::

::: exercise exr:rcf-compute-similar {level=2 compute=true}
Let
$$ A = \begin{bmatrix} 0 & -1 & 1 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & -1 & 1 & -1 \\ 1 & 1 & -1 & 0 \end{bmatrix}, \quad B = \begin{bmatrix} -4 & -7 & -5 & 3 \\ 0 & 1 & 0 & 0 \\ 2 & 3 & 3 & -1 \\ -1 & -1 & -1 & 2 \end{bmatrix}, \quad C = \begin{bmatrix} 3 & -2 & -1 & 0 \\ 7 & -4 & 6 & -8 \\ -4 & 2 & -9 & 10 \\ -6 & 3 & -10 & 12 \end{bmatrix}. $$

1. Find $\chi$ of each matrix with `CharPoly` of `examples/A2/minpoly`.
2. Find the invariant factors of each with `InvariantFactors` of `examples/A2/smith`, and decide which pairs are similar over $\mathbb{Q}$ with `Similar`.
3. Why does none of the three have a Jordan form over $\mathbb{Q}$? Which ones are similar over $\mathbb{R}$?
:::

::: exercise exr:rcf-lean {level=2 lean=true}
In Lean with Mathlib, prove that the companion matrix of $x^2 + a_1 x + a_0$ has this characteristic polynomial: for `a₀ a₁ : ℚ`, the matrix `!![0, -a₀; 1, -a₁]` has `charpoly = X ^ 2 + C a₁ * X + C a₀`. Use the formula for the characteristic polynomial of a $2 \times 2$ matrix.
:::

::: lean exr:rcf-lean
:::

::: exercise exr:rcf-transpose {level=3}
Prove that each square matrix $A$ over a field is similar to its transpose $A^{\mathsf T}$.
:::

::: exercise exr:rcf-f2-classes {level=3}
Show that there are exactly $14$ similarity classes of $3 \times 3$ matrices over $\mathbb{F}_2$.
:::

::: exercise exr:rcf-commutant {level=3}
Let $T$ be cyclic. Prove that each operator $S$ with $ST = TS$ is a polynomial in $T$. Find an operator $T$, not cyclic, for which this fails.
:::

::: exercise exr:rcf-max-vector {level=3}
Prove without the Smith form that each $T$ has a vector $v$ with $m_{T,v} = m_T$. Deduce @cor:rcf-cyclic-test directly: if $m_T = \chi_T$, then $T$ is cyclic.
:::

::: exercise exr:rcf-cancellation {level=3}
Let $A$, $B$ and $C$ be square matrices, with $A$ and $B$ of the same size. Prove that if $A \oplus C \sim B \oplus C$, then $A \sim B$.
:::

::: exercise exr:rcf-frobenius {level=4 source=frobenius1879}
Frobenius proved that $xI - A \approx xI - B$ gives $A \sim B$ with matrix algebra and no modules. Suppose $P(x)(xI - A) = (xI - B)Q(x)$, with $P$ and $Q$ invertible over $F[x]$. Divide on the left and on the right by the monic matrices of degree $1$, as $P(x) = (xI - B)P_1(x) + S$ and $Q(x) = Q_1(x)(xI - A) + R$, with $S$ and $R$ constant. Show that $S = R$ and $BS = SA$. Then show that $S$ is invertible, so $B = SAS^{-1}$.
:::

::: exercise exr:rcf-smith-integers {level=4 source=smith1861}
The algorithm of @thm:rcf-smith-form works over $\mathbb{Z}$, with division of integers with remainder in place of the division of polynomials.

1. Find the Smith form of $M = \begin{bmatrix} 2 & 4 \\ 6 & 8 \end{bmatrix}$ over $\mathbb{Z}$, and check it with the gcds of the minors.
2. Show that the group $\mathbb{Z}^2 / M\mathbb{Z}^2$ is isomorphic to $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, and that it has $|\det M|$ elements.
:::
