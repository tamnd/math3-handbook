---
title: Exercises
---

::: exercise exr:minp-divide {level=1}
1. Divide $x^5 - 3x^3 + x + 2$ by $x^2 - 1$ over $\mathbb{Q}$.
2. Find $\gcd(x^4 + x^3 + 2x^2 + x + 1, \; x^3 - 1)$ over $\mathbb{Q}$ by Euclid's algorithm, and polynomials $s$ and $t$ with $s a + t b = \gcd(a, b)$.
3. Divide $x^3 + x + 1$ by $x + 1$ over $\mathbb{F}_2$.
:::

::: exercise exr:minp-small-matrices {level=1}
Find the minimal polynomial of each matrix, and compare it with the characteristic polynomial.
$$ \begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix}, \quad \begin{bmatrix} 3 & 1 \\ 0 & 3 \end{bmatrix}, \quad \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}. $$
:::

::: exercise exr:minp-inverse {level=1}
Let $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{bmatrix}$. Find $\chi_A$, and use the Cayley-Hamilton theorem to write $A^{-1}$ as a polynomial in $A$. Compute $A^{-1}$ in this way and check it.
:::

::: exercise exr:minp-irreducible {level=1}
1. Which of $x^2 + 1$, $x^2 + x + 1$, $x^3 + x + 1$ and $x^4 + 1$ are irreducible over $\mathbb{F}_2$?
2. Show that each real polynomial of degree $2$ with no real root is irreducible over $\mathbb{R}$, and that each real polynomial of degree at least $3$ is not. Use the complex roots, which come in conjugate pairs.
:::

::: exercise exr:minp-special {level=2}
1. Let $P$ be a projection with $P \neq 0$ and $P \neq I$. Show that $m_P = x^2 - x$.
2. Let $N$ be nilpotent on a space of dimension $n$, with $N^{n-1} \neq 0$. Show that $m_N = x^n$.
3. Let $C$ be the companion matrix of the monic polynomial $p = x^n + a_{n-1} x^{n-1} + \dots + a_0$: the $n \times n$ matrix with ones directly below the diagonal, last column $(-a_0, -a_1, \dots, -a_{n-1})$, and zeros elsewhere. Show that $C^k e_1 = e_{k+1}$ for $k < n$, and that $m_{C, e_1} = p$. Conclude that $m_C = \chi_C = p$.
:::

::: exercise exr:minp-power {level=2}
Let $A = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix}$. Find $A^{100}$ and $B^{100}$ by dividing $x^{100}$ by the minimal polynomial.
:::

::: exercise exr:minp-invertible {level=2}
Show that $T$ is invertible exactly when the constant term of $m_T$ is not $0$, and that then $T^{-1}$ is a polynomial in $T$ of degree less than $\deg m_T$. Show that an operator that commutes with $T$ commutes with $T^{-1}$.
:::

::: exercise exr:minp-same-factors {level=2}
1. Show that similar matrices have the same minimal polynomial.
2. Find two $4 \times 4$ nilpotent matrices with the same minimal polynomial $x^2$ and the same characteristic polynomial $x^4$ that are not similar.
3. Show that each irreducible factor of $\chi_T$ divides $m_T$. For $F = \mathbb{C}$ this follows from the roots. In general, induct on $\dim V$: take the invariant subspace $W$ spanned by a Krylov sequence, and use part 3 of @exr:minp-special with the block triangular form of Chapter 4.
:::

::: exercise exr:minp-krylov-compute {level=2 compute=true}
Let $A = \begin{bmatrix} 1 & 1 & 0 & 0 \\ -1 & 3 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 1 & 0 & 0 & 2 \end{bmatrix}$.

1. Use @alg:minp-krylov, or the function `MinPoly` of `examples/A2/minpoly`, to find $m_A$. Compare it with `CharPoly`.
2. Find $m_{A, v}$ for $v = e_1$, $e_3$ and $e_4$, and check that their least common multiple is $m_A$.
3. Is $A$ diagonalizable? Use @prop:minp-squarefree.
:::

::: exercise exr:minp-lean {level=2 lean=true}
In Lean with Mathlib, the Cayley-Hamilton theorem for a square matrix $M$ over a commutative ring is `Matrix.aeval_self_charpoly M`, which says that `aeval M M.charpoly = 0`. Use it to show that each $2 \times 2$ matrix $A$ over $\mathbb{Q}$ satisfies $A^2 - (\operatorname{tr} A) A + (\det A) I = 0$. The lemma `Matrix.charpoly_fin_two` gives the characteristic polynomial of a $2 \times 2$ matrix.
:::

::: lean exr:minp-lean
:::

::: exercise exr:minp-derivative {level=2}
1. Find the minimal polynomial of the derivative $D$ on $\mathcal{P}_n$ over $\mathbb{R}$, and of the map $p(x) \mapsto p(x + 1)$ on $\mathcal{P}_n$.
2. Over $\mathbb{F}_p$, find the minimal polynomial of $D$ on $\mathcal{P}_n$ for $n \geq p$. Note that $D x^p = 0$.
:::

::: exercise exr:minp-primary-proof {level=3}
Let $T$ act on $V$ with $m_T = fg$, where $f$ and $g$ are coprime and monic. Give a proof that does not use @thm:minp-primary-decomposition of these facts: $V = \ker f(T) \oplus \ker g(T)$, $\ker f(T) = \operatorname{im} g(T)$, and the minimal polynomial of $T$ on $\ker f(T)$ is $f$.
:::

::: exercise exr:minp-block-lcm {level=3}
Let $A = \begin{bmatrix} B & 0 \\ 0 & C \end{bmatrix}$ with square blocks $B$ and $C$. Show that $m_A$ is the least common multiple of $m_B$ and $m_C$. For a block triangular $A = \begin{bmatrix} B & X \\ 0 & C \end{bmatrix}$, show that $m_A$ divides $m_B m_C$, and give an example where it is not the least common multiple.
:::

::: exercise exr:minp-roots-of-unity {level=3}
1. Let $A$ be a complex matrix with $A^k = I$ for some $k \geq 1$. Show that $A$ is diagonalizable, and that its eigenvalues are $k$-th roots of unity.
2. Find a real $2 \times 2$ matrix with $A^3 = I$ that is not diagonalizable over $\mathbb{R}$.
3. Find a matrix over $\mathbb{F}_3$ with $A^3 = I$ that is not diagonalizable over any field that contains $\mathbb{F}_3$.
:::

::: exercise exr:minp-field-extension {level=3}
Let $A$ be a matrix with rational entries. Show that its minimal polynomial over $\mathbb{Q}$ is its minimal polynomial over $\mathbb{C}$. Use the Krylov sequence, or the linear system that the coefficients of $m_A$ solve.
:::

::: exercise exr:minp-semisimple-real {level=3}
1. Show that a real square matrix is semisimple exactly when it is diagonalizable over $\mathbb{C}$.
2. Show that a semisimple operator over $\mathbb{R}$ has an invariant complement for each invariant subspace. Start with the case where $m_T$ is irreducible.
:::

::: exercise exr:minp-ch-ring {level=4 source=lang2002}
Let $R$ be a commutative ring and $A$ an $n \times n$ matrix over $R$. Prove that $\chi_A(A) = 0$, where $\chi_A = \det(xI - A)$ is computed in $R[x]$. Check that the proof of @thm:minp-cayley-hamilton uses only the rules of a commutative ring, and apply it to integer matrices and to matrices of polynomials.
:::

::: exercise exr:minp-nilpotent-count {level=4 source=fine1958}
Let $q$ be a prime and $\mathbb{F}_q$ the field with $q$ elements. Fine and Herstein proved that the number of nilpotent $n \times n$ matrices over $\mathbb{F}_q$ is $q^{n^2 - n}$.

1. Check the formula for $n = 2$ by listing the nilpotent $2 \times 2$ matrices over $\mathbb{F}_2$, and for $n = 2$ and any $q$ by counting the matrices with trace and determinant $0$.
2. Explain why the probability that a random $n \times n$ matrix over $\mathbb{F}_q$ is nilpotent is $q^{-n}$. A program checks $n = 3$ over $\mathbb{F}_2$ in less than a second, and finds $64$ such matrices.
:::
