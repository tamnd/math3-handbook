---
title: Asymptotic cones
---

In @fig:qiso-opening we went away from $\mathbb{Z}^2$, and it began to look like a plane. We now construct the space that is seen from infinitely far away. For a metric space $(X, d)$ the space $(X, \frac1n d)$ is $X$ seen at the scale $n$. We need a limit of these spaces, and the numbers $\frac1n d(x_n, y_n)$ need not converge. An ultrafilter chooses a limit for each bounded sequence.

Let $\omega$ be an [[ultrafilter|ultrafilter]] on $\{1, 2, 3, \dots\}$ that contains all sets with finite complement. By @thm:club-ultrafilter-exists there is one. Let $(a_n)$ be a bounded sequence of real numbers. Then there is exactly one $a \in \mathbb{R}$ with $\{ n : |a_n - a| < \epsilon \} \in \omega$ for all $\epsilon > 0$. We write $a = \lim_\omega a_n$. To find $a$, cut an interval that contains all $a_n$ into halves. For one half the set of the $n$ with $a_n$ in this half is in $\omega$. Go on with this half. The intervals shrink to a point $a$. There is only one $a$, since two disjoint sets are not both in $\omega$. The set $\omega$ is closed under finite intersections, so the usual rules hold for sums, multiples and $\leq$. If $a_n$ converges, then $\lim_\omega a_n$ is the usual limit.

::: definition def:qiso-asymptotic-cone (Asymptotic cone)
Let $(X, d)$ be a metric space and $p \in X$. Take all sequences $(x_n)$ in $X$ for which the numbers $\frac1n d(p, x_n)$ are bounded, and let
$$ d_\omega\big( (x_n), (y_n) \big) = \lim_\omega \frac{d(x_n, y_n)}{n} . $$ {#eq:qiso-cone-metric}
Identify two sequences if this number is $0$. The set of the classes $[x_n]$ with the metric $d_\omega$ is the **asymptotic cone** $\operatorname{Cone}_\omega(X)$.
:::

Another point $p$ gives the same sequences and the same cone. The cone can depend on $\omega$ [@drutukapovich2018, Chapter 10]. The cone of a bounded space is a point.

::: theorem thm:qiso-cone-invariant (Cones of quasi-isometric spaces)
Let $f \colon X \to Y$ be a quasi-isometric embedding with the constants $(L, C)$. Then $\hat f[x_n] = [f(x_n)]$ defines a map $\hat f \colon \operatorname{Cone}_\omega(X) \to \operatorname{Cone}_\omega(Y)$ with
$$ \frac1L d_\omega(\xi, \eta) \leq d_\omega(\hat f(\xi), \hat f(\eta)) \leq L \, d_\omega(\xi, \eta) . $$ {#eq:qiso-cone-map}
If $f$ is a quasi-isometry, then $\hat f$ is a homeomorphism.
:::

::: proof
Divide @eq:qiso-embedding by $n$. We get
$$ \frac1L \frac{d(x_n, y_n)}{n} - \frac{C}{n} \leq \frac{d(f(x_n), f(y_n))}{n} \leq L \frac{d(x_n, y_n)}{n} + \frac{C}{n} . $$
With $y_n = p$ this shows that $(f(x_n))$ is one of the sequences for $Y$ and the base point $f(p)$. The limit $\lim_\omega$ gives @eq:qiso-cone-map, since $\frac{C}{n} \to 0$. So $\hat f$ is well defined, continuous and injective, and its inverse on the image is continuous. If $f$ is a quasi-isometry, let $g$ be a quasi-inverse, and let $[y_n] \in \operatorname{Cone}_\omega(Y)$. Then $x_n = g(y_n)$ gives a point of $\operatorname{Cone}_\omega(X)$, and $d(f(x_n), y_n) \leq C$. So $\hat f[x_n] = [y_n]$.
:::

The error $C$ is gone, and only the factor $L$ is left. In a cone, a quasi-isometry has become a map that we can study by topology.

::: figure fig:qiso-cone {fig=g17-qiso-cone width=1.0}
The ball of radius $n$ around $0$ in $\mathbb{Z}^2$ for the word metric, drawn at the scale $\frac1n$. (a) $n = 1$ with $5$ points. (b) $n = 4$ with $41$ points. (c) $n = 16$ with $545$ points. The line is the unit sphere $|u_1| + |u_2| = 1$ in the cone.
:::

::: example ex:qiso-cone-lattice (The cone of $\mathbb{Z}^k$)
Let $\mathbb{Z}^k$ have the word metric for the standard basis, $d(x, y) = \|x - y\|_1$ with $\|u\|_1 = |u_1| + \dots + |u_k|$. For a sequence with bounded $\frac1n \|x_n\|_1$ let $\Phi[x_n] = \lim_\omega \frac{x_n}{n} \in \mathbb{R}^k$, in each coordinate. The rules for $\lim_\omega$ give
$$ d_\omega([x_n], [y_n]) = \lim_\omega \Big\| \frac{x_n}{n} - \frac{y_n}{n} \Big\|_1 = \big\| \Phi[x_n] - \Phi[y_n] \big\|_1 . $$
So $\Phi$ is well defined and keeps distances. It is onto: for $v \in \mathbb{R}^k$ round each coordinate of $nv$ down to get $x_n$. So $\operatorname{Cone}_\omega(\mathbb{Z}^k)$ is $\mathbb{R}^k$ with the norm $\|\cdot\|_1$, for each $\omega$ (@fig:qiso-cone).
:::

::: corollary cor:qiso-dimension (The dimension of a lattice)
If $\mathbb{Z}^m$ and $\mathbb{Z}^n$ are quasi-isometric, then $m = n$.
:::

::: proof
By @thm:qiso-cone-invariant and @ex:qiso-cone-lattice, $\mathbb{R}^m$ and $\mathbb{R}^n$ are homeomorphic. By @cor:exc-invariance-dimension, $m = n$.
:::

::: check chk:qiso-cones
1. Let $\omega$ contain the set of the even numbers. What is $\lim_\omega (-1)^n$?
2. Which point of $\operatorname{Cone}_\omega(\mathbb{Z}^2)$ is given by $x_n = (\lfloor \sqrt n \rfloor, 3n)$?
3. What is the cone of the half-line $[0, \infty)$?
:::
