---
title: Exercises
---

::: exercise exr:hahn-extensions-r3 {level=1}
In $\mathbb{R}^3$ let $M$ be the line through $(1, 1, 0)$, and let $f(t, t, 0) = t$. Find $\lVert f \rVert$ and all the extensions of $f$ to $\mathbb{R}^3$ with the same norm, first for $\lVert \cdot \rVert_1$ and then for $\lVert \cdot \rVert_2$. For $\lVert \cdot \rVert_1$, find the interval of @prop:hahn-one-step with $x_0 = (0, 0, 1)$, and compare.
:::

::: exercise exr:hahn-gauge-square {level=1}
Show that the Minkowski functional of the square $[-1, 1]^2$ is $\lVert \cdot \rVert_\infty$. Then find the Minkowski functional of the box $[-1, 2] \times [-3, 1]$, and its values at $(4, 0)$, $(-1, -1)$ and $(1, 2)$. Is it a seminorm?
:::

::: exercise exr:hahn-banach-limit-alternating {level=1}
Let $L$ be a Banach limit. Show that $L(x) = \frac12$ for $x = (1, 0, 1, 0, \ldots)$, and that $L(y) = 0$ for $y_k = (-1)^k$. Use only the three properties of @def:hahn-banach-limit.
:::

::: exercise exr:hahn-sublinear-check {level=1}
Which of these maps on $\ell^\infty$ are sublinear? Give a proof or a counterexample for each.

1. $p(x) = \sup_k x_k$.
2. $p(x) = \inf_k x_k$.
3. $p(x) = \limsup_k |x_k| + x_1$.
4. $p(x) = |x_1| - |x_2|$.
5. $p(x) = \sum_k 2^{-k} |x_k|$.
:::

::: exercise exr:hahn-complex-real {level=2}
1. Regard $\mathbb{C}$ as a complex vector space, and let $f(z) = (2 + i) z$. Write $u = \operatorname{Re} f$ as a real functional of $(x, y)$, where $z = x + i y$, and check that $f(z) = u(z) - i u(i z)$.
2. Let $X$ be a complex normed space and $f$ a bounded complex linear functional on $X$. Show that $\lVert f \rVert = \lVert \operatorname{Re} f \rVert$. Check this for part 1, with the norm $|z|$.
3. State and prove @thm:hahn-norming for complex normed spaces.
:::

::: exercise exr:hahn-dual-separable-apps {level=2}
1. Show that $(\ell^\infty)^*$ is not separable.
2. For $t \in [0, 1]$ let $\delta_t(u) = u(t)$ on $C[0, 1]$. Show that $\lVert \delta_s - \delta_t \rVert = 2$ for $s \ne t$, and deduce that $C[0, 1]^*$ is not separable, while $C[0, 1]$ is separable.
3. Show that the canonical embedding of $\ell^1$ into its bidual is not onto.
:::

::: exercise exr:hahn-distance-plane {level=2}
1. Let $X$ be a normed space and $f \in X^*$ with $f \ne 0$. Show that $\operatorname{dist}(x_0, \ker f) = |f(x_0)|/\lVert f \rVert$ for each $x_0 \in X$. Use @prop:hahn-distance and the annihilator of $\ker f$.
2. In $\mathbb{R}^2$ let $f(x, y) = x + 2 y$ and $x_0 = (3, 1)$. Find the distance from $x_0$ to the line $x + 2 y = 0$ for $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ and $\lVert \cdot \rVert_\infty$.
3. For each of the three norms, find a nearest point of the line.
:::

::: exercise exr:hahn-banach-limit-periodic {level=2}
1. Let $x = (0, 1, 2, 0, 1, 2, \ldots)$. Show that $L(x) = 1$ for each Banach limit $L$.
2. Let $x$ be periodic with period $n$, so $x_{k+n} = x_k$ for all $k$. Show that each Banach limit gives the average $(x_1 + \dots + x_n)/n$.
3. Let $L$ be a Banach limit. Show that $L(x y) = L(x) L(y)$ fails for some $x, y \in \ell^\infty$, so $L$ is not multiplicative.
:::

::: exercise exr:hahn-unique-strictly-convex {level=2}
1. Let $X$ be a normed space whose dual $X^*$ is strictly convex (@def:bsp-uniformly-convex). Show that each bounded functional on a subspace of $X$ has exactly one extension to $X$ with the same norm.
2. Deduce that the extension is unique in $\ell^p$ for $1 < p < \infty$. Use @prop:bsp-clarkson.
3. In $\ell^1$, let $M$ be the line through $e_1$ and $f(t e_1) = t$. Find all the extensions of $f$ with the same norm.
:::

::: exercise exr:hahn-projection-norm {level=2}
1. Let $x_0 \ne 0$ in a normed space $X$. Show that there is a projection $P$ of $X$ onto the line $\mathbb{R} x_0$ with $\lVert P \rVert = 1$.
2. In $C[0, 1]$ with the max norm, let $x_0(t) = t$. Find a projection of norm $1$ onto $\mathbb{R} x_0$.
3. Show that $P u = 2 \big( \int_0^1 u \big) x_0$ is also a projection onto $\mathbb{R} x_0$, and find its norm.
:::

::: exercise exr:hahn-compute {level=2 compute=true}
Use the package of @alg:hahn-gauge, @alg:hahn-one-step and @alg:hahn-separate.

1. Compute the gauge of the pentagon with the corners $(2, 0)$, $(1, 2)$, $(-1, 1)$, $(-1, -1)$ and $(1, -2)$ at the points $(3, 3)$, $(-2, 0)$, $(1, 1)$ and $(0, -3)$. Check one value by hand.
2. In $\mathbb{R}^3$ with $\lVert \cdot \rVert_\infty$, let $f(t, t, 0) = t$ on the line through $(1, 1, 0)$. Compute the interval of one step for $x_0 = (0, 0, 1)$ and for $x_0 = (1, 0, 0)$, and find all the extensions of $f$ with the same norm.
3. Let $P = \{ (0, 0), (3, 0), (0, 3), (2, 2) \}$ and $Q = \{ (4, 3), (5, 1), (6, 4), (3, 5) \}$. Find a line that separates the two convex hulls strictly, and the distance between the hulls. Then add the point $(2, 1)$ to $Q$, and explain the answer of the program.
:::

::: exercise exr:hahn-lean {level=2 lean=true}
In Lean with Mathlib, let `E` be a real normed space. Prove that each `x : E` with `x ≠ 0` has a functional `g : StrongDual ℝ E` with `‖g‖ = 1` and `g x = ‖x‖`, as in @thm:hahn-norming. Then prove that two different points `x ≠ y` have a functional `g` with `g x ≠ g y`, as in @cor:hahn-separates-points.
:::

::: lean exr:hahn-lean
:::

::: exercise exr:hahn-minimal-sublinear {level=3}
This exercise gives a second proof of @thm:hahn-dominated, with Zorn's lemma applied to sublinear functionals. Let $p$, $M$ and $f$ be as in the theorem.

1. Let $p'(x) = \inf_{m \in M} \big( p(x - m) + f(m) \big)$. Show that $p'$ is a real-valued sublinear functional with $p' \le p$ and $p' = f$ on $M$. Show that each linear $F \le p'$ extends $f$.
2. Show that the sublinear functionals $q$ with $q \le p'$, ordered by $q_1 \le q_2$ at each point, have a minimal element. The pointwise infimum of a chain is a lower bound.
3. Let $q$ be minimal, let $x_0 \in X$, and let $q_1(y) = \inf_{t \ge 0} \big( q(y + t x_0) - t q(x_0) \big)$. Show that $q_1$ is sublinear and $q_1 \le q$. Deduce that $q(x_0) + q(-x_0) = 0$.
4. Show that $q$ is linear, and finish the proof.
:::

::: exercise exr:hahn-hilbert-strict {level=3}
Let $H$ be a Hilbert space, let $A$ be a nonempty closed convex subset, and let $B$ be a nonempty compact convex subset with $A \cap B = \emptyset$.

1. Show that $K = B - A$ is closed and convex, and that $0 \notin K$.
2. Let $z$ be the point of $K$ nearest to $0$ (@thm:bsp-nearest-point). Show that $\langle z, k \rangle \ge \lVert z \rVert^2$ for each $k \in K$.
3. Deduce @thm:hahn-separation-strict in $H$ with $f = \langle z, \cdot \rangle$, without the Hahn-Banach theorem, and show that $\inf_B f - \sup_A f = \lVert z \rVert^2$.
:::

::: exercise exr:hahn-ellinfty-annihilator {level=3}
This exercise gives a second proof of @cor:hahn-ellinfty-dual, and describes the whole dual of $\ell^\infty$.

1. Show that there is a $g \in (\ell^\infty)^*$ with $g = 0$ on $c_0$, $g(\mathbf{1}) = 1$ and $\lVert g \rVert = 1$.
2. Show that $g$ is not of the form $\varphi_b$ with $b \in \ell^1$.
3. Let $f \in (\ell^\infty)^*$, and let $b_k = f(e_k)$. Show that $b \in \ell^1$ with $\lVert b \rVert_1 \le \lVert f \rVert$, and that $f - \varphi_b \in c_0^0$. So each $f$ is $\varphi_b + h$ with $b \in \ell^1$ and $h \in c_0^0$, in exactly one way.
:::

::: exercise exr:hahn-separable-dominated {level=3}
Let $X$ be a separable normed space, and let $p$ be a sublinear functional on $X$ with $p(x) \le C \lVert x \rVert$ for all $x$ and some constant $C$.

1. Show that $|p(x) - p(y)| \le C \lVert x - y \rVert$.
2. Let $M$ be a subspace and $f$ a linear functional on $M$ with $f \le p$. Prove that $f$ has a linear extension $F \le p$ to $X$, without Zorn's lemma.
3. On $c_0$ let $p(x) = \sup_k x_k$. Find all the $F \in c_0^*$ with $F \le p$.
:::

::: exercise exr:hahn-moments-1927 {level=4 source=hahn1927}
Hahn's paper of 1927 asked when a system of linear equations for a functional has a solution with a given bound on its norm [@hahn1927]. Let $X$ be a normed space, let $x_1, \dots, x_n \in X$, let $c_1, \dots, c_n$ be real numbers, and let $K \ge 0$.

1. Suppose some $f \in X^*$ has $f(x_i) = c_i$ for each $i$ and $\lVert f \rVert \le K$. Show that $\big| \sum_i a_i c_i \big| \le K \big\lVert \sum_i a_i x_i \big\rVert$ for all real $a_1, \dots, a_n$.
2. Prove the converse.
3. On $C[0, 1]$ with the max norm, find all the $c$ for which some $f$ with $\lVert f \rVert \le 1$ has $f(1) = 1$ and $f(t) = c$.
4. Show that no $f \in C[0, 1]^*$ with $\lVert f \rVert \le 1$ has $f(1) = 1$, $f(t) = \frac12$ and $f(t^2) = 0$.
:::

::: exercise exr:hahn-invariant-mean-1923 {level=4 source=banach1923}
Banach built a finitely additive measure on all the bounded subsets of the line that is invariant under translations and gives each interval its length [@banach1923]. This exercise builds such a measure on the circle with the Hahn-Banach theorem, a later and shorter route. Let $X$ be the space of the bounded functions $f \colon \mathbb{R} \to \mathbb{R}$ with $f(x + 1) = f(x)$, with the sup norm. For real $a$ let $(\tau_a f)(x) = f(x + a)$. For $f \in X$ let
$$ p(f) = \inf \sup_x \frac1n \sum_{i=1}^n f(x + a_i) , $$
where the infimum runs over all $n \ge 1$ and all real $a_1, \dots, a_n$.

1. Show that $p$ is sublinear and $p(f) \le \sup f$. For subadditivity, use the $n m$ numbers $a_i + b_j$.
2. Show that $p(f - \tau_a f) \le 0$ for each $f \in X$ and each $a$. Use $a_i = i a$.
3. Deduce that there is a linear $L$ on $X$ with $\inf f \le L(f) \le \sup f$ and $L(\tau_a f) = L(f)$ for all $f$ and $a$.
4. Let $\mu(A) = L(1_A)$ for each set $A \subseteq [0, 1)$, with $1_A$ extended with period $1$. Show that $\mu$ is finitely additive, invariant under rotations of the circle, and that $\mu([0, r/n)) = r/n$ for integers $0 \le r \le n$.
:::
