---
title: Three shadows
---

A finite set $A$ of points in $\mathbb{Z}^3$ stands in a room. Light from above throws its shadow on the floor, and light from two sides throws a shadow on each of two walls. The shadows have 4, 6 and 9 points. How many points can $A$ have?

In formulas, the shadows are the three sets
$$ A_{12} = \{(x, y) : (x, y, z) \in A\} , \quad A_{13} = \{(x, z) : (x, y, z) \in A\} , \quad A_{23} = \{(y, z) : (x, y, z) \in A\} . $$
A point of the floor can have many points of $A$ above it. So one shadow gives no upper bound for the size of $A$, but two shadows do. A point $(x, y, z)$ is known when we know $(x, y)$ and $(x, z)$, so $|A| \le 4 \cdot 6 = 24$. The third shadow must help too, but how?

::: example ex:shea-twelve (Twelve points)
Take the four floor points $(0, 0)$, $(0, 1)$, $(0, 2)$, $(1, 0)$, and put points at the heights 0, 1 and 2 on each of them. These are 12 points. The shadow on the plane of $x$ and $z$ has $2 \cdot 3 = 6$ points, and the shadow on the plane of $y$ and $z$ has $3 \cdot 3 = 9$ points. @fig:shea-shadows shows the set.
:::

::: figure fig:shea-shadows {fig=p5-shea-shadows width=0.72}
The 12 points of @ex:shea-twelve, drawn as unit cells, with their three shadows. The shadow on the floor has 4 cells, and the shadows on the two walls have 6 and 9 cells.
:::

## A random point

Here is the way of this chapter. Choose a point $(X, Y, Z)$ of $A$ at random, each with the same chance. Then $H(X, Y, Z) = \log |A|$. The pair $(X, Y)$ is a random point of the floor shadow. It need not be uniform there, but it has at most 4 values, so $H(X, Y) \le \log 4$. In the same way $H(X, Z) \le \log 6$ and $H(Y, Z) \le \log 9$.

Now suppose that we knew the inequality
$$ 2 H(X, Y, Z) \le H(X, Y) + H(X, Z) + H(Y, Z) $$ {#eq:shea-three}
for all triples of random variables. It says that three pairs, which hold each variable twice, have at least twice the entropy of the triple. Then
$$ 2 \log |A| \le \log 4 + \log 6 + \log 9 = \log 216 , $$
and $|A| \le \sqrt{216} = 14.70$. So $A$ has at most 14 points.

The inequality @eq:shea-three is true. @sec:shea-han proves it with the chain rule and one property of entropy, in a few lines. No geometry is left in the proof. So the same lines work for triangles in a graph, where the "points" are triples of vertices and the "shadows" are edges.

::: example ex:shea-box (A box)
Let $A$ be the box with $2 \cdot 3 \cdot 4 = 24$ points, with $x$ in $\{1, 2\}$, $y$ in $\{1, 2, 3\}$ and $z$ in $\{1, 2, 3, 4\}$. Its shadows have $6$, $8$ and $12$ points, and $\sqrt{6 \cdot 8 \cdot 12} = \sqrt{576} = 24$. For a box the bound is exact. The coordinates of a random point of a box are independent, and @eq:shea-three is then an equality: both sides are $2(\log 2 + \log 3 + \log 4)$.
:::

The pattern of the chapter is always the same. To count a set, choose a uniform element of it. Its entropy is the logarithm of the size. Split the element into parts, bound the entropy of the whole by the entropies of the parts, and bound each part by the logarithm of the number of its values. The work lies in the choice of the parts.

::: check chk:shea-opening
1. The three shadows of a set in $\mathbb{Z}^3$ have 5 points each. Which bound does @eq:shea-three give?
2. Find a set with 7 points whose three shadows have 5 points each.
3. The floor shadow of a set has one point. Show that the two other shadows have the same size, and compare the bound from @eq:shea-three with the size of the set.
:::
