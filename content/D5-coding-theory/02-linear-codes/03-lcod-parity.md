---
title: Parity check matrices
---

The receiver asks: is this word a codeword? The Hamming code of A1 answers it with three equations.

::: definition def:lcod-parity-check (Parity check matrix)
A **parity check matrix** of an $[n, k]_q$ code $C$ with $k < n$ is an $(n - k) \times n$ matrix $H$ over $\mathbb{F}_q$ of rank $n - k$ with
$$ C = \{ x \in \mathbb{F}_q^n : H x^{\mathsf T} = 0 \} . $$ {#eq:lcod-check}
:::

::: lean def:lcod-parity-check
:::

Each row of $H$ is one linear equation, a parity check, that all codewords satisfy. Let $H$ be an $r \times n$ matrix of rank $r$ over $\mathbb{F}_q$. Its [[null-space|null space]] is a subspace, by the proof of @thm:null-space-subspace, which works over every field. The map $x \mapsto H x^{\mathsf T}$ has the image $\mathbb{F}_q^r$, so by @thm:rank-nullity-maps the null space has the dimension $k = n - r$. So every such $H$ is a parity check matrix of an $[n, n - r]_q$ code. We must still show that every code has one.

## From a generator matrix to a check matrix

::: proposition prop:lcod-parity-from-generator (Check matrix from the systematic form)
Let $C$ be an $[n, k]_q$ code with $1 \le k < n$ and the generator matrix $G = [\, I_k \mid A \,]$. Then
$$ H = [\, -A^{\mathsf T} \mid I_{n-k} \,] $$ {#eq:lcod-check-systematic}
is a parity check matrix of $C$. Every $[n, k]_q$ code with $k < n$ has a parity check matrix.
:::

::: proof
The last $n - k$ columns of $H$ form an identity matrix, so $H$ has rank $n - k$. By the count above, its null space $N$ has dimension $k$. Next, $H G^{\mathsf T} = -A^{\mathsf T} I_k + I_{n-k} A^{\mathsf T} = 0$, so each row of $G$ lies in $N$, and $C \subseteq N$. Both spaces have dimension $k$, so $C = N$.

For a general code with $k \ge 1$, permute the positions to reach the form $[\, I_k \mid A \,]$ (@thm:lcod-systematic), take $H$ as above, and apply the inverse permutation to the columns of $H$. For $k = 0$ take $H = I_n$.
:::

::: lean prop:lcod-parity-from-generator
:::

::: example ex:lcod-check-examples (Three check matrices)
1. In @ex:lcod-systematic the matrix $A$ has the rows 101, 110, 111 and 011. The sign has no effect in $\mathbb{F}_2$, so the columns of $H = [\, A^{\mathsf T} \mid I_3 \,]$ are these four words and 100, 010, 001: the seven nonzero vectors of $\mathbb{F}_2^3$, in another order than in @eq:hamming-matrix.
2. The even weight code of length $n$ has the check matrix $[\, 1 \ 1 \cdots 1 \,]$ with one row.
3. The tetracode of @ex:lcod-first has $G = \begin{bmatrix} 1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 2 \end{bmatrix}$. Here the sign matters: $-1 = 2$ and $-2 = 1$ in $\mathbb{F}_3$, so
$$ H = \begin{bmatrix} 2 & 2 & 1 & 0 \\ 2 & 1 & 0 & 1 \end{bmatrix} . $$ {#eq:lcod-tetracode-check}
:::

If $B$ is an invertible matrix of size $n - k$, then $BH$ has the same null space, so it is a check matrix too.

::: pitfall pit:lcod-sign (The minus sign)
Many texts on binary codes write $[\, A^{\mathsf T} \mid I \,]$. This is right when $q$ is a power of 2, because then $-1 = 1$ in $\mathbb{F}_q$. For odd $q$ it is wrong as soon as $A \ne 0$. For the tetracode the first row of this form is $(1, 1, 1, 0)$, and the codeword $(1, 0, 1, 1)$ gives $1 + 1 = 2 \ne 0$.
:::

## The minimum distance from the columns

Write $h_1, \dots, h_n$ for the columns of $H$. Then
$$ H x^{\mathsf T} = x_1 h_1 + x_2 h_2 + \dots + x_n h_n , $$ {#eq:lcod-column-combination}
so a codeword is a linear relation between the columns, and its weight is the number of columns that the relation uses.

::: theorem thm:lcod-columns (Minimum distance and dependent columns)
Let $C \ne \{0\}$ be a linear code with the parity check matrix $H$. The minimum distance of $C$ is the least number $d$ such that some $d$ columns of $H$ are linearly dependent.
:::

::: proof
Here columns at different positions count as different, even if they are equal as vectors. Let $w$ be the minimum weight of a nonzero codeword, which is the minimum distance by @thm:lcod-min-weight, and let $\delta$ be the least number of dependent columns.

Let $c$ be a codeword of weight $w$. By @eq:lcod-column-combination, $\sum_{c_j \ne 0} c_j h_j = 0$, with all coefficients nonzero. So the $w$ columns at the positions with $c_j \ne 0$ are linearly dependent, and $\delta \le w$.

Conversely, let the columns at the positions of a set $J$ with $\lvert J \rvert = \delta$ be dependent. Then there are $x_j$ for $j \in J$, not all zero, with $\sum_{j \in J} x_j h_j = 0$. Put $x_j = 0$ for $j \notin J$. The word $x$ is a nonzero codeword of weight at most $\delta$, so $w \le \delta$.
:::

::: lean thm:lcod-columns
:::

We have $d \ge 2$ exactly when no column of $H$ is zero. We have $d \ge 3$ exactly when, in addition, no column is a multiple of another column. For $q = 2$ this says that the columns are nonzero and distinct.

::: example ex:lcod-hamming-columns (The Hamming matrix read again)
In @eq:hamming-matrix column $j$ is the number $j$ in base two. The seven columns are nonzero and distinct, so $d \ge 3$. The columns 1, 2 and 3 add to zero, so $d = 3$, and the relation is the codeword $1110000$ (@fig:lcod-columns). In the same way, the matrix whose columns are the 63 nonzero vectors of $\mathbb{F}_2^6$ gives a $[63, 57, 3]$ code with $2^{57}$ codewords.
:::

::: figure fig:lcod-columns {fig=d5-lcod-columns width=0.85}
The columns of the check matrix @eq:hamming-matrix of the Hamming code. The columns 1, 2 and 3 add to zero, and this relation is the codeword $c = 1110000$.
:::

::: check chk:lcod-parity
1. Give a parity check matrix of the repetition code of length 4 over $\mathbb{F}_2$.
2. The columns of a binary check matrix are $100$, $010$, $001$, $110$ and $011$, read from the top down. Find $n$, $k$ and $d$.
3. Which change of $H$ corresponds to a permutation of the positions of $C$, and which to a new choice of the parity checks?
:::
