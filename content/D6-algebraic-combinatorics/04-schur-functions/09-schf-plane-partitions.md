---
title: Boxes in a corner
---

A plane partition in the $a \times b \times c$ box (@def:lgv-plane-partition) is an $a \times b$ array $\pi$ of integers from $0$ to $c$ that decrease weakly along the rows and down the columns. Put $\pi_{ij}$ cubes on the square $(i, j)$ of the floor. Then the cubes form a pile in the corner of the box, and its volume is $\lvert \pi \rvert = \sum_{i,j} \pi_{ij}$. D2 counted these piles with @thm:lgv-macmahon-box. Now we count them by volume.

The count comes from a bijection with tableaux of the rectangle $(b^a)$, the shape with $a$ rows of length $b$. We first carry it out on one example. Let $a = b = c = 2$ and

$$ \pi = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \lvert \pi \rvert = 4 . $$

Turn the array by $180$ degrees, so that the rows and columns increase. Then add $i$ to each entry of row $i$:

$$ \rho = \begin{pmatrix} 0 & 1 \\ 1 & 2 \end{pmatrix} , \qquad T = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} . $$

The array $T$ is a tableau of shape $(2, 2)$ with entries at most $a + c = 4$. The sum of $T_{ij} - 1$ over its cells is $6 = \lvert \pi \rvert + 2$. @fig:schf-boxes shows the pile and its tableau.

::: figure fig:schf-boxes {fig=d6-schf-boxes width=0.8}
Left: the pile of $4$ cubes in the corner of the $2 \times 2 \times 2$ box for the plane partition with rows $2, 1$ and $1, 0$. Right: the tableau with rows $1, 2$ and $3, 4$ that the bijection gives. The arrow is labeled "turn and add $i$ to row $i$".
:::

::: theorem thm:schf-macmahon-box (MacMahon's box formula with volumes) {lean="none: rests on the hook-content formula, not in Mathlib"}
For $a, b, c \ge 1$,

$$ \sum_{\pi} q^{\lvert \pi \rvert} = \prod_{i=1}^{a} \prod_{j=1}^{b} \prod_{k=1}^{c} \frac{1 - q^{i+j+k-1}}{1 - q^{i+j+k-2}} = \prod_{i=1}^{a} \prod_{j=1}^{b} \frac{[i + j + c - 1]}{[i + j - 1]} , $$ {#eq:schf-macmahon-box}

where $\pi$ runs over the plane partitions in the $a \times b \times c$ box.
:::

::: proof
Let $\lambda = (b^a)$ and $n = a + c$. For a plane partition $\pi$ in the box put $\rho_{ij} = \pi_{a+1-i, \, b+1-j}$ and $T_{ij} = \rho_{ij} + i$. The rows of $\rho$ and of $T$ increase weakly. The columns of $T$ increase strictly, since $T_{i+1, j} = \rho_{i+1, j} + i + 1 > \rho_{ij} + i$. The entries satisfy $1 \le T_{ij} \le c + a = n$. So $T$ is a tableau of shape $\lambda$ with entries at most $n$.

Conversely, let $T$ be such a tableau, and put $\rho_{ij} = T_{ij} - i$. The column strictness gives $T_{ij} \ge i$, so $\rho_{ij} \ge 0$. It also gives $T_{ij} \le T_{aj} - (a - i) \le c + i$, so $\rho_{ij} \le c$. The rows of $\rho$ increase weakly, and $T_{i+1, j} \ge T_{ij} + 1$ gives $\rho_{i+1, j} \ge \rho_{ij}$. Turning $\rho$ by $180$ degrees gives a plane partition in the box. The two maps are inverse to each other.

Under $x_k = q^{k-1}$ the tableau $T$ has the weight $q^{e}$ with

$$ e = \sum_{i, j} (T_{ij} - 1) = \sum_{i, j} \rho_{ij} + b \sum_{i=1}^{a} (i - 1) = \lvert \pi \rvert + n(\lambda) , $$

since $n(\lambda) = \sum_i (i - 1) \lambda_i = b \binom{a}{2}$. The smallest tableau, with $T_{ij} = i$, comes from $\pi = 0$ and has the weight $q^{n(\lambda)}$. So

$$ \sum_\pi q^{\lvert \pi \rvert} = q^{-n(\lambda)} s_\lambda(1, q, \dots, q^{n-1}) = \prod_{i=1}^{a} \prod_{j=1}^{b} \frac{[a + c + j - i]}{[(b - j) + (a - i) + 1]} , $$

by @thm:schf-hook-content. Here the cell $(i, j)$ of the rectangle has the content $j - i$ and the hook length $(b - j) + (a - i) + 1$. In the numerator put $a + 1 - i$ for $i$. In the denominator put $a + 1 - i$ for $i$ and $b + 1 - j$ for $j$. Both substitutions only reorder the factors, and the right side becomes $\prod_{i,j} [i + j + c - 1]/[i + j - 1]$. For the triple product, the factors with $k = 1, \dots, c$ telescope for fixed $i, j$:

$$ \prod_{k=1}^{c} \frac{1 - q^{i+j+k-1}}{1 - q^{i+j+k-2}} = \frac{1 - q^{i+j+c-1}}{1 - q^{i+j-1}} = \frac{[i + j + c - 1]}{[i + j - 1]} . $$

This proves both forms of @eq:schf-macmahon-box.
:::

For the $2 \times 2 \times 2$ box the formula gives

$$ \frac{[3]}{[1]} \cdot \frac{[4]}{[2]} \cdot \frac{[4]}{[2]} \cdot \frac{[5]}{[3]} = (1 + q^2)^2 \, [5] = 1 + q + 3q^2 + 3q^3 + 4q^4 + 3q^5 + 3q^6 + q^7 + q^8 . $$

So the $20$ piles in this box have the volumes $0$ to $8$, with the numbers $1, 1, 3, 3, 4, 3, 3, 1, 1$. The four piles of volume $4$ are the arrays with rows $2, 2$ and $0, 0$, with rows $2, 0$ and $2, 0$, with rows $2, 1$ and $1, 0$, and with rows $1, 1$ and $1, 1$. At $q = 1$ the formula gives the count of @thm:lgv-macmahon-box. Our test program checked @eq:schf-macmahon-box and the bijection for all $a, b, c \le 4$ with $abc \le 32$.

## All plane partitions

A plane partition without a box is an array $(\pi_{ij})_{i, j \ge 1}$ of integers $\pi_{ij} \ge 0$, with only finitely many $\pi_{ij} \ne 0$, that decrease weakly along the rows and down the columns.

::: corollary cor:schf-macmahon (MacMahon's generating function) {lean="none: rests on the box formula and on limits of power series"}
In $\mathbb{Z}[\![q]\!]$,

$$ \sum_{\pi} q^{\lvert \pi \rvert} = \prod_{m \ge 1} \frac{1}{(1 - q^m)^m} , $$ {#eq:schf-macmahon}

where $\pi$ runs over all plane partitions.
:::

::: proof
The product is a power series, because the factor $(1 - q^m)^{-m}$ is $1$ modulo $q^m$. So modulo $q^{d+1}$ only the factors with $m \le d$ count.

Fix $d \ge 1$. Let $\pi$ be a plane partition with $\lvert \pi \rvert = d$. If $\pi_{ij} \ge 1$, then $\pi_{i'j'} \ge 1$ for all $i' \le i$ and $j' \le j$, so $ij \le d$. Hence $\pi$ lies in the $d \times d \times d$ box. So for all $a, b, c \ge d$, the coefficient of $q^d$ on the left of @eq:schf-macmahon-box is the number of plane partitions of volume $d$.

Now take $a = b = c = d$ and work modulo $q^{d+1}$ on the right of @eq:schf-macmahon-box. Write each factor as $(1 - q^{i+j+c-1})/(1 - q^{i+j-1})$. The numerator is $1$ modulo $q^{d+1}$, since $i + j + c - 1 > d$. The factor is $1$ also if $i + j - 1 > d$. For each $m \le d$ there are exactly $m$ pairs $(i, j)$ with $i + j - 1 = m$, and all of them have $i, j \le d$. So the right side is $\prod_{m \le d} (1 - q^m)^{-m}$ modulo $q^{d+1}$. The two sides of @eq:schf-macmahon have the same coefficient of $q^d$ for every $d$, and both have the constant term $1$.
:::

The first coefficients of @eq:schf-macmahon are $1, 1, 3, 6, 13, 24, 48$. For instance, the three plane partitions of $2$ are a single entry $2$, a row $1, 1$, and a column $1, 1$.

::: check chk:schf-plane-partitions
1. Apply the bijection to the plane partition with rows $1, 1$ and $1, 0$ in the $2 \times 2 \times 2$ box.
2. Compute the formula for the $1 \times 1 \times c$ box. Which piles does it count?
3. List the six plane partitions of $3$.
:::
