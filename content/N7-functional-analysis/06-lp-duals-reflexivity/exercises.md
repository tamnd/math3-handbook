---
title: Exercises
---

::: exercise exr:refl-norming-x {level=1}
In $L^3[0, 1]$ let $f(t) = t$. Find $\lVert f \rVert_3$ and the norming function $u_f$ of @def:refl-norming. Check that $\lVert u_f \rVert_{3/2} = 1$ and $\int_0^1 f u_f = \lVert f \rVert_3$. Then regard $u_f$ as a vector of $L^{3/2}$, and find its norming function in $L^3$.
:::

::: exercise exr:refl-c-attain {level=1}
Let $\psi(x) = \sum_{k \ge 1} 2^{-k} x_k$.

1. Show that $\psi$ has the norm $1$ on $\ell^\infty$ and on the space $c$ of convergent sequences, and that it attains its norm on both.
2. Let $x_0 = e_1$. Find the distance from $x_0$ to $\ker \psi$ in $c$ and in $c_0$. In each space, find all the points of $\ker \psi$ at this distance.
3. The space $c$ is not reflexive. Explain why part 1 does not contradict James's theorem of Section 6.7.
4. Let $\chi(x) = \psi(x) - \lim_k x_k$ on $c$. Show that $\lVert \chi \rVert = 2$, and that $\chi$ does not attain its norm.
:::

::: exercise exr:refl-finite-dim {level=1}
Let $X$ be a normed space of the finite dimension $n$. Show that $X^*$ and $X^{**}$ have the dimension $n$, and that the canonical embedding $J$ is onto. So $X$ is reflexive.
:::

::: exercise exr:refl-l1-not-attained {level=1}
Let $\varphi(f) = \int_0^1 t f(t) \, dt$.

1. On $L^1[0, 1]$, show that $\lVert \varphi \rVert = 1$, and that no $f$ with $\lVert f \rVert_1 \le 1$ has $\varphi(f) = 1$.
2. On $L^p[0, 1]$ with $1 < p < \infty$, find $\lVert \varphi \rVert$ and the $f$ in the unit ball with $\varphi(f) = \lVert \varphi \rVert$.
:::

::: exercise exr:refl-functional-norms {level=1}
Let $w(t) = \cos(\pi t)$ and $\varphi(f) = \int_0^1 f w$. Find the norm of $\varphi$ on $L^1[0, 1]$, on $L^2[0, 1]$, on $L^\infty[0, 1]$ and on $C[0, 1]$. On which of the four spaces does $\varphi$ attain its norm?
:::

::: exercise exr:refl-half-line {level=1}
On $(0, \infty)$ with the Lebesgue measure, let $\varphi(f) = \int_0^\infty e^{-t} f(t) \, dt$.

1. For $1 < p < \infty$, find $\lVert \varphi \rVert$ on $L^p(0, \infty)$ and the $f$ with $\lVert f \rVert_p = 1$ where it is attained.
2. Find $\lVert \varphi \rVert$ on $L^1(0, \infty)$ and on $L^\infty(0, \infty)$. Is it attained?
:::

::: exercise exr:refl-bidual-c {level=2}
Let $c$ be the space of convergent sequences with $\lVert \cdot \rVert_\infty$. By @exr:bop-dual-c, each $f \in c^*$ is $f_a(x) = a_0 \lim x + \sum_{k \ge 1} a_k x_k$ for exactly one $a = (a_0, a_1, \ldots) \in \ell^1(\mathbb{N}_0)$, and $\lVert f_a \rVert = \lVert a \rVert_1$.

1. Show that $c^{**}$ is isometric to $\ell^\infty(\mathbb{N}_0)$, where $b$ acts by $f_a \mapsto \sum_{k \ge 0} a_k b_k$.
2. Find the sequence $b$ that corresponds to $J x$ for $x \in c$.
3. Show that $J(c)$ is the set of the $b$ with $b_k \to b_0$. Find a $b$ outside $J(c)$, and the functional on $c^*$ that it gives.
4. Let $T x = (\lim x, x_1 - \lim x, x_2 - \lim x, \ldots)$ be the isomorphism of $c$ onto $c_0$ of @prop:bsp-c-c0. By part 1 and @prop:refl-c0-bidual, $T^{**}$ maps $\ell^\infty(\mathbb{N}_0)$ into $\ell^\infty$. Find $T^{**} b$, and show that $T^{**}$ maps $J(c)$ onto $J(c_0) = c_0$. Deduce again that $c$ is not reflexive.
5. Let $b = (0, 1, 1, \ldots)$. Show that the distance from $b$ to $J(c)$ is $\frac12$. Find the distance from $T^{**} b$ to $c_0$ in $\ell^\infty$, and compare it with the distance from $\mathbf{1}$ to $c_0$. Deduce that $\lVert T^{**} \rVert \ge 2$.
:::

::: exercise exr:refl-l1-dual {level=2}
Prove @thm:refl-l1-dual for the Lebesgue measure on $[0, 1]$. Let $\varphi \in L^1[0, 1]^*$.

1. Show that $\nu(A) = \varphi(\mathbf{1}_A)$ is a signed measure with $\nu \ll m$, and find an integrable $g$ with $\varphi(\mathbf{1}_A) = \int_A g$.
2. Show that $|g| \le \lVert \varphi \rVert$ almost everywhere.
3. Show that $\varphi = \varphi_g$ and $\lVert g \rVert_\infty = \lVert \varphi \rVert$.
4. Let $\mu$ be the counting measure on the Borel sets of $[0, 1]$, which is not $\sigma$-finite, and let $N \subseteq [0, 1]$ be a set that is not a Borel set. Show that $\varphi(f) = \sum_{t \in N} f(t)$ is a bounded functional on $L^1(\mu)$, and that it is not $\varphi_g$ for any $g \in L^\infty(\mu)$.
:::

::: exercise exr:refl-subspace {level=2}
Prove @thm:refl-subspace. Let $\Phi \in M^{**}$.

1. Show that $\tilde\Phi(f) = \Phi(f|_M)$ defines a $\tilde\Phi \in X^{**}$, so $\tilde\Phi = J x$ for some $x \in X$.
2. Show that $x \in M$. If $x \notin M$, use @prop:hahn-distance.
3. Show that $\Phi = J_M x$, where $J_M$ is the canonical embedding of $M$. Each $h \in M^*$ extends to $X$ by @thm:hahn-norming.
:::

::: exercise exr:refl-ell1-explicit {level=2}
By @thm:bop-dual-ell1, $(\ell^1)^{**}$ is $(\ell^\infty)^*$, and $J x$ is $\varphi_x(b) = \sum_k x_k b_k$. By @exr:hahn-ellinfty-annihilator, each $\Phi \in (\ell^\infty)^*$ is $\Phi = \varphi_x + \Psi$ in exactly one way, with $x_k = \Phi(e_k)$, $x \in \ell^1$, and $\Psi = 0$ on $c_0$.

1. Show that $\lVert \Phi \rVert = \lVert x \rVert_1 + \lVert \Psi \rVert$.
2. Show that the distance from $\Phi$ to $J(\ell^1)$ is $\lVert \Psi \rVert$, and that $J x$ is the only nearest point.
3. Let $\Phi$ be a Banach limit. Find $x$, $\lVert \Phi - J x \rVert$ and the distance from $\Phi$ to $J(\ell^1)$. Deduce that $\ell^1$ is not reflexive.
4. For the counting measure on $\mathbb{N}$, @thm:refl-ba writes $\Phi$ through the set function $\lambda(A) = \Phi(\mathbf{1}_A)$. Show that $\lambda$ is countably additive exactly when $\Psi = 0$.
:::

::: exercise exr:refl-compute {level=2 compute=true}
Use the package of @alg:refl-modulus.

1. Compute $\delta_X(\varepsilon)$ for $\ell^p$ in the plane with $p = 3$ and $p = 4$, at $\varepsilon = \frac12$, $1$ and $\frac32$. Compare with the number $1 - (1 - (\varepsilon/2)^p)^{1/p}$ from the proof of @prop:bsp-clarkson.
2. Do the same for $p = \frac32$, and compare with the bound from Clarkson's second inequality, which is the same formula with $q = 3$ in place of $p$.
3. Compute $\delta_X(1)$ for $p = 1.1$, $1.01$ and $1.001$, and explain the trend with the space $\ell^1$ of @chk:refl-milman-pettis.
:::

::: exercise exr:refl-lean {level=2 lean=true}
In Lean with Mathlib, let `E` be a real normed space. The canonical embedding into the bidual is `NormedSpace.inclusionInDoubleDual ℝ E`. Prove that it keeps the norm of each `x : E`, as in @prop:hahn-bidual-isometry, and that it is one to one.
:::

::: lean exr:refl-lean
:::

::: exercise exr:refl-hexagon {level=2}
In the plane let $\lVert \cdot \rVert_H$ be the norm whose unit ball is the regular hexagon with the corners $(\pm 1, 0)$ and $(\pm \frac12, \pm \frac{\sqrt3}{2})$.

1. Show that each side of the hexagon has the length $1$ in the norm $\lVert \cdot \rVert_H$.
2. Show that $\delta_X(\varepsilon) = 0$ for $0 < \varepsilon \le 1$ and $\delta_X(\varepsilon) > 0$ for $1 < \varepsilon \le 2$.
3. Let $x = (1, 0)$ and $y = (-\frac12, -\frac{\sqrt3}{2})$. Show that $\lVert x - y \rVert_H = 2$, and find $\lVert \frac12 (x + y) \rVert_H$. Why is $\delta_X(2) = 1$ for $\ell^p$ with $1 < p < \infty$, but not here?
4. Is the space reflexive? Is it uniformly convex?
:::

::: exercise exr:refl-product {level=2}
Let $X$ and $Y$ be normed spaces, and give $X \times Y$ the norm $\lVert x \rVert + \lVert y \rVert$.

1. Show that $(f, g) \mapsto \big( (x, y) \mapsto f(x) + g(y) \big)$ is an isometric isomorphism of $X^* \times Y^*$, with the norm $\max(\lVert f \rVert, \lVert g \rVert)$, onto $(X \times Y)^*$.
2. Let $X$ and $Y$ be reflexive. Show that $X \times Y$ is reflexive.
3. Show that $L^2[0, 1] \times \ell^3$ is reflexive, and that $\ell^2 \times c_0$ is not.
:::

::: exercise exr:refl-kernel-l1 {level=2}
In $L^1[0, 1]$ let $\varphi(f) = \int_0^1 t f(t) \, dt$, as in @exr:refl-l1-not-attained, and let $x_0 = 1$. Find the distance from $x_0$ to $\ker \varphi$. Show that no $f \in \ker \varphi$ attains it, and find $f_n \in \ker \varphi$ with $\lVert x_0 - f_n \rVert_1$ tending to the distance.
:::

::: exercise exr:refl-lp-dual-convex {level=3}
This exercise proves @thm:refl-lp-dual for $1 < p < \infty$ and each measure, by uniform convexity and without the Radon-Nikodym theorem. Let $\varphi \in (L^p)^*$ with $\lVert \varphi \rVert = 1$.

1. Let $\lVert f_n \rVert_p \le 1$ with $\varphi(f_n) \to 1$. Show that $(f_n)$ is a Cauchy sequence, by @prop:bsp-clarkson. Its limit $f$ has $\lVert f \rVert_p = 1$ and $\varphi(f) = 1$.
2. Let $h \in L^p$. Show that $t \mapsto \lVert f + t h \rVert_p^p$ is differentiable at $t = 0$, with the derivative $p \int |f|^{p - 1} \operatorname{sgn} f \, h \, d\mu$. Use dominated convergence.
3. Use $1 + t \varphi(h) = \varphi(f + t h) \le \lVert f + t h \rVert_p$ to show that $\varphi = \varphi_{u_f}$.
:::

::: exercise exr:refl-helly {level=3}
Prove @lem:refl-helly.

1. Show that condition 1 implies condition 2.
2. Assume condition 2 and that $f_1, \dots, f_n$ are linearly independent. Let $T x = (f_1(x), \dots, f_n(x))$, and let $U$ be the image under $T$ of the open ball of the radius $M + \eta$. Show that $U$ is convex and open in $\mathbb{R}^n$. If $c = (c_1, \dots, c_n) \notin U$, separate $c$ from $U$ by a linear functional on $\mathbb{R}^n$, and get a contradiction.
3. Remove the assumption of linear independence.
:::

::: exercise exr:refl-milman-pettis-seq {level=3}
This exercise proves @thm:refl-milman-pettis again, with one sequence of vectors in place of a vector for each $\varepsilon$. Let $X$ be a uniformly convex Banach space, let $\Phi \in X^{**}$ with $\lVert \Phi \rVert = 1$, and choose $f_n \in X^*$ with $\lVert f_n \rVert = 1$ and $\Phi(f_n) \to 1$.

1. By @lem:refl-helly, choose $x_n$ with $\lVert x_n \rVert \le 1 + \frac1n$ and $f_k(x_n) = \Phi(f_k)$ for $k \le n$. Show that $(x_n)$ is a Cauchy sequence. Look at $f_n \big( \frac12 (x_n + x_m) \big)$ for $m \ge n$.
2. Let $x$ be the limit, and let $f \in X^*$. Choose $y_n$ with $\lVert y_n \rVert \le 1 + \frac1n$, $f(y_n) = \Phi(f)$ and $f_k(y_n) = \Phi(f_k)$ for $k \le n$. Show that $\lVert x_n - y_n \rVert \to 0$, and deduce that $\Phi = J x$.
:::

::: exercise exr:refl-strict-not-enough {level=3}
On $c_0$ let
$$ |||x||| = \lVert x \rVert_\infty + \Big( \sum_{k \ge 1} 2^{-k} x_k^2 \Big)^{1/2} . $$

1. Show that $|||\cdot|||$ is a norm with $\lVert x \rVert_\infty \le |||x||| \le 2 \lVert x \rVert_\infty$.
2. Show that $(c_0, |||\cdot|||)$ is strictly convex. Use the case of equality in the triangle inequality for the second term.
3. Show that $(c_0, |||\cdot|||)$ is not uniformly convex.
:::

::: exercise exr:refl-linfty-dual-hb {level=3}
This exercise shows with the Hahn-Banach theorem, and without a Banach limit, that the image of $L^1[0, 1]$ in $L^\infty[0, 1]^*$ is a proper subspace. Then it measures how far the functional $\Lambda$ of Section 6.3 is from this image. Regard $C[0, 1]$ as a closed subspace of $L^\infty[0, 1]$.

1. Show that the distance from $\mathbf{1}_{[0, 1/2]}$ to $C[0, 1]$ in $L^\infty$ is $\frac12$.
2. Deduce a $\Theta \in L^\infty[0, 1]^*$ that vanishes on $C[0, 1]$ and has $\Theta(\mathbf{1}_{[0, 1/2]}) = \frac12$.
3. Show that $\Theta \ne \varphi_h$ for each $h \in L^1[0, 1]$.
4. Show that $\lVert \Lambda - \varphi_h \rVert = 1 + \lVert h \rVert_1$ for each $h \in L^1[0, 1]$. Find the distance from $\Lambda$ to the image of $L^1[0, 1]$.
:::

::: exercise exr:refl-small-p {level=3}
Let $0 < p < 1$, and let $L^p[0, 1]$ be the space of the classes of measurable $f$ with $d(f) = \int_0^1 |f|^p < \infty$. It is a vector space, and $d(f - g)$ is a metric on it. Let $\varphi \colon L^p[0, 1] \to \mathbb{R}$ be linear and continuous for this metric.

1. Show that there is an $r > 0$ such that $d(f) < r$ implies $|\varphi(f)| < 1$.
2. Let $\varphi(f) = 1$. Split $[0, 1]$ at a point $s$ with $\int_0^s |f|^p = \frac12 d(f)$, and show that some $f_1 \in \{ 2 f \mathbf{1}_{[0, s]}, 2 f \mathbf{1}_{(s, 1]} \}$ has $\varphi(f_1) \ge 1$ and $d(f_1) = 2^{p - 1} d(f)$.
3. Deduce that $\varphi = 0$. So the dual of $L^p[0, 1]$ is $\{ 0 \}$, and no norm on $L^p[0, 1]$ gives this metric.
:::

::: exercise exr:refl-riesz1910 {level=4 source=riesz1910}
Riesz found the dual of $L^p[a, b]$ in 1910 with the integral of a function and its differences, without measures [@riesz1910]. This exercise follows his route on $[0, 1]$. Let $1 < p < \infty$, let $q$ be the conjugate exponent of $p$, let $\varphi \in L^p[0, 1]^*$, and let $F(x) = \varphi(\mathbf{1}_{[0, x]})$.

1. Let $0 = x_0 < x_1 < \dots < x_m = 1$, and let $\Delta F_i = F(x_i) - F(x_{i - 1})$ and $\Delta x_i = x_i - x_{i - 1}$. Show that
$$ \sum_{i=1}^m \frac{|\Delta F_i|^q}{(\Delta x_i)^{q - 1}} \le \lVert \varphi \rVert^q . $$
Test $\varphi$ on a step function.
2. Show that $F$ is absolutely continuous, with Hölder's inequality for sums.
3. Let $g = F'$, as in @thm:ldiff-ftc. Show that $\lVert g \rVert_q \le \lVert \varphi \rVert$. Use the dyadic partitions, Fatou's lemma, and the Lebesgue points of $g$.
4. Show that $\varphi = \varphi_g$.
:::

::: exercise exr:refl-james1951 {level=4 source=james1951}
Let $Z$ be James's space of Section 6.4, with the norm given there.

1. Show that $\lVert \cdot \rVert$ is a norm, and that $\lVert x \rVert_\infty \le \lVert x \rVert \le 2 \lVert x \rVert_2$. So $\ell^2 \subseteq Z \subseteq c_0$.
2. Let $s_n = e_1 + \dots + e_n$. Show that $\lVert s_n \rVert = 1$, and that $\lVert s_m - s_n \rVert = \sqrt2$ for $m > n$.
3. James proved that $\lim_n f(s_n)$ exists for each $f \in Z^*$. Assume this, and let $\Phi(f) = \lim_n f(s_n)$. Show that $\Phi \in Z^{**}$ and $\Phi \notin J(Z)$.
4. Show that no subsequence of $(s_n)$ converges in norm.
:::
