---
title: An identity of 2 × 2 matrices
---

Matrices do not commute, but the $2 \times 2$ matrices obey a law in three letters. We find it by a computation with the trace and the determinant.

## A computation

Take the two matrices of @fig:plyi-opening,
$$ a = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} , \qquad b = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
The products are
$$ ab = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix} , \qquad ba = \begin{pmatrix} 3 & 4 \\ 1 & 2 \end{pmatrix} , \qquad c = ab - ba = \begin{pmatrix} -1 & -3 \\ 3 & 1 \end{pmatrix} . $$
The matrix $c$ has trace $0$ and determinant $(-1) \cdot 1 - (-3) \cdot 3 = 8$. Its square is
$$ c^2 = \begin{pmatrix} 1 - 9 & 3 - 3 \\ -3 + 3 & -9 + 1 \end{pmatrix} = -8 I . $$
So $c^2$ is a scalar matrix, and it commutes with every $2 \times 2$ matrix. This is no accident.

## Every commutator has a scalar square

Let $C$ be a commutative ring and let
$$ c = \begin{pmatrix} p & q \\ r & s \end{pmatrix} \in M_2(C) . $$
Then
$$ c^2 = \begin{pmatrix} p^2 + qr & q(p + s) \\ r(p + s) & s^2 + qr \end{pmatrix} , $$
and
$$ (p + s) c = \begin{pmatrix} p^2 + ps & q(p + s) \\ r(p + s) & ps + s^2 \end{pmatrix} . $$
The difference is $(qr - ps) I$, so
$$ c^2 - \operatorname{Tr}(c) \, c + \det(c) \, I = 0 . $$ {#eq:plyi-two-by-two}
This is the theorem of Cayley and Hamilton for $n = 2$ (A6, @thm:talg-cayley-hamilton). For $a, b \in M_2(C)$ the traces of $ab$ and $ba$ agree, since both are $\sum_{i,j} a_{ij} b_{ji}$. So $c = ab - ba$ has trace $0$, and @eq:plyi-two-by-two gives $c^2 = -\det(c) \, I$. A scalar matrix commutes with every matrix, so
$$ (ab - ba)^2 e - e (ab - ba)^2 = 0 \qquad (a, b, e \in M_2(C)) . $$ {#eq:plyi-wagner}

The left side is a polynomial in three letters that do not commute, with integer coefficients. @eq:plyi-wagner says that its value is $0$ for every choice of three matrices. Such a polynomial is a polynomial identity of $M_2(C)$.

## Questions

Every commutative ring satisfies @eq:plyi-wagner too, since there $ab - ba = 0$. The polynomial of @eq:plyi-wagner has degree $5$. @sec:plyi-amitsur-levitzki finds an identity of $M_2(C)$ of degree $4$, and @sec:plyi-lower-bound shows that $M_2(k)$ has no identity of degree $3$ over a field $k$. The identity of @eq:plyi-wagner fails for $3 \times 3$ matrices (@chk:plyi-opening). So the size of a matrix ring governs the degrees of its identities.

This leads to three questions. Which algebras satisfy some polynomial identity? How does an identity restrict the structure of a ring? Does an identity force finite dimension when every element satisfies a polynomial equation over the field? The answers are Kaplansky's theorem in @sec:plyi-kaplansky and the theorems of Shirshov and Kurosh in @sec:plyi-shirshov and @sec:plyi-kurosh.

We write $E_{ij}$ for the matrix unit with $1$ at the place $(i, j)$ and $0$ elsewhere, as in A6. The rule $E_{ij} E_{lm} = \delta_{jl} E_{im}$ computes all their products.

::: check chk:plyi-opening

1. Compute $c = ab - ba$ and $c^2$ for $a = E_{12}$ and $b = E_{21}$ in $M_2(\mathbb{Q})$.
2. In $M_3(\mathbb{Q})$ take $a = E_{12}$, $b = E_{21}$ and $e = E_{13}$. Show that @eq:plyi-wagner fails.
3. Let $a \in M_2(C)$ have trace $0$. Show that $a^2$ is a scalar matrix.
:::
