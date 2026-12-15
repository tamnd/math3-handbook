---
title: "Paths on a grid"
---

The streets of a town form a square grid. Mia walks from the corner $(0, 0)$ to the corner $(4, 3)$, 4 blocks east and 3 blocks north. To keep the walk short, each block goes east or north. How many different walks are there?

We draw the grid in the plane with the points $(x, y)$ that have whole-number coordinates. A step to the right adds 1 to $x$, and a step up adds 1 to $y$.

::: definition def:pas-path (Lattice path)
A **lattice path** is a path on the grid from one point to another point in which each step goes one unit to the right or one unit up. We write a step to the right as R and a step up as U.
:::

So a lattice path is a string of letters R and U. The walk RRURUUR goes 2 blocks right, 1 block up, 1 block right, 2 blocks up and 1 block right. It ends at $(4, 3)$.

::: theorem thm:pas-paths (The number of lattice paths)
Let $a$ and $b$ be whole numbers with $a, b \ge 0$. The number of lattice paths from $(0, 0)$ to $(a, b)$ is
$$ \binom{a + b}{a} = \frac{(a + b)!}{a! \, b!}. $$
:::

::: proof
A lattice path from $(0, 0)$ to $(a, b)$ has exactly $a$ steps R and exactly $b$ steps U, so it has $a + b$ steps. Its string has $a + b$ letters, with $a$ letters R. Different paths have different strings, and each such string gives a path that ends at $(a, b)$. So the paths match the strings.

A string of $a + b$ letters with $a$ letters R is fixed by the places of the letters R. These places form a subset of $a$ elements of the $a + b$ places, so there are $\binom{a + b}{a}$ strings. The formula follows from @thm:cmb-formula, and also from @thm:pmn-repeats.
:::

For Mia, $a = 4$ and $b = 3$, so there are $\binom{7}{4} = 35$ walks.

## The grid and the triangle

There is a second way to count the paths, with a number at each point. A path to the point $(x, y)$ with $x, y \ge 1$ arrives with its last step. If the last step is R, the path comes from $(x - 1, y)$. If the last step is U, the path comes from $(x, y - 1)$. So, by the addition principle,
$$ \text{(paths to } (x, y)) = \text{(paths to } (x - 1, y)) + \text{(paths to } (x, y - 1)). $$
On the two edges $x = 0$ and $y = 0$ there is one path to each point. @fig:pas-paths shows the numbers for the grid of Mia.

::: figure fig:pas-paths {fig=s21-pas-paths width=0.6}
The number of lattice paths from $(0, 0)$ to each point of the grid. Each number is the sum of the number on its left and the number below it. The path RRURUUR is in colour.
:::

With $n = x + y$ and $k = x$, this sum is Pascal's rule: $\binom{x + y}{x} = \binom{x + y - 1}{x - 1} + \binom{x + y - 1}{x}$. The numbers on each slanted line $x + y = n$ of the grid are row $n$ of Pascal's triangle. So the grid is the triangle turned by $45^\circ$.

::: example ex:pas-through (Through one corner)
How many walks of Mia go through the corner $(2, 2)$? A walk through $(2, 2)$ has two parts. From $(0, 0)$ to $(2, 2)$ there are $\binom{4}{2} = 6$ paths. From $(2, 2)$ to $(4, 3)$ the walk needs 2 steps R and 1 step U, so there are $\binom{3}{2} = 3$ paths. By the multiplication principle there are $6 \cdot 3 = 18$ walks through $(2, 2)$. The other $35 - 18 = 17$ walks do not go through $(2, 2)$.
:::

The number of lattice paths from a point $(p, q)$ to a point $(p + a, q + b)$ is also $\binom{a + b}{a}$, because only the numbers of steps R and U matter.

::: example ex:pas-blocked (A closed street)
The block from $(1, 1)$ to $(2, 1)$ is closed. How many paths from $(0, 0)$ to $(3, 2)$ do not use it? All the paths: $\binom{5}{3} = 10$. A path that uses the block goes from $(0, 0)$ to $(1, 1)$ in 2 ways, and from $(2, 1)$ to $(3, 2)$ in 2 ways. So $2 \cdot 2 = 4$ paths use the closed block, and $10 - 4 = 6$ paths do not use it.
:::

::: pitfall pit:pas-not-power (Not $2^{a + b}$)
Each step is R or U, and a path to $(a, b)$ has $a + b$ steps. But the number of paths is not $2^{a + b}$. The strings of $a + b$ letters R and U number $2^{a + b}$, and most of them do not have exactly $a$ letters R. For $(2, 2)$ there are $2^4 = 16$ strings but only $\binom{4}{2} = 6$ paths.
:::

::: check chk:pas-paths
1. How many lattice paths go from $(0, 0)$ to $(3, 3)$?
2. Draw the path URRURRU. Where does it end?
3. How many lattice paths go from $(0, 0)$ to $(5, 2)$? Find the number in two ways: with @thm:pas-paths, and with numbers at the points of the grid.
4. How many lattice paths from $(0, 0)$ to $(4, 4)$ go through $(1, 3)$?
:::
