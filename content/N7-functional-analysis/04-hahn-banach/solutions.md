---
title: Solutions
---

## Check yourself

::: answer chk:hahn-examples
1. $\lVert (t, t) \rVert_\infty = |t|$, so $\lVert f \rVert = 1$. An extension is $F(x, y) = a x + b y$ with $a + b = 1$, and its norm is $|a| + |b|$. This is $1$ exactly when $a, b \ge 0$. So the extensions are $F = (a, 1 - a)$ with $0 \le a \le 1$, a whole segment.
2. $\lVert (t, t) \rVert_1 = 2 |t|$, so $\lVert f \rVert = \frac12$. An extension $F = (a, b)$ with $a + b = 1$ has the norm $\max(|a|, |b|) \ge \frac12 (a + b) = \frac12$, with equality only for $a = b = \frac12$. So the extension is unique.
3. Let $L = \lim x$. If $L \ge 0$, then $|x_k - y_k| = |x_k + 1| \to L + 1 \ge 1$ along the even $k$. If $L < 0$, then $|x_k - y_k| = |x_k - 1| \to 1 - L > 1$ along the odd $k$. In both cases $\lVert x - y \rVert_\infty \ge 1$.
:::

::: answer chk:hahn-analytic
1. $|x| + 2|y|$ is a norm, so it is sublinear. $\max(x, 0)$ is sublinear, as the maximum of two linear maps. $x^2 + y^2$ is not, since doubling $(x, y)$ multiplies it by $4$. $|x - y| - x$ is sublinear, as the sum of a seminorm and a linear map.
2. $p(t, 0) = \max(t, 0)$. The bound $\varphi t \le \max(t, 0)$ for $t > 0$ gives $\varphi \le 1$, and for $t < 0$ it gives $\varphi \ge 0$. So $0 \le \varphi \le 1$. For $\varphi = \frac12$, $b = \inf_t (\max(t, 1) - \frac{t}{2}) = \frac12$, at $t = 1$, and $a = \sup_t (\frac{t}{2} - \max(t, -1)) = \frac12$, at $t = -1$. So $c = \frac12$ is the only value, and $F(x, y) = \frac12 (x + y)$.
3. To show that the union $N_1$ is a subspace and that $g_1$ is well defined. Two pairs of a chain are comparable, so two vectors of $N_1$ lie in one subspace of the chain, and two pairs give the same value at a common point.
:::

::: answer chk:hahn-normed
1. The dual norm is $\lVert \cdot \rVert_1$. For $x_0 = (1, 1)$ we need $|a| + |b| = 1$ and $a + b = 1$, so the norming functionals are $(a, 1 - a)$ with $0 \le a \le 1$. For $x_0 = (1, 0)$ we need $a = 1$, so $b = 0$, and $(1, 0)$ is the only one.
2. Exactly for the $a$ with finitely many terms $a_k \ne 0$. For such $a$, the signs of the $a_k$ form an $x \in c_0$ with $\varphi_a(x) = \lVert a \rVert_1$. If infinitely many $a_k \ne 0$, the value $\pm \lVert a \rVert_1$ needs $x_k = \pm \operatorname{sgn} a_k$ for all those $k$, with one sign, and this $x$ is not in $c_0$.
3. $M \subseteq \overline{M}$ gives $(\overline{M})^0 \subseteq M^0$. A bounded $f$ that is $0$ on $M$ is $0$ on $\overline{M}$, by continuity. So $M^0 \subseteq (\overline{M})^0$.
:::

::: answer chk:hahn-bidual
1. $J$ is the identity. The functional $J x$ maps $a \in X^*$ to $\langle a, x \rangle$, so it is given by the vector $x$ in the pairing, and its norm is $\lVert x \rVert_1$.
2. $\Phi(\varphi_a) = \sum_k a_k k/(k + 1)$. If $\Phi = J x$ with $x \in c_0$, then $x_k = \Phi(\varphi_{e_k}) = k/(k + 1)$. This sequence tends to $1$, so it is not in $c_0$.
3. The dual $X^*$ is complete, so $X^{**}$ is a Banach space (@prop:bop-dual-complete). By @prop:hahn-bidual-isometry, $J$ is an isometry from $X$ onto $J(X)$. If $X$ is complete, then $J(X)$ is complete, so it is closed in $X^{**}$. If $J(X)$ is closed, then it is complete as a closed subset of a Banach space. A Cauchy sequence $(x_n)$ in $X$ gives the Cauchy sequence $(J x_n)$, which converges to some $J x$. Then $\lVert x_n - x \rVert = \lVert J x_n - J x \rVert \to 0$, so $X$ is complete.
:::

::: answer chk:hahn-minkowski
1. For the disc, $x \in t C$ exactly when $\lVert x \rVert_2 \le 2 t$, so $p_C(x) = \lVert x \rVert_2/2$. For the half-plane, $(x, y) \in t C$ exactly when $x < t$, so $p_C(x, y) = \max(x, 0)$. This $p_C$ is $0$ on the half-plane $x \le 0$.
2. $p_C(-2, 3) = \max(2, -3, 1) = 2$. The ray leaves $C$ at $(-2, 3)/2 = (-1, \frac32)$, on the side $x = -1$.
3. It contains the disc of radius $\frac12$ about $0$, so it is absorbing. It is not balanced: $(1.2, 0)$ lies in it, but $(-1.2, 0)$ does not.
:::

::: answer chk:hahn-separation
1. On the open unit disc, $2 x + y < \sqrt5$, and $\sqrt5$ is the supremum. At $(2, 1)$ the value is $5$. So the line separates for $\sqrt5 \le c \le 5$.
2. Nonempty closed convex subsets of $\mathbb{R}$ are closed intervals. If $A$ and $B$ are disjoint, one lies to the left of the other, say $A \subseteq (-\infty, \alpha]$ and $B \subseteq [\beta, \infty)$ with $\alpha = \sup A$ and $\beta = \inf B$. Then $\alpha \in A$ and $\beta \in B$, so $\alpha < \beta$, and $c = \frac12 (\alpha + \beta)$ separates strictly. In $\mathbb{R}^2$ the two sets in the right panel of @fig:hahn-strict cannot be separated strictly: the set where $x y \ge 1$ and $x > 0$, and the half-plane $y \le 0$.
3. To find a minimum $2 \delta > 0$ of the distance to $A$ on $B$. Without compactness the infimum can be $0$, as in the right panel of @fig:hahn-strict.
:::

::: answer chk:hahn-banach-limit
1. Suppose a window of $n$ terms holds the powers $2^i < 2^{i+1} < \dots < 2^{i+m-1}$. Then $2^i (2^{m-1} - 1) \le n - 1$, so $2^{m-1} \le n$ and $m \le 1 + \log_2 n$. As in @ex:hahn-squares, $0 \le L(x) \le (1 + \log_2 n)/n$ for each $n$, so $L(x) = 0$.
2. No. Let $x$ be the sequence of @ex:hahn-squares and $y = -x$. Then $\limsup x_k = 1$ and $\limsup y_k = 0$, since $y \le 0$ and $y_k = 0$ for each $k$ that is not a square. But $x + y = 0$, so $\limsup (x_k + y_k) = 0 \ne 1$.
3. $x - y$ has only finitely many terms $\ne 0$, so it lies in $c_0$, and $L(x - y) = 0$ by @thm:hahn-banach-limit-exists.
:::

::: answer chk:hahn-link-c4
1. The cone $K = \{ A x : x \ge 0 \}$ is closed and convex, and $b \notin K$. @cor:hahn-closed-convex gives a $y$ with $\sup_{z \in K} \langle y, z \rangle < \langle y, b \rangle$. Since $K$ is a cone that contains $0$, the supremum is $0$. So $\langle A^T y, x \rangle \le 0$ for all $x \ge 0$, that is $A^T y \le 0$, and $\langle y, b \rangle > 0$. The vector $-y$ solves the other system of Farkas's lemma.
2. The range of $T$ contains each sequence with only finitely many terms $\ne 0$, so it is dense in $\ell^2$. But it does not contain $b = (1/k)_k$, since $T x = b$ forces $x = \mathbf{1}$. So the range is not closed.
3. In $\mathbb{R}^n$ no. A nonempty convex set has interior points relative to its affine span, and C4 separates any two nonempty disjoint convex sets (@prop:cvxs-disjoint-separation). In infinite dimension the condition is needed, as @ex:hahn-dense-subspace shows.
:::

## Exercises

::: solution exr:hahn-extensions-r3
For $\lVert \cdot \rVert_1$, $\lVert (t, t, 0) \rVert_1 = 2 |t|$, so $\lVert f \rVert = \frac12$. An extension $F = (\alpha, \beta, \gamma)$ has $\alpha + \beta = 1$ and the norm $\max(|\alpha|, |\beta|, |\gamma|) \ge \frac12 (\alpha + \beta) = \frac12$. Equality holds exactly when $\alpha = \beta = \frac12$ and $|\gamma| \le \frac12$. With $p = \frac12 \lVert \cdot \rVert_1$ and $x_0 = (0, 0, 1)$, @prop:hahn-one-step gives $b = \inf_t (|t| + \frac12 - t) = \frac12$ and $a = \sup_t (t - |t| - \frac12) = -\frac12$. So the interval $[-\frac12, \frac12]$ is the set of the allowed values $c = F(x_0) = \gamma$.

For $\lVert \cdot \rVert_2$, $\lVert f \rVert = 1/\sqrt2$. An extension $F = (\alpha, \beta, \gamma)$ has $\alpha + \beta = 1$ and $\alpha^2 + \beta^2 + \gamma^2 \ge \frac12 (\alpha + \beta)^2 = \frac12$, with equality only for $\alpha = \beta = \frac12$ and $\gamma = 0$. So the extension $(\frac12, \frac12, 0)$ is unique.
:::

::: solution exr:hahn-gauge-square
The square is the closed unit ball of $\lVert \cdot \rVert_\infty$, so its gauge is $\lVert \cdot \rVert_\infty$ by part 5 of @prop:hahn-gauge. For the box, $t C$ is given by $-t \le x \le 2 t$ and $-3 t \le y \le t$. So $p_C(x, y) = \max(-x, x/2, -y/3, y)$. The values are $p_C(4, 0) = 2$, $p_C(-1, -1) = 1$ and $p_C(1, 2) = 2$. It is not a seminorm, since $p_C(-4, 0) = 4 \ne p_C(4, 0)$.
:::

::: solution exr:hahn-banach-limit-alternating
$x + S^* x = \mathbf{1}$, so $L(x) + L(S^* x) = 1$, and $L(S^* x) = L(x)$ gives $L(x) = \frac12$. For $y$, $S^* y = -y$, so $L(y) = L(S^* y) = -L(y)$, and $L(y) = 0$.
:::

::: solution exr:hahn-sublinear-check
1. Sublinear: $\sup_k (x_k + y_k) \le \sup_k x_k + \sup_k y_k$, and $\sup_k t x_k = t \sup_k x_k$ for $t \ge 0$.
2. Not sublinear. For $x = (0, 1, 1, 1, \ldots)$ and $y = (1, 0, 1, 1, \ldots)$, $p(x) = p(y) = 0$ but $p(x + y) = 1$.
3. Sublinear, as the sum of the seminorm $\limsup_k |x_k|$ and the linear map $x_1$.
4. Not sublinear. Each sublinear $p$ has $p(x) + p(-x) \ge p(0) = 0$, but here $p(e_2) + p(-e_2) = -2$.
5. Sublinear, since it is a seminorm. It is finite, since it is at most $\lVert x \rVert_\infty$.
:::

::: solution exr:hahn-complex-real
1. $(2 + i)(x + i y) = (2x - y) + i (x + 2y)$, so $u(x, y) = 2x - y$. Since $i z = -y + i x$, $u(i z) = -2y - x$, and $u(z) - i u(i z) = (2x - y) + i (x + 2y) = f(z)$.
2. $|u(x)| \le |f(x)|$ gives $\lVert u \rVert \le \lVert f \rVert$. Write $f(x) = |f(x)| e^{i \theta}$. As in the proof of @thm:hahn-complex, $|f(x)| = f(e^{-i \theta} x) = u(e^{-i \theta} x) \le \lVert u \rVert \lVert x \rVert$. So $\lVert f \rVert \le \lVert u \rVert$. In part 1, $\lVert f \rVert = |2 + i| = \sqrt5$, and $u$ on $\mathbb{R}^2$ with the Euclidean norm has the norm $\lVert (2, -1) \rVert_2 = \sqrt5$.
3. Let $X$ be a complex normed space. If $M$ is a subspace and $f \in M^*$, apply @thm:hahn-complex with the seminorm $p(x) = \lVert f \rVert \lVert x \rVert$. It gives $F$ with $|F| \le p$, so $\lVert F \rVert = \lVert f \rVert$. For $x_0 \ne 0$, let $g(\lambda x_0) = \lambda \lVert x_0 \rVert$ on $\mathbb{C} x_0$. Then $|g(\lambda x_0)| = \lVert \lambda x_0 \rVert$, so $\lVert g \rVert = 1$, and its extension $f$ has $\lVert f \rVert = 1$ and $f(x_0) = \lVert x_0 \rVert$.
:::

::: solution exr:hahn-dual-separable-apps
1. If $(\ell^\infty)^*$ were separable, then $\ell^\infty$ would be separable by @prop:hahn-dual-separable. This contradicts @prop:bsp-ellinfty-nonseparable.
2. $|u(s) - u(t)| \le 2 \lVert u \rVert_\infty$, so $\lVert \delta_s - \delta_t \rVert \le 2$. A continuous $u$ with $\lVert u \rVert_\infty = 1$, $u(s) = 1$ and $u(t) = -1$ gives equality. The open balls of radius $1$ about the $\delta_t$ are disjoint, and there are uncountably many. A dense subset of $C[0, 1]^*$ meets each ball, so it is uncountable. But $C[0, 1]$ is separable, by the polynomials with rational coefficients. So the converse of @prop:hahn-dual-separable fails again.
3. $(\ell^1)^* = \ell^\infty$ isometrically, so $(\ell^1)^{**}$ is isometric to $(\ell^\infty)^*$, which is not separable by part 1. The image $J(\ell^1)$ is isometric to $\ell^1$, so it is separable. Hence $J(\ell^1) \ne (\ell^1)^{**}$.
:::

::: solution exr:hahn-distance-plane
1. Let $M = \ker f$, and choose $x_1$ with $f(x_1) = 1$. For $g \in M^0$ and $x \in X$, $x - f(x) x_1 \in M$, so $g(x) = g(x_1) f(x)$. So $M^0 = \{ \lambda f \}$, and $\lVert \lambda f \rVert \le 1$ means $|\lambda| \le 1/\lVert f \rVert$. By @prop:hahn-distance, $\operatorname{dist}(x_0, M) = \max \lambda f(x_0) = |f(x_0)|/\lVert f \rVert$.
2. $f(x_0) = 5$. For $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ and $\lVert \cdot \rVert_\infty$, the dual norms of $f = (1, 2)$ are $\lVert (1, 2) \rVert_\infty = 2$, $\lVert (1, 2) \rVert_2 = \sqrt5$ and $\lVert (1, 2) \rVert_1 = 3$. So the distances are $\frac52$, $\sqrt5$ and $\frac53$.
3. For $\lVert \cdot \rVert_1$: $(3, -\frac32)$, since $x_0 - (3, -\frac32) = (0, \frac52)$. For $\lVert \cdot \rVert_2$: $(2, -1)$, since $x_0 - (2, -1) = (1, 2)$ has the length $\sqrt5$. For $\lVert \cdot \rVert_\infty$: $(\frac43, -\frac23)$, since $x_0 - (\frac43, -\frac23) = (\frac53, \frac53)$. Each of the three points lies on the line.
:::

::: solution exr:hahn-banach-limit-periodic
1. $x + S^* x + (S^*)^2 x = 3 \cdot \mathbf{1}$, since each block $0, 1, 2$ is rotated. So $3 L(x) = 3$ and $L(x) = 1$.
2. $\sum_{j < n} (S^*)^j x = (x_1 + \dots + x_n) \mathbf{1}$, so $n L(x) = x_1 + \dots + x_n$.
3. Let $x = (1, 0, 1, 0, \ldots)$ and $y = S^* x = (0, 1, 0, 1, \ldots)$. Then $x y = 0$, so $L(x y) = 0$, while $L(x) L(y) = \frac14$ by part 2.
:::

::: solution exr:hahn-unique-strictly-convex
1. Let $f$ be a bounded functional on a subspace $M$. If $f = 0$, the only extension with the norm $0$ is $0$. Otherwise we may assume $\lVert f \rVert = 1$. Let $F_1 \ne F_2$ be extensions with the norm $1$. Then $G = \frac12 (F_1 + F_2)$ extends $f$, so $\lVert G \rVert \ge 1$. But $X^*$ is strictly convex, so $\lVert G \rVert < 1$. This is a contradiction.
2. $(\ell^p)^*$ is isometric to $\ell^q$ with $1 < q < \infty$ (@thm:bop-dual-ellp). By @prop:bsp-clarkson, $\ell^q$ is uniformly convex, so it is strictly convex. Part 1 applies.
3. The extensions are $\varphi_b$ with $b \in \ell^\infty$, $b_1 = 1$ and $|b_k| \le 1$ for $k \ge 2$, since $\lVert \varphi_b \rVert = \lVert b \rVert_\infty$ (@thm:bop-dual-ell1). There are infinitely many.
:::

::: solution exr:hahn-projection-norm
1. Let $f$ be a norming functional for $x_0$ (@thm:hahn-norming), and let $P x = f(x) x_0/\lVert x_0 \rVert$. Then $P x_0 = x_0$, so $P^2 = P$, with the range $\mathbb{R} x_0$. Also $\lVert P x \rVert = |f(x)| \le \lVert x \rVert$, and $\lVert P x_0 \rVert = \lVert x_0 \rVert$. So $\lVert P \rVert = 1$.
2. $\lVert x_0 \rVert_\infty = 1$, and $\delta_1(u) = u(1)$ has $\lVert \delta_1 \rVert = 1$ and $\delta_1(x_0) = 1$. So $P u = u(1) \, t$ is a projection with the norm $1$.
3. $g(u) = 2 \int_0^1 u$ has $g(x_0) = 1$, so $P^2 = P$ with the range $\mathbb{R} x_0$. Then $\lVert P u \rVert_\infty = 2 |\int_0^1 u| \le 2 \lVert u \rVert_\infty$, with equality for $u = 1$. So $\lVert P \rVert = 2$.
:::

::: solution exr:hahn-compute
1. `Gauge` gave $p_C(3, 3) = 2.25$, $p_C(-2, 0) = 2$, $p_C(1, 1) = 0.75$ and $p_C(0, -3) = 2$. By hand at $(1, 1)$: the five edges give $(a_i, b_i) = ((2, 1), 4)$, $((-1, 2), 3)$, $((-2, 0), 2)$, $((-1, -2), 3)$ and $((2, -1), 4)$. The quotients at $(1, 1)$ are $\frac34$, $\frac13$, $-1$, $-1$ and $\frac14$, and the largest is $\frac34$.
2. With the six vectors $\pm e_i$, `OneStep` gave the interval $[0, 0]$ for $x_0 = e_3$ and $[0, 1]$ for $x_0 = e_1$. An extension $F = (a, b, c)$ of norm $1$ has $a + b = 1$ and $|a| + |b| + |c| = 1$. So $c = 0$ and $a, b \ge 0$: the extensions are $(a, 1 - a, 0)$ with $0 \le a \le 1$, in agreement with both intervals.
3. `Separate` gave $z = (-2, -1)$ and $c = -8.5$. So $f(x, y) = -2x - y$, and the line is $2x + y = 8.5$. On $P$ the values of $2x + y$ are at most $6$, and on $Q$ they are at least $11$. The distance between the hulls is $\lvert z \rvert = \sqrt5 = 5/\lVert (2, 1) \rVert_2$. After adding $(2, 1)$ to $Q$, the program reports that the hulls meet. Indeed $(2, 1) = \frac13 (3, 0) + \frac12 (2, 2) + \frac16 (0, 0)$ lies in the hull of $P$.
:::

::: solution exr:hahn-lean
In Mathlib, `exists_dual_vector` is part 2 of @thm:hahn-norming. Its proof uses `exists_extension_norm_eq`, the extension with the same norm. For two points, apply it to `x - y`.

```lean
import Mathlib.Analysis.Normed.Module.HahnBanach

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

example (x : E) (hx : x ≠ 0) : ∃ g : StrongDual ℝ E, ‖g‖ = 1 ∧ g x = ‖x‖ :=
  exists_dual_vector ℝ x (norm_ne_zero_iff.mpr hx)

example (x y : E) (h : x ≠ y) : ∃ g : StrongDual ℝ E, g x ≠ g y := by
  obtain ⟨g, -, hg⟩ := exists_dual_vector ℝ (x - y) (norm_ne_zero_iff.mpr (sub_ne_zero.mpr h))
  refine ⟨g, fun hxy => ?_⟩
  have h0 : g (x - y) = 0 := by rw [map_sub, hxy, sub_self]
  rw [hg] at h0
  exact h (sub_eq_zero.mp (norm_eq_zero.mp h0))
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:hahn-minimal-sublinear
1. From $f(m) \ge -p(-m)$ and $p(-m) \le p(-x) + p(x - m)$ we get $p(x - m) + f(m) \ge -p(-x)$, so $p'$ is real. For $s > 0$, the substitution $m = s m'$ gives $p'(s x) = s \, p'(x)$, and $p'(0) = 0$. For $m_1, m_2 \in M$,
$$ p(x + y - m_1 - m_2) + f(m_1 + m_2) \le \big( p(x - m_1) + f(m_1) \big) + \big( p(y - m_2) + f(m_2) \big) , $$
and the infimum gives $p'(x + y) \le p'(x) + p'(y)$. The choice $m = 0$ gives $p' \le p$. For $m' \in M$, $p(m' - m) + f(m) \ge f(m' - m) + f(m) = f(m')$, and $m = m'$ gives the value $f(m')$. So $p' = f$ on $M$. A linear $F \le p'$ has $F \le f$ on $M$, and $F(-m) \le f(-m)$ gives $F \ge f$. So $F = f$ on $M$.
2. Let $\mathcal{C}$ be a chain of sublinear $q \le p'$, and $q_0 = \inf_{\mathcal{C}} q$. Each $q$ has $q(x) \ge -q(-x) \ge -p'(-x)$, so $q_0$ is real. It is positively homogeneous. For $x, y$ and $\varepsilon > 0$ choose $q_1, q_2 \in \mathcal{C}$ with $q_1(x) < q_0(x) + \varepsilon$ and $q_2(y) < q_0(y) + \varepsilon$, and let $q$ be the smaller of the two. Then $q_0(x + y) \le q(x) + q(y) < q_0(x) + q_0(y) + 2 \varepsilon$. So $q_0$ is a lower bound in the family, and Zorn's lemma gives a minimal $q$.
3. From $q(y + t x_0) \ge t q(x_0) - q(-y)$, $q_1$ is real. Positive homogeneity follows from $t = s t'$. For $y, z$ and $t, u \ge 0$,
$$ q(y + z + (t + u) x_0) - (t + u) q(x_0) \le \big( q(y + t x_0) - t q(x_0) \big) + \big( q(z + u x_0) - u q(x_0) \big) , $$
so $q_1$ is subadditive. The choice $t = 0$ gives $q_1 \le q$. By minimality $q_1 = q$. The choice $t = 1$ gives $q(-x_0) = q_1(-x_0) \le q(0) - q(x_0) = -q(x_0)$. With $q(x_0) + q(-x_0) \ge q(0) = 0$, equality holds.
4. By part 3, $q(-x) = -q(x)$ for all $x$. So $q(x + y) = -q(-x - y) \ge -q(-x) - q(-y) = q(x) + q(y)$, and $q$ is additive. With $q(t x) = t q(x)$ for $t \ge 0$ and $q(-x) = -q(x)$, $q$ is linear. Then $F = q$ is linear with $F \le p' \le p$, and it extends $f$ by part 1.
:::

::: solution exr:hahn-hilbert-strict
1. $K$ is convex, since $B$ and $A$ are convex. Let $b_n - a_n \to k$. A subsequence of $(b_n)$ converges to some $b \in B$, since $B$ is compact. Along it, $a_n \to b - k$, and $b - k \in A$, since $A$ is closed. So $k = b - (b - k) \in K$. Since $A \cap B = \emptyset$, $0 \notin K$.
2. For $k \in K$ and $0 < \lambda \le 1$, the point $z + \lambda (k - z)$ lies in $K$. So $\lVert z + \lambda (k - z) \rVert^2 \ge \lVert z \rVert^2$, that is, $2 \lambda \langle z, k - z \rangle + \lambda^2 \lVert k - z \rVert^2 \ge 0$. Divide by $\lambda$ and let $\lambda \to 0$ to get $\langle z, k \rangle \ge \lVert z \rVert^2$.
3. For $a \in A$ and $b \in B$, $f(b) - f(a) = \langle z, b - a \rangle \ge \lVert z \rVert^2 > 0$. So $\inf_B f - \sup_A f \ge \lVert z \rVert^2$. If $z = b_0 - a_0$, then $f(b_0) - f(a_0) = \lVert z \rVert^2$, so equality holds. The proof uses the completeness of $H$ through @thm:bsp-nearest-point, and no Hahn-Banach theorem.
:::

::: solution exr:hahn-ellinfty-annihilator
1. $c_0$ is closed, and $\operatorname{dist}(\mathbf{1}, c_0) = 1$, by @ex:hahn-dist-c0. By @prop:hahn-distance there is a $g \in c_0^0$ with $\lVert g \rVert \le 1$ and $g(\mathbf{1}) = 1$. Then $\lVert g \rVert \ge g(\mathbf{1})/\lVert \mathbf{1} \rVert_\infty = 1$.
2. $g(e_k) = 0$ for each $k$. If $g = \varphi_b$, then $b_k = 0$ for each $k$, so $g = 0$, which contradicts $g(\mathbf{1}) = 1$.
3. For each $n$, the sequence $x$ of the signs of $b_1, \dots, b_n$, followed by zeros, has $\lVert x \rVert_\infty \le 1$ and $f(x) = \sum_{k \le n} |b_k|$. So $\sum_{k \le n} |b_k| \le \lVert f \rVert$, and $b \in \ell^1$. The functional $h = f - \varphi_b$ is $0$ at each $e_k$, so on $c_{00}$, and so on its closure $c_0$. If $\varphi_b + h = \varphi_{b'} + h'$, the values at $e_k$ give $b = b'$, and then $h = h'$.
:::

::: solution exr:hahn-separable-dominated
1. $p(x) \le p(y) + p(x - y) \le p(y) + C \lVert x - y \rVert$, and the same with $x$ and $y$ exchanged.
2. Let $(x_n)$ be dense, and extend $f$ step by step to $M_n = M_{n-1} + \mathbb{R} x_n$ as in the proof of @prop:hahn-separable-case, with $c = b$ at each step. The union $D$ is a dense subspace with a linear $F_0 \le p$. Then $|F_0(x)| \le \max(p(x), p(-x)) \le C \lVert x \rVert$, so $F_0$ has a bounded extension $F$ to $X$ by Section 4.1. For $x \in X$ choose $d_j \in D$ with $d_j \to x$. Then $F(d_j) \le p(d_j)$, and both sides are continuous, by part 1. So $F(x) \le p(x)$.
3. The answer is the set of the $\varphi_a$ with $a_k \ge 0$ for all $k$ and $\sum_k a_k \le 1$. Indeed $F = \varphi_a \le p$ with $x = -e_k$ gives $-a_k \le 0$, and with $x = e_1 + \dots + e_n$ it gives $\sum_{k \le n} a_k \le 1$. Conversely, each $x \in c_0$ has $\sup_k x_k \ge 0$, since $x_k \to 0$. So $\sum_k a_k x_k \le (\sum_k a_k) \sup_k x_k \le \sup_k x_k$.
:::

::: solution exr:hahn-moments-1927
1. $|\sum_i a_i c_i| = |f(\sum_i a_i x_i)| \le K \lVert \sum_i a_i x_i \rVert$.
2. Let $N$ be the span of the $x_i$, and let $g(\sum_i a_i x_i) = \sum_i a_i c_i$. If $\sum_i a_i x_i = \sum_i a'_i x_i$, the condition with $a_i - a'_i$ gives $\sum_i a_i c_i = \sum_i a'_i c_i$. So $g$ is well defined. It is linear, with $|g(y)| \le K \lVert y \rVert$. By @thm:hahn-norming it has an extension $f \in X^*$ with $\lVert f \rVert \le K$, and $f(x_i) = c_i$.
3. The condition says $|a + b c| \le \max_t |a + b t| = \max(|a|, |a + b|)$ for all $a$ and $b$. The case $(a, b) = (0, 1)$ gives $|c| \le 1$, and $(1, -1)$ gives $|1 - c| \le 1$. So $0 \le c \le 1$. Conversely, for $0 \le c \le 1$, $f = \delta_c$ has $\lVert f \rVert = 1$, $f(1) = 1$ and $f(t) = c$. So the answer is $[0, 1]$.
4. Take $a = (0, 1, -1)$, so $\sum_i a_i x_i = t - t^2$, with $\lVert t - t^2 \rVert_\infty = \frac14$. The condition needs $|\frac12 - 0| \le \frac14$, which is false. By part 1 no such $f$ exists.
:::

::: solution exr:hahn-invariant-mean-1923
1. Each average is at least $\inf f$, so $p(f)$ is real, and $n = 1$, $a_1 = 0$ gives $p(f) \le \sup f$. Homogeneity for $t \ge 0$ is clear. Let $\varepsilon > 0$, and choose $a_1, \dots, a_n$ for $f$ and $b_1, \dots, b_m$ for $g$ within $\varepsilon$ of $p(f)$ and $p(g)$. Let $F(y) = \frac1n \sum_i f(y + a_i)$ and $G(y) = \frac1m \sum_j g(y + b_j)$. Then
$$ \frac{1}{n m} \sum_{i, j} (f + g)(x + a_i + b_j) = \frac1m \sum_j F(x + b_j) + \frac1n \sum_i G(x + a_i) \le \sup F + \sup G . $$
So $p(f + g) < p(f) + p(g) + 2 \varepsilon$.
2. With $a_i = i a$ for $i = 1, \dots, n$, the average of $f(x + i a) - f(x + (i + 1) a)$ telescopes to $(f(x + a) - f(x + (n + 1) a))/n \le 2 \lVert f \rVert_\infty/n$. So $p(f - \tau_a f) \le 0$.
3. @thm:hahn-dominated with $M = \{0\}$ gives a linear $L \le p$. Then $L(f) \le \sup f$ and $L(f) = -L(-f) \ge \inf f$. By part 2, $L(f - \tau_a f) \le 0$. Also $\tau_a f - f = g - \tau_{-a} g$ with $g = \tau_a f$, so $L(\tau_a f - f) \le 0$. Hence $L(\tau_a f) = L(f)$.
4. $1_{A \cup B} = 1_A + 1_B$ for disjoint $A, B$, so $\mu$ is finitely additive. The rotation of $A$ by $a$ has the indicator $\tau_{-a} 1_A$, so $\mu$ is invariant. The $n$ arcs $[j/n, (j + 1)/n)$ are rotations of $[0, 1/n)$, and they partition $[0, 1)$, so $n \, \mu([0, 1/n)) = L(\mathbf{1}) = 1$. The arc $[0, r/n)$ is the union of $r$ of them, so its measure is $r/n$.
:::
