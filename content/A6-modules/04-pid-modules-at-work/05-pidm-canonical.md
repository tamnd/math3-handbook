---
title: Rational and Jordan forms by hand
---

## The recipe

Let $A$ be an $n \times n$ matrix over a field $F$. By @thm:canf-presentation the matrix $xI - A$ presents the $F[x]$-module $V_A$, in which $x$ acts as $A$. So the Smith normal form of $xI - A$ over $F[x]$ gives everything:

1. its monic diagonal entries of degree at least $1$ are the invariant factors $d_1 \mid \dots \mid d_s$, and $A$ is similar to $C(d_1) \oplus \dots \oplus C(d_s)$ (@thm:canf-rational);
2. the prime powers $(x - \lambda)^e$ in the factorizations of the $d_i$ are the elementary divisors, and when they are all of this form, $A$ is similar to the sum of the Jordan blocks $J_e(\lambda)$ (@thm:canf-jordan);
3. two matrices are similar exactly when their matrices $xI - A$ and $xI - B$ have the same Smith normal form (@thm:canf-similarity).

The product $d_1 \cdots d_s$ is the characteristic polynomial $\chi_A$, and $d_s$ is the minimal polynomial. As a check on the Jordan form, the number of blocks $J_e(\lambda)$ with $e \geq k$ is $\operatorname{rank}(A - \lambda I)^{k-1} - \operatorname{rank}(A - \lambda I)^k$ (@prop:canf-block-count). @fig:pidm-jordan shows the passage from the diagonal to the blocks.

::: figure fig:pidm-jordan {fig=a6-pidm-jordan width=0.95}
From the Smith normal form of $xI - C$ to the Jordan form of $C$. Left: the diagonal $1, 1, x - 1, (x - 1)^2(x + 1)$. Middle: the elementary divisors $x - 1$, $(x - 1)^2$ and $x + 1$, sorted by eigenvalue. Right: the Jordan form $J_1(1) \oplus J_2(1) \oplus J_1(-1)$, with one block for each elementary divisor.
:::

## A matrix of size three

::: example ex:pidm-canonical-three (One eigenvalue, two blocks)
Let
$$ B = \begin{pmatrix} 3 & 1 & -1 \\ 0 & 2 & 0 \\ 1 & 1 & 1 \end{pmatrix}, \qquad xI - B = \begin{pmatrix} x - 3 & -1 & 1 \\ 0 & x - 2 & 0 \\ -1 & -1 & x - 1 \end{pmatrix} . $$
The entry $-1$ in place $(1, 2)$ is a unit. Swap $C_1$ and $C_2$ to bring it to the corner, then clear its column with $R_2 + (x - 2)R_1$ and $R_3 - R_1$, and its row with $C_2 + (x - 3)C_1$ and $C_3 + C_1$:
$$ \begin{pmatrix} -1 & x - 3 & 1 \\ x - 2 & 0 & 0 \\ -1 & -1 & x - 1 \end{pmatrix} \to \begin{pmatrix} -1 & 0 & 0 \\ 0 & (x - 2)(x - 3) & x - 2 \\ 0 & -(x - 2) & x - 2 \end{pmatrix} . $$
The block that remains is $(x - 2)M$ with $M = \begin{pmatrix} x - 3 & 1 \\ -1 & 1 \end{pmatrix}$. The matrix $M$ has the unit entry $1$, and $\det M = (x - 3) + 1 = x - 2$, so its Smith normal form is $\operatorname{diag}(1, x - 2)$, and moves on $M$ are moves on $(x - 2)M$. With the sign change of $R_1$, the Smith normal form of $xI - B$ is
$$ \operatorname{diag}\bigl(1, \ x - 2, \ (x - 2)^2\bigr) . $$
So $B$ has the invariant factors $x - 2$ and $(x - 2)^2$, with $\chi_B = (x - 2)^3$ and $m_B = (x - 2)^2$. Its rational form is $C(x - 2) \oplus C(x^2 - 4x + 4)$ and its Jordan form is $J_1(2) \oplus J_2(2)$. The check: $B - 2I = \begin{pmatrix} 1 & 1 & -1 \\ 0 & 0 & 0 \\ 1 & 1 & -1 \end{pmatrix}$ has rank $1$, so there are $3 - 1 = 2$ blocks, and $(B - 2I)^2 = 0$.
:::

## Two matrices of size four

::: example ex:pidm-canonical-four (Same characteristic polynomial, not similar)
Let
$$ C = \begin{pmatrix} 0 & 1 & 0 & 0 \\ -1 & 2 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 3 & -1 & 2 & -1 \end{pmatrix}, \qquad D = \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & -1 & 2 & 0 \\ 3 & -1 & 2 & -1 \end{pmatrix} . $$
Both have $\chi = (x - 1)^3(x + 1)$. The last column of each is $-e_4$, so $\chi$ is $x + 1$ times the characteristic polynomial of the upper left $3 \times 3$ block, and both blocks have the characteristic polynomial $(x - 1)^3$.

For $C$, swap $C_1$ and $C_2$ of $xI - C$ to bring the entry $-1$ to the corner, and clear with $R_2 + (x - 2)R_1$, $R_4 + R_1$ and $C_2 + xC_1$. Row $2$ becomes $(0, (x - 1)^2, 0, 0)$, since $1 + x(x - 2) = (x - 1)^2$. The $3 \times 3$ block that remains is
$$ \begin{pmatrix} (x - 1)^2 & 0 & 0 \\ 0 & x - 1 & 0 \\ x - 3 & -2 & x + 1 \end{pmatrix} . $$
Its entry $-2$ is a unit of $\mathbb{Q}[x]$. Clearing its column and its row with the multipliers $\tfrac{x - 1}{2}$, $\tfrac{x - 3}{2}$ and $\tfrac{x + 1}{2}$ leaves the unit $-2$ and the $2 \times 2$ block
$$ (x - 1) \begin{pmatrix} x - 1 & 0 \\ \tfrac{x - 3}{2} & \tfrac{x + 1}{2} \end{pmatrix} . $$
In the inner matrix, subtracting column $2$ from column $1$ makes the entry $(2, 1)$ equal to $-2$, a unit, and its determinant is $\tfrac{1}{2}(x - 1)(x + 1)$. So its Smith normal form is $\operatorname{diag}(1, (x - 1)(x + 1))$, and the Smith normal form of $xI - C$ is
$$ \operatorname{diag}\bigl(1, \ 1, \ x - 1, \ (x - 1)^2(x + 1)\bigr) . $$
The elementary divisors are $x - 1$, $(x - 1)^2$ and $x + 1$, so $C$ is similar to $J_1(1) \oplus J_2(1) \oplus J_1(-1)$, as in @fig:pidm-jordan. The check: $C - I$ has rank $2$, so the eigenvalue $1$ has $4 - 2 = 2$ blocks.

For $D$ we use minors. The $3 \times 3$ minor of $xI - D$ on the rows $1, 2, 3$ and the columns $1, 2, 3$ is $(x - 1)^3$, and the minor on the rows $1, 2, 4$ and the columns $2, 3, 4$ is $x + 1$:
$$ \det \begin{pmatrix} x & -1 & 0 \\ 0 & x - 1 & -1 \\ -1 & 1 & x - 2 \end{pmatrix} = (x - 1)^3, \qquad \det \begin{pmatrix} -1 & 0 & 0 \\ x - 1 & -1 & 0 \\ 1 & -2 & x + 1 \end{pmatrix} = x + 1 . $$
These are coprime, so $\Delta_3 = 1$, and the Smith normal form is $\operatorname{diag}(1, 1, 1, (x - 1)^3(x + 1))$. So $D$ has one invariant factor, $V_D$ is cyclic, and $D$ is similar to $J_3(1) \oplus J_1(-1)$. The check: $D - I$ has rank $3$, so the eigenvalue $1$ has one block.

By @thm:canf-similarity, $C$ and $D$ are not similar, although they have the same characteristic polynomial. They do not even have the same minimal polynomial: $m_C = (x - 1)^2(x + 1)$ and $m_D = (x - 1)^3(x + 1)$.
:::

The two examples show the two ways to work. Moves give $P$ and $Q$, which we did not record here, but they need care with the units. Minors give the diagonal fast when one minor is a unit or when two are coprime, but there are $\binom{n}{k}^2$ minors of size $k$. The tests of `examples/A6/pidwork` compute the invariant factors of $B$, $C$ and $D$ with `examples/A4/canonical`, compare them with these results, and check that $C$ and $D$ are not similar.

::: check chk:pidm-canonical
1. Find the Smith normal form of $xI - J_2(5)$ and of $xI - 5I_2$, and conclude that the two matrices are not similar.
2. A $3 \times 3$ matrix has the invariant factors $x$ and $x^2$. Give its rational form and its Jordan form.
3. Can a $3 \times 3$ matrix have the invariant factors $x - 1$ and $(x - 2)^2$?
:::
