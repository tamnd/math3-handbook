---
title: Flat strips
---

In the plane two parallel lines bound a strip. In a CAT(0) space parallel lines need not exist at all. But if two lines stay near each other, then a flat strip lies between them. In this section a line is a geodesic line. Two lines $c, c'$ are parallel if $d(c(t), c'(t))$ is bounded for $t \in \mathbb{R}$.

::: theorem thm:catz-flat-strip (The flat strip theorem)
Let $c$ and $c'$ be parallel lines in a CAT(0) space $X$. After a shift of the parameter of $c'$ there is a number $D \geq 0$ with
$$ d(c(s), c'(t))^2 = D^2 + (s - t)^2 \qquad \text{for all } s, t \in \mathbb{R} . $$ {#eq:catz-strip}
There is an isometry from the strip $\mathbb{R} \times [0, D] \subset E^2$ to the smallest convex set that contains both lines. It maps $(t, 0)$ to $c(t)$ and $(t, D)$ to $c'(t)$.
:::

::: figure fig:catz-strip {fig=g17-catz-strip width=1.0}
(a) Two parallel lines and the strip between them. Equality in the triangle inequality on the coloured segment shows that the map from the plane strip keeps distances. (b) Three lines that are pairwise parallel, with a path over all of them. A shift $b$ on the way from $c_1$ to $c_2$ would make $c$ too short.
:::

::: proof
*The distances of the lines.* For each $a \in \mathbb{R}$ the function $t \mapsto d(c(t + a), c'(t))$ is convex and bounded on $\mathbb{R}$, so it is constant. So $d(c(s), c'(t))^2 = h(s - t)$ for a continuous function $h$. We have $\sqrt{h(u)} \geq |u| - \sqrt{h(0)}$, so $h$ has a smallest value $D^2$. Shift the parameter of $c'$ such that $h(0) = D^2$. Then $c(0)$ is the nearest point of $c$ to $c'(0)$, and @prop:catz-projection gives $h(u) \geq D^2 + u^2$ for all $u$. The quadrilateral $c(0), c(u), c'(u), c'(0)$ has the sides $|u|, D, |u|, D$ and diagonals with the squares $h(-u)$ and $h(u)$. By @eq:catz-four-points
$$ h(u) + h(-u) \leq 2D^2 + 2u^2 . $$
So $h(u) = D^2 + u^2$, which is @eq:catz-strip. If $D = 0$, then $c = c'$. Let $D > 0$.

*The strip.* For $\lambda \in [0, 1]$ let $c_\lambda(t)$ be the point at the fraction $\lambda$ of $[c(t), c'(t)]$. Let $\Phi(t, \lambda D) = c_\lambda(t)$. We show first that $\Phi$ makes no distance larger. Let $p = (s, \lambda D)$ and $q = (t, \mu D)$. By @eq:catz-strip the triangle $c(s), c(t), c'(t)$ has the comparison triangle $(s, 0), (t, 0), (t, D)$. So $d(c(s), \Phi(q)) \leq |(s, 0) - q|$, and in the same way $d(c'(s), \Phi(q)) \leq |(s, D) - q|$. The point $\Phi(p)$ lies at the fraction $\lambda$ of $[c(s), c'(s)]$. With @eq:catz-fraction and @eq:catz-stewart we get $d(\Phi(p), \Phi(q)) \leq |p - q|$.

Now let $\lambda < \mu$. The straight line through $p$ and $q$ meets the two boundary lines in points $P = (s_0, 0)$ and $Q = (t_0, D)$, in the order $P, p, q, Q$. Hence
$$ |P - Q| = d(\Phi(P), \Phi(Q)) \leq d(\Phi(P), \Phi(p)) + d(\Phi(p), \Phi(q)) + d(\Phi(q), \Phi(Q)) \leq |P - p| + |p - q| + |q - Q| = |P - Q| . $$
All inequalities are equalities, so $d(\Phi(p), \Phi(q)) = |p - q|$. For $\lambda = \mu$ this follows by continuity.

*The smallest convex set.* The isometry $\Phi$ maps segments to geodesics, and these are unique in $X$. So the image of the strip is convex. A convex set that contains $c$ and $c'$ contains all segments $[c(t), c'(t)]$, and so the whole image.
:::

This is the **flat strip theorem**. If $c$ and $c'$ do not have the same image, then $X$ contains a piece of the plane. In $\mathbb{H}^2$ the inequality in part 3 of @prop:catz-examples is strict if the corners do not lie on one line. So $\mathbb{H}^2$ contains no flat strip with $D > 0$, and parallel lines have the same image.

## All parallel lines

We say that two lines $c, c'$ are matched if @eq:catz-strip holds for them without a shift. By the theorem, each line parallel to $c$ is matched to $c$ after exactly one shift. Is a line matched to $c$ also matched to each other line that is matched to $c$? In $E^n$ this is so. In general the shifts could add up on the way around. The next proof excludes this with one path.

::: proposition prop:catz-product (Parallel lines form a product)
Let $c$ be a line in a CAT(0) space $X$, and let $X_c$ be the union of all lines that are parallel to $c$. Then $X_c$ is convex, and there is a CAT(0) space $Y$ and an isometry $Y \times \mathbb{R} \to X_c$ that maps the sets $\{y\} \times \mathbb{R}$ to the lines parallel to $c$. If $X$ is complete, then so are $X_c$ and $Y$.
:::

::: proof
*No shift.* Let $c_1$ and $c_2$ be matched to $c$, with the distances $D_1$ and $D_2$. They are parallel to each other, so by @thm:catz-flat-strip there are $D_3 \geq 0$ and a shift $b$ with $d(c_1(s), c_2(t))^2 = D_3^2 + (t - s + b)^2$. Put $a = D_1 + D_2 + D_3$. For $s \in \mathbb{R}$ consider the points
$$ c(0) , \qquad c_1(D_1 s) , \qquad c_2((D_1 + D_3)s - b) , \qquad c(as - b) $$
(@fig:catz-strip). By @eq:catz-strip their consecutive distances are $D_1\sqrt{1 + s^2}$, $D_3\sqrt{1 + s^2}$ and $D_2\sqrt{1 + s^2}$. The first and the last point have the distance $|as - b|$. So $a^2(1 + s^2) \geq (as - b)^2$, that is
$$ a^2 \geq b^2 - 2abs \qquad \text{for all } s \in \mathbb{R} . $$
This forces $ab = 0$. If $a = 0$, then $c_1 = c = c_2$ and $b = 0$. So $b = 0$ in each case, and $c_1$ and $c_2$ are matched.

*The product.* Let $Y$ be the set of all lines matched to $c$, with the distance $d(c_1, c_2) = d(c_1(0), c_2(0))$. Since any two of them are matched, the map $(c_1, t) \mapsto c_1(t)$ is an isometry from $Y \times \mathbb{R}$ to $X_c$. Let $c_1, c_2 \in Y$. The strip between them consists of lines that are matched to $c_1$. By the first step, applied to the lines matched to $c_1$, they are matched to $c$ too. So $X_c$ contains the strip, and it is convex. Also, the geodesic from $c_1(0)$ to $c_2(0)$ consists of points $c'(0)$ with $c' \in Y$. So $Y$ is isometric to a convex subset of $X$, and it is a CAT(0) space.

*Completeness.* Let $X$ be complete, and let $c_n \in Y$ be a Cauchy sequence. As $d(c_n(t), c_m(t))$ does not depend on $t$, the limits $c_\infty(t) = \lim c_n(t)$ exist, and $c_\infty$ is a line matched to $c$. So $Y$ is complete, and so is the product $X_c$.
:::

For $X = E^n$ the space $Y$ is $E^{n-1}$. For $X = T \times \mathbb{R}$ with a tree $T$ and the line $c = \{y\} \times \mathbb{R}$ it is $T$. If $c$ lies in $T \times \{0\}$, then $Y$ is a line, since parallel lines in a tree have the same image. For us the main use is the set $\operatorname{Min}(g)$.

::: corollary cor:catz-min (The set of least displacement is a product)
Let $g$ be a hyperbolic isometry of a CAT(0) space $X$. Then $\operatorname{Min}(g)$ is isometric to $Y \times \mathbb{R}$ with a CAT(0) space $Y$, and $g(y, t) = (y, t + \ell(g))$. If an isometry $h$ of $X$ commutes with $g$, then $h$ maps $\operatorname{Min}(g)$ to itself, and there is an isometry $h'$ of $Y$ and a number $\tau(h)$ with $h(y, t) = (h'(y), t + \tau(h))$. If $X$ is complete, then so is $Y$.
:::

::: proof
By @prop:catz-axis the set $\operatorname{Min}(g)$ is the union of the lines $c$ with $gc(t) = c(t + \ell(g))$. For two such lines $c, c'$ the function $d(c(t), c'(t))$ has the period $\ell(g)$. So it is bounded, and $c, c'$ are parallel. Fix one line $c$, and let $X_c = Y_c \times \mathbb{R}$ as in @prop:catz-product. Then $\operatorname{Min}(g)$ is a union of sets $\{y\} \times \mathbb{R}$. So it is $Y \times \mathbb{R}$ with $Y \subseteq Y_c$, and $Y$ is convex, since $\operatorname{Min}(g)$ is convex. If $X$ is complete, then the closed set $\operatorname{Min}(g)$ is complete, and so is $Y$.

Let $hg = gh$. Then $hc$ is again a line with $ghc(t) = hc(t + \ell(g))$. So $h$ maps each line $\{y\} \times \mathbb{R}$ to a line $\{h'(y)\} \times \mathbb{R}$ and $(y, t)$ to $(h'(y), t + \tau_y)$. The distance of two lines $y, y'$ is the distance of $(y, 0)$ and $(y', 0)$, and only points with equal second coordinates realize it. Since $h$ keeps distances, $h'$ is an isometry and $\tau_y = \tau_{y'}$. The map $h^{-1}$ also commutes with $g$, so $h'$ is onto.
:::

::: check chk:catz-strips
1. In the plane with the maximum norm $\max(|x|, |y|)$ the maps $t \mapsto (t, 0)$ and $t \mapsto (t, \sin t)$ are both isometric. Why does this not contradict the flat strip theorem?
2. Let $X = E^2$ and let $c, c_1, c_2$ be three parallel lines with $D_1 = 1$, $D_2 = 2$. Which values can $D_3$ have?
3. Let $g$ be the glide reflection of @ex:catz-isometries. What are $Y$ and $h'$ for $h = g$? What are they for $g^2$ and $h = g$?
:::
