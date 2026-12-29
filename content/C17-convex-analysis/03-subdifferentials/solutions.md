---
title: Solutions
---

## Check yourself

::: answer chk:cvsd-opening
1. $f(x) = \sum_n n \cdot n^{-2} = \sum_n 1/n = +\infty$, so $x \notin \operatorname{dom} f$.
2. Yes. $f(x) = \sum_n n^{-3}$ is finite, and the candidate $y_n = 2 n x_n = 2/n$ lies in $\ell^2$. By @eq:cvsd-opening-gap its gap is $0$, so $y = (2/n)$ is a subgradient, and it is the only one.
3. $N = 100$ gives $\varepsilon_N = 0.0313 < 0.05$, and $\lVert z^{(100)} - x \rVert = 0.0118$.
:::

::: answer chk:cvsd-max-formula
1. $\partial f(0) = [1, 2]$. The derivatives are $f'(0; 1) = 2 = \max_{y \in [1, 2]} y$ and $f'(0; -1) = -1 = \max_{y \in [1, 2]} (-y)$.
2. $\{ 1 \} \times [-1, 1]$, by @eq:cvsd-norm with the dual norm $\max(\lvert y_1 \rvert, \lvert y_2 \rvert)$.
3. Here $M = \{ 1 \}$ and $s(1) = 1$, so $\partial \lVert \cdot \rVert (u) = \{ \delta_1 \}$. By @cor:cvsd-gateaux the norm is Gâteaux differentiable at $u$.
:::

::: answer chk:cvsd-calculus
1. $\partial \lvert \cdot \rvert (0) = [-1, 1]$ in each variable, so $\partial f(0) = [-1, 1]^2$.
2. $A^* b = (b, -b)$ and $\partial \lvert \cdot \rvert (0) = [-1, 1]$, so $\partial (f \circ A)(1, 1) = \{ (b, -b) : \lvert b \rvert \le 1 \}$.
3. Both pieces are active at $1$, with the derivatives $1$ and $2$. By @prop:cvsd-max-rule, $\partial f(1) = [1, 2]$.
:::

::: answer chk:cvsd-epsilon
1. $f^* = \iota_{\{ 3 \}}$, so the gap is $0$ at $y = 3$ and $+\infty$ elsewhere. Thus $\partial_\varepsilon f(0) = \{ 3 \}$.
2. $f^*(y) = y^2/4$, and the gap at $1$ is $(1 - y/2)^2$. So $\partial_\varepsilon f(1) = [2 - 2 \sqrt{\varepsilon}, 2 + 2 \sqrt{\varepsilon}]$. At $d = 1$ the quotient is $((1 + t)^2 - 1 + \varepsilon)/t = 2 + t + \varepsilon / t$, with the least value $2 + 2 \sqrt{\varepsilon}$ at $t = \sqrt{\varepsilon}$.
3. Divide the inequality $\lambda f(u) \ge \lambda f(x) + \langle u - x, y \rangle - \varepsilon$ by $\lambda$. It says $y / \lambda \in \partial_{\varepsilon / \lambda} f(x)$.
:::

::: answer chk:cvsd-ekeland
1. $f(1) = 1 = \inf f + 1$. Part 1: $\frac14 + \frac12 \le 1$. Part 2: $\frac12 \le 1$. Part 3: $w^2 - \frac14 + \lvert w - \frac12 \rvert$ equals $(w - \frac12)(w + \frac32)$ for $w > \frac12$ and $(\frac12 - w)^2$ for $w < \frac12$, and both are positive.
2. The gap is $f(1) + f^*(0) - 0 = 1$, so the least $\varepsilon$ is $1$. Then $z = 0$ and $y = 0 \in [-1, 1] = \partial f(0)$ work, with $\lvert z - 1 \rvert = 1 = \sqrt{\varepsilon}$.
3. It applies @thm:cvsd-ekeland on the metric space $X$, which must be complete.
:::

::: answer chk:cvsd-cyclic
1. No. The two pairs give $(0 - 1)(1 - 0) = -1 < 0$, so the set is not monotone.
2. $f(2, 0) = \max(0, 1, 1) = 1$ and $f(0, 3) = \max(0, 2, 3) = 3$.
3. $f(x) = \frac12 \langle x, A x \rangle$. Its gradient is $A x$.
:::

::: answer chk:cvsd-differentiability
1. At the points with $x_1 x_2 \ne 0$. This set is open and dense, so it is a dense $G_\delta$ set.
2. No. Its second coordinate is $0$.
3. The quotient is $(\delta + \delta - 0)/\delta = 2$ for $h = \pm 1$, so $\Delta(0, \delta) = 2$ for all $\delta$. It does not tend to $0$, and $\lvert t \rvert$ is not differentiable at $0$.
:::

::: answer chk:cvsd-duality-mapping
1. The dual norm is $\lvert y_1 \rvert + \lvert y_2 \rvert$. $J(1, 0)$ asks for $\lvert y_1 \rvert + \lvert y_2 \rvert = 1$ and $y_1 = 1$, so $J(1, 0) = \{ (1, 0) \}$. Here $\lVert (1, 1) \rVert = 1$, so $J(1, 1)$ asks for $\lvert y_1 \rvert + \lvert y_2 \rvert = 1$ and $y_1 + y_2 = 1$. It is the segment from $(1, 0)$ to $(0, 1)$.
2. $\lVert x \rVert_4 = 2^{1/4}$ and $J(x) = 2^{(2 - 4)/4} (1, 1) = 2^{-1/2} (1, 1)$. Then $\lVert J(x) \rVert_{4/3} = 2^{-1/2} \cdot 2^{3/4} = 2^{1/4}$ and $\langle x, J(x) \rangle = 2^{1/2} = \lVert x \rVert^2$.
3. If $y \in J(x)$, then $\lVert t y \rVert = \lvert t \rvert \lVert x \rVert = \lVert t x \rVert$ and $\langle t x, t y \rangle = t^2 \lVert x \rVert^2$, so $t y \in J(t x)$. For $t \ne 0$ apply this to $1/t$ as well. For $t = 0$ both sides are $\{ 0 \}$.
:::

## Exercises

::: solution exr:cvsd-two-corners
By @thm:cvsd-sum-rule, $\partial f(t) = \partial \lvert \cdot \rvert (t) + \partial \lvert \cdot - 1 \rvert (t)$. So $\partial f(t) = \{ -2 \}$ for $t < 0$, $[-2, 0]$ at $t = 0$, $\{ 0 \}$ for $0 < t < 1$, $[0, 2]$ at $t = 1$, and $\{ 2 \}$ for $t > 1$. The set $\{ t : 0 \in \partial f(t) \} = [0, 1]$ is the set of minimum points, with $\min f = 1$.
:::

::: solution exr:cvsd-euclidean-norm
The dual norm is again Euclidean. By @ex:cvsd-norm the subdifferential at $0$ is the closed unit ball. For $x \ne 0$ it is the set of $y$ with $\lVert y \rVert = 1$ and $\langle x, y \rangle = \lVert x \rVert$. Equality in the Cauchy-Schwarz inequality gives $y = x / \lVert x \rVert$, the gradient.
:::

::: solution exr:cvsd-eps-abs
The conjugate of $\lvert \cdot \rvert$ is $\iota_{[-1, 1]}$, so the gap at $0$ is $\iota_{[-1, 1]}(y)$, and $\partial_\varepsilon \lvert \cdot \rvert (0) = [-1, 1] = \partial \lvert \cdot \rvert (0)$ for each $\varepsilon$. For $\iota_{[0, 1]}$ the condition is $u y \le \varepsilon$ for $u \in [0, 1]$, that is, $y \le \varepsilon$. So $\partial_\varepsilon \iota_{[0, 1]}(0) = (-\infty, \varepsilon]$, while $\partial \iota_{[0, 1]}(0) = (-\infty, 0]$.
:::

::: solution exr:cvsd-three-pairs
1. The pairs $(0, 1)$ and $(2, 0)$ give $(0 - 2)(1 - 0) = -2 < 0$. The set is not monotone, so it is not cyclically monotone.
2. The $y$ values do not decrease as $x$ grows, so the set is monotone, and cyclically monotone by @prop:cvsd-real-line. The weights $w_{ij} = (x_j - x_i) y_i$ are $w_{01} = w_{02} = 0$, $w_{10} = -1$, $w_{12} = 1$, $w_{20} = -2$, $w_{21} = -1$. The longest paths from $0$ are $\varphi_0 = 0$, $\varphi_1 = 0$, $\varphi_2 = 1$, so $f(x) = \max(0, x - 1, 1 + (x - 2)) = \max(0, x - 1)$. Indeed $0 \in \partial f(0)$, $1 \in [0, 1] = \partial f(1)$ and $1 \in \partial f(2)$.
:::

::: solution exr:cvsd-hilbert-j
Let $y \in J(x)$. Then $\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2 \langle x, y \rangle + \lVert y \rVert^2 = \lVert x \rVert^2 - 2 \lVert x \rVert^2 + \lVert x \rVert^2 = 0$, so $y = x$. And $x \in J(x)$, since $J(x)$ is not empty, or by a direct check.
:::

::: solution exr:cvsd-support-subdifferential
1. For $v \in X^*$, $\sigma_C(v) \ge \langle x, v \rangle = \sigma_C(y) + \langle x, v - y \rangle$. This is the subgradient inequality for the element $x$ of $X^{**}$.
2. The dual norm of $c_0$ is the norm of $\ell^1$, so $\sigma_C = \lVert \cdot \rVert_1$ on $\ell^1$. Each $y_n \ne 0$, so @ex:cvsd-ell-one gives $\partial \lVert \cdot \rVert_1 (y) = \{ (\operatorname{sign} y_n) \} = \{ (1, 1, 1, \dots) \}$ in $(\ell^1)^* = \ell^\infty$. This sequence does not tend to $0$, so it is not in $c_0$. By @sec:cvsd-duality-mapping no $x \in C$ has $\langle x, y \rangle = 1$, so part 1 gives no element here.
:::

::: solution exr:cvsd-max-eigenvalue
Let $K = \operatorname{conv} \{ v v^{\mathsf T} : \lVert v \rVert = 1 \}$. It is the convex hull of a compact set in finite dimension, so it is compact. As $\langle A, v v^{\mathsf T} \rangle = v^{\mathsf T} A v$, we have $\lambda(A) = \max_{\lVert v \rVert = 1} v^{\mathsf T} A v = \sigma_K(A)$. Let $X \in \partial \sigma_K(A)$. The test points $B = 0$ and $B = 2 A$ give $\langle A, X \rangle = \sigma_K(A)$, and then $\sigma_K(B) \ge \langle B, X \rangle$ for all $B$. By part 3 of @prop:csep-support-function, $X \in K$. With part 1 of @exr:cvsd-support-subdifferential, $\partial \lambda(A) = \{ X \in K : \langle A, X \rangle = \lambda(A) \}$.

Write $X = \sum \mu_i v_i v_i^{\mathsf T}$ with $\mu_i > 0$, $\sum \mu_i = 1$ and $\lVert v_i \rVert = 1$. Then $\langle A, X \rangle = \sum \mu_i v_i^{\mathsf T} A v_i \le \lambda(A)$, with equality exactly when each $v_i^{\mathsf T} A v_i = \lambda(A)$. A unit vector $v$ has $v^{\mathsf T} A v = \lambda(A)$ exactly when $A v = \lambda(A) v$, by the spectral theorem. This gives the formula. For $A = I$ each unit vector is an eigenvector, so $\partial \lambda(I) = K$. By the spectral theorem $K$ is the set of positive semidefinite matrices with trace $1$.
:::

::: solution exr:cvsd-total-variation
Let $D$ be the $(n - 1) \times n$ matrix with $(D u)_i = u_{i+1} - u_i$. The norm $\lVert \cdot \rVert_1$ is continuous, so @cor:cvsd-chain-rule gives $\partial T(u) = \{ D^{\mathsf T} p : p \in \partial \lVert \cdot \rVert_1 (D u) \}$. Here $p_i = \operatorname{sign}(u_{i+1} - u_i)$ where this is not $0$, and $p_i \in [-1, 1]$ elsewhere, and $(D^{\mathsf T} p)_j = p_{j-1} - p_j$ with $p_0 = p_n = 0$. For $u = (0, 0, 1)$ we have $D u = (0, 1)$ and $p = (p_1, 1)$, so $\partial T(u) = \{ (-p_1, p_1 - 1, 1) : \lvert p_1 \rvert \le 1 \}$, the segment from $(1, -2, 1)$ to $(-1, 0, 1)$.
:::

::: solution exr:cvsd-caristi
Let $x_0 \in E$, $\varepsilon = \varphi(x_0) - \inf \varphi + 1$ and $\lambda = \varepsilon$. Then @thm:cvsd-ekeland applies to $\varphi$ with $\varepsilon / \lambda = 1$, and gives $z$ with $\varphi(w) > \varphi(z) - d(w, z)$ for all $w \ne z$. If $T z \ne z$, take $w = T z$: then $\varphi(T z) > \varphi(z) - d(T z, z) \ge \varphi(T z)$, a contradiction. So $T z = z$.
:::

::: solution exr:cvsd-eps-parabola-halfplane
For $c > 0$ the points of $A$ with $t > s^2$ give smaller values of $s - c t$ than $(s, s^2)$, so the test on the parabola suffices. A program with this test and $60$ steps of bisection on $c \in [0, 10^4]$ gives the least $c$ as $2.5000$, $25.0000$ and $250.0000$ for $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$. These agree with $1/(4 \varepsilon)$ from @sec:cvsd-epsilon, where $s - c s^2$ has the largest value $1/(4c)$ at $s = 1/(2c)$. The vector $(1, -c)$ grows as $\varepsilon \to 0$, and the sum with $(0, c) \in \partial_\varepsilon \iota_B(0)$ stays at $(1, 0)$.
:::

::: solution exr:cvsd-three-sums
Let $\bar x \in \operatorname{dom} f_3$ be the point where $f_1$ and $f_2$ are finite and continuous. Then $\bar x \in \operatorname{dom}(f_2 + f_3)$, so @thm:cvsd-sum-rule gives $\partial (f_1 + (f_2 + f_3)) = \partial f_1 + \partial (f_2 + f_3)$. As $f_2$ is finite and continuous at $\bar x \in \operatorname{dom} f_3$, the theorem gives $\partial (f_2 + f_3) = \partial f_2 + \partial f_3$.
:::

::: solution exr:cvsd-derivative-continuous
For $s < t$ in $I$ we have $f'_+(s) \le f'_-(t)$, and $f'_-(t) \le f'_+(t)$. Let $t \in I$ and $s > t$. For $r > s$, $f'_+(s) \le (f(r) - f(s))/(r - s)$. Let $s \downarrow t$: by continuity of $f$, $\limsup_{s \downarrow t} f'_+(s) \le (f(r) - f(t))/(r - t)$, and $r \downarrow t$ gives at most $f'_+(t)$. The bound $f'_+(s) \ge f'_+(t)$ holds for $s > t$, so $f'_+(s) \to f'_+(t)$ as $s \downarrow t$. In the same way $f'_-(s) \to f'_-(t)$ as $s \uparrow t$. Now let $t \in D$ and $s \in D$. Then $f'(s) = f'_+(s) = f'_-(s)$, and both one-sided limits at $t$ are $f'(t)$.
:::

::: solution exr:cvsd-unbounded
1. The condition is $u y \le 0$ for $u \in [0, 1]$, so $\partial \iota_{[0, 1]}(0) = (-\infty, 0]$. This does not contradict @thm:cvsd-max-formula, since $\iota_{[0, 1]}$ is not continuous at $0$.
2. For $\lVert h \rVert < 1$, $\langle r h, y \rangle \le f(x + r h) - f(x) \le M - f(x)$. The supremum over $h$ gives $r \lVert y \rVert \le M - f(x)$.
:::

::: solution exr:cvsd-small-derivative
The function $f$ is continuous, hence lower semicontinuous. Choose $x_0$ with $f(x_0) \le \inf f + \varepsilon$, and apply @thm:cvsd-ekeland with $\lambda = 1$. It gives $z$ with $f(z) \le f(x_0)$ and $f(z + t h) \ge f(z) - \varepsilon t \lVert h \rVert$ for $t > 0$ and $h \in X$. Divide by $t$ and let $t \downarrow 0$: $\langle h, f'(z) \rangle \ge -\varepsilon \lVert h \rVert$. With $-h$ in place of $h$ this gives $\lvert \langle h, f'(z) \rangle \rvert \le \varepsilon \lVert h \rVert$, so $\lVert f'(z) \rVert \le \varepsilon$.
:::

::: solution exr:cvsd-max-norm-frechet
At $u = 0$ the subdifferential is the unit ball of $X^*$, so there is no derivative. Let $u \ne 0$, and let $M$ be the set of $t$ with $\lvert u(t) \rvert = \lVert u \rVert$. If $M$ has two points $t \ne t'$, then $s(t) \delta_t \ne s(t') \delta_{t'}$ both lie in $\partial \lVert \cdot \rVert (u)$ by @sec:cvsd-max-formula, and the norm is not Gâteaux differentiable at $u$. Let $M = \{ t_0 \}$. Choose distinct $t_n \to t_0$ with $t_n \ne t_0$, and let $y_n = s(t_0) \delta_{t_n}$. Then $\lVert y_n \rVert = 1$, and $\langle u, y_n \rangle = s(t_0) u(t_n) \to \lVert u \rVert$. For $s \ne t$ a continuous $v$ with $\lvert v \rvert \le 1$, $v(s) = 1$ and $v(t) = -1$ shows $\lVert \delta_s - \delta_t \rVert = 2$. So $\lVert y_n - y_m \rVert = 2$ for $n \ne m$, the sequence does not converge, and @thm:cvsd-smulian shows that the norm is not Fréchet differentiable at $u$.
:::

::: solution exr:cvsd-ell-one-uncountable
At $x = 0$ the subdifferential is the unit ball of the dual, so there is no derivative. Let $x \ne 0$. The set $S = \{ j : x_j \ne 0 \}$ is the union of the finite sets $\{ j : \lvert x_j \rvert > 1/k \}$, so it is countable, and some $i \in I$ is not in $S$. For $\sigma = \pm 1$ let $y^\sigma_j = \operatorname{sign} x_j$ for $j \in S$, $y^\sigma_i = \sigma$, and $y^\sigma_j = 0$ otherwise. The functional $x' \mapsto \sum_j x'_j y^\sigma_j$ has norm at most $1$, and its value at $x$ is $\lVert x \rVert_1$. By @ex:cvsd-norm both functionals lie in $\partial \lVert \cdot \rVert (x)$, and they differ at $e_i$. By @cor:cvsd-gateaux the norm is not Gâteaux differentiable at $x$.
:::

::: solution exr:cvsd-ekeland-complete
Let $(x_n)$ be a Cauchy sequence with no limit. For each $x$ the numbers $d(x, x_n)$ form a Cauchy sequence, so $f(x) = 2 \lim_n d(x, x_n)$ exists. The function $f$ is $2$-Lipschitz, so it is continuous. It is positive, since $f(x) = 0$ would give $x_n \to x$. Also $f(x_m) \le 2 \sup_{n \ge m} d(x_m, x_n) \to 0$, so $\inf f = 0$. Choose $m$ with $f(x_m) \le 1$, and apply the principle with $x_0 = x_m$ and $\varepsilon = \lambda = 1$. It gives $z$ with $f(w) > f(z) - d(w, z)$ for all $w \ne z$. Only finitely many $x_m$ equal $z$, since $f(x_m) \to 0 < f(z)$. Take $w = x_m$ and let $m \to \infty$: then $0 \ge f(z) - \frac12 f(z)$, which contradicts $f(z) > 0$.
:::

::: solution exr:cvsd-dual-frechet-reflexive
This solution is ours. Let $y \in X^*$ with $\lVert y \rVert = 1$. Choose $x_n \in X$ with $\lVert x_n \rVert = 1$ and $\langle x_n, y \rangle \to 1$. In $X^{**}$ the points $x_n$ have norm $1$, by @prop:hahn-bidual-isometry. Apply @thm:cvsd-smulian in the normed space $X^*$ at the point $y$: the sequence $(x_n)$ converges in the norm of $X^{**}$. The image of $X$ in $X^{**}$ is complete, hence closed, so the limit is some $x \in X$ with $\lVert x \rVert = 1$ and $\langle x, y \rangle = 1$. So $y$ attains its norm. By scaling, each $y \in X^*$ attains its norm on $\overline{B}_X$, and @thm:csep-james shows that $X$ is reflexive.
:::

::: solution exr:cvsd-lean
We write the two subgradient inequalities at the other point and add them.

```lean
import Mathlib

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (f : E → ℝ) (x₁ x₂ : E)
    (g₁ g₂ : E →L[ℝ] ℝ) (h₁ : ∀ y, f x₁ + g₁ (y - x₁) ≤ f y)
    (h₂ : ∀ y, f x₂ + g₂ (y - x₂) ≤ f y) :
    0 ≤ (g₁ - g₂) (x₁ - x₂) := by
  have a := h₁ x₂
  have b := h₂ x₁
  simp only [sub_apply, map_sub] at *
  linarith
```

The inequalities $f(x_1) + g_1(x_2 - x_1) \le f(x_2)$ and $f(x_2) + g_2(x_1 - x_2) \le f(x_1)$ add up to $g_1(x_2 - x_1) + g_2(x_1 - x_2) \le 0$, which is the claim.
:::
