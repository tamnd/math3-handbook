---
title: The ternary Golay code
---

The second exceptional count is over the alphabet with three letters:
$$ V_3(11, 2) = 1 + 11 \cdot 2 + 55 \cdot 4 = 1 + 22 + 220 = 243 = 3^5 . $$ {#eq:hgol-ball-11}
So $3^6$ codewords with $d = 5$ would fill $\mathbb{F}_3^{11}$. The construction has the same steps as in the binary case.

## A matrix from the squares modulo 5

The nonzero squares modulo 5 are 1 and 4. Give the residues the signs $\chi(0) = 0$, $\chi(1) = \chi(4) = 1$ and $\chi(2) = \chi(3) = -1$. Let $S$ be the $6 \times 6$ matrix with rows and columns numbered $0, \dots, 5$, with $s_{00} = 0$, $s_{0j} = s_{i0} = 1$ and $s_{ij} = \chi(j - i)$ for $i, j \ge 1$. In $\mathbb{F}_3$ we have $-1 = 2$, so
$$ S = \begin{bmatrix} 0 & 1 & 1 & 1 & 1 & 1 \\ 1 & 0 & 1 & 2 & 2 & 1 \\ 1 & 1 & 0 & 1 & 2 & 2 \\ 1 & 2 & 1 & 0 & 1 & 2 \\ 1 & 2 & 2 & 1 & 0 & 1 \\ 1 & 1 & 2 & 2 & 1 & 0 \end{bmatrix} . $$ {#eq:hgol-ternary-matrix}

::: definition def:hgol-ternary-golay (Ternary Golay codes)
The **extended ternary Golay code** $\mathcal{G}_{12}$ is the code over $\mathbb{F}_3$ with the generator matrix $[\, I_6 \mid S \,]$. The **ternary Golay code** $\mathcal{G}_{11}$ is $\mathcal{G}_{12}$ punctured at position 12.
:::

::: lean def:hgol-ternary-golay
:::

::: proposition prop:hgol-ternary-self-dual (The extended ternary Golay code is self-dual)
The matrix $S$ is symmetric, and $S S^{\mathsf T} = -I_6$ over $\mathbb{F}_3$. The code $\mathcal{G}_{12}$ is a self-dual $[12, 6]_3$ code, and all its weights are divisible by 3.
:::

::: proof
The matrix is symmetric because $\chi(-a) = \chi(a)$ for all $a$ modulo 5.

Compute the products of the rows with the entries $0, 1, -1$ as integers. Each row has five nonzero entries, so its product with itself is 5. The product of row 0 with a row $i \ge 1$ is $\chi(0) + \dots + \chi(4) = 0$. For two rows $i \ne i'$ with $i, i' \ge 1$ the first column gives 1. The rest gives $\sum_x \chi(x) \chi(x + a)$ with $a = i - i'$. The values $\chi(0), \dots, \chi(4)$ are $0, 1, -1, -1, 1$. For $a = 1$ the sum is $0 - 1 + 1 - 1 + 0 = -1$. For $a = 2$ it is $0 - 1 - 1 + 0 + 1 = -1$. The sums for $a = 4$ and $a = 3$ are the same, by $x \mapsto x - a$. So the product of the rows is $1 - 1 = 0$. Together $S S^{\mathsf T} = 5 I$, and $5 = -1$ in $\mathbb{F}_3$.

So the generator matrix $G = [\, I \mid S \,]$ has $G G^{\mathsf T} = I + S S^{\mathsf T} = 0$, and $k = 6 = 12/2$. The code is self-dual. Each nonzero letter has the square 1 in $\mathbb{F}_3$, so $c \cdot c$ is $\operatorname{wt}(c)$ modulo 3. It is 0, so 3 divides the weight.
:::

::: lean prop:hgol-ternary-self-dual
:::

## The distances 6 and 5

::: theorem thm:hgol-ternary-perfect (The ternary Golay codes)
$\mathcal{G}_{12}$ is a $[12, 6, 6]_3$ code. $\mathcal{G}_{11}$ is an $[11, 6, 5]_3$ code, and it is perfect with radius 2.
:::

::: proof
All weights of $\mathcal{G}_{12}$ are divisible by 3, and each row of $G$ has weight $1 + 5 = 6$. So we must exclude the weight 3. Since $S S^{\mathsf T} = -I$ and $S$ is symmetric, $-S \, [\, I \mid S \,] = [\, -S \mid I \,]$, and $-S$ is invertible. So the codewords are the words $(u, uS)$ and also the words $(-vS, v)$. Let $c = (u, v)$ be a codeword of weight 3.

- $\operatorname{wt}(u) = 0$ gives $v = uS = 0$ and $c = 0$.
- $\operatorname{wt}(u) = 1$ makes $c$ a nonzero multiple of a row of $[\, I \mid S \,]$, of weight 6.
- $\operatorname{wt}(u) = 2$ gives $\operatorname{wt}(v) = 1$, so $c$ is a nonzero multiple of a row of $[\, -S \mid I \,]$, of weight 6.
- $\operatorname{wt}(u) = 3$ gives $v = 0$, so $u = -vS = 0$ and $c = 0$.

Each case is a contradiction, so $d = 6$. The first row $(1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1)$ of $G$ has weight 6 and is nonzero at position 12. So $\mathcal{G}_{11}$ is an $[11, 6, 5]_3$ code by @prop:hgol-modify. By @eq:hgol-ball-11, $3^6 \cdot V_3(11, 2) = 3^6 \cdot 3^5 = 3^{11}$, which is @eq:hgol-perfect-count with $t = 2$.
:::

::: lean thm:hgol-ternary-perfect
:::

## The weights

@alg:hgol-weights with $p = 3$ runs through the $3^6 = 729$ words of each code. The counts are the result of the program here, and Chapter 10 proves them.

| weight | 0 | 5 | 6 | 8 | 9 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{G}_{12}$ | 1 | | 264 | | 440 | | 24 |
| $\mathcal{G}_{11}$ | 1 | 132 | 132 | 330 | 110 | 24 | |

::: example ex:hgol-ternary-extend (The check that gives distance 6)
The last letter of a word of $\mathcal{G}_{12}$ is determined by the other eleven, so $\mathcal{G}_{12}$ adds one check letter to $\mathcal{G}_{11}$. This letter is not $-(c_1 + \dots + c_{11})$. The program extends $\mathcal{G}_{11}$ with this plain sum, and the result has 30 words of weight 5. So here $\widehat{d} = d = 5$, as in @pit:hgol-extend-q. The check of $\mathcal{G}_{12}$ is its own first row, for example: $c_1 + c_8 + c_9 + c_{10} + c_{11} + c_{12} = 0$.
:::

::: pitfall pit:hgol-signs (The signs matter)
Over $\mathbb{F}_3$ the entries 2 of $S$ cannot be replaced by 1. If all entries 2 of @eq:hgol-ternary-matrix become 1, then the rows 0 and 1 have the product $4 = 1$, and the code is not self-dual.
:::

::: check chk:hgol-ternary
1. Check by hand that the rows 1 and 2 of @eq:hgol-ternary-matrix have the product 0 in $\mathbb{F}_3$.
2. Find the weight of the sum of the first two rows of $[\, I_6 \mid S \,]$.
3. How many syndromes does $\mathcal{G}_{11}$ have, and how many errors of weight 1 and of weight 2 do they name?
:::
