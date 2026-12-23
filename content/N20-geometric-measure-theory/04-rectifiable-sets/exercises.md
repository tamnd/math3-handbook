---
title: Exercises
---

Here $1 \le m \le n$, and $F$ is the four-corner set.

::: exercise exr:rcfb-union {level=1}
Show that a countable union of $m$-rectifiable sets is $m$-rectifiable, and that each measurable subset of an $m$-rectifiable set is $m$-rectifiable.
:::

::: exercise exr:rcfb-koch-length {level=1}
The $k$-th stage of the Koch curve over $[0, 1]$ has $4^k$ segments of the length $3^{-k}$. What is the first $k$ for which the length of the stage is more than $100$?
:::

::: exercise exr:rcfb-circle-tangent {level=1}
Let $E$ be the unit circle in the plane. Find $T_xE$ for every $x \in E$. What happens at the points $x \notin E$?
:::

::: exercise exr:rcfb-countable {level=1}
Let $D \subset \mathbb{R}^n$ be countable. Show that $D$ is $1$-rectifiable and purely $1$-unrectifiable. At which points does $D$ have an approximate tangent line?
:::

::: exercise exr:rcfb-product {level=2}
Let $E \subset \mathbb{R}^n$ be $m$-rectifiable. Show that $E \times [0, 1] \subset \mathbb{R}^{n+1}$ is $(m+1)$-rectifiable. First show that $\mathcal{H}^{m+1}(Z \times [0, 1]) = 0$ if $\mathcal{H}^m(Z) = 0$.
:::

::: exercise exr:rcfb-image {level=2}
Let $E \subset \mathbb{R}^n$ be $m$-rectifiable and $f \colon \mathbb{R}^n \to \mathbb{R}^N$ Lipschitz with $N \ge m$. Show that $f(E)$ is $m$-rectifiable. Is the image of a purely $m$-unrectifiable set always purely $m$-unrectifiable?
:::

::: exercise exr:rcfb-infinite {level=2}
Let $E = \mathbb{R} \times \mathbb{Q}$. Show that $E$ is $1$-rectifiable and has infinite length in every ball. Show that for each $x \in \mathbb{R}^2$ and each $r > 0$ the integral in @eq:rcfb-tangent is infinite for some $\varphi \ge 0$.
:::

::: exercise exr:rcfb-bv {level=2}
Let $u \colon [a, b] \to \mathbb{R}$ have the finite total variation $V$ (@def:bv-bounded-variation). Show that its graph $G$ is $1$-rectifiable and $\mathcal{H}^1(G) \le b - a + V$. Use the parameter $s(x) = x + v(x)$, where $v(x)$ is the variation of $u$ on $[a, x]$.
:::

::: exercise exr:rcfb-touching {level=2}
Let $E$ be the union of the parabolas $y = x^2$ and $y = -x^2$. Find the limit in @eq:rcfb-tangent at the point $0$. Does $E$ have an approximate tangent line there? Compare with @cor:rcfb-locality.
:::

::: exercise exr:rcfb-diagonal {level=2}
Show that each of the two diagonals of the unit square meets $F$ in a set of dimension $\frac12$.
:::

::: exercise exr:rcfb-arctan2 {level=2}
Let $h(x, y) = x + 2y$.

1. Show $h(F_k) = [0, 3]$ for every stage $F_k$.
2. Show that there is a countable set $N \subset [0, 3]$ such that each $t \in [0, 3] \setminus N$ is $h(z)$ for exactly one $z \in F$.
3. Is there a set $A \subset F$ with $\mathcal{H}^1(A) > 0$ on which the inverse of $h$ is Lipschitz?
:::

::: exercise exr:rcfb-circles {level=2}
Let $E \subset \mathbb{R}^2$ be the union of all circles with rational centers and rational radii. Show that $E$ is $1$-rectifiable and has infinite length in every ball. Show that nevertheless the parabola $y = x^2$ meets $E$ in a null set.
:::

::: exercise exr:rcfb-projection-length {level=2 compute=true}
Compute the length of the projection of $F_6$ in the directions $(1, q)$ for $q = 1, \dots, 8$. Besides $q = 2$ there is one $q$ for which the length is the same at all stages from $1$ to $6$. Find it, and find the length of the projection of $F$ in this direction.
:::

::: exercise exr:rcfb-half {level=2}
Prove @eq:rcfb-golab with the factor $2$ on the right side, from @thm:rcfb-continua and the theorem of Arzelà and Ascoli. Do not use densities.
:::

::: exercise exr:rcfb-normal-cone {level=3}
1. Find a compact $1$-rectifiable set $E \subset \mathbb{R}^2$ of finite positive length with the following property. For almost every $x \in E$, all $\varepsilon > 0$ and all $r > 0$ there is a point $y \in E \cap B(x, r)$, $y \ne x$, with $|P_T(y - x)| \le \varepsilon |P_{T^\perp}(y - x)|$ for $T = T_xE$.
2. Show that a continuum of finite positive length never has this property.
:::

::: exercise exr:rcfb-density-set {level=3}
Let $E$ be a $1$-rectifiable compact set in the plane with finite length, and let $D(E)$ be the set of all $x \in E$ at which the density $\Theta^1(\mathcal{H}^1 \llcorner E, x)$ does not exist or is not $1$. Show that $D(E)$ is a null set. Find an $E$ for which $D(E)$ is not countable. For this, consider the graph of $x \mapsto d(x, C)$ over $[0, 1]$.
:::

::: exercise exr:rcfb-lean {level=3 lean=true}
In Lean with Mathlib, let `f : X → Y` be Lipschitz with the constant `K` between two metric spaces, and let `s` be a subset of `X`. Prove that `f '' s` has Hausdorff measure `0` in each dimension `d` above `dimH s`. Then prove `dimH (f '' s) ≤ dimH s`, without the theorem of the library that says this.
:::

::: exercise exr:rcfb-inner {level=4 source=eilenbergharrold1943}
Let $E$ be a continuum of finite length. For $x \ne y$ in $E$ let $d_E(x, y)$ be the least constant $\ell$ of @lem:rcfb-arcs, and let $d_E(x, x) = 0$.

1. Show that $d_E$ is a metric on $E$ and that $|x - y| \le d_E(x, y)$.
2. Show that $d_E(x_j, x) \to 0$ if and only if $|x_j - x| \to 0$, for $x_j, x \in E$.
3. Show that any two points $x \ne y$ are joined by a curve $\gamma \colon [0, 1] \to E$ with $d_E(\gamma(s), \gamma(t)) = |s - t| \, d_E(x, y)$ for all $s, t$.
:::

## Talk about it

1. A friend says: "A set of finite length is a curve with some points missing." Which two examples of this chapter answer this?
2. You see a photo of a set in the plane, with a finite number of pixels. Can you tell if the set is rectifiable? What can the beta numbers say?
3. Which proof of this chapter shows best why the scales must be allowed to depend on the point?

Project: take the outline of a coast or a leaf from an image as a set of points. Compute the level sums of @sec:rcfb-computing for several $k$, and compare them with those of a circle and of $F$.
