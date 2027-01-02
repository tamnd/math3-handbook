---
title: A polynomial with scalar values
---

A commutator of $2 \times 2$ matrices need not be a scalar matrix, but its square always is. So a polynomial can take central values without being an identity.

In this chapter $k$ is a field, and an algebra is a $k$-algebra with a $1$. Every statement about rings is for such algebras unless it says otherwise. The letter $C$ always stands for a commutative ring with $1$. We write $[x, y] = xy - yx$, and $E_{ij}$ for the matrix unit with $1$ at the place $(i, j)$ and $0$ elsewhere.

## The square of a commutator

Let $x, y \in M_2(C)$. The matrices $xy$ and $yx$ have the same trace, so $c = [x, y]$ has trace $0$. The theorem of Cayley and Hamilton for $2 \times 2$ matrices, @eq:plyi-two-by-two, says that $c^2 - \operatorname{Tr}(c) \, c + \det(c) \, I = 0$. Its proof in @sec:plyi-opening uses only the ring operations of $C$. So it holds over every commutative ring, also in characteristic $2$. With $\operatorname{Tr}(c) = 0$ it gives
$$ [x, y]^2 = -\det([x, y]) \, I \qquad (x, y \in M_2(C)) . $$ {#eq:cpol-square}
So every value of the polynomial $[x, y]^2$ on $M_2(C)$ is a scalar matrix, and it commutes with every element of $M_2(C)$.

This polynomial is not an identity of $M_2(C)$ when $C \neq 0$. Take $x = E_{12}$ and $y = E_{21}$. Then
$$ [E_{12}, E_{21}] = E_{11} - E_{22} , \qquad (E_{11} - E_{22})^2 = E_{11} + E_{22} = I . $$
The value $I$ is not $0$. @fig:cpol-opening shows some values: those of $[x, y]^2$ lie on the line of scalar matrices, and those of $[x, y]$ need not.

The polynomial $[x, y]$ itself does not have central values. For $x = E_{11}$ and $y = E_{12}$ we get $[x, y] = E_{12}$, and $E_{12}$ does not commute with $E_{21}$. On $M_3(C)$ the polynomial $[x, y]^2$ has values that are not scalar (@chk:cpol-opening). So the square of a commutator is a special fact about $2 \times 2$ matrices.

## The constant term

The constant polynomial $1$ also has central values on every algebra, and it is not an identity. It tells us nothing. The same holds for $1 + s_{2n}$ on $M_n(k)$, since $s_{2n}$ is an identity of $M_n(k)$ by @thm:plyi-amitsur-levitzki. For this reason the definition in @sec:cpol-central asks for a polynomial with constant term $0$.

## Kaplansky's question

In a talk of 1956, Kaplansky asked twelve problems on rings. Problem 5 asked whether there is a polynomial that always takes values in the center of $M_n(K)$, for a field $K$, without being identically $0$ [@drenskykostadinov2026, Section 1]. This report is in a preprint of January 2026, revised in July 2026; it was not refereed on 2027-01-01. The same preprint says that Kaplansky later revised the problem. The new version asks for a homogeneous multilinear polynomial of positive degree, and this rules out $1 + s_{2n}$ [@drenskykostadinov2026, Section 1]. Formanek and Razmyslov answered the question in 1972 and 1973 [@drenskykostadinov2026, Section 1].

For $n = 2$ the polynomial $[x, y]^2$ answers the first version of the question. Replace $y$ by $y_1 + y_2$, put $u = [x, y_1]$ and $v = [x, y_2]$, and expand:
$$ [x, y_1 + y_2]^2 - u^2 - v^2 = uv + vu . $$ {#eq:cpol-linearized-square}
All three terms on the left are scalar matrices, so the right side has scalar values too. @exr:plyi-commutator-square proves that $uv + vu$ is scalar for any two commutators $u$ and $v$ of $M_2(C)$. It is linear in $y_1$ and in $y_2$. @sec:cpol-formanek builds a polynomial of this kind for every $n$, and @eq:cpol-linearized-square is its case $n = 2$, up to the sign.

## What the polynomials do

A polynomial with central values gives a way to find central elements in a ring that satisfies an identity. In a semiprime algebra with an identity, every nonzero ideal meets the center in a nonzero element (@thm:cpol-rowen). For a prime algebra $R$ with an identity, this lets us invert the nonzero central elements. The result is a central simple algebra over the field of fractions of the center (@thm:cpol-posner). The proof needs one more tool, the radical of a polynomial ring $R[t]$ (@thm:cpol-amitsur).

::: check chk:cpol-opening

1. Compute $[x, y]$ and $[x, y]^2$ for $x = E_{11}$ and $y = E_{12} + E_{21}$ in $M_2(\mathbb{Q})$.
2. In $M_3(\mathbb{Q})$ take $x = E_{12}$ and $y = E_{21}$. Show that $[x, y]^2$ is not a scalar matrix.
3. Let $C$ be the field $\mathbb{F}_2$ with two elements. Find $x, y \in M_2(C)$ with $[x, y] = I$.
:::
