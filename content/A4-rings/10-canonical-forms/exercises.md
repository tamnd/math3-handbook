---
title: Exercises
---

::: exercise exr:canf-rational-from-factors {level=1}
A matrix $A$ over $\mathbb{Q}$ has the invariant factors $x + 1$, $(x + 1)(x - 2)$ and $(x + 1)(x - 2)^2$. Find its size, $\chi_A$ and $m_A$, and write down its rational canonical form.
:::

::: exercise exr:canf-jordan-from-divisors {level=1}
A matrix $A$ over $\mathbb{C}$ has the elementary divisors $(x - 1)^3$, $x - 1$, $(x + 2)^2$, $x + 2$ and $x - i$. Write down its Jordan form and its invariant factors, and find $\chi_A$ and $m_A$.
:::

::: exercise exr:canf-similar-three {level=1}
Which two of these matrices over $\mathbb{Q}$ are similar? Use the invariant factors.
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \quad B = \begin{pmatrix} 2 & 0 & 1 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \quad C = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{pmatrix} . $$
:::

::: exercise exr:canf-cayley-check {level=1}
Let $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$. Find $\chi_A$, check that $\chi_A(A) = 0$, and find the invariant factors of $A$.
:::

::: exercise exr:canf-smith-three {level=2}
Let
$$ A = \begin{pmatrix} 3 & 1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix} . $$
Bring $xI - A$ to its Smith normal form over $\mathbb{Q}[x]$ by row and column operations. Then write down the rational canonical form and the Jordan form of $A$.
:::

::: exercise exr:canf-minpoly-from-smith {level=2}
The Smith normal form of $xI - A$, for a $6 \times 6$ matrix $A$ over $\mathbb{Q}$, is $\operatorname{diag}(1, 1, 1, x, x(x - 1), x(x - 1)^2)$. Find $\chi_A$, $m_A$, the Jordan form and the rank of $A$. Is $A$ diagonalizable?
:::

::: exercise exr:canf-nilpotent-classes {level=2}
List the similarity classes of nilpotent $3 \times 3$ matrices, with the invariant factors and the ranks of $N$ and $N^2$ for each. How many classes of nilpotent $5 \times 5$ matrices are there?
:::

::: exercise exr:canf-transpose {level=2}
Prove that each square matrix $A$ over a field is similar to its transpose $A^{\mathsf T}$, with @thm:canf-similarity. Compare your proof with @exr:rcf-transpose.
:::

::: exercise exr:canf-f2-classes {level=2}
List the similarity classes of $2 \times 2$ matrices over the field with $2$ elements, with one matrix in each class and the size of the class. Which of them are conjugacy classes of $\mathrm{GL}_2$? Compare with the conjugacy classes of the symmetric group $S_3$.
:::

::: exercise exr:canf-diagonalizable {level=2}
Decide which of these are diagonalizable over $\mathbb{Q}$, over $\mathbb{R}$ and over $\mathbb{C}$.

1. $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$.
2. $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
3. A matrix $A$ with $A^3 = A$.
4. The matrix of the cyclic permutation $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$ of $F^3$.

For part 3, what changes over the field with $2$ elements?
:::

::: exercise exr:canf-presentation-dimension {level=3}
This exercise proves the second inclusion of @thm:canf-presentation by counting dimensions.

1. Let $K = (xI - A)F[x]^n$. Show that the classes of the constant columns span $F[x]^n / K$ over $F$, so that its dimension is at most $n$.
2. Deduce that the onto map $F[x]^n / K \to V_A$ induced by $\varepsilon$ is an isomorphism.
3. Find the dimension of $F[x]^n / K$ a second way, from the Smith normal form of $xI - A$ and the degree of $\det(xI - A)$.
:::

::: exercise exr:canf-real-similar {level=3}
Prove part 2 of @prop:canf-field-extension for $F = \mathbb{R}$ and $E = \mathbb{C}$ without invariant factors. Let $AS = SB$ with $S = U + iV$ invertible and $U$, $V$ real. Show that $A(U + tV) = (U + tV)B$ for every real $t$. Then show that $\det(U + tV)$ is a polynomial in $t$ that is not $0$, and find a real $t$ with $U + tV$ invertible.
:::

::: exercise exr:canf-classes-three {level=3}
Let $F$ be a finite field with $q$ elements. Show that there are $q^3 + q^2 + q$ similarity classes of $3 \times 3$ matrices over $F$, and that $\mathrm{GL}_3(F)$ has $q^3 - q$ conjugacy classes. Check the first count against @exr:rcf-f2-classes.
:::

::: exercise exr:canf-commuting {level=3}
Let $A$ be an $n \times n$ matrix over $F$.

1. Show that an $n \times n$ matrix $S$ commutes with $A$ exactly when $v \mapsto Sv$ is a homomorphism of $F[x]$-modules $V_A \to V_A$.
2. Let $V_A$ be cyclic, $V_A \cong F[x]/(d)$. Show that each homomorphism $F[x]/(d) \to F[x]/(d)$ is the product by some class $\bar g$. Deduce that the matrices that commute with $A$ are the polynomials $g(A)$, and that they form a space of dimension $n$.
3. For general $A$ with the invariant factors $d_1, \dots, d_s$, show that the matrices that commute with $A$ form a space of dimension $\sum_{i, j} \deg \gcd(d_i, d_j)$. Use that $\operatorname{Hom}(F[x]/(a), F[x]/(b)) \cong F[x]/(\gcd(a, b))$, as for cyclic groups in @prop:modh-hom-cyclic.
:::

::: exercise exr:canf-weierstrass {level=4 source=weierstrass1868}
Weierstrass classified pairs of quadratic forms, that is pencils $xB - A$ of symmetric matrices, by the elementary divisors of $xB - A$ over $F[x]$ [@weierstrass1868]. Two pencils $xB - A$ and $xB' - A'$ of $n \times n$ matrices over $F$ are *strictly equivalent* if $P(xB - A)Q = xB' - A'$ for constant invertible matrices $P$ and $Q$.

1. Let $B$ and $B'$ be invertible. Show that $xB - A$ is strictly equivalent to $xI - B^{-1}A$.
2. Prove Weierstrass's theorem for such pencils: $xB - A$ and $xB' - A'$ are strictly equivalent exactly when they have the same Smith normal form over $F[x]$.
3. Find the name that the paper gives to the elementary divisors, and the condition on the determinant of the pencil that it needs in place of "$B$ is invertible".
:::

::: exercise exr:canf-frobenius {level=4 source=frobenius1879}
Frobenius read the invariant factors of $xI - A$ from the gcds of its minors [@frobenius1879]. The last of them gives the minimal polynomial. Let $\Delta_{n-1}$ be the monic gcd of the $(n - 1) \times (n - 1)$ minors of $xI - A$.

1. Show that $m_A = \chi_A / \Delta_{n-1}$, with @prop:snf-minors and @thm:canf-cayley-hamilton.
2. The entries of the adjugate $\operatorname{adj}(xI - A)$ are these minors, up to sign. So $\operatorname{adj}(xI - A) = \Delta_{n-1} C(x)$ for a matrix $C(x)$ over $F[x]$. Show that $(xI - A) C(x) = m_A(x) I$.
3. Check both parts for the matrix $A$ of @ex:canf-ranks.
:::

::: exercise exr:canf-compute {level=2 compute=true}
Use the package `examples/A4/canonical`.

1. Find the invariant factors and the rational canonical form of the matrix $A$ of @ex:canf-ranks, and of $A + A^{\mathsf T}$.
2. Build $J = J_3(1) \oplus J_2(1) \oplus J_1(-2)$, and hide it as $SJS^{-1}$ with a random invertible integer matrix $S$. Check that `Jordan` finds the blocks of $J$ again.
3. Take $10^4$ random $3 \times 3$ matrices with entries from $-2$ to $2$. Count how often $V_A$ is cyclic, that is how often $A$ has one invariant factor, and how often `Jordan` reports that $\chi_A$ splits over $\mathbb{Q}$.
:::

## Talk about it

- A2 gave three proofs: one for the rational form, one for the Jordan form and one for Cayley-Hamilton. This chapter gave one theorem and read the three off it. Discuss with a friend what each approach teaches that the other hides.
- The Jordan form needs the eigenvalues, and the rational form does not. Talk about which form you would compute in exact arithmetic, and which one in floating point, where a small change of $A$ can change the blocks.
- A small project: for $q = 2, 3, 5$, list all $2 \times 2$ matrices over the field with $q$ elements, sort them into classes by their invariant factors, and compare the class sizes with @prop:canf-classes-gl2.
