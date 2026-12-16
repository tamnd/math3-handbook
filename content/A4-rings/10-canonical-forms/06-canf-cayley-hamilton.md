---
title: Cayley-Hamilton and the minimal polynomial
---

The two polynomials of A2, Chapter 5, are read from the invariant factors. The characteristic polynomial is their product, and the minimal polynomial is the last one. The Cayley-Hamilton theorem follows at once.

::: theorem thm:canf-cayley-hamilton (Cayley-Hamilton from the invariant factors)
Let $A$ be an $n \times n$ matrix over a field $F$, with the invariant factors $d_1 \mid \dots \mid d_s$. Then

1. $\chi_A = d_1 d_2 \cdots d_s$;
2. $m_A = d_s$;
3. $\chi_A(A) = 0$.
:::

::: proof
1. Let $P(xI - A)Q = \operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ with $P$ and $Q$ invertible over $F[x]$. The determinants of $P$ and $Q$ are units of $F[x]$, that is nonzero constants. So $\chi_A = \det(xI - A)$ is a nonzero constant times $d_1 \cdots d_s$. Both polynomials are monic, so the constant is $1$.

2. By @prop:canf-annihilator-minpoly, $\operatorname{Ann}(V_A) = (m_A)$. By @thm:canf-rational, $V_A$ is a torsion module with the invariant factors $d_1, \dots, d_s$, so $\operatorname{Ann}(V_A) = (d_s)$ by @prop:snf-annihilator. Two monic generators of one ideal are equal, so $m_A = d_s$.

3. By parts 1 and 2, $m_A$ divides $\chi_A$. Since $m_A(A) = 0$, also $\chi_A(A) = 0$.
:::

This is the Cayley-Hamilton theorem of A2 (@thm:minp-cayley-hamilton). The proof uses no determinant of a matrix of matrices, and no triangular form. It uses the structure theorem, and the fact that $\det(xI - A)$ is the product of the diagonal of the Smith normal form. @prop:snf-annihilator also gives an element with the annihilator $(d_s)$, so some vector $v$ has $m_{A,v} = m_A$. This is the vector of @exr:rcf-max-vector.

The invariant factors give more than the two polynomials. Each $d_i$ divides $d_s$, and $d_1$ is not a unit.

::: corollary cor:canf-char-min (The characteristic and the minimal polynomial)
Let $A$ be an $n \times n$ matrix over $F$, with $s$ invariant factors. Then
$$ m_A \mid \chi_A \mid m_A^{\,s}, \qquad s \leq n . $$
So $\chi_A$ and $m_A$ have the same irreducible factors, and $\chi_A = m_A$ exactly when $s = 1$, that is when $V_A$ is cyclic.
:::

::: proof
$m_A = d_s$ is one factor of $\chi_A = d_1 \cdots d_s$. Each $d_i$ divides $d_s$, so the product divides $d_s^{\,s}$. Each $d_i$ has degree at least $1$ and the degrees add up to $n$, so $s \leq n$. An irreducible factor of $\chi_A$ divides $m_A^{\,s}$, so it divides $m_A$. Finally $\chi_A = m_A$ exactly when $d_1 \cdots d_{s-1} = 1$, that is when $s = 1$. By @thm:canf-rational, $s = 1$ means $V_A \cong F[x]/(d_1)$, a cyclic module.
:::

The last part is the cyclic test of A2 (@cor:rcf-cyclic-test). The elementary divisors of $A$ also show when $A$ is diagonalizable.

::: proposition prop:canf-diagonalizable (Diagonalizable matrices)
An $n \times n$ matrix $A$ over $F$ is diagonalizable over $F$ exactly when $m_A$ is a product of distinct factors $x - \lambda$ with $\lambda \in F$.
:::

::: proof
Let $A$ be similar to $\operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Then $V_A \cong \bigoplus_i F[x]/(x - \lambda_i)$, so the elementary divisors of $A$ are the $x - \lambda_i$ (@thm:snf-uniqueness). The exponent of $x - \lambda$ in $d_s$ is the largest exponent among the elementary divisors that are powers of $x - \lambda$, by @thm:snf-elementary, part 2. So each exponent in $m_A = d_s$ is $1$.

Conversely, let $m_A = (x - \lambda_1) \cdots (x - \lambda_k)$ with distinct $\lambda_j$. Each elementary divisor is a power of an irreducible factor of some $d_i$, and $d_i \mid m_A$. So each elementary divisor is some $x - \lambda_j$ to the power $1$. By @thm:snf-elementary, $V_A$ is a direct sum of modules $F[x]/(x - \lambda_j)$, each of dimension $1$ with $x$ acting as $\lambda_j$. A basis vector from each summand gives a basis of eigenvectors.
:::

This is @thm:minp-diagonalizable of A2, now one more reading of the elementary divisors. In the language of the Jordan form, $A$ is diagonalizable exactly when $\chi_A$ splits and each Jordan block has size $1$.

::: example ex:canf-cayley-hamilton (Reading the polynomials)
1. The matrix $B$ of @ex:canf-rational has the invariant factors $x - 1$ and $(x - 1)(x^2 + 1)$. So $\chi_B = (x - 1)^2 (x^2 + 1)$ and $m_B = (x - 1)(x^2 + 1)$. Over $\mathbb{Q}$ and $\mathbb{R}$, $m_B$ has the irreducible factor $x^2 + 1$, so $B$ is not diagonalizable. Over $\mathbb{C}$, $m_B = (x - 1)(x - i)(x + i)$ has distinct roots, so $B$ is diagonalizable there.
2. The matrix $A$ of @ex:canf-module has the single invariant factor $(x - 1)^2(x - 2)$. So $\chi_A = m_A$, and $V_A$ is cyclic, as $e_3$ showed. The factor $(x - 1)^2$ makes $A$ not diagonalizable over any field.
3. The matrix of @ex:canf-ranks has $s = 2$ and $\chi = (x - 2)^3(x + 1)$, which divides $m^2 = (x - 2)^4(x + 1)^2$.
:::

::: check chk:canf-cayley-hamilton
1. A $6 \times 6$ matrix has $m_A = (x - 1)^2$. List the possible lists of invariant factors.
2. Can a $3 \times 3$ matrix have $\chi_A = x^3$ and $m_A = x^3 - x$?
3. Show with @prop:canf-diagonalizable that a matrix with $A^2 = A$ is diagonalizable.
:::
