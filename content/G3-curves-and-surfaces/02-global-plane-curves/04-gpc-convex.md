---
title: Convex curves and total curvature
---

An ellipse bends always to the same side. A kidney-shaped curve bends to the left on most of its length but to the right in its dent. This section proves that the sign of $\kappa_s$ tells which of the two kinds a simple closed curve is. It then adds up the absolute curvature along a closed curve. In the plane the total is at least $2\pi$, and Fenchel's theorem proves the same bound for closed curves in space.

## Convex curves

::: definition def:gpc-convex-curve (Convex curve)
A simple closed regular plane curve is a **convex curve** if, for each of its points, the curve lies in one of the two closed half planes bounded by the tangent line at that point.
:::

::: lean def:gpc-convex-curve
:::

A circle is convex, since the whole circle lies on the side of each tangent line where the centre is. For a curve $\boldsymbol{\beta}$ by arc length and a fixed parameter $s$, the signed distance from $\boldsymbol{\beta}(u)$ to the tangent line at $\boldsymbol{\beta}(s)$ is the [height function]{.idx}
$$ h_s(u) = \big( \boldsymbol{\beta}(u) - \boldsymbol{\beta}(s) \big) \cdot J\mathbf{T}(s) . $$ {#eq:gpc-height}
It has $h_s(s) = 0$, $h_s'(u) = \mathbf{T}(u) \cdot J\mathbf{T}(s)$, so $h_s'(s) = 0$, and $h_s''(s) = \mathbf{T}'(s) \cdot J\mathbf{T}(s) = \kappa_s(s)$. The curve is convex when, for each $s$, the function $h_s$ is either $\ge 0$ everywhere or $\le 0$ everywhere.

::: theorem thm:gpc-convex (Convex curves and the sign of the curvature)
A simple closed regular plane curve of class $C^2$ is convex if and only if $\kappa_s \ge 0$ everywhere or $\kappa_s \le 0$ everywhere.
:::

::: proof
Let $\boldsymbol{\beta}$ have unit speed and period $L$.

Suppose first that $\kappa_s \ge 0$; for $\kappa_s \le 0$ reverse the curve. Let $\theta$ be an angle function on $\mathbb{R}$. It is nondecreasing, since $\theta' = \kappa_s \ge 0$. By @thm:gpc-hopf, $\theta(s + L) - \theta(s) = \pm 2\pi$, and it is not negative, so it is $2\pi$. Suppose that the curve is not convex. Then for some $s_0$ the height function $h_{s_0}$ takes a positive value and a negative value. It takes its maximum at some $s_1$ and its minimum at some $s_2$, with $h_{s_0}(s_1) > 0 > h_{s_0}(s_2)$. At these points $h_{s_0}' = 0$, so $\mathbf{T}(s_1)$ and $\mathbf{T}(s_2)$ are orthogonal to $J\mathbf{T}(s_0)$, that is, equal to $\pm\mathbf{T}(s_0)$. Of the three vectors $\mathbf{T}(s_0), \mathbf{T}(s_1), \mathbf{T}(s_2)$, two are equal. Call their parameters $a < b$, with $b < a + L$. Then $\theta(b) - \theta(a)$ is a multiple of $2\pi$ in $[0, 2\pi]$, since $\theta$ is nondecreasing and $\theta(a + L) = \theta(a) + 2\pi$. If it is $0$, $\theta$ is constant on $[a, b]$. If it is $2\pi$, $\theta$ is constant on $[b, a + L]$. In both cases $\mathbf{T}$ is constant on an arc from one of the two points to the other, so their difference is a multiple of $\mathbf{T}(s_0)$. Then $h_{s_0}(a) = h_{s_0}(b)$. But the three values $0$, $h_{s_0}(s_1)$ and $h_{s_0}(s_2)$ are distinct, a contradiction.

Conversely, suppose that the curve is convex. For each $s$ let $\sigma(s) = 1$ if $h_s \ge 0$ everywhere and $\sigma(s) = -1$ if $h_s \le 0$ everywhere. Both cannot hold. Otherwise the whole curve lies on the tangent line at $\boldsymbol{\beta}(s)$, so $\mathbf{T} = \pm\mathbf{T}(s)$ everywhere, and by continuity $\mathbf{T}$ is constant. Then $\boldsymbol{\beta}(u) = \boldsymbol{\beta}(0) + u\mathbf{T}$ is not periodic. The set where $\sigma = 1$ is closed. If $s_k \to s$ and $h_{s_k}(u) \ge 0$ for all $u$ and $k$, then $h_s(u) \ge 0$ in the limit. In the same way the set where $\sigma = -1$ is closed. The two sets are disjoint and cover $\mathbb{R}$, so $\sigma$ is continuous and therefore constant. Say $\sigma = 1$. Then each $h_s$ has a minimum at $u = s$, so $\kappa_s(s) = h_s''(s) \ge 0$. If $\sigma = -1$, then $\kappa_s \le 0$ in the same way.
:::

The theorem needs the curve to be simple. The limaçon $r = \frac12 + \cos t$ has $\kappa_s > 0$ everywhere, as @sec:gpc-four-vertex computes, but it crosses itself, and its inner loop lies on both sides of some of its tangent lines. @fig:gpc-convex compares a convex curve with a simple curve that is not convex.

::: figure fig:gpc-convex {fig=g3-gpc-convex width=1.0}
Left: an oval, with its tangent line at one point, and the whole curve on one side. Middle: a simple curve with a dent. The tangent line at $\boldsymbol{\beta}(s_0)$ crosses the curve, and the points $s_1$ and $s_2$ of the proof of @thm:gpc-convex have tangents parallel to it. Right: $\kappa_s$ along each curve, as a function of $s/L$. It changes sign only for the curve with the dent.
:::

## Total curvature of plane curves

::: definition def:gpc-total-curvature (Total curvature)
The **total curvature** of a closed regular curve $\boldsymbol{\beta}$ of class $C^2$ and length $L$, in the plane or in space, is $\int_0^L \kappa(s)\,ds$, where $\kappa \ge 0$ is its curvature.
:::

::: lean def:gpc-total-curvature
:::

For a plane curve, $\kappa = \lvert \kappa_s \rvert$, and the total curvature is the total turning of the tangent with every turn counted as positive.

::: corollary cor:gpc-plane-total (Total curvature of plane curves)
A closed regular plane curve of class $C^2$ with rotation index $n$ has the total curvature at least $2\pi\lvert n \rvert$. A simple closed curve has the total curvature at least $2\pi$, with equality if and only if it is convex.
:::

::: proof
By @eq:gpc-index-integral, $2\pi\lvert n \rvert = \lvert \int_0^L \kappa_s\,ds \rvert \le \int_0^L \lvert \kappa_s \rvert\,ds$. For a simple closed curve $\lvert n \rvert = 1$ by @thm:gpc-hopf. For a continuous function $f$, the equality $\lvert \int f \rvert = \int \lvert f \rvert$ holds if and only if $f \ge 0$ everywhere or $f \le 0$ everywhere. With $f = \kappa_s$, @thm:gpc-convex finishes the proof.
:::

## The tangent indicatrix and Fenchel's theorem

For a curve in space, the curvature has no sign and the rotation index has no meaning. The total curvature still has a meaning, and its bound $2\pi$ still holds. The proof looks at the unit tangent as a curve on the sphere.

::: definition def:gpc-tangent-indicatrix (Tangent indicatrix)
The **tangent indicatrix** of a unit speed curve $\boldsymbol{\beta}$ in $\mathbb{R}^3$ is the curve $\mathbf{T} = \boldsymbol{\beta}'$ on the unit sphere $S^2$. @fig:gpc-indicatrix shows an example.
:::

::: lean def:gpc-tangent-indicatrix
:::

If $\boldsymbol{\beta}$ is closed and of class $C^2$, the indicatrix is a closed curve of class $C^1$, and its length is $\int_0^L \lVert \mathbf{T}' \rVert\,ds = \int_0^L \kappa\,ds$, the total curvature of $\boldsymbol{\beta}$. It may stop where $\kappa = 0$, so it need not be regular. The proof of Fenchel's theorem needs two facts about curves on the sphere.

::: lemma lem:gpc-sphere-distance (Curves on the sphere are at least as long as great circle arcs)
Let $\mathbf{c} : [0, t_1] \to S^2$ be of class $C^1$ with length $\ell$. Then $\arccos\big(\mathbf{c}(0) \cdot \mathbf{c}(t_1)\big) \le \ell$.
:::

::: proof
Let $\mathbf{p} = \mathbf{c}(0)$, $\phi(t) = \mathbf{p} \cdot \mathbf{c}(t)$, $f = \arccos\phi$, and let $\ell(t)$ be the length of $\mathbf{c}$ on $[0, t]$. Where $\lvert \phi \rvert < 1$, $f$ is differentiable with $f' = -\phi'/\sqrt{1 - \phi^2}$. Since $\mathbf{c} \cdot \mathbf{c} = 1$, the vector $\mathbf{c}'$ is orthogonal to $\mathbf{c}$. So $\phi' = (\mathbf{p} - \phi\mathbf{c}) \cdot \mathbf{c}'$, and $\lVert \mathbf{p} - \phi\mathbf{c} \rVert^2 = 1 - \phi^2$. By the Cauchy-Schwarz inequality, $\lvert f' \rvert \le \lVert \mathbf{c}' \rVert = \ell'$ there.

Suppose that $f(t_1) > \ell(t_1)$. Let $t_0$ be the largest $t \le t_1$ with $f(t) \le \ell(t)$; it exists because $f(0) = 0 = \ell(0)$, and $f(t_0) = \ell(t_0)$ by continuity. On $(t_0, t_1]$ we have $f > \ell \ge 0$, so $\phi < 1$. Let $t_2$ be the first point of $(t_0, t_1]$ with $\phi(t_2) = -1$, or $t_2 = t_1$ if there is none. On $(t_0, t_2)$, $f - \ell$ is differentiable with a derivative $\le 0$. By the mean value theorem, $f(t_2) - \ell(t_2) \le f(t_0) - \ell(t_0) = 0$. This contradicts $f > \ell$ on $(t_0, t_1]$.
:::

::: lemma lem:gpc-hemisphere (Short closed curves lie in a hemisphere)
A closed curve of class $C^1$ on $S^2$ with length $\ell < 2\pi$ lies in an open hemisphere $\{ \mathbf{x} \in S^2 : \mathbf{x} \cdot \mathbf{m} > 0 \}$ for some unit vector $\mathbf{m}$.
:::

::: proof
Let $\mathbf{p}$ be the start point. By the intermediate value theorem there is a point $\mathbf{q}$ of the curve that divides it into two arcs from $\mathbf{p}$ to $\mathbf{q}$, each of length $\ell/2 < \pi$. By @lem:gpc-sphere-distance, $\arccos(\mathbf{p} \cdot \mathbf{q}) < \pi$, so $\mathbf{q} \ne -\mathbf{p}$. Let $\mathbf{m} = (\mathbf{p} + \mathbf{q})/\lVert \mathbf{p} + \mathbf{q} \rVert$, the midpoint of the short great circle arc from $\mathbf{p}$ to $\mathbf{q}$. Then $\mathbf{p} \cdot \mathbf{m} = (1 + \mathbf{p} \cdot \mathbf{q})/\lVert \mathbf{p} + \mathbf{q} \rVert > 0$.

Suppose that the curve leaves the open hemisphere about $\mathbf{m}$. By the intermediate value theorem it then meets the great circle $\mathbf{x} \cdot \mathbf{m} = 0$, at a point $\mathbf{r}$ on one of the two arcs. Say that this arc has the lengths $a$ from $\mathbf{p}$ to $\mathbf{r}$ and $b$ from $\mathbf{r}$ to $\mathbf{q}$, so $a + b = \ell/2$. Let $R\mathbf{x} = 2(\mathbf{x} \cdot \mathbf{m})\mathbf{m} - \mathbf{x}$ be the rotation by $\pi$ about the axis $\mathbf{m}$. Since $\lVert \mathbf{p} + \mathbf{q} \rVert^2 = 2(1 + \mathbf{p} \cdot \mathbf{q})$, we get $R\mathbf{q} = \mathbf{p}$, and $R\mathbf{r} = -\mathbf{r}$. The image under $R$ of the arc from $\mathbf{r}$ to $\mathbf{q}$ runs from $-\mathbf{r}$ to $\mathbf{p}$ with the length $b$. Follow the arc from $\mathbf{r}$ back to $\mathbf{p}$, and then this image backwards from $\mathbf{p}$ to $-\mathbf{r}$. This curve joins $\mathbf{r}$ to $-\mathbf{r}$ with length $a + b < \pi$. But $\arccos(\mathbf{r} \cdot (-\mathbf{r})) = \pi$, which contradicts @lem:gpc-sphere-distance.
:::

::: theorem thm:gpc-fenchel (Fenchel's theorem)
A closed regular curve of class $C^2$ in $\mathbb{R}^3$ has the total curvature at least $2\pi$. A plane convex curve has the total curvature exactly $2\pi$.
:::

::: proof
Let $\boldsymbol{\beta}$ have unit speed and length $L$. Since $\boldsymbol{\beta}$ is closed, $\int_0^L \mathbf{T}\,ds = \boldsymbol{\beta}(L) - \boldsymbol{\beta}(0) = \mathbf{0}$. Suppose that the total curvature, the length of the indicatrix, is less than $2\pi$. By @lem:gpc-hemisphere there is a unit vector $\mathbf{m}$ with $\mathbf{T} \cdot \mathbf{m} > 0$ everywhere. Then $\int_0^L \mathbf{T} \cdot \mathbf{m}\,ds > 0$, which contradicts $\int_0^L \mathbf{T}\,ds = \mathbf{0}$. The second claim is @cor:gpc-plane-total.
:::

Fenchel proved more: the total curvature is exactly $2\pi$ only for plane convex curves [@fenchel1929]. We do not prove this part. Twenty years later Fáry and Milnor found the next bound, for knots. A closed curve in space without self-crossings is knotted if no deformation through such curves carries it to a circle. A precise statement needs the language of topology.

::: theorem thm:gpc-fary-milnor (Fáry-Milnor)
A knotted closed curve in $\mathbb{R}^3$ has the total curvature greater than $4\pi$ [@fary1949; @milnor1950].
:::

::: figure fig:gpc-indicatrix {fig=g3-gpc-indicatrix width=1.0}
Left: the closed curve $(\cos t, \sin t, 0.6\sin 2t)$ in space. Right: its tangent indicatrix on the unit sphere, dotted where it is behind the sphere. The indicatrix has the length $8.95 > 2\pi$, and it does not lie in any open hemisphere.
:::

::: check chk:gpc-convex
1. Show that the ellipse $(\cos t, 2\sin t)$ is a convex curve, with @thm:gpc-convex.
2. Find the total curvature of the boundary of a stadium: two half circles of radius $1$ joined by two segments of length $3$. The curve is only of class $C^1$; compute $\int \lvert \kappa_s \rvert\,ds$ piece by piece.
3. A closed space curve has $\kappa \le 1$ everywhere. Show that its length is at least $2\pi$.
:::
