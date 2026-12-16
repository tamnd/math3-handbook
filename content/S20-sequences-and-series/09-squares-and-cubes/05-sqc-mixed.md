---
title: "New sums from old ones"
---

We now know three sums: $T_n = \sum k$, $P_n = \sum k^2$ and $C_n = \sum k^3$. With the rules of Chapter 6, they give the sum of every term that is a polynomial in $k$ of degree at most 3. Expand the term, split the sum, and put in the formulas.

## Products of neighbours

::: proposition prop:sqc-neighbours (Products of neighbours)
For every whole number $n \ge 1$,
$$ 1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}. $$
:::

::: proof
Since $k(k + 1) = k^2 + k$, the sum rule @prop:sig-add gives
$$ \sum_{k=1}^{n} k(k + 1) = P_n + T_n = \frac{n(n + 1)(2n + 1)}{6} + \frac{3n(n + 1)}{6} = \frac{n(n + 1)(2n + 4)}{6} = \frac{n(n + 1)(n + 2)}{3}. $$
:::

The formula is easy to remember. The sum of the products of two neighbours is the product of three neighbours, divided by 3. In the same way, the sum $1 + 2 + \dots + n$ of single numbers is the product of two neighbours, $n(n + 1)$, divided by 2. @exr:sqc-three-neighbours asks for the next case.

::: example ex:sqc-odd-squares (The odd squares)
Compute $1^2 + 3^2 + 5^2 + \dots + (2n - 1)^2$. Expand $(2k - 1)^2 = 4k^2 - 4k + 1$. By the rules,
$$ \sum_{k=1}^{n} (2k - 1)^2 = 4P_n - 4T_n + n = \frac{2n(n + 1)(2n + 1)}{3} - 2n(n + 1) + n. $$
Take out the factor $\frac{n}{3}$: the bracket is $2(n + 1)(2n + 1) - 6(n + 1) + 3 = 4n^2 - 1$. So the sum is $\frac{n(2n - 1)(2n + 1)}{3}$. For $n = 3$: $1 + 9 + 25 = 35 = \frac{3 \cdot 5 \cdot 7}{3}$.
:::

There is a second way. The odd squares up to $(2n - 1)^2$ are all the squares up to $(2n)^2$ without the even squares, and the even squares are $(2k)^2 = 4k^2$. So the sum is $P_{2n} - 4P_n$. For $n = 3$: $P_6 - 4P_3 = 91 - 56 = 35$.

## Piles with a triangle base

Cannonballs and oranges can also form a pile whose layers are triangles. The top layer is one ball. The layer under it is a triangle of 3 balls, then 6, then 10. The layer number $k$ is a triangle of $T_k$ balls (@fig:sqc-tetra). The pile has the form of a tetrahedron, a pyramid with four faces that are triangles.

::: figure fig:sqc-tetra {fig=s20-sqc-tetra width=0.6}
The four layers of a triangle pile with 4 layers, seen from above. They hold 1, 3, 6 and 10 balls, so the pile holds 20 balls.
:::

::: definition def:sqc-tetrahedral (Tetrahedral number)
For a whole number $n \ge 1$, the $n$th **tetrahedral number** is
$$ \mathrm{Te}_n = T_1 + T_2 + \dots + T_n = \sum_{k=1}^{n} \frac{k(k + 1)}{2}. $$
It is the number of balls in a pile of $n$ layers in which the layer number $k$ is a triangle of $T_k$ balls.
:::

The first tetrahedral numbers are 1, 4, 10, 20, 35, 56. Each is a sum of [[triangle-number|triangle numbers]].

::: proposition prop:sqc-tetrahedral (The tetrahedral numbers)
For every whole number $n \ge 1$, $\mathrm{Te}_n = \frac{n(n + 1)(n + 2)}{6}$.
:::

::: proof
Each term is half a product of neighbours, $T_k = \frac12 k(k + 1)$. By @prop:sig-factor and @prop:sqc-neighbours, $\mathrm{Te}_n = \frac12 \cdot \frac{n(n + 1)(n + 2)}{3}$.
:::

::: example ex:sqc-tetra-pile (A pile of 12 layers)
Ana builds a triangle pile of oranges with 12 layers. The bottom layer holds $T_{12} = 78$ oranges, and the pile holds $\mathrm{Te}_{12} = \frac{12 \cdot 13 \cdot 14}{6} = 364$ oranges. A square pyramid with 12 layers holds $P_{12} = 650$.
:::

## Square piles from triangle piles

A square layer of $k$ by $k$ balls splits along a diagonal into a triangle of $T_k$ balls and a triangle of $T_{k-1}$ balls, as in @fig:sqc-split-layers. This is @prop:gau-neighbours: $k^2 = T_k + T_{k-1}$, with $T_0 = 0$.

::: figure fig:sqc-split-layers {fig=s20-sqc-split-layers width=0.6}
The square layers of 1, 4, 9 and 16 balls. The dark balls on and under the diagonal form a triangle of $T_k$ balls, and the light balls form a triangle of $T_{k-1}$ balls.
:::

::: proposition prop:sqc-two-piles (A square pyramid from two triangle piles)
For every whole number $n \ge 2$, $P_n = \mathrm{Te}_n + \mathrm{Te}_{n-1}$.
:::

::: proof
By @prop:gau-neighbours, $P_n = \sum_{k=1}^{n} \left(T_k + T_{k-1}\right) = \sum_{k=1}^{n} T_k + \sum_{k=1}^{n} T_{k-1}$. The first sum is $\mathrm{Te}_n$. In the second sum the term for $k = 1$ is $T_0 = 0$, and the other terms are $T_1, \dots, T_{n-1}$, so it is $\mathrm{Te}_{n-1}$.
:::

So a square pyramid of balls is two triangle piles, one with a layer fewer than the other. For example, $P_4 = 30 = 20 + 10 = \mathrm{Te}_4 + \mathrm{Te}_3$. The formulas agree with this, since by @prop:sqc-tetrahedral
$$ \frac{n(n + 1)(n + 2)}{6} + \frac{(n - 1)n(n + 1)}{6} = \frac{n(n + 1)\left((n + 2) + (n - 1)\right)}{6} = \frac{n(n + 1)(2n + 1)}{6}. $$

::: check chk:sqc-mixed
1. Compute $1 \cdot 2 + 2 \cdot 3 + \dots + 10 \cdot 11$.
2. Compute $\mathrm{Te}_{10}$, and check that $\mathrm{Te}_{10} - \mathrm{Te}_9 = T_{10}$.
3. Compute $\sum_{k=1}^{10} (k^2 - 2k)$.
4. A square pyramid has 9 layers. How many balls has it? Write the number as the sum of two tetrahedral numbers.
:::
