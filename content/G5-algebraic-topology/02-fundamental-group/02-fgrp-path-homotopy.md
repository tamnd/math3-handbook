---
title: Path homotopy
---

This section defines the deformations of paths that keep the ends fixed. It builds a product of paths and a reverse, and it proves the laws of a group for them up to deformation. Each law comes from a change of speed along the path.

## Homotopy with fixed ends

::: definition def:fgrp-path-homotopy (Path homotopy)
Let $f$ and $g$ be paths in $X$ from $x_0$ to $x_1$. A **path homotopy** from $f$ to $g$ is a map $H \colon I \times I \to X$ with
$$ H(s, 0) = f(s) , \quad H(s, 1) = g(s) , \quad H(0, t) = x_0 , \quad H(1, t) = x_1 $$
for all $s, t \in I$. When there is one, $f$ and $g$ are path homotopic, and we write $f \simeq_p g$.
:::

::: lean def:fgrp-path-homotopy
:::

A path homotopy is a homotopy relative to $\{ 0, 1 \}$ in the sense of @def:htpy-rel. So $\simeq_p$ is an equivalence relation on the paths from $x_0$ to $x_1$, by the remark after that definition. The class of $f$ is its path class $[f]$. @fig:fgrp-path-homotopy draws $H$ as a square: the bottom side is $f$, the top side is $g$, and $H$ maps the left side to $x_0$ and the right side to $x_1$. Each horizontal line $t = \text{const}$ is a path from $x_0$ to $x_1$.

::: figure fig:fgrp-path-homotopy {fig=g5-fgrp-path-homotopy width=0.9}
A path homotopy. (a) The square $I \times I$ with its four sides: $f$ at the bottom, $g$ at the top, and the constant paths at $x_0$ and $x_1$ on the left and the right. (b) The image in the plane without a disc: the paths $H(\cdot, t)$ sweep from $f$ to $g$ with both ends fixed. They do not cross the hole.
:::

Paths into a convex set give the first example. Let $C \subseteq \mathbb{R}^n$ be convex, and let $f$ and $g$ be paths in $C$ from $x_0$ to $x_1$. They agree at $0$ and $1$, so by @prop:htpy-convex the straight line homotopy $H(s, t) = (1 - t) f(s) + t g(s)$ is a path homotopy. Any two paths in $C$ with the same ends are path homotopic.

## Product and reverse

Let $f$ be a path from $x_0$ to $x_1$ and $g$ a path from $x_1$ to $x_2$. Their product is the path from $x_0$ to $x_2$
$$ (f \cdot g)(s) = \begin{cases} f(2s) & 0 \le s \le \tfrac12 , \\ g(2s - 1) & \tfrac12 \le s \le 1 . \end{cases} $$ {#eq:fgrp-product}
It runs $f$ and then $g$, each at double speed. At $s = \tfrac12$ both formulas give $x_1$, so $f \cdot g$ is continuous by the pasting lemma (@thm:tmap-pasting). The reverse of $f$ is the path $\bar{f}(s) = f(1 - s)$ from $x_1$ to $x_0$.

::: lemma lem:fgrp-product-classes (Classes multiply)
If $f \simeq_p f'$ and $g \simeq_p g'$, and $f(1) = g(0)$, then $f \cdot g \simeq_p f' \cdot g'$ and $\bar{f} \simeq_p \bar{f'}$.
:::

::: proof
Let $F$ be a path homotopy from $f$ to $f'$ and $G$ one from $g$ to $g'$. Put $H(s, t) = F(2s, t)$ for $s \le \tfrac12$ and $H(s, t) = G(2s - 1, t)$ for $s \ge \tfrac12$. At $s = \tfrac12$ both give $f(1) = g(0)$, since $F$ and $G$ fix the ends. So $H$ is continuous by the pasting lemma, and it is a path homotopy from $f \cdot g$ to $f' \cdot g'$. The map $(s, t) \mapsto F(1 - s, t)$ is a path homotopy from $\bar{f}$ to $\bar{f'}$.
:::

::: lean lem:fgrp-product-classes
:::

So the product $[f] [g] = [f \cdot g]$ and the reverse $[f]^{-1} = [\bar{f}]$ of path classes are well defined.

## The laws by reparametrization

A path $f$ run at another speed is $f \circ \varphi$, where $\varphi \colon I \to I$ is a map with $\varphi(0) = 0$ and $\varphi(1) = 1$. It does not change the class.

::: lemma lem:fgrp-reparametrize (Change of speed)
Let $f$ be a path and let $\varphi \colon I \to I$ be a map with $\varphi(0) = 0$ and $\varphi(1) = 1$. Then $f \circ \varphi \simeq_p f$.
:::

::: proof
The interval $I$ is convex, and $\varphi$ agrees with $\mathrm{id}_I$ at $0$ and $1$. By @prop:htpy-convex the map $(s, t) \mapsto (1 - t) \varphi(s) + t s$ is a homotopy from $\varphi$ to $\mathrm{id}_I$ relative to $\{ 0, 1 \}$. Composed with $f$, it is a path homotopy from $f \circ \varphi$ to $f$.
:::

::: lean lem:fgrp-reparametrize
:::

::: proposition prop:fgrp-path-laws (The laws for paths)
Let $f$ be a path from $x$ to $y$, $g$ a path from $y$ to $z$, and $h$ a path from $z$ to $u$. Then

1. $(f \cdot g) \cdot h \simeq_p f \cdot (g \cdot h)$;
2. $c_x \cdot f \simeq_p f \simeq_p f \cdot c_y$;
3. $f \cdot \bar{f} \simeq_p c_x$ and $\bar{f} \cdot f \simeq_p c_y$.
:::

::: proof
1. Let $\varphi$ be the map that is linear on $[0, \tfrac14]$, $[\tfrac14, \tfrac12]$ and $[\tfrac12, 1]$, with $\varphi(0) = 0$, $\varphi(\tfrac14) = \tfrac12$, $\varphi(\tfrac12) = \tfrac34$ and $\varphi(1) = 1$. On $[0, \tfrac14]$ both $(f \cdot g) \cdot h$ and $(f \cdot (g \cdot h)) \circ \varphi$ are $f(4s)$. On $[\tfrac14, \tfrac12]$ both are $g(4s - 1)$, and on $[\tfrac12, 1]$ both are $h(2s - 1)$. So $(f \cdot g) \cdot h = (f \cdot (g \cdot h)) \circ \varphi$, and @lem:fgrp-reparametrize applies.
2. Let $\varphi(s) = \max(0, 2s - 1)$. Then $c_x \cdot f = f \circ \varphi$. Let $\psi(s) = \min(2s, 1)$. Then $f \cdot c_y = f \circ \psi$.
3. Put
$$ H(s, t) = \begin{cases} f(2s(1 - t)) & 0 \le s \le \tfrac12 , \\ f((2 - 2s)(1 - t)) & \tfrac12 \le s \le 1 . \end{cases} $$
At $s = \tfrac12$ both give $f(1 - t)$, so $H$ is continuous. We have $H(s, 0) = (f \cdot \bar{f})(s)$, $H(s, 1) = x$, and $H(0, t) = H(1, t) = x$. So $H$ is a path homotopy from $f \cdot \bar{f}$ to $c_x$. At time $t$ the path goes along $f$ up to $f(1 - t)$ and comes back. The second claim is the first one for $\bar{f}$, since the reverse of $\bar{f}$ is $f$.
:::

::: lean prop:fgrp-path-laws
:::

@fig:fgrp-associativity draws the homotopy of part 1 in the square. The bottom side is divided at $\tfrac14$ and $\tfrac12$ and the top side at $\tfrac12$ and $\tfrac34$. On the segments that join the points of division, the homotopy runs through the same point of $f$, $g$ or $h$, so the square falls into three pieces, one for each path.

::: figure fig:fgrp-associativity {fig=g5-fgrp-associativity width=0.75}
The homotopy from $(f \cdot g) \cdot h$ at the bottom to $f \cdot (g \cdot h)$ at the top. The slanted segments join the points of division $\tfrac14$ and $\tfrac12$ to $\tfrac12$ and $\tfrac34$. Each horizontal line runs through $f$, $g$ and $h$ in turn, with the speeds given by the three pieces of the square.
:::

The three laws say that path classes compose like the arrows of a category in which each arrow is invertible, a groupoid in the sense of F6. Section 2.3 picks out the loops at one point, where the product is always defined.

::: check chk:fgrp-path-homotopy
1. Let $f(s) = (\cos \pi s, \sin \pi s)$ and $g(s) = (\cos \pi s, -\sin \pi s)$, two paths from $(1, 0)$ to $(-1, 0)$. Are they path homotopic in $\mathbb{R}^2$? Does the straight line homotopy stay in $\mathbb{R}^2 \setminus \{ 0 \}$?
2. Is $(f \cdot g) \cdot h$ equal to $f \cdot (g \cdot h)$ as a map? At which point is $(f \cdot g) \cdot h$ at time $s = \tfrac12$?
3. Write $f \cdot c_y$ as $f \circ \psi$ and check the formula for $\psi$ on $[0, \tfrac12]$ and on $[\tfrac12, 1]$.
:::
