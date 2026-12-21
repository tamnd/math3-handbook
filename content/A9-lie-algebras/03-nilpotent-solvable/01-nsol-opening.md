---
title: Brackets of triangular matrices
---

Throughout the chapter $k$ is a field, every Lie algebra is a Lie algebra over $k$ of finite dimension, and $V$ is a vector space over $k$ of finite dimension. Each section states when it needs more, such as $k = \mathbb{C}$. We write $E_{ij}$ for the matrix with entry $1$ in row $i$ and column $j$ and $0$ elsewhere. As in Chapter 1, $\mathfrak{b}_n$ is the Lie algebra of upper triangular $n \times n$ matrices and $\mathfrak{n}_n$ that of strictly upper triangular ones, so that $\dim \mathfrak{b}_n = n(n + 1)/2$ and $\dim \mathfrak{n}_n = n(n - 1)/2$.

Start with two matrices of $\mathfrak{b}_3$ over $\mathbb{Q}$:

$$
x = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 3 & 4 \\ 0 & 0 & 5 \end{pmatrix}, \qquad y = \begin{pmatrix} 2 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad [x, y] = xy - yx = \begin{pmatrix} 0 & -2 & -4 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.
$$

The products $xy$ and $yx$ are again upper triangular, and both have the diagonal $(2, 3, 5)$, the products of the diagonal entries of $x$ and $y$. So the diagonal cancels in the bracket. This holds for any two upper triangular matrices of any size: the diagonal entry $i$ of $xy$ is $x_{ii} y_{ii}$, and that of $yx$ is $y_{ii} x_{ii}$.

The matrix units tell the whole story. Since $E_{ij} E_{kl}$ is $E_{il}$ when $j = k$ and $0$ otherwise,

$$
[E_{ij}, E_{kl}] = \delta_{jk} E_{il} - \delta_{li} E_{kj},
$$

where $\delta_{jk}$ is $1$ for $j = k$ and $0$ otherwise. Call $j - i$ the level of $E_{ij}$, so that the diagonal has level $0$ and the strictly upper triangular units have level at least $1$. A product of units of levels $a$ and $b$ is $0$ or a unit of level $a + b$. For $a \ge 0$ let $N_a$ be the span of the units of level at least $a$. Then $N_a N_b \subseteq N_{a + b}$, and so $[N_a, N_b] \subseteq N_{a + b}$. Here $N_0 = \mathfrak{b}_n$ and $N_1 = \mathfrak{n}_n$.

::: example ex:nsol-b3-derived (The derived algebras of $\mathfrak{b}_3$)
Take $L = \mathfrak{b}_3$, of dimension $6$. By the rule above, $[L, L] \subseteq N_1 = \mathfrak{n}_3$. Equality holds, since $E_{12} = [E_{11}, E_{12}]$, $E_{23} = [E_{22}, E_{23}]$ and $E_{13} = [E_{12}, E_{23}]$. So $[L, L] = \mathfrak{n}_3$ has dimension $3$.

Next, $[\mathfrak{n}_3, \mathfrak{n}_3] \subseteq N_2$, the line of $E_{13}$, and it contains $E_{13} = [E_{12}, E_{23}]$. So it is the line $k E_{13}$, of dimension $1$. The bracket of $E_{13}$ with itself is $0$, so the next term is $0$. The dimensions are $6, 3, 1, 0$.
:::

In the example we took the bracket of the last term with itself. If we instead take the bracket with all of $L$ each time, the terms of $\mathfrak{b}_3$ stop at $\mathfrak{n}_3$: $[\mathfrak{b}_3, \mathfrak{n}_3]$ contains $E_{12}$, $E_{23}$ and $E_{13}$ as above, so it is $\mathfrak{n}_3$ again. For $\mathfrak{n}_n$ the second way also reaches $0$.

::: example ex:nsol-n4-lower (Brackets with $\mathfrak{n}_4$)
Take $L = \mathfrak{n}_4$, of dimension $6$, spanned by $E_{12}, E_{23}, E_{34}$ of level $1$, $E_{13}, E_{24}$ of level $2$ and $E_{14}$ of level $3$. First, $[L, L] \subseteq N_2$, and it contains $E_{13} = [E_{12}, E_{23}]$, $E_{24} = [E_{23}, E_{34}]$ and $E_{14} = [E_{12}, E_{24}]$. So $[L, L] = N_2$, of dimension $3$.

Next, $[L, N_2] \subseteq N_3 = k E_{14}$, and $E_{14} = [E_{12}, E_{24}]$ lies in it. So $[L, [L, L]] = k E_{14}$, of dimension $1$. Last, $[L, k E_{14}] \subseteq N_4 = 0$. The dimensions are $6, 3, 1, 0$.
:::

We can check one more bracket from $x$ and $y$ above. With $w = E_{12} + E_{23}$ in $\mathfrak{n}_3$,

$$
\bigl[[x, y], w\bigr] = [-2E_{12} - 4E_{13}, E_{12} + E_{23}] = -2E_{13},
$$

a multiple of $E_{13}$, as the rule of levels says. One more bracket with any element of $\mathfrak{b}_3$ gives a multiple of $E_{13}$ again, but one more bracket with an element of $\mathfrak{n}_3$ gives $0$.

So in triangular matrices, repeated brackets die out. The next two sections make this into two definitions. A Lie algebra is solvable when brackets of the last term with itself reach $0$, and nilpotent when brackets with the whole algebra reach $0$. So $\mathfrak{b}_3$ will be solvable but not nilpotent, and $\mathfrak{n}_4$ nilpotent. The question of the chapter goes the other way. Is every Lie algebra of nilpotent matrices strictly upper triangular in some basis? Is every solvable Lie algebra of matrices upper triangular in some basis? @sec:nsol-engel answers yes to the first question over every field. @sec:nsol-lie answers yes to the second over $\mathbb{C}$, and @sec:nsol-limits shows that the second answer is no in characteristic $p$ and over $\mathbb{R}$.

::: check chk:nsol-opening
1. Find $[E_{11} + E_{23}, E_{12} + E_{33}]$ in $\mathfrak{b}_3$, and check that its diagonal is $0$.
2. What is $[N_1, N_2]$ inside $\mathfrak{n}_4$? Give a basis.
3. Is the line $k E_{13}$ an ideal of $\mathfrak{b}_3$?
:::
