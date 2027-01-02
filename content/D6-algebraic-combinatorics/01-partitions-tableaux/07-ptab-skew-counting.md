---
title: Skew shapes
---

Does a formula with one factor for each cell also hold for skew shapes? This section shows that it does not. It gives a family of skew shapes whose standard tableaux are counted by numbers from D2. One of the counts has a prime factor that is too large. Then we state what takes the place of the product.

## Alternating permutations as tableaux

For $m \geq 1$ consider the skew shape

$$ \sigma_m = (m, m - 1, \dots, 2, 1) / (m - 2, m - 3, \dots, 1) , $$

with $\mu = \emptyset$ for $m = 1$ and $m = 2$. Row $m$ has one cell, and each other row has two. So $\sigma_m$ has $2m - 1$ cells. They form a staircase: start at the lowest cell $(m, 1)$, go up to $(m - 1, 1)$, go right to $(m - 1, 2)$, go up again, and so on to the cell $(1, m)$. We call this order of the cells the walk along $\sigma_m$.

::: proposition prop:ptab-zigzag (Staircases and zigzags) {lean="none: Mathlib has no skew tableaux"}
For $m \geq 1$ the number of standard tableaux of shape $\sigma_m$ is the [[euler-zigzag-number|Euler zigzag number]] $E_{2m-1}$, the number of [[alternating-permutation|alternating permutations]] of $2m - 1$ letters. For $m = 1, 2, 3, 4$ the numbers are $1, 2, 16, 272$.
:::

::: proof
Let $w_1, w_2, \dots, w_{2m-1}$ be the entries of a filling of $\sigma_m$ in the order of the walk. Each column has at most two cells, and so has each row. Two neighbor cells in a row or in a column are neighbors in the walk. So all conditions on a standard tableau are conditions on neighbors $w_k$ and $w_{k+1}$. The odd steps go up, to a smaller entry. The even steps go right, to a larger entry. So the filling is standard if and only if $w$ is a permutation of $1, \dots, 2m - 1$ with

$$ w_1 > w_2 < w_3 > \cdots < w_{2m-1} . $$

The alternating permutations of @def:lbl-alternating start with a step up. The map $w_k \mapsto 2m - w_k$ exchanges the two kinds. So the number of standard tableaux is $E_{2m-1}$, and D2 has the values $E_1 = 1$, $E_3 = 2$, $E_5 = 16$ and $E_7 = 272$.
:::

The number 16 is the number of @sec:ptab-opening. This is no accident. In every standard tableau of shape $(3, 2, 1)$ the 1 stands in the cell $(1, 1)$. Take it away and lower the other entries by 1. The result is a standard tableau of shape $\sigma_3 = (3, 2, 1)/(1)$.

For $m = 4$ the number is $272 = 2^4 \cdot 17$. Suppose that a formula $f^{\sigma_4} = \frac{7!}{h_1 h_2 \cdots h_k}$ with integers $h_i$ holds. Then 272 divides $7!$. But the prime 17 does not divide $7! = 1 \cdot 2 \cdots 7$. So no hook lengths, however we define them, can give a product formula for all skew shapes.

## A sum of products

Naruse announced in 2014 what replaces the product: a sum of products of the usual hook lengths of $\lambda$. The terms belong to certain sets of cells that start as $\mu$ and drift through $\lambda$.

::: definition def:ptab-excited (Excited diagram) {lean="none: Mathlib has no skew diagrams"}
Let $\mu \subseteq \lambda$. Let $D$ be a set of cells of $\lambda$, and let $(i, j) \in D$ be a cell such that $(i + 1, j)$, $(i, j + 1)$ and $(i + 1, j + 1)$ lie in $\lambda$ and not in $D$. An excited move replaces $(i, j)$ by $(i + 1, j + 1)$. An **excited diagram** of $\mu$ in $\lambda$ is a set of cells that arises from $\mu$ by finitely many excited moves, or by none.
:::

@fig:ptab-excited shows all excited diagrams in one case.

::: figure fig:ptab-excited {fig=d6-ptab-excited width=1.0}
The five excited diagrams of $\mu = (2, 1)$ in $\lambda = (4, 3, 2, 1)$, in color. An arrow is an excited move. The cells outside each diagram show the hook lengths of $\lambda$, and the number below is their product.
:::

::: theorem thm:ptab-naruse (Naruse's formula, stated) {lean="none: Mathlib has no skew tableaux; stated without proof"}
Let $\mu \subseteq \lambda$, and let $N = \lvert \lambda/\mu \rvert$. Then

$$
f^{\lambda/\mu} = N! \sum_D \; \prod_{c \in \lambda \setminus D} \frac{1}{h(c)} ,
$$ {#eq:ptab-naruse}

where $D$ runs over the excited diagrams of $\mu$ in $\lambda$, and $h(c)$ is the hook length of $c$ in $\lambda$.
:::

We do not prove this theorem here, and no proof in this volume uses it. Morales, Pak and Panova state it as Theorem 1.2 of [@moralespakpanova2018] and give an algebraic and a combinatorial proof. For $\mu = \emptyset$ the only excited diagram is $\emptyset$, and the formula is the hook length formula.

::: example ex:ptab-naruse (Two small sums) {lean="none: a worked example"}
Let $\lambda = (2, 2)$ and $\mu = (1)$. The hook lengths of $\lambda$ are $3, 2$ and $2, 1$. The excited diagrams are $\{(1, 1)\}$ and $\{(2, 2)\}$. So

$$ f^{(2, 2)/(1)} = 3! \left( \frac{1}{2 \cdot 2 \cdot 1} + \frac{1}{3 \cdot 2 \cdot 2} \right) = 6 \cdot \frac{1}{3} = 2 . $$

For $\sigma_4 = (4, 3, 2, 1)/(2, 1)$ the five products of @fig:ptab-excited are $27, 135, 135, 675$ and $1575$, and

$$ 7! \left( \frac{1}{27} + \frac{2}{135} + \frac{1}{675} + \frac{1}{1575} \right) = 5040 \cdot \frac{17}{315} = 272 . $$

The prime 17 comes from the sum and from none of its terms.
:::

@exr:ptab-naruse-strip proves the formula for the skew shapes that run along the whole lower right border of $\lambda$. The shapes $\sigma_m$ are of this kind, with $\lambda = (m, m - 1, \dots, 1)$.

::: check chk:ptab-skew-counting
1. Find the permutation $w$ of the standard tableau of shape $\sigma_3$ with the rows $\cdot\, 1\, 4$, $2\, 5$ and $3$.
2. Find all excited diagrams of $(1)$ in $(3, 3)$, and compute $f^{(3, 3)/(1)}$ with Naruse's formula.
3. Why has $\mu = \lambda$ only one excited diagram? What does the formula say then?
:::
