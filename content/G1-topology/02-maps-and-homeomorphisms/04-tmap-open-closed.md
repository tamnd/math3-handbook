---
title: Open and closed maps
---

A continuous map pulls open sets back to open sets. The maps that push open sets forward form a second class, and it is not the same class.

::: definition def:tmap-open-map (Open map)
A map $f \colon X \to Y$ is an **open map** when $f(U)$ is open in $Y$ for each open set $U$ of $X$.
:::

::: lean def:tmap-open-map
:::

::: definition def:tmap-closed-map (Closed map)
A map $f \colon X \to Y$ is a **closed map** when $f(F)$ is closed in $Y$ for each closed set $F$ of $X$.
:::

::: lean def:tmap-closed-map
:::

Images keep unions, $f(\bigcup_i U_i) = \bigcup_i f(U_i)$, so $f$ is open when $f(B)$ is open for each $B$ in a basis of $X$. Images do not keep intersections or complements, and this is why open and closed maps differ, while for preimages the two notions agree.

::: proposition prop:tmap-open-bijection (Open bijections)
For a continuous bijection $f \colon X \to Y$ these are equivalent: $f$ is a homeomorphism; $f$ is open; $f$ is closed.
:::

::: proof
The inverse $g = f^{-1}$ has $g^{-1}(U) = f(U)$ for each $U \subseteq X$. So $g$ is continuous exactly when $f(U)$ is open for each open $U$, that is, when $f$ is open. By (2) of @thm:tmap-equivalent-forms, $g$ is continuous exactly when $f(F)$ is closed for each closed $F$, that is, when $f$ is closed.
:::

::: lean prop:tmap-open-bijection
:::

::: example ex:tmap-projection (The projection of the plane)
Let $p(x, y) = x$ from $\mathbb{R}^2$ to $\mathbb{R}$. The open rectangles $(a, b) \times (c, d)$ form a basis of $\mathbb{R}^2$, and $p$ maps each of them onto the open interval $(a, b)$. So $p$ is open. The hyperbola $H = \{ (x, y) : xy = 1 \}$ is closed, as the preimage of the closed set $\{ 1 \}$ under the continuous map $xy$. Its image $p(H) = \mathbb{R} \setminus \{ 0 \}$ is not closed, as in @fig:tmap-projection. So $p$ is not closed.
:::

::: figure fig:tmap-projection {fig=g1-tmap-projection width=0.45}
The hyperbola $xy = 1$ is closed in the plane, and its projection to the $x$-axis is $\mathbb{R} \setminus \{ 0 \}$, which is not closed. The point $0$ is a limit of the image and not in it.
:::

The three properties are independent. The map $x \mapsto x^2$ on $\mathbb{R}$ is continuous and closed (@exr:tmap-open-closed-examples), and it is not open, since it maps $\mathbb{R}$ onto $[0, \infty)$. The inclusion of $[0, 1]$ in $\mathbb{R}$ is continuous and closed and not open. The identity map from $\mathbb{R}$ with its usual topology to $\mathbb{R}$ with the discrete topology is open and closed, since each set of the target is open and closed. It is not continuous, since $\{ 0 \}$ is open in the target and not in the domain.

::: check chk:tmap-open-closed
1. Show that the exponential map $\mathbb{R} \to \mathbb{R}$ is open and not closed.
2. Let $f \colon X \to Y$ be any map and let $Y$ have the discrete topology. Show that $f$ is open and closed.
3. Show that the composite of two open maps is open.
:::
