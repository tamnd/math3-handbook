---
title: Exercises
---

::: exercise exr:wtop-unit-vectors {level=1}
Let $e_n$ be the unit vectors. @prop:wtop-orthonormal shows that $e_n \rightharpoonup 0$ in $\ell^2$.

1. Let $1 < p < \infty$. Show that $e_n \rightharpoonup 0$ in $\ell^p$, with @thm:bop-dual-ellp.
2. Show that $e_n \rightharpoonup 0$ in $c_0$, with $c_0^* = \ell^1$ (@sec:bop-dual).
3. Show that $(e_n)$ does not converge weakly in $\ell^1$. Use the functional of $\ell^\infty = (\ell^1)^*$ (@thm:bop-dual-ell1) given by $b = (1, -1, 1, -1, \ldots)$.
:::

::: exercise exr:wtop-operators {level=1}
Let $X$ and $Y$ be normed spaces, and let $T \in B(X, Y)$.

1. Show that $T$ is continuous from $X$ with the weak topology to $Y$ with the weak topology. Find the preimage of a basic set $U(T x_0; g_1, \dots, g_n; \varepsilon)$ of $Y$.
2. Deduce that $x_n \rightharpoonup x$ gives $T x_n \rightharpoonup T x$.
3. Let $T x = (x_2, x_3, \ldots)$ on $\ell^2$. Find the weak limit of $T^n x$ for $x \in \ell^2$, and of $T^n e_{n+1}$.
:::

::: exercise exr:wtop-dirac-sequence {level=1}
Work in $C[0, 1]^*$, the space of the signed Radon measures on $[0, 1]$ (@thm:rmk-dual).

1. Let $u$ satisfy $|u(x) - u(y)| \le L |x - y|$. Show that $|\delta_{1/n}(u) - \delta_0(u)| \le L/n$. For $u(x) = \sqrt{x}$, find $\delta_{1/n}(u) - \delta_0(u)$. So $\delta_{1/n} \to \delta_0$ weak-star with no common rate.
2. Let $\eta_n = n (\delta_{1/n} - \delta_0)$. Show that $\eta_n(u) \to u'(0)$ for each $u \in C^1[0, 1]$, and that $(\eta_n)$ does not converge weak-star in $C[0, 1]^*$.
3. Let $\mu_n = \frac1n \sum_{j=1}^n \delta_{j/n}$, and let $\lambda$ be Lebesgue measure on $[0, 1]$. Show that $\lVert \mu_n - \lambda \rVert = 2$, although $\mu_n \to \lambda$ weak-star.
:::

::: exercise exr:wtop-plane-balls {level=1}
Draw the closed unit balls of $\mathbb{R}^2$ for the norms $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ and $\lVert \cdot \rVert_\infty$, and find their extreme points. In each case check that the ball is the convex hull of its extreme points.
:::

::: exercise exr:wtop-norms {level=2}
1. Let $H$ be a Hilbert space, and let $x_n \rightharpoonup x$ and $\lVert x_n \rVert \to \lVert x \rVert$ in $H$. Show that $\lVert x_n - x \rVert \to 0$. Expand $\lVert x_n - x \rVert^2$ with the inner product.
2. In $\ell^2$, let $x_n = e_1 + t_n e_n$ with real numbers $t_n$. Find the conditions on $(t_n)$ for $x_n \rightharpoonup e_1$, for $\lVert x_n \rVert \to 1$ and for $\lVert x_n - e_1 \rVert \to 0$. Compare with part 1.
3. In $c_0$, show that $x_n = e_1 + e_n$ tends weakly to $e_1$, that $\lVert x_n \rVert = \lVert e_1 \rVert = 1$ for $n \ge 2$, and that $x_n$ does not tend to $e_1$ in norm.
:::

::: exercise exr:wtop-ball-c {level=2}
Let $c$ be the space of the convergent real sequences with the sup norm.

1. Show that the extreme points of $\overline{B}_c$ are the sequences $x$ with $x_k \in \{ -1, 1 \}$ for each $k$ that are constant from some index on. Deduce that $c$ is not isometrically isomorphic to $c_0$, although the two spaces are isomorphic (@prop:bsp-c-c0).
2. Find the extreme points of $\overline{B}_{\ell^\infty}$.
3. Show that the extreme points of $\overline{B}_{\ell^1}$ are the vectors $\pm e_n$. Show that $\overline{B}_{\ell^1}$ is the closure in norm of their convex hull, and compare with @thm:wtop-krein-milman for $\ell^1 = c_0^*$.
:::

::: exercise exr:wtop-not-norm {level=2}
Let $\nu_n$ be the measure on $[0, 1]$ with the density $\sin(2 \pi n x)$, so $\nu_n(u) = \int_0^1 u(x) \sin(2 \pi n x) \, dx$ for $u \in C[0, 1]$.

1. Show that $\nu_n(u) \to 0$ for each $u \in C^1[0, 1]$. Integrate by parts.
2. Show that $\lVert \nu_n \rVert = \int_0^1 |\sin(2 \pi n x)| \, dx = \frac{2}{\pi}$, with @prop:radn-density-parts.
3. Deduce that $\nu_n \to 0$ weak-star in $C[0, 1]^*$, and that $(\nu_n)$ does not converge in norm.
:::

::: exercise exr:wtop-sphere-l2 {level=2}
Let $S$ be the unit sphere of the space.

1. Prove @prop:wtop-sphere-dense. Show first that $\overline{B}_X$ is weakly closed, with @thm:hahn-norming. For $\lVert x_0 \rVert < 1$ and a basic set $U = U(x_0; f_1, \dots, f_n; \varepsilon)$, take $y \ne 0$ with $f_i(y) = 0$ for each $i$, and look at $\lVert x_0 + t y \rVert$ for $t > 0$.
2. In $\ell^2$, let $\lVert x \rVert < 1$. Find $t_n > 0$ with $\lVert x + t_n e_n \rVert = 1$, and show that $x + t_n e_n \rightharpoonup x$. So each point of the ball is a weak limit of a sequence in $S$.
3. In $\ell^1$, let $x_n \in S$ and $x_n \rightharpoonup x$. Show that $\lVert x \rVert = 1$, with Schur's theorem of Section 7.2. Compare with part 1. What does this say about sequences and the weak closure?
:::

::: exercise exr:wtop-direct-nearest {level=2}
1. On $\mathbb{R}^2$ with $\lVert \cdot \rVert_\infty$, find all the points of the line $x_1 = 1$ that are nearest to $0$. So a nearest point need not be unique.
2. In $L^1[0, 1]$, let $A = \{ f : \int_0^1 t f(t) \, dt = 1 \}$. Show that $A$ is closed and convex, that the distance from $0$ to $A$ is $1$, and that no point of $A$ has the norm $1$.
3. In $\ell^1$, let $A = \{ x : \sum_k (1 - 2^{-k}) x_k = 1 \}$. Show again that the distance from $0$ to $A$ is $1$ and is not attained. Compare parts 2 and 3 with @prop:wtop-direct-method and @prop:refl-no-nearest.
:::

::: exercise exr:wtop-mazur {level=3}
1. Deduce part 2 of @thm:wtop-mazur from part 1. Show first that $\overline{\operatorname{conv}} \{ x_n, x_{n+1}, \ldots \}$ is weakly closed and contains $x_m$ for $m \ge n$.
2. Let $u_n \in C[0, 1]$ have a common bound, and let $u_n(t) \to 0$ for each $t$. Show that $u_n \rightharpoonup 0$, with @thm:rmk-dual and the dominated convergence theorem for $|\nu|$.
3. Let $u_n$ be the function with the graph of a tent of height $1$ on $[\frac{1}{n+1}, \frac1n]$, and $0$ elsewhere. Find convex combinations of the $u_n$ that tend to $0$ in norm, as part 2 of @thm:wtop-mazur promises.
4. Let $\varphi \colon X \to (-\infty, \infty]$ be convex, and let each set $\{ \varphi \le c \}$ with $c \in \mathbb{R}$ be closed in norm. Show that $x_n \rightharpoonup x$ gives $\varphi(x) \le \liminf_n \varphi(x_n)$. Apply this to $\varphi(x) = \sum_k k x_k^2$ on $\ell^2$: show that $\varphi$ is the supremum of its partial sums, so that each set $\{ \varphi \le c \}$ is closed, and that $\varphi$ is not continuous at $0$, with $x_n = e_n / \sqrt{n}$. Deduce that $x_n \rightharpoonup x$ and $\varphi(x_n) \le C$ give $\varphi(x) \le C$.
:::

::: exercise exr:wtop-polar-compact {level=3}
1. Let $X$ be a normed space, and let $U$ be a neighbourhood of $0$ in norm, with $\{ \lVert x \rVert < r \} \subseteq U$. Show that $U^\circ \subseteq \frac1r \overline{B}_{X^*}$, and that $U^\circ$ is weak-star closed. Deduce that it is weak-star compact.
2. Let $X$ be a Banach space, and let $C \subseteq X^*$ be weak-star compact. Show that $C$ is bounded. Apply @thm:baire-uniform-boundedness to the functionals $f \in C$, and use that $f \mapsto f(x)$ is continuous on $C$ for each $x$.
3. Let $X$ have infinite dimension, and let $x_1, \dots, x_n \in X$. Show that the polar of $\{ x_1, \dots, x_n \}$ contains a subspace other than $\{ 0 \}$, so that it is not weak-star compact.
4. Let $X$ be a Banach space. Show that $\overline{B}_{X^*}$ is weakly compact exactly when $X$ is reflexive, with @thm:wtop-reflexive-ball and @thm:refl-dual-reflexive.
:::

::: exercise exr:wtop-sequential {level=3}
Prove @prop:wtop-sequential.

1. Show that $d$ is a metric on $\overline{B}_{X^*}$. For $d(f, g) = 0 \Rightarrow f = g$, use that the $x_k$ are dense in $\overline{B}_X$.
2. Show that the identity map from $\overline{B}_{X^*}$ with the weak-star topology to $\overline{B}_{X^*}$ with the metric $d$ is continuous. Deduce part 1 with @thm:tcpt-homeomorphism.
3. Deduce part 2 with @thm:cpt-sequential-equivalence.
:::

::: exercise exr:wtop-minkowski {level=3}
1. Let $A$ be a compact convex subset of $\mathbb{R}^n$. Prove that $A$ is the convex hull of $\operatorname{ext} A$, without a closure, by induction on $n$. For a boundary point $p$ of $A$, take points $q_j \notin A$ with $q_j \to p$, and separate each $q_j$ from $A$ by a functional of norm $1$ (@thm:hahn-separation-strict). Take a limit $\psi$ of a subsequence of these functionals. Then $\psi(p) = \max_A \psi$, and $A_\psi = \{ a \in A : \psi(a) = \psi(p) \}$ lies in a hyperplane. For an interior point, use a line through it.
2. In $\mathbb{R}^3$, let $A$ be the convex hull of the circle $(x - 1)^2 + y^2 = 1$, $z = 0$ and the segment from $(0, 0, -1)$ to $(0, 0, 1)$. Show that $\operatorname{ext} A$ is not closed.
3. Let $A$ be a compact convex set in $X$ with the weak topology, or in $X^*$ with the weak-star topology. Let $F \subseteq A$ be closed, and let $A$ be the closure of $\operatorname{conv} F$. Prove Milman's converse: $\operatorname{ext} A \subseteq F$. For $u \in \operatorname{ext} A \setminus F$, take a closed convex neighbourhood $V$ of $0$ with $u \notin F + V$, and cover $F$ by finitely many sets $x_i + V$ with $x_i \in F$. Show that $A$ is the convex hull of the compact convex sets $A_i$, the closures of $\operatorname{conv}(F \cap (x_i + V))$.
:::

::: exercise exr:wtop-not-metrizable {level=3}
Let $X$ be a normed space of infinite dimension. Prove that the weak topology of $X$ is not metrizable.

1. Let $f, f_1, \dots, f_n \in X^*$, and let $f = 0$ on the intersection of the kernels of the $f_i$. Show that $f$ is a linear combination of the $f_i$.
2. Suppose that a metric gives the weak topology. Each ball about $0$ of radius $\frac1m$ contains a basic set $U(0; f_{m, 1}, \dots, f_{m, k_m}; \varepsilon_m)$. Show that each $f \in X^*$ is a linear combination of the $f_{m, i}$.
3. So $X^*$ is the union of countably many subspaces of finite dimension. Show that this is false, with @prop:bop-dual-complete and @thm:baire-category.
:::

::: exercise exr:wtop-alaoglu-1940 {level=4 source=alaoglu1940}
Alaoglu proved @thm:wtop-alaoglu in 1940. Prove it again with ultrafilters, without Tychonoff's theorem.

1. Let $\mathcal{U}$ be an ultrafilter on $\overline{B}_{X^*}$, and let $x \in X$. Show that the image of $\mathcal{U}$ under $h \mapsto h(x)$ converges to exactly one point of $[-\lVert x \rVert, \lVert x \rVert]$, with @prop:fil-image-ultrafilter and @thm:fil-compact-ultrafilters. Call this point $f(x)$.
2. Show that $f$ is linear with $\lVert f \rVert \le 1$. For $\varepsilon > 0$, find a $g \in \overline{B}_{X^*}$ with $|g(z) - f(z)| < \varepsilon$ for $z = x$, $y$ and $x + y$.
3. Show that $\mathcal{U}$ converges to $f$ in the weak-star topology, and deduce @thm:wtop-alaoglu.
:::

::: exercise exr:wtop-de-branges-1959 {level=4 source=debranges1959}
De Branges's method finds the closure of an algebra that does not separate points. Let $K$ be a compact Hausdorff space, let $\mathcal{A}$ be a subalgebra of $C(K)$ that contains the constants, and let $u \in C(K)$ have $u(s) = u(t)$ for all $s, t$ with $h(s) = h(t)$ for each $h \in \mathcal{A}$.

1. Let $W$ be the set of the proof of @thm:wtop-de-branges, and let $\mu$ be an extreme point of $W$ other than $0$. Show that $|\mu|$ lies on a set $P$ on which each $h \in \mathcal{A}$ is constant, and deduce that $\int u \, d\mu = 0$.
2. Show that $\int u \, d\nu = 0$ for each $\nu \in W$, with @thm:wtop-krein-milman.
3. Deduce that $u$ lies in the closure of $\mathcal{A}$, and describe the closure of $\mathcal{A}$. Show that this gives @thm:wtop-de-branges again.
:::

::: exercise exr:wtop-empirical-compute {level=2 compute=true}
Use @alg:wtop-empirical with $x_0 = 0$.

1. For $\theta = \sqrt2$, compute $c_1, \dots, c_5$ for $n = 10^2$, $10^3$ and $10^4$, and compare them with the bound @eq:wtop-geometric.
2. The same bound holds for the sums with $\sin(2 \pi k x)$. Deduce that each weak-star limit of the empirical measures is Lebesgue measure, with @thm:sw-stone-weierstrass for the trigonometric polynomials on the circle.
3. Compute $c_1, \dots, c_5$ for $\theta = \frac25$ and $n = 10^3$. Find the weak-star limit of the empirical measures in this case.
:::

::: exercise exr:wtop-lean {level=2 lean=true}
In Lean with Mathlib, let `E` be a real normed space. Prove that the closed unit ball of the dual is compact in the weak-star topology, as in @thm:wtop-alaoglu. Use `WeakDual.isCompact_closedBall (𝕜 := ℝ) 0 1`.
:::

::: lean exr:wtop-lean
:::
