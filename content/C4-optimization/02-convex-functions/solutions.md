---
title: Solutions
---

## Check yourself

::: answer chk:cvxf-definition
Yes: it is the maximum of three affine functions, and each affine function is convex. Its sublevel set at 0 is $\{ (x, y) : x + y \le 0 , \ 2x - y \le 0 \}$, the part of the plane with $2x \le y \le -x$. It is the intersection of two half-planes, so it is convex, as every sublevel set of a convex function is.
:::

::: answer chk:cvxf-operations
The norm $\lVert x \rVert$ is convex and $1 - x_1$ is affine, so their maximum is convex by @prop:cvxf-supremum. The map $x \mapsto x_1 + x_2$ is linear and $t \mapsto t^2$ is convex, so $(x_1 + x_2)^2$ is convex by the affine substitution of @prop:cvxf-operations. A sum of two convex functions is convex.
:::

::: answer chk:cvxf-first-order
The Hessian is the matrix with the rows $(2, 1)$ and $(1, 2)$, with the eigenvalues $1$ and $3$. It is positive definite, so $f$ is strictly convex. The gradient $(2x + y - 3, \ x + 2y)$ is zero at $(2, -1)$, and $f(2, -1) = 4 - 2 + 1 - 6 = -3$ is the minimum.
:::

::: answer chk:cvxf-strong-smooth
The Hessian has the rows $(4, 2)$ and $(2, 4)$ and the eigenvalues $2$ and $6$. So $\mu = 2$, $L = 6$ and $\kappa = 3$. At $x = (1, 0)$, $f(x) = 2$ and $\nabla f(x) = (4, 2)$. The descent lemma says $f(0, 0) \le 2 + \langle (4, 2), (-1, 0) \rangle + 3 \cdot 1 = 1$, and indeed $f(0, 0) = 0$.
:::

::: answer chk:cvxf-subgradients
For $\lvert x \rvert + x^2$, rule 2 of @prop:cvxf-subdifferential-rules gives $\partial f(0) = [-1, 1] + \{ 0 \} = [-1, 1]$. For $\max(x, 2x, 0)$ all three functions are $0$ at $0$, so by rule 3 $\partial f(0)$ is the hull of $\{ 1, 2, 0 \}$, the interval $[0, 2]$. Both contain $0$, so $0$ is a minimizer of both. For the second function every $x \le 0$ is a minimizer.
:::

::: answer chk:cvxf-conjugate
For $\lvert x \rvert$ the conjugate is $0$ on $[-1, 1]$ and $+\infty$ outside, by item 5 of @sec:cvxf-conjugate. For $-\log x$, the function $yx + \log x$ is unbounded for $y \ge 0$. For $y < 0$ its maximum is at $x = -1/y$, so $f^*(y) = -1 - \log(-y)$. At $x = 2$, $y = -1$: $f(2) + f^*(-1) = -\log 2 - 1 \approx -1.693$, which is at least $\langle 2, -1 \rangle = -2$.
:::

::: answer chk:cvxf-quasiconvex
No. The points $(1, 0)$ and $(0, 1)$ lie in the sublevel set at 0, but their midpoint has $f = \frac14$. On the quadrant it is not quasiconvex either: $(4, \frac14)$ and $(\frac14, 4)$ have $f = 1$, and their midpoint has $f = 2.125^2 > 1$. It is log-concave there, since $\log f = \log x_1 + \log x_2$ is concave.
:::

## Exercises

::: solution exr:cvxf-normal-cone
1. $g \in \partial \iota_C(x)$ means $\iota_C(y) \ge \langle g, y - x \rangle$ for all $y$. For $y \notin C$ this holds, and for $y \in C$ it says $\langle g, y - x \rangle \le 0$. For each $y$ the set of these $g$ is a closed half-space through 0, so their intersection is a closed convex cone.
2. At the centre, $\{ 0 \}$. At $(1, \frac12)$, the ray $\{ (t, 0) : t \ge 0 \}$. At $(1, 1)$, the quadrant $\{ (s, t) : s, t \ge 0 \}$.
3. The ray $\{ t x : t \ge 0 \}$: by the Cauchy-Schwarz inequality, $\langle g, y - x \rangle \le 0$ for all $y$ in the disc exactly when $g$ is a nonnegative multiple of $x$.
:::

::: solution exr:cvxf-quasiconvex-line
On $\mathbb{R}$ the convex sets are the intervals. If $f$ has one of the three shapes, each sublevel set is an interval. Conversely, let $f$ be quasiconvex and let $c$ be a minimizer of $f$ on a closed interval $[a, b]$. If $f$ were not nonincreasing on $[a, c]$, there would be $s < t \le c$ with $f(s) < f(t)$; then $s$ and $c$ lie in the sublevel set at $\max(f(s), f(c)) < f(t)$ but $t$ does not, which is impossible. In the same way $f$ is nondecreasing on $[c, b]$. Letting $[a, b]$ grow gives the three shapes: the minimizers either stay in a bounded set, or run off to one side.
:::

::: solution exr:cvxf-monotone-convex
Let $z_t = x + t(y - x)$. For $s < t$, $\varphi'(t) - \varphi'(s) = \langle \nabla f(z_t) - \nabla f(z_s), y - x \rangle = \frac{1}{t - s} \langle \nabla f(z_t) - \nabla f(z_s), z_t - z_s \rangle \ge 0$. So $\varphi$ is convex for each line, and then $f$ is convex: the inequality of convexity for $x, y$ is that of $\varphi$ at $0$ and $1$.
:::

::: solution exr:cvxf-logistic
1. $\nabla \ell(x) = -b \sigma(-u) a$, since $\frac{d}{du} \log(1 + e^{-u}) = -\sigma(-u)$. Differentiating again, with $\sigma' = \sigma (1 - \sigma)$ and $b^2 = 1$, gives $\sigma(-u)(1 - \sigma(-u)) a a^{\mathsf T} = \sigma(u) \sigma(-u) a a^{\mathsf T}$.
2. The factor $p(1 - p)$ with $p = \sigma(u)$ lies in $(0, \frac14]$, and $a a^{\mathsf T}$ has the eigenvalues $\lVert a \rVert^2$ and 0. So $0 \preceq \nabla^2 \ell \preceq \frac14 \lVert a \rVert^2 I$, and @prop:cvxf-hessian-bounds gives $L = \frac14 \lVert a \rVert^2$. At $x = 0$ the bound is attained, so no smaller $L$ works.
3. For $n \ge 2$ the Hessian has the eigenvalue $0$ in the directions orthogonal to $a$. For $n = 1$, $\sigma(u) \sigma(-u) \to 0$ as $u \to \infty$. In both cases no $\mu > 0$ bounds the Hessian from below. With the ridge term, $\mu = \lambda$ and $L = \frac14 \lVert a \rVert^2 + \lambda$.
:::

::: solution exr:cvxf-self-conjugate
With $y = x$, @eq:cvxf-fenchel-young gives $2 f(x) \ge \lVert x \rVert^2$, so $f \ge q$ for $q = \frac12 \lVert \cdot \rVert^2$. If $g \le h$, then $\langle y, x \rangle - h(x) \le \langle y, x \rangle - g(x)$, so $h^* \le g^*$. Hence $f = f^* \le q^* = q$, and $f = q$.
:::

::: solution exr:cvxf-norm-conjugate
1. If $\lVert y \rVert_* \le 1$, then $\langle y, x \rangle \le \lVert x \rVert$ for all $x$, so the supremum is $0$, at $x = 0$. If $\lVert y \rVert_* > 1$, there is $x$ with $\lVert x \rVert \le 1$ and $\langle y, x \rangle > 1$. Then $\langle y, tx \rangle - \lVert tx \rVert \ge t (\langle y, x \rangle - 1) \to \infty$.
2. A linear function on the unit ball of $\lVert \cdot \rVert_1$ has its maximum at a corner $\pm e_i$, so the dual norm is $\max_i \lvert y_i \rvert$. For the Euclidean norm, the Cauchy-Schwarz inequality gives $\langle y, x \rangle \le \lVert y \rVert$, with equality at $x = y / \lVert y \rVert$.
3. Write $x$ as $r u$ with $r \ge 0$ and $\lVert u \rVert_1 = 1$. Then $\sup_x (\langle y, x \rangle - \frac12 \lVert x \rVert_1^2) = \sup_{r \ge 0} (r \lVert y \rVert_\infty - \frac12 r^2) = \frac12 \lVert y \rVert_\infty^2$.
:::

::: solution exr:cvxf-lse-conjugate
If $y_k < 0$, take $x = -t e_k$. Then $\langle y, x \rangle - \operatorname{lse}(x) \ge -t y_k - \log n \to \infty$. If $y \ge 0$ and $s = \sum_i y_i \ne 1$, take $x = t (1, \dots, 1)$. Then the value is $t s - t - \log n$, which is unbounded as $t \to \pm \infty$. Now let $y \in \Delta_n$. By Jensen's inequality for the concave $\log$, with the weights $y_i$ over the $i$ with $y_i > 0$,
$$ \operatorname{lse}(x) \ge \log \sum_{y_i > 0} y_i \frac{e^{x_i}}{y_i} \ge \sum_{y_i > 0} y_i (x_i - \log y_i) , $$
so $\langle y, x \rangle - \operatorname{lse}(x) \le \sum_i y_i \log y_i$. Equality is attained, or approached, by $x_i = \log y_i$ where $y_i > 0$ and $x_i = -t$ with $t \to \infty$ elsewhere.
:::

::: solution exr:cvxf-subdifferential-sum
For $g_i \in \partial f_i(x)$, add the two inequalities @eq:cvxf-subgradient. For $g \in \partial f_1(Ax + b)$, $f_1(Ay + b) \ge f_1(Ax + b) + \langle g, A(y - x) \rangle = h(x) + \langle A^{\mathsf T} g, y - x \rangle$. For the maximum $f$, if $g_i \in \partial f_i(x)$, then $f(y) \ge f_i(y) \ge f(x) + \langle g_i, y - x \rangle$, since $f_i(x) = f(x)$. Combine the two inequalities with the weights $1 - t$ and $t$. Since both subdifferentials are convex, these combinations make up the whole hull.
:::

::: solution exr:cvxf-linear-fractional
For $x \in P$, the pair $s = 1/(c^{\mathsf T} x + d) > 0$ and $z = sx$ satisfies $Gz = s Gx \le hs$ and $c^{\mathsf T} z + ds = 1$, and $a^{\mathsf T} z + bs$ is the value of the ratio at $x$. Conversely, let $(z, s)$ be feasible. If $s > 0$, then $x = z / s$ lies in $P$ and gives the same value. If $s = 0$, then $Gz \le 0$ and $c^{\mathsf T} z = 1$, so $z \ne 0$ and $x + tz \in P$ for all $x \in P$ and $t \ge 0$; this is impossible for a bounded $P$. So the two problems have the same values.
:::

::: solution exr:cvxf-legendre-compute
1. The largest error is about $5 \cdot 10^{-5}$, near $y = \pm 4$. The maximizer $x^* = \operatorname{sign}(y) \sqrt{\lvert y \rvert}$ of $yx - f(x)$ is at most $h/2$ from the grid, with $h = 0.01$, so the error is at most $\frac12 f''(x^*) (h/2)^2 = \lvert x^* \rvert h^2 / 4$, largest at $\lvert x^* \rvert = 2$.
2. The biconjugate is the convex envelope of $\cos$ on $[0, 4\pi]$. It equals $-1$ on $[\pi, 3\pi]$, and on $[0, \pi]$ it is the line from $(0, 1)$ tangent to the graph at the root $x_0 \approx 2.331$ of $1 - \cos x = x \sin x$, followed by $\cos$ itself. The two agree on $[x_0, \pi]$, on $[3\pi, 4\pi - x_0]$ with $4\pi - x_0 \approx 10.235$, and at the ends $0$ and $4\pi$.
:::

::: solution exr:cvxf-lean-convex
```lean
import Mathlib

theorem convexOn_sq_add_norm :
    ConvexOn ℝ Set.univ (fun x : ℝ => x ^ 2 + ‖x‖) :=
  (Even.convexOn_pow even_two).add convexOn_univ_norm
```

`Even.convexOn_pow` says that $x^n$ is convex on $\mathbb{R}$ for even $n$, `convexOn_univ_norm` that a norm is convex, and `ConvexOn.add` that the sum of two convex functions is convex.
:::

::: solution exr:cvxf-first-order-proof
1. The strict inequality gives $f(x) > f(z) + \langle \nabla f(z), x - z \rangle$ and $f(y) > f(z) + \langle \nabla f(z), y - z \rangle$. The weighted sum is $(1 - t) f(x) + t f(y) > f(z) + \langle \nabla f(z), (1 - t) x + t y - z \rangle = f(z)$.
2. Part 1 of the theorem gives $f(m) \ge f(x) + \frac12 \langle \nabla f(x), y - x \rangle$. With $f(m) < \frac12 f(x) + \frac12 f(y)$ this gives $f(y) > f(x) + \langle \nabla f(x), y - x \rangle$.
3. At $x = 0$ the inequality is $y^4 > 0$ for $y \ne 0$, which holds. So $x^4$ is strictly convex by part 2, though $f''(0) = 0$. A positive definite Hessian is enough for strict convexity but not necessary.
:::

::: solution exr:cvxf-continuity-proof
Step 1. Each point of the simplex $S$ with the corners $x \pm \delta e_i$ is a convex combination of the corners, so by Jensen's inequality $f \le M$ on $S$, with $M$ the largest value at a corner. The simplex contains the ball $B(x, \delta / \sqrt{n})$; take $2r = \delta / \sqrt{n}$. Step 2. For $\lVert h \rVert < 2r$, $f(x) \le \frac12 f(x + h) + \frac12 f(x - h)$, so $f(x + h) \ge 2 f(x) - M$. So $\lvert f \rvert$ is bounded on $B(x, 2r)$, and $f$ varies by at most $2(M - f(x))$ there. Step 3. The point $w$ lies in $B(x, 2r)$, and $z = (1 - \theta) y + \theta w$ with $\theta = \lVert z - y \rVert / (\lVert z - y \rVert + r)$. Convexity gives $f(z) - f(y) \le \theta (f(w) - f(y)) \le \frac{\lVert z - y \rVert}{r} \cdot 2 (M - f(x))$. Exchanging $y$ and $z$ gives the Lipschitz bound.
:::

::: solution exr:cvxf-cocoercive-proof
1. $g$ differs from $f$ by a linear function, so it is convex and L-smooth with $\nabla g(z) = \nabla f(z) - \nabla f(x)$, which vanishes at $z = x$. By @thm:cvxf-first-order, $x$ minimizes $g$.
2. By @eq:cvxf-sufficient-decrease for $g$ at $y$, $g(x) \le g\big(y - \frac1L \nabla g(y)\big) \le g(y) - \frac{1}{2L} \lVert \nabla f(y) - \nabla f(x) \rVert^2$. Write out $g(x)$ and $g(y)$.
3. The same with $x$ and $y$ exchanged gives $f(y) \le f(x) - \langle \nabla f(y), x - y \rangle - \frac{1}{2L} \lVert \nabla f(x) - \nabla f(y) \rVert^2$. The sum of the two is @eq:cvxf-cocoercive.
:::

::: solution exr:cvxf-fenchel-history
1. For fixed $y$, the function $xy - f(x)$ is strictly concave with the derivative $y - f'(x)$, which is zero at $x = (f')^{-1}(y)$. So $g(y) = f^*(y)$. Differentiating $g(y) = x(y) y - f(x(y))$ gives $g'(y) = x(y) + (y - f'(x(y))) x'(y) = x(y)$. So $g' = (f')^{-1}$, and the transform of $g$ is $f$, by the same computation or by @thm:cvxf-biconjugate.
2. $L'(v) = mv = p$, so $v = p/m$ and $H(p) = pv - \frac12 m v^2 = \frac{p^2}{2m}$, the kinetic energy.
:::
