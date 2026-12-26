---
title: Lawvere metric spaces
---

The town of @sec:enrc-opening has a distance that is not symmetric. If a street is closed, a square can be out of reach, at the distance $\infty$. A metric in the sense of N3 (@def:ms-metric-space) forbids both. Which conditions on a distance come from the definition of a category, and which are extra?

## The base

The category $[0, \infty]$ has the numbers $u$ with $0 \le u \le \infty$ as objects, and a morphism $u \to v$ exactly if $u \ge v$. It is monoidal with $u \otimes v = u + v$ and $I = 0$, where $u + \infty = \infty$. All diagrams commute, because there is at most one morphism between two objects. So the sum is a symmetric monoidal product, with $\sigma$ the equality $u + v = v + u$.

The order is reversed, so read these words with care. A product of a family is its supremum: $w \ge \sup u_i$ exactly if $w \ge u_i$ for all $i$. A coproduct is an infimum. All limits and colimits exist, because in an order they are products and coproducts.

The base is also closed (@def:mcc-closed). We look for the number $[u, v]$ with $w + u \ge v$ exactly if $w \ge [u, v]$. It is the smallest $w$ with $w + u \ge v$. We write
$$ [u, v] = (v - u)^+ = \max(v - u, 0) \quad \text{for } u < \infty , \qquad [\infty, v] = 0 . $$ {#eq:enrc-hom}
For $u = \infty$ each $w \ge 0$ has $w + \infty \ge v$, so the smallest $w$ is $0$. So in the whole chapter $(v - \infty)^+ = 0$ for all $v$, also for $v = \infty$, and $(\infty - u)^+ = \infty$ for $u < \infty$.

## The spaces

::: definition def:enrc-lawvere (Lawvere metric space)
A **Lawvere metric space** is a set $X$ with a function $d \colon X \times X \to [0, \infty]$ such that for all $x$, $y$, $z$ in $X$
$$ d(x, x) = 0 , \qquad d(x, z) \le d(x, y) + d(y, z) . $$
:::

::: proposition prop:enrc-metric (Spaces as enriched categories)
Put $X(x, y) = d(x, y)$, the distance *from* $x$ *to* $y$.

1. The small categories enriched over $([0, \infty], +, 0)$ are the Lawvere metric spaces.
2. The enriched functors $X \to Y$ are the maps $h$ with $d(h(x), h(y)) \le d(x, y)$ for all $x$, $y$, the non-expanding maps.
3. There is an enriched natural transformation $h \Rightarrow k$ exactly if $d(h(x), k(x)) = 0$ for all $x$, and then only one.
4. A Lawvere metric space is a metric space exactly if $d$ is finite and symmetric and $d(x, y) = 0$ only for $x = y$.
:::

::: proof
A unit $j_x \colon 0 \to X(x, x)$ is the inequality $0 \ge d(x, x)$, so $d(x, x) = 0$. A composition $X(y, z) \otimes X(x, y) \to X(x, z)$ is $d(y, z) + d(x, y) \ge d(x, z)$. The equations @eq:enrc-axioms hold, because there is at most one morphism between two objects. In part 2, the morphisms $h_{x, y}$ are the inequalities, and in part 3 a morphism $0 \to Y(h(x), k(x))$ is $0 \ge d(h(x), k(x))$. Again all equations hold. Part 4 compares the two lists of conditions.
:::

So finiteness, symmetry and separation of points are the three conditions of a metric that do not come from categories.

::: example ex:enrc-town (The town)
Write the six streets as a table $w$ with $w = \infty$ where there is no street and $w(x, x) = 0$. The times $t(x, y)$ of the best trips form a Lawvere metric space with four points. In the order $a$, $b$, $c$, $d$, with the start in the row,
$$ t = \begin{pmatrix} 0 & 2 & 5 & 6 \\ 9 & 0 & 3 & 4 \\ 6 & 8 & 0 & 1 \\ 5 & 7 & 10 & 0 \end{pmatrix} . $$
The two streets of $7$ and of $9$ minutes are on no best trip (@fig:enrc-town). In general $t$ is the largest function with $t \le w$ and the two rules of @def:enrc-lawvere (@exr:enrc-graph-distance). The Go package `enriched` computes $t$ from $w$.
:::

::: figure fig:enrc-town {fig=f14-enrc-town width=0.95}
Left: the six one-way streets with their times in minutes. The two dashed streets are slower than a detour. Right: the times of the best trips, from the square of the row to the square of the column. The two shaded entries are smaller than the street times $7$ and $9$.
:::

::: example ex:enrc-numbers (Numbers with a direction)
On $\mathbb{R}$ put $d(x, y) = (y - x)^+$. To go up costs the height, and to go down is free. The triangle inequality holds because $z - x = (y - x) + (z - y)$. We call this space the *one-way line*. In the same way $[0, \infty]$ becomes a Lawvere metric space with $d(u, v) = [u, v]$, and @thm:enrc-self will explain this.
:::

## The maximum in place of the sum

The order $[0, \infty]$ has a second monoidal product, $u \otimes v = \max(u, v)$, again with the unit $0$. A category enriched over $([0, \infty], \max, 0)$ is a set with $d(x, x) = 0$ and $d(x, z) \le \max(d(x, y), d(y, z))$. With the three extra conditions this is an [[ultrametric]] space (@def:ms-ultrametric), for example $\mathbb{Q}$ with the $p$-adic distance. The internal hom for $\max$ is another one: $[u, v] = v$ for $u < v$ and $[u, v] = 0$ for $u \ge v$. So "enriched over $[0, \infty]$" needs a product, and without another word we mean the sum.

::: check chk:enrc-lawvere
1. Is $d(x, y) = (y - x)^2$ on $\mathbb{R}$ a Lawvere metric? Is $d(x, y) = \sqrt{|x - y|}$?
2. Compute $(3 - 5)^+$, $(5 - \infty)^+$ and $(\infty - \infty)^+$ as the smallest $w$ with $w + u \ge v$.
3. Find the product and the coproduct of the numbers $1/n$, $n \ge 1$, in $[0, \infty]$.
:::
