---
title: Exercises
---

::: exercise exr:jhne-rectangle {level=1}
Show that the largest ellipse in the rectangle $[-a, a] \times [-b, b]$ is $x^2/a^2 + y^2/b^2 \le 1$.
:::

::: exercise exr:jhne-polygon {level=1}
Let $P$ be the regular $m$-gon, $m \ge 3$, whose edges touch the unit circle at $u_k = (\cos(2\pi k/m), \sin(2\pi k/m))$. Show that the weights $c_k = 2/m$ give a John decomposition, and find $\mathcal{E}_P$.
:::

::: exercise exr:jhne-trace {level=1}
Let $u_1, \dots, u_m$ and $c_1, \dots, c_m$ form a John decomposition of the identity in $\mathbb{R}^n$.

1. Show that $m \ge n + 1$.
2. Suppose that only $\sum_i c_i u_i u_i^T = I$ is known. Show that it allows $m = n$ only if the $u_i$ form an orthonormal basis and all $c_i = 1$.
3. Let $m = n + 1$. Show that $c_i = n/(n + 1)$ and $\langle u_i, u_j \rangle = -1/n$ for $i \ne j$. Hint: look at the vectors $\sqrt{c_i} (u_i, 1/\sqrt{n})$ in $\mathbb{R}^{n+1}$.
:::

::: exercise exr:jhne-hexagon {level=1}
Compute the volume ratio of a disc and of a regular hexagon, and give the weights of a John decomposition for the hexagon.
:::

::: exercise exr:jhne-half-disc {level=1}
Let $K$ be the half-disc $x^2 + y^2 \le 1$, $y \ge 0$. Show that the largest ellipse in $K$ is $x^2/a^2 + (y - b)^2/b^2 \le 1$ with $a^2 = 2/3$ and $b^2 = 2/9$. Use @exr:jhne-symmetry, find the points of contact, and check that they lie on the arc and on the base. What part of the area of $K$ does the ellipse fill?
:::

::: exercise exr:jhne-compute-khachiyan {level=2 compute=true}
Run Khachiyan's method for the points $(0, 0)$, $(4, 0)$, $(5, 2)$, $(2, 4)$, $(0, 2)$ with $\varepsilon = 0.1$, $0.01$ and $0.001$. Report the number of steps, the center and the area, and compare with @thm:jhne-khachiyan. Which point gets a weight near $0$, and why? Give an interval for the least area.
:::

::: exercise exr:jhne-symmetry {level=2}
Let $T$ be an invertible affine map with $TK = K$. Show that $T\mathcal{E}_K = \mathcal{E}_K$. Conclude that $\mathcal{E}_K$ has the center $0$ if $K = -K$, and that $\mathcal{E}_K$ is a disc if $K$ is a regular polygon with the center $0$.
:::

::: exercise exr:jhne-square-disc {level=2}
Show that the Banach-Mazur distance between the square $[-1, 1]^2$ and the disc $B$ is $\sqrt{2}$. Hint: compare the areas of a parallelogram around $B$ and of a parallelogram in $\lambda B$.
:::

::: exercise exr:jhne-lean-cube {level=2 lean=true}
State and prove in Lean that the $2n$ vectors $\pm e_i$ with the weights $1/2$ satisfy $\sum_i c_i u_i u_i^T = I$ and $\sum_i c_i u_i = 0$.
:::

::: exercise exr:jhne-holder {level=2}
Derive from @thm:jhne-brascamp-lieb with $n = 1$ the inequality $\int \prod_i f_i^{c_i} \le \prod_i (\int f_i)^{c_i}$ for $c_i > 0$ with $\sum_i c_i = 1$. Deduce Hölder's inequality $\int |gh| \le \|g\|_p \|h\|_q$ for $1/p + 1/q = 1$.
:::

::: exercise exr:jhne-three-directions {level=2}
Show that for measurable $F, G, H \ge 0$ on $\mathbb{R}$,
$$ \int_{\mathbb{R}} \int_{\mathbb{R}} F(s) G(t) H(s + t) \, ds \, dt \le \frac{\sqrt{3}}{2} \|F\|_{3/2} \|G\|_{3/2} \|H\|_{3/2} , $$
and that Gaussian functions give equality.
:::

::: exercise exr:jhne-cross-lowner {level=2}
Let $C = \operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$. Show that the Löwner ellipsoid of $C$ is $B$ and that $\mathcal{E}_C = n^{-1/2} B$. So the two ellipsoids of $C$ differ by the factor $\sqrt{n}$.
:::

::: exercise exr:jhne-few-points {level=2}

1. Let $K = -K$ with $\mathcal{E}_K = B$, and let the contact points of $K$ be exactly the $2n$ points $\pm u_1, \dots, \pm u_n$. Show that the $u_j$ are orthonormal and that $K \subseteq U [-1, 1]^n$ for the orthogonal matrix $U$ with the columns $u_j$.
2. Let $K$ be the regular hexagon around $B$. Show that no two pairs of its contact points carry a John decomposition, so that a decomposition needs all three pairs.
:::

::: exercise exr:jhne-polar-ellipsoids {level=3}
For a convex body $K$ with $0$ in its interior let $K^\circ = \{ y : \langle x, y \rangle \le 1 \text{ for all } x \in K \}$. Show that $(AB)^\circ = A^{-1} B$ for a positive definite $A$. Let $K = -K$. Show that the Löwner ellipsoid of $K^\circ$ is $(\mathcal{E}_K)^\circ$.
:::

::: exercise exr:jhne-gaussian-equality {level=3}
Let $\sum_i c_i u_i u_i^T = I$ as in @thm:jhne-brascamp-lieb.

1. Show that $f_i(t) = e^{-\lambda t^2}$, with one $\lambda > 0$ for all $i$, gives equality.
2. Show that $f_i(t) = e^{-\pi (t - a_i)^2}$ gives equality if and only if $a_i = \langle z, u_i \rangle$ for all $i$, for some $z \in \mathbb{R}^n$.
:::

::: exercise exr:jhne-cube-section {level=3}
Let $H \subseteq \mathbb{R}^n$ be a subspace of dimension $k$, and let $y \in \mathbb{R}^n$. Show that $(H + y) \cap [-1/2, 1/2]^n$ has the $k$-dimensional volume at most $(n/k)^{k/2}$. Hint: for the orthogonal projection $P$ onto $H$ take $u_i = Pe_i / |Pe_i|$ and $c_i = |Pe_i|^2$, and leave out the $i$ with $Pe_i = 0$.
:::

::: exercise exr:jhne-near-simplex {level=3}
Let $n = 2$, let $\mathcal{E}_K = B$, and let $P$ be the regular triangle with $\mathcal{E}_P = B$.

1. Show that no open arc of the unit circle of length more than $2\pi/3$ misses all points of a John decomposition. Hint: use the moments of order $1$ and $2$ with $q(x) = (x + \cos a)(1 - x)$.
2. Deduce $\operatorname{vol}(K) \le 3\sqrt{3}$, with equality only if $K$ is a rotation of $P$.
3. Show: for each $\varepsilon > 0$ there is $\delta > 0$ such that $\operatorname{vol}(K) \ge 3\sqrt{3} - \delta$ implies $d_H(K, RP) \le \varepsilon$ for a rotation $R$.
:::

::: exercise exr:jhne-barthe-reverse {level=4 source=barthe1998}
Barthe proves a reverse form of @thm:jhne-brascamp-lieb [@barthe1998, Theorem 5]: if $\sum_i c_i u_i u_i^T = I$, then
$$ \int_{\mathbb{R}^n}^{*} \sup \Big\{ \prod_i f_i(\theta_i)^{c_i} : x = \sum_i c_i \theta_i u_i \Big\} \, dx \ge \prod_i \Big( \int f_i \Big)^{c_i} , $$
where $\int^*$ is the outer integral, the infimum of $\int g$ over measurable $g$ above the integrand. Prove it for $f_i$ as in step 1 of the proof of @thm:jhne-brascamp-lieb. Hint: use the inverse maps $G^{-1}$ and $F_i^{-1} \circ G$.
:::

## Talk about it

1. Why does the proof of @thm:jhne-john need the gain of order $t$, and not only $\det(I + tH) \le 1$?
2. Which results of this chapter change if we use the least ellipsoid around $K$ in place of the largest one in it?
3. Explain to a friend why the Gaussian functions are the extreme case of @thm:jhne-brascamp-lieb.

Project: extend the program to compute the John ellipsoid of a polygon given by its edges, and test it on the half-disc cut by many lines.
