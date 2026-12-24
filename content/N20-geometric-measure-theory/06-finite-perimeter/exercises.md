---
title: Exercises
---

All sets are measurable, and $U \subset \mathbb{R}^n$ is open.

::: exercise exr:fper-polygon {level=1}
Let $E_k$ be the regular polygon with $k$ corners on the unit circle. Find $P(E_k)$ and its limit for $k \to \infty$. Why does this limit agree with the perimeter of the disc, while the limit for the pixel sets does not?
:::

::: exercise exr:fper-null-set {level=1}
Let $E$ be the open unit disc in the plane without its points with rational coordinates. Find $P(E)$, the topological boundary of $E$, and the reduced boundary of $E$.
:::

::: exercise exr:fper-annulus {level=1}
Let $E = \{ x \in \mathbb{R}^2 : 1 < |x| < 2 \}$. Find $P(E)$ and $\nu_E$. Then find $P(E)$ for the same set in $\mathbb{R}^n$.
:::

::: exercise exr:fper-corner-density {level=1}
A polygon has the interior angle $\beta \ne 180°$ at the corner $x$. Find the density of the polygon at $x$. Is $x$ in the reduced boundary, and is it in the essential boundary?
:::

::: exercise exr:fper-complement {level=2}
Show that $P(E) = P(\mathbb{R}^n \setminus E)$ for every $E$. Let $n \ge 2$ and $P(E) < \infty$. Show that exactly one of the numbers $|E|$ and $|\mathbb{R}^n \setminus E|$ is finite.
:::

::: exercise exr:fper-scaling {level=2}
Let $\lambda > 0$ and $\lambda E = \{ \lambda x : x \in E \}$. Show that $P(\lambda E) = \lambda^{n-1} P(E)$. For which power $q$ does the quotient $P(E) / |E|^q$ not change under scaling? Compute this quotient for a square and for a disc in the plane.
:::

::: exercise exr:fper-infinite {level=2}
Find a set $E \subset \mathbb{R}^2$ of finite area and locally finite perimeter with $P(E) = \infty$. Then find a bounded set for which $P(E; B(0, r)) = \infty$ for every $r > 0$.
:::

::: exercise exr:fper-half-space {level=2}
Let $|E| < \infty$ and $H = \{ x : x \cdot \nu < t \}$ for a unit vector $\nu$ and $t \in \mathbb{R}$. Show that $P(E \cap H) \le P(E)$. Give an example with $|E| = \infty$ for which this is false.
:::

::: exercise exr:fper-rof {level=2}
Let $f = c \, 1_{(0, L)}$ on the line with $c, L > 0$. Find the function $u \in BV(\mathbb{R})$ for which $\int_{\mathbb{R}} (u - f)^2 \, dx + |Du|(\mathbb{R})$ has the least value. For which steps $f$ is $u = 0$?
:::

::: exercise exr:fper-unbounded {level=2}
Let $0 < a < 1$ and $u(x) = \max(|x|^{-a} - 1, 0)$ on $\mathbb{R}^2$. Show that $u \in BV(\mathbb{R}^2)$, and compute $|Du|(\mathbb{R}^2)$ in two ways: with the gradient and with @thm:fper-coarea. Is there an unbounded function in $BV(\mathbb{R})$?
:::

::: exercise exr:fper-max {level=2}
Let $u, v \in L^1_{\mathrm{loc}}(U)$. Show that
$$ |D \max(u, v)|(U) + |D \min(u, v)|(U) \le |Du|(U) + |Dv|(U) . $$
Give an example in which the left side is smaller.
:::

::: exercise exr:fper-graph {level=2}
Let $n \ge 2$, let $D \subset \mathbb{R}^{n-1}$ be open, and let $\psi \colon D \to \mathbb{R}$ be Lipschitz. Let $E = \{ (x', y) : x' \in D, \ y < \psi(x') \}$. Show that $P(E; D \times \mathbb{R}) = \int_D \sqrt{1 + |\nabla \psi|^2} \, dx'$, and find $\nu_E$. Compute this number for $D = (-1, 1)$ and $\psi(x) = |x|$.
:::

::: exercise exr:fper-grid-directions {level=2 compute=true}
Take the problem of @ex:fper-grid with a half-plane whose edge has the slope $\frac12$, and then the slope $\frac13$. Compute the least costs for $h = \frac18$, $\frac1{16}$ and $\frac1{32}$ with four and with eight neighbors. Compare them with $2 \varphi_4$ and $2 \varphi_8$. Is the minimum cut unique?
:::

::: exercise exr:fper-support {level=2}
Let $E$ have locally finite perimeter in $U$.

1. Let $|E \Delta E'| = 0$. Show that $E$ and $E'$ have the same reduced boundary in $U$. Is this true for the topological boundary?
2. Show that the closure of $\partial^*E$ in $U$ is the set of all $x \in U$ with $0 < |E \cap B(x, r)| < |B(x, r)|$ for all small $r > 0$.
:::

::: exercise exr:fper-convex {level=3}
Let $K \subset \mathbb{R}^n$ be closed and convex, and $|E| < \infty$. Show that $P(E \cap K) \le P(E)$. Deduce that $P(K) \le P(E)$ if $K \subset E$. Here $K$ may also be an open convex set.
:::

::: exercise exr:fper-half-density {level=3}
Let $E$ be the union of discs in @ex:fper-dense, and let $Z$ be the union of the circles $\partial B(q_j, 2^{-j})$. Show that $\mathcal{H}^1(E^{(1/2)} \setminus Z) = 0$ and that $0 < \mathcal{H}^1(E^{(1/2)}) \le 2\pi$.
:::

::: exercise exr:fper-lean {level=3 lean=true}
Let $E$ be the union of $k$ disjoint intervals $(a_i, b_i]$, and let $\varphi \in C^1(\mathbb{R})$ with $|\varphi| \le 1$. Show that $\big| \int_E \varphi' \, dx \big| \le 2k$. Show that for bounded intervals with disjoint closures no smaller number than $2k$ works for all $\varphi$. Prove the first part in Lean with Mathlib.
:::

::: exercise exr:fper-discs {level=4 source=ambrosiocasellesmasnoumorel2001}
Let $D_1, D_2, \dots$ be open discs in the plane with the radii $r_j$ and with disjoint closures. Let $\sum_j r_j < \infty$, $E = \bigcup_j D_j$ and $Z = \bigcup_j \partial D_j$.

1. Show that $P(E) = 2\pi \sum_j r_j$ and that $\partial^*E$ and $Z$ differ by a null set for $\mathcal{H}^1$.
2. Find such discs in the unit square for which the topological boundary of $E$ has positive area.
:::

## Talk about it

1. A photo shows a lake with a rough shore. The number of pixels on the shore grows fast when the camera has more pixels. Has the lake a finite perimeter? What can a photo say about this, and what can it not say?
2. The three boundaries $\partial^*E$, $E^{(1/2)}$ and $\partial^eE$ are the same up to a null set. For which question do you take which one?
3. The existence proof in @sec:fper-existence is short. Where is the hard work that it needs, and what does it not say about the set that it finds?

Project: take a photo with two colors that are easy to separate. Fix some pixels as object and some as background, and give a low cost to pairs of neighbors with different colors. Use @alg:fper-min-cut to cut out the object. Then change the costs, and use four and eight neighbors. When does the outline follow the axes of the grid?
