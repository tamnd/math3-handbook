---
title: More colors
---

Color the edges of a complete graph with three colors instead of two. Is there again a size that forces a triangle of one color? The trick is to merge two colors into one and use the theorem for fewer colors.

## Ramsey numbers for $r$ colors

::: definition def:ram-multicolor (Ramsey numbers for more colors)
Let $r \ge 1$ and $k_1, \dots, k_r \ge 1$. The Ramsey number $R(k_1, \dots, k_r)$ is the least $n$ such that every coloring of the edges of $K_n$ with the colors $1, \dots, r$ has, for some $i$, a $K_{k_i}$ in the color $i$. We write $R_r(3)$ for $R(3, \dots, 3)$ with $r$ entries.
:::

::: lean def:ram-multicolor
:::

For $r = 2$ this is @def:ramsey-number with red as color 1 and blue as color 2. For $r = 1$ there is one color, every edge has it, and $R(k_1) = k_1$.

::: theorem thm:ram-multicolor (Ramsey's theorem for $r$ colors)
For all $r \ge 1$ and $k_1, \dots, k_r \ge 1$, the number $R(k_1, \dots, k_r)$ exists. For $r \ge 3$,
$$ R(k_1, \dots, k_r) \le R\bigl(k_1, \dots, k_{r-2}, R(k_{r-1}, k_r)\bigr) . $$ {#eq:ram-merge}
:::

::: proof
We use induction on $r$. The cases $r = 1$ and $r = 2$ hold by the remark above and by @thm:ramsey-finite. Let $r \ge 3$, and let $m = R(k_{r-1}, k_r)$. By the induction hypothesis, $n = R(k_1, \dots, k_{r-2}, m)$ exists, for $r - 1$ colors.

Take a coloring of the edges of $K_n$ with $r$ colors. Merge the colors $r - 1$ and $r$ into one new color, called $r - 1$. The result is a coloring with $r - 1$ colors. By the choice of $n$, it has a $K_{k_i}$ in the color $i$ for some $i \le r - 2$, or a $K_m$ in the merged color. In the first case we are done, since the colors $1, \dots, r - 2$ did not change. In the second case, the edges of this $K_m$ have the old colors $r - 1$ and $r$ only. Since $m = R(k_{r-1}, k_r)$, it contains a $K_{k_{r-1}}$ in the color $r - 1$ or a $K_{k_r}$ in the color $r$.
:::

::: lean thm:ram-multicolor
:::

The merge proves existence but gives poor bounds. For triangles, the split at a vertex does better.

## Three colors and triangles

::: proposition prop:ram-r333 (Three colors)
$R(3, 3, 3) \le 17$.
:::

::: proof
Color the edges of $K_{17}$ with three colors, and fix a vertex $v$. It has 16 edges. By the general pigeonhole principle (@thm:pigeonhole-general), at least $\lceil 16/3 \rceil = 6$ of them have the same color, say color 1, to the vertices of a set $A$ with $|A| \ge 6$. If an edge inside $A$ has color 1, it forms a triangle of color 1 with $v$. Otherwise the edges inside $A$ have the colors 2 and 3 only. Since $|A| \ge 6 = R(3, 3)$, the set $A$ holds a triangle of color 2 or of color 3.
:::

::: lean prop:ram-r333
:::

The bound is exact: R. E. Greenwood and A. M. Gleason gave in 1955 a coloring of $K_{16}$ with three colors and no monochromatic triangle [@greenwood1955]. So $R(3, 3, 3) = 17$ (@exr:ram-r333). It is the only known exact value of a Ramsey number with more than two colors, apart from the trivial cases.

The same split works for $r$ colors. A vertex of $K_n$ has $n - 1$ edges. If $n - 1 > r (R_{r-1}(3) - 1)$, the pigeonhole principle gives one color with at least $R_{r-1}(3)$ of them, and the argument finishes as above. This gives
$$ R_r(3) \le r \bigl(R_{r-1}(3) - 1\bigr) + 2 , $$ {#eq:ram-triangle-colors}
and @exr:ram-multicolor-bound turns it into $R_r(3) \le 3 \cdot r!$. Section 5 uses the numbers $R_r(3)$ to solve an equation in integers.

::: example ex:ram-r333-bound (From two to three colors)
With $r = 2$, @eq:ram-triangle-colors gives $R(3, 3) \le 2 (R_1(3) - 1) + 2 = 2 \cdot 2 + 2 = 6$, the party problem again. With $r = 3$ it gives $R_3(3) \le 3 \cdot 5 + 2 = 17$, which is @prop:ram-r333. With $r = 4$ it gives $R_4(3) \le 4 \cdot 16 + 2 = 66$. The true value of $R_4(3)$ is unknown; it lies between 51 and 62.
:::

::: check chk:ram-colors
1. What is $R(3, 3, 2)$? (A $K_2$ of color 3 is one edge of color 3.)
2. Use @eq:ram-merge to bound $R(3, 3, 3)$, and compare the result with @prop:ram-r333.
3. Why does the proof of @prop:ram-r333 fail for $K_{16}$?
:::
