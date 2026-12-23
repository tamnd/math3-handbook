---
title: Isometries
---

How does an isometry $g$ of a CAT(0) space move the points? A translation of the plane moves all points equally far. A rotation has one fixed point, and other points move farther the farther away they are. The function $x \mapsto d(x, gx)$ tells these cases apart.

::: definition def:catz-translation-length (Translation length)
Let $g$ be an isometry of a metric space $X$. Its **translation length** is $\ell(g) = \inf_{x \in X} d(x, gx)$, and $\operatorname{Min}(g)$ is the set of all $x$ with $d(x, gx) = \ell(g)$.
:::

If $h$ is another isometry, then $d(hx, hgh^{-1}hx) = d(x, gx)$. So
$$ \ell(hgh^{-1}) = \ell(g) , \qquad \operatorname{Min}(hgh^{-1}) = h \operatorname{Min}(g) . $$ {#eq:catz-conjugate}
In particular, if $h$ commutes with $g$, then $h$ maps $\operatorname{Min}(g)$ to itself. In a CAT(0) space $g$ maps geodesics to geodesics, so $x \mapsto d(x, gx)$ is convex on each geodesic by @eq:catz-convex. Hence $\operatorname{Min}(g)$ is closed and convex.

::: definition def:catz-semisimple (Semisimple isometry)
An isometry $g$ is a **semisimple isometry** if $\operatorname{Min}(g) \neq \emptyset$. It is elliptic if it has a fixed point, and hyperbolic if it is semisimple with $\ell(g) > 0$.
:::

::: example ex:catz-isometries (Four isometries)
1. The glide reflection $g(x, y) = (x + 1, -y)$ of the plane has $d(p, gp) = \sqrt{1 + 4y^2}$ for $p = (x, y)$. So $\ell(g) = 1$, and $\operatorname{Min}(g)$ is the line $y = 0$ (@fig:catz-axis).
2. Let $g(z) = 2z$ on $\mathbb{H}^2$. By @eq:qiso-half-plane, $\cosh d(z, 2z) = 1 + \frac{|z|^2}{4 (\operatorname{Im} z)^2}$. This is smallest on the imaginary axis, with the value $\frac54 = \cosh \log 2$. So $\ell(g) = \log 2 = 0.693$.
3. For $g(z) = z + 1$ on $\mathbb{H}^2$ we have $\cosh d(z, z + 1) = 1 + \frac{1}{2(\operatorname{Im} z)^2}$. So $\ell(g) = 0$, but $g$ has no fixed point and is not semisimple.
4. A free group acts on the tree of its Cayley graph. A reduced word $w = s_1 \dots s_n$ with $s_1 \neq s_n^{-1}$ moves the vertex $1$ along the letters of $w$, and the images of this path under the powers of $w$ form a line without turns. So $\ell(w) = n$ by part 2 of the next proposition.
:::

::: figure fig:catz-axis {fig=g17-catz-axis width=1.0}
(a) A glide reflection with $\ell(g) = 1$. The point $x$ moves by $1.887$. The way from the midpoint $m$ of $[x, gx]$ over $gx$ to $gm$ has a corner, so $m$ moves less. (b) The map $z \mapsto 2z$ of $\mathbb{H}^2$ moves $i$ by $0.693$ along the axis and $1 + i$ by $0.962$.
:::

A line that $g$ moves along itself by a positive distance, $g c(t) = c(t + a)$, is an axis of $g$.

::: proposition prop:catz-axis (Axes)
Let $g$ be an isometry of a CAT(0) space $X$.

1. If $g$ is hyperbolic, then each point of $\operatorname{Min}(g)$ lies on a geodesic line $c$ with $g c(t) = c(t + \ell(g))$ for all $t$.
2. If a geodesic line $c$ satisfies $g c(t) = c(t + a)$ for all $t$ with $a > 0$, then $g$ is hyperbolic, $\ell(g) = a$, and $c$ lies in $\operatorname{Min}(g)$.
3. If $g$ is semisimple, then $g^n$ is semisimple and $\ell(g^n) = |n|\,\ell(g)$ for each $n \in \mathbb{Z}$.
:::

::: proof
1. Let $x \in \operatorname{Min}(g)$ and $\ell = \ell(g)$. The geodesics $g^n[x, gx]$ for $n \in \mathbb{Z}$ fit together to a path $c \colon \mathbb{R} \to X$ with $c(0) = x$ and $gc(t) = c(t + \ell)$. Let $m = c(\frac{\ell}{2})$ be the midpoint of $[x, gx]$. The part of $c$ from $m$ over $gx$ to $gm$ consists of two geodesics of length $\frac{\ell}{2}$. Since $d(m, gm) \geq \ell$, the triangle inequality is an equality here, and this part of $c$ is a geodesic. So $c$ keeps distances near the parameter $\ell$, and with the powers of $g$ near all multiples of $\ell$. Between them $c$ is a geodesic by its definition. So $c$ is a local geodesic, and by @prop:catz-geodesics it is a geodesic line.
2. Let $y \in X$ and $n \geq 1$. Then
$$ n\, d(y, gy) \geq d(y, g^n y) \geq d(c(0), g^n c(0)) - 2d(y, c(0)) = na - 2d(y, c(0)) . $$
Divide by $n$ and let $n \to \infty$. So $d(y, gy) \geq a$, with equality on $c$.
3. If $g$ has a fixed point, then $g^n$ has the same one. Let $g$ be hyperbolic with the line $c$ of part 1. For $n > 0$ we have $g^n c(t) = c(t + n\ell)$, and part 2 applies to $g^n$. For $n < 0$ use the line $t \mapsto c(-t)$, and for $n = 0$ there is nothing to show.
:::

An isometry can leave a smaller space invariant. Then the translation length can be computed there.

::: lemma lem:catz-invariant (Invariant subsets)
Let $g$ be an isometry of a CAT(0) space $X$, and let $C \subseteq X$ be convex, complete and not empty with $gC = C$. The restriction of $g$ to $C$ has the translation length $\ell(g)$. If $g$ is semisimple, then so is the restriction.
:::

::: proof
Let $\pi$ be the projection to $C$. The nearest point of $gC = C$ to $gx$ is $g\pi(x)$, so $\pi(gx) = g\pi(x)$. By @prop:catz-projection $d(\pi(x), g\pi(x)) \leq d(x, gx)$. So the infimum over $C$ is not larger than $\ell(g)$, and $\pi$ maps $\operatorname{Min}(g)$ to $\operatorname{Min}(g) \cap C$.
:::

For a geometric action the two cases with trouble do not occur: no infimum is missed, and $\ell(g) = 0$ only for elements of finite order.

::: proposition prop:catz-geometric (Elements in a geometric action)
Let a group $G$ act geometrically on a CAT(0) space $X$. Then each $g \in G$ is semisimple. It has a fixed point exactly if its order is finite. So $\ell(g) > 0$ for each element $g$ of infinite order. For each $R > 0$ only finitely many numbers $\ell(g) \leq R$ occur for $g \in G$.
:::

::: proof
Let $X = \bigcup_{h \in G} hK$ with a compact set $K$. Choose $x_n$ with $d(x_n, gx_n) \to \ell(g)$ and $h_n \in G$ with $y_n = h_n^{-1}x_n \in K$. For $g_n = h_n^{-1}gh_n$ we have $d(y_n, g_n y_n) = d(x_n, gx_n)$. So there is a ball $B$ that contains all $y_n$ and all $g_n y_n$, and only finitely many elements of $G$ occur among the $g_n$. We pass to a subsequence for which $g_n = g'$ is constant and $y_n$ converges to a point $y \in K$. Then $d(y, g'y) = \ell(g) = \ell(g')$ by @eq:catz-conjugate, so $g'$ is semisimple. Since $g$ is conjugate to $g'$, it is semisimple too.

If the order of $g$ is finite, then $g$ has a fixed point by @thm:catz-fixed-point, since $X$ is complete (@lem:catz-proper). Conversely let $gx = x$. All powers $g^n$ fix $x$. They are finitely many elements, since the action is geometric. So the order of $g$ is finite.

For the last claim let $\ell(g) \leq R$ and $x \in \operatorname{Min}(g)$. After a conjugation we may assume that $x \in K$. Then $x$ and $gx$ lie in a fixed ball $B$ that depends only on $K$ and $R$. So $g$ is conjugate to one of finitely many elements.
:::

The translation $z \mapsto z + 1$ belongs to the action of $SL(2, \mathbb{Z})$ on $\mathbb{H}^2$. So this action cannot be geometric, as @ex:qiso-modular shows in another way.

::: check chk:catz-isometries
1. Find $\ell(g)$ and $\operatorname{Min}(g)$ for the rotation of the plane by $90$ degrees around $0$, and for the screw motion $g(x, y, z) = (-y, x, z + 1)$ of $E^3$.
2. Let $X$ be a complete CAT(0) space, and let $g^2$ have a fixed point. Why does $g$ have a fixed point?
3. Let $g(z, t) = (z + 1, t + 1)$ on $\mathbb{H}^2 \times \mathbb{R}$. Is $g$ semisimple?
:::
