---
title: The Smith normal form by hand
---

## The tools

Let $R$ be a principal ideal domain. By @thm:snf-smith every $n \times k$ matrix $A$ over $R$ is equivalent to a matrix $D = PAQ$ in Smith normal form, with $P$ and $Q$ invertible, and @alg:snf-smith finds $D$, $P$ and $Q$ when $R$ is $\mathbb{Z}$ or $F[x]$. The diagonal entries $d_1 \mid d_2 \mid \dots$ of $D$ give the module that $A$ presents:
$$ R^n / AR^k \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} , $$ {#eq:pidm-presented}
where $r$ is the rank of $D$. A summand $R/(d_i)$ with $d_i$ a unit is $0$.

This section runs the algorithm by hand on five matrices. We use the elementary operations of A4, which give a matrix equivalent to the first in the sense of @def:snf-equivalent: swap two rows or two columns, add a multiple of one row (or column) to another, and multiply a row or a column by a unit. We write $R_i$ for row $i$ and $C_j$ for column $j$, so that $R_2 - 4R_1$ means "subtract $4$ times row $1$ from row $2$". The product of the row moves, applied to $I_n$ in the same order, is $P$, and the product of the column moves, applied to $I_k$, is $Q$. Keep the two lists apart, since row moves and column moves act on different sides.

To check a result, use @prop:snf-minors. Let $\Delta_j(A)$ be a gcd of the $j \times j$ minors of $A$. Then $d_1 d_2 \cdots d_j \sim \Delta_j(A)$, so $d_1 \sim \Delta_1$ and $d_j \sim \Delta_j / \Delta_{j-1}$ while $\Delta_{j-1} \neq 0$. @fig:pidm-opening shows the first run.

::: figure fig:pidm-opening {fig=a6-pidm-opening width=0.95}
The six moves that take $\operatorname{diag}(2, 4, 6)$ to its Smith normal form $\operatorname{diag}(2, 2, 12)$. Each arrow is labelled by its move: a move on rows multiplies on the left, a move on columns on the right. The gcd of the $2 \times 2$ minors is $4$ before and after, and the determinant changes only in sign.
:::

## Three integer matrices

::: example ex:pidm-diag-246 (A diagonal matrix that is not in Smith form)
The matrix $A = \operatorname{diag}(2, 4, 6)$ is diagonal, but $4 \nmid 6$. Its moves are $C_2 + C_3$, then $R_3 - R_2$, a swap of $R_2$ and $R_3$, then $R_3 - 2R_2$, $C_3 - 3C_2$, and the sign change $-R_3$:
$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 6 & 6 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 6 \\ 0 & 4 & 0 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 6 \\ 0 & 0 & -12 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 12 \end{pmatrix} . $$
The row moves and the column moves give
$$ P = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 1 \\ 0 & -3 & 2 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & -3 \\ 0 & 1 & -2 \end{pmatrix}, \qquad PAQ = \operatorname{diag}(2, 2, 12) . $$
The minors agree: $\Delta_1 = 2$, the $2 \times 2$ minors are $8$, $12$ and $24$ with gcd $4 = 2 \cdot 2$, and $\Delta_3 = 48 = 2 \cdot 2 \cdot 12$. So $\mathbb{Z}/2 \oplus \mathbb{Z}/4 \oplus \mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/12$.
:::

The move $C_2 + C_3$ brings $4$ and $6$ into one column, so that Euclid's algorithm can work on them. A diagonal matrix such as $\operatorname{diag}(2, 3)$, whose entries cannot be put in a chain of divisors by swaps and sign changes, always needs such a move, since no other nonzero entry shares a row or a column with a diagonal entry.

::: example ex:pidm-unimodular-block (A matrix with a unit entry)
Let $A = \begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{pmatrix}$. The entry $1$ in the corner clears its row and its column: $R_2 - 4R_1$, $R_3 - 7R_1$, $C_2 - 2C_1$, $C_3 - 3C_1$. What remains is the block $\begin{pmatrix} -3 & -6 \\ -6 & -11 \end{pmatrix}$, and $R_3 - 2R_2$ turns its second row into $(0, 1)$. Swap $R_2$ and $R_3$, swap $C_2$ and $C_3$, clear with $R_3 + 6R_2$, and change the sign of $R_3$:
$$ \begin{pmatrix} 1 & 0 & 0 \\ 0 & -3 & -6 \\ 0 & 0 & 1 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -6 & -3 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 3 \end{pmatrix} , $$
$$ P = \begin{pmatrix} 1 & 0 & 0 \\ 1 & -2 & 1 \\ -2 & 11 & -6 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & -3 & -2 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$
Here $\det A = -3$, and $\Delta_2 = 1$, since the minors $1 \cdot 5 - 2 \cdot 4 = -3$ and $5 \cdot 10 - 6 \cdot 8 = 2$ are coprime. So $\mathbb{Z}^3 / A\mathbb{Z}^3 \cong \mathbb{Z}/3$, a cyclic group.
:::

::: example ex:pidm-circulant (A circulant)
Let $A = \begin{pmatrix} 4 & 6 & 2 \\ 2 & 4 & 6 \\ 6 & 2 & 4 \end{pmatrix}$, whose rows are the cyclic shifts of one row. The least entry is $2$. Swap $C_1$ and $C_3$ to bring a $2$ to the corner, clear with $R_2 - 3R_1$, $R_3 - 2R_1$, $C_2 - 3C_1$, $C_3 - 2C_1$, and work on the block that remains:
$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & -14 & -10 \\ 0 & -10 & -2 \end{pmatrix} \xrightarrow{\text{swap } R_2, R_3;\ C_2, C_3} \begin{pmatrix} 2 & 0 & 0 \\ 0 & -2 & -10 \\ 0 & -10 & -14 \end{pmatrix} \xrightarrow{R_3 - 5R_2,\ C_3 - 5C_2,\ -R_2} \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 36 \end{pmatrix} , $$
$$ P = \begin{pmatrix} 1 & 0 & 0 \\ 2 & 0 & -1 \\ 7 & 1 & -5 \end{pmatrix}, \qquad Q = \begin{pmatrix} 0 & 1 & -5 \\ 0 & 0 & 1 \\ 1 & -2 & 7 \end{pmatrix} . $$
Every entry is even, so $\Delta_1 = 2$. The $2 \times 2$ minors take the values $\pm 4$, $\pm 20$ and $\pm 28$, with gcd $4$, and $\det A = 144$. So $d_1 = 2$, $d_2 = 4/2 = 2$, $d_3 = 144/4 = 36$, and $\mathbb{Z}^3 / A\mathbb{Z}^3 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/36$.
:::

The order of the moves is not fixed, so $P$ and $Q$ are not unique. Another run on the circulant gives other matrices, but the same $D$, by @prop:snf-minors.

## Two polynomial matrices

Over $F[x]$ the size of an entry is its degree, and the units are the nonzero constants.

::: example ex:pidm-poly-crt (Two coprime factors)
Let $A = \begin{pmatrix} x & 0 \\ 0 & x - 1 \end{pmatrix}$ over $\mathbb{Q}[x]$. The move $C_1 + C_2$ followed by $R_1 - R_2$ makes a unit appear, since $x - (x - 1) = 1$:
$$ \begin{pmatrix} x & 0 \\ x - 1 & x - 1 \end{pmatrix} \to \begin{pmatrix} 1 & 1 - x \\ x - 1 & x - 1 \end{pmatrix} \to \begin{pmatrix} 1 & 1 - x \\ 0 & x(x - 1) \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ 0 & x(x - 1) \end{pmatrix} , $$
with the moves $R_2 - (x - 1)R_1$ and $C_2 + (x - 1)C_1$ at the end. So $\mathbb{Q}[x]/(x) \oplus \mathbb{Q}[x]/(x - 1) \cong \mathbb{Q}[x]/(x(x - 1))$. This is the Chinese remainder theorem for the coprime polynomials $x$ and $x - 1$, found by moves.
:::

::: example ex:pidm-poly-two (A common factor)
Let $A = \begin{pmatrix} x^2 & x \\ x & x^2 \end{pmatrix}$ over $\mathbb{Q}[x]$. The entry of least degree is $x$. Swap $C_1$ and $C_2$, then clear with $R_2 - xR_1$ and $C_2 - xC_1$, and change the sign of $R_2$:
$$ \begin{pmatrix} x & x^2 \\ x^2 & x \end{pmatrix} \to \begin{pmatrix} x & x^2 \\ 0 & x - x^3 \end{pmatrix} \to \begin{pmatrix} x & 0 \\ 0 & x^3 - x \end{pmatrix} . $$
Check: $\Delta_1 = x$ and $\Delta_2 = \det A = x^4 - x^2$, so $d_2 = x^3 - x = x(x - 1)(x + 1)$.
:::

::: check chk:pidm-by-hand
1. Find the Smith normal form of $\operatorname{diag}(4, 6)$ and the matrices $P$ and $Q$.
2. Use minors to find the Smith normal form of $\begin{pmatrix} 2 & 4 & 4 \\ 2 & 6 & 8 \end{pmatrix}$.
3. Find the Smith normal form of $\begin{pmatrix} x - 1 & 0 \\ 0 & (x - 1)^2 \end{pmatrix}$ over $\mathbb{Q}[x]$. Is it already in Smith form?
:::
