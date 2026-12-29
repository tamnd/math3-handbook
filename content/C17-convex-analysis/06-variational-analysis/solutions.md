---
title: Solutions
---

## Check yourself

::: answer chk:vrnl-opening
1. At $(0, 2)$ we have $x_1 = 0$ and $x_2 > 0$, so the Fréchet subgradients form $[-1, 1] \times \{ -1 \}$. At $(3, 0)$ we have $x_2 = 0$, and there is none.
2. Off the axes $\nabla g(x) = (\operatorname{sign} x_1, \operatorname{sign} x_2)$, with the four limits $(\pm 1, \pm 1)$ at $0$. The function $g$ is convex, so by part 5 of @prop:vrnl-limiting-subgradients its Fréchet subgradients at $0$ form $\partial g(0) = [-1, 1]^2$.
3. $-f(x) = \lvert x_2 \rvert - \lvert x_1 \rvert$ is $f$ with the two coordinates swapped. The computation of @sec:vrnl-opening with the coordinates swapped gives $\partial_L (-f)(0) = \{ -1, 1 \} \times [-1, 1]$.
:::

::: answer chk:vrnl-clarke
1. The function is Lipschitz with the constant $1$, so $f^\circ(0; v) \le \lvert v \rvert$. With $y = -t v$ the quotient is $(-0 + \lvert t v \rvert)/t = \lvert v \rvert$. So $f^\circ(0; v) = \lvert v \rvert$ and $\partial_C f(0) = [-1, 1]$.
2. Off the line $x_1 = x_2$, a null set, the gradient is $(1, 0)$ where $x_1 > x_2$ and $(0, 1)$ where $x_2 > x_1$. Both occur near $0$, so $\partial_C f(0)$ is the segment from $(1, 0)$ to $(0, 1)$.
3. Here $f(y) - f(x) = 0 = 2 \xi$, so $\xi = 0$. For $u \ne 0$, $\partial_C f(u) = \{ \operatorname{sign} u \}$ by part 7 of @prop:vrnl-clarke-properties, and $\partial_C f(0) = [-1, 1]$ by part 6. So the only choice is $u = 0$ and $\xi = 0$.
:::

::: answer chk:vrnl-normals
1. $C$ is closed and convex, so by part 5 of @prop:vrnl-limiting-subgradients both cones equal the convex normal cone $\{ v : v_1 \le 0 , \ v_2 \le 0 \}$.
2. For each $v$, $(\sqrt{\lvert u \rvert} - v u)/\lvert u \rvert \ge 1/\sqrt{\lvert u \rvert} - \lvert v \rvert \to +\infty$ as $u \to 0$. So the lower limit is $+\infty \ge 0$, and every $v$ is a Fréchet subgradient.
3. By @def:vrnl-limiting-subdifferential, $(v, -1) \in N_{\operatorname{epi} f}(0, 0)$ exactly when $v \in \partial_L f(0) = [0, \infty)$, and $-1 \notin [0, \infty)$. The normals $(-1, -1)$ sit at the points $(1/k, 1 - 1/k)$ of the graph, which tend to $(0, 1)$ and not to $(0, 0)$.
:::

::: answer chk:vrnl-extremal
1. $A \cap B = \{ 0 \}$. With $a_k = (0, 1/k)$ the set $A - a_k = \{ x_2 \le -1/k \}$ misses $B \subseteq \{ x_2 \ge 0 \}$. Both sets are convex, $N_A(0) = \mathbb{R}_+ (0, 1)$ and $N_B(0) = \mathbb{R}_+ (0, -1)$, so $v = (0, 1)$.
2. $f + g = x + \iota_{[0, \infty)}$ is convex, and $\partial (f + g)(0) = (-\infty, 1]$. Also $\partial_L f(0) = (-\infty, 0]$ and $\partial_L g(0) = [-1, 1]$, with the sum $(-\infty, 1]$. The two sides are equal.
3. They give $\lVert y_k - x \rVert^2 \le \lVert a_k \rVert$ and $\lVert z_k - x \rVert^2 \le \lVert a_k \rVert$. So the minimizers tend to $x$ and lie in the open ball, where they are local minimizers of the functions in the proof. Without these terms the minimizers can stay at other points of $U$, and the limits would be normals at those points.
:::

::: answer chk:vrnl-regularity
1. $F^{-1}(y) = \{ y/2 \}$, and $\lvert x - y/2 \rvert = \frac12 \lvert 2 x - y \rvert$. So $\kappa = \frac12$ is the best constant.
2. $\frac12$. The map $x \mapsto -x$ carries $F^{-1}(y)$ onto itself and keeps $F(x)$, so the constants at $-1$ are those at $1$.
3. Put $F(x) = x_1^2 + x_2^2 - 2$. The minimizer is $\bar x = (-1, -1)$, where $A = F'(\bar x) = (-2, -2)$ is onto $\mathbb{R}$. Then $(1, 1) = y^* (-2, -2)$ gives $y^* = -\frac12$.
:::

::: answer chk:vrnl-coderivative
1. By @exr:vrnl-smooth-coderivative, $D^* F(0 \mid 0)(w) = \{ F'(0) w \} = \{ 0 \}$. So $0 \in D^* F(0 \mid 0)(1)$, the test fails, and $F$ is not metrically regular at $0$ for $0$.
2. The graph is the closed half plane $\{ y \ge x \}$, so $N_{\operatorname{gra} F}(0, 0) = \mathbb{R}_+ (1, -1)$. Then $D^* F(0 \mid 0)(w) = \{ w \}$ for $w \ge 0$ and $\varnothing$ for $w < 0$. From $0 \in D^* F(0 \mid 0)(w)$ we get $w = 0$, so $F$ is metrically regular. Directly, $\operatorname{dist}(x, F^{-1}(y)) = (x - y)_+ = \operatorname{dist}(y, F(x))$.
3. The constraint is active, and $\nabla g(1, 1) = (2, 2)$. The direction $d = (-1, -1)$ has $\langle \nabla g(1, 1), d \rangle = -4 < 0$, so MFCQ holds.
:::

::: answer chk:vrnl-epi
1. For $x_k \to x$, $f_k(x_k) \ge (k - \lvert x_k \rvert)^2 \to \infty$. The epi-limit is the constant $+\infty$, which is not proper.
2. For $x \in \pi \mathbb{Z}$ the values $\sin(k x)$ are $0$. For other $x$ the values $\sin(k x)$ have no limit. Suppose they tend to $s$. Then $\sin((k + 1) x) - \sin((k - 1) x) = 2 \cos(k x) \sin x$ gives $\cos(k x) \to 0$, and $\cos(2 k x) = 2 \cos^2(k x) - 1 \to -1$, which contradicts $\cos(k x) \to 0$. So the pointwise limit exists only on $\pi \mathbb{Z}$. Since $f_k \ge x^2 - 1$ and $x^2$ is continuous, the first condition holds for $x^2 - 1$. Some $x_k$ with $\lvert x_k - x \rvert \le 2 \pi/k$ has $\sin(k x_k) = -1$, and then $f_k(x_k) \to x^2 - 1$. So the epi-limit is $x^2 - 1$.
3. $M_{\lambda f}(x) = x^2/(2 \lambda)$, and $f^* = 0$, so $M_{\lambda^{-1} f^*}(x/\lambda) = \min_u \frac{\lambda}{2} (u - x/\lambda)^2 = 0$. The sum is $x^2/(2 \lambda)$.
:::

::: answer chk:vrnl-descent
1. For $x \ne 0$, $\partial_L f(x) = \{ \operatorname{sign} x \}$, so $\operatorname{dist}(0, \partial_L f(x)) = 1$. With $\varphi(s) = s$, $\eta = \infty$ and $U = \mathbb{R}$, the left side of @eq:vrnl-kl is $1$.
2. Here $x_{k+1} - x_k = -\gamma \nabla f(x_k)$. By @thm:cvxf-descent-lemma, $f(x_{k+1}) \le f(x_k) - \gamma \lVert \nabla f(x_k) \rVert^2 + \frac{L \gamma^2}{2} \lVert \nabla f(x_k) \rVert^2$, so $a = 1/\gamma - L/2 > 0$. With $w_{k+1} = \nabla f(x_{k+1})$, $\lVert w_{k+1} \rVert \le L \lVert x_{k+1} - x_k \rVert + \lVert \nabla f(x_k) \rVert$, so $b = L + 1/\gamma$.
3. The KL inequality holds only where $f(x) > f(\tilde x)$, and the step @eq:vrnl-length-step divides by $\Delta_k$. In the case $f(x_K) = \tilde f$ neither is available, but condition 1 gives the conclusion at once.
:::

## Exercises

::: solution exr:vrnl-clarke-max
Both functions are nondecreasing and Lipschitz with the constant $1$. Off $0$ they are $C^1$, so part 7 of @prop:vrnl-clarke-properties gives $\partial_C f(x) = \{ 0 \}$ for $x < 0$ and $\{ 1 \}$ for $x > 0$, and $\partial_C g(x) = \{ 1 \}$ for $x < 0$ and $\{ 0 \}$ for $x > 0$.

At $0$, monotonicity gives $0 \le f(y + t v) - f(y) \le t v$ for $v > 0$ and $t v \le f(y + t v) - f(y) \le 0$ for $v < 0$, and the same for $g$. So $f^\circ(0; v) \le \max(v, 0)$ and $g^\circ(0; v) \le \max(v, 0)$. For $f$, $y = 0$ gives the quotient $\max(v, 0)$. For $g$ and $v > 0$, $y = -t v$ gives the quotient $v$; for $v < 0$, $y = t \lvert v \rvert$ gives $0$. So $f^\circ(0; v) = g^\circ(0; v) = \max(v, 0)$, and $\partial_C f(0) = \partial_C g(0) = [0, 1]$.

For $\partial_L g(0)$: a Fréchet subgradient $v$ at $0$ needs $0 \ge v u - o(u)$ for $u > 0$ and $u \ge v u - o(\lvert u \rvert)$ for $u < 0$. These give $v \le 0$ and $v \ge 1$, so $\hat\partial g(0) = \varnothing$. Near $0$ the Fréchet subgradients are $1$ for $x < 0$ and $0$ for $x > 0$. So $\partial_L g(0) = \{ 0, 1 \}$, and $\operatorname{conv} \partial_L g(0) = [0, 1] = \partial_C g(0)$, as @thm:vrnl-clarke-hull says.
:::

::: solution exr:vrnl-minus-abs
A Fréchet subgradient $v$ at $0$ needs $-\lvert u \rvert \ge v u - o(\lvert u \rvert)$. For $u > 0$ this gives $v \le -1$, and for $u < 0$ it gives $v \ge 1$. So $\hat\partial f(0) = \varnothing$.

The epigraph is the set $\{ x : x_2 \ge -\lvert x_1 \rvert \}$ of the example in @sec:vrnl-normals, with $N_{\operatorname{epi} f}(0, 0) = \mathbb{R}_+ (-1, -1) \cup \mathbb{R}_+ (1, -1)$. The vector $(v, -1)$ lies in this cone exactly when $v = -1$ or $v = 1$. So $\partial_L f(0) = \{ -1, 1 \}$. By @exr:vrnl-clarke-minus, $\partial_C f(0) = -\partial_C \lvert \cdot \rvert (0) = [-1, 1]$, which is also $\operatorname{conv} \partial_L f(0)$.
:::

::: solution exr:vrnl-square-corner
The square is closed and convex, so by part 5 of @prop:vrnl-limiting-subgradients, $\hat N_C(0) = N_C(0) = \{ v : v_1 \le 0 , \ v_2 \le 0 \}$.

The cones depend only on the set near the point. Near $0$ the set $S$ equals the inward corner $\mathbb{R}^2 \setminus (0, \infty)^2$ of @sec:vrnl-normals, so $\hat N_S(0) = \{ 0 \}$ and $N_S(0) = \mathbb{R}_+ (1, 0) \cup \mathbb{R}_+ (0, 1)$. The convex set has the larger Fréchet cone, and its limiting cone is convex.
:::

::: solution exr:vrnl-cube-map
At $0$: $F^{-1}(y) = \{ y^{1/3} \}$, so for $x = 0$ the inequality @eq:vrnl-regular reads $\lvert y \rvert^{1/3} \le \kappa \lvert y \rvert$. It fails for small $y \ne 0$, whatever $\kappa$ is, since $\lvert y \rvert^{-2/3} \to \infty$.

At $1$: $F$ is $C^1$, so it is strictly differentiable by @prop:bder-c1-strict, with $A = F'(1) = 3$. Each $y$ equals $A x$ with $\lvert x \rvert = \lvert y \rvert / 3$, so $c = \frac13$ is a constant of part 2 of @thm:omap-open-mapping. @thm:vrnl-lyusternik-graves gives regularity with every $\kappa > \frac13$.
:::

::: solution exr:vrnl-epi-intervals
Let $x \notin [a, b]$ and $x_k \to x$. Then $\operatorname{dist}(x, [a, b]) > 0$, and since $a_k \to a$ and $b_k \to b$, $x_k \notin [a_k, b_k]$ for large $k$. So the values tend to $+\infty$, and both conditions hold at $x$. Let $x \in [a, b]$. The first condition holds since all values are at least $0$. The points $x_k = \min(\max(x, a_k), b_k) \in [a_k, b_k]$ tend to $\min(\max(x, a), b) = x$, and $\iota_{[a_k, b_k]}(x_k) = 0$.

For $\iota_{(0, 1/k)}$ the limit is $\iota_{\{ 0 \}}$. At $x \ne 0$, each $x_k \to x$ lies outside $(0, 1/k)$ for large $k$. At $0$ the values are at least $0$, and $x_k = 1/(2 k)$ is a recovery sequence. So the epi-limit is finite at $0$, although every $\iota_{(0, 1/k)}$ has the value $+\infty$ at $0$.
:::

::: solution exr:vrnl-clarke-minus
Put $y' = y + t v$. Then $y' \to x$ when $y \to x$ and $t \downarrow 0$, and
$$ \frac{-f(y + t v) + f(y)}{t} = \frac{f(y' - t v) - f(y')}{t} . $$
Taking the upper limits gives $(-f)^\circ(x; v) = f^\circ(x; -v)$. So $\xi \in \partial_C (-f)(x)$ means $\langle v, \xi \rangle \le f^\circ(x; -v)$ for all $v$. With $w = -v$ this reads $\langle w, -\xi \rangle \le f^\circ(x; w)$ for all $w$, that is, $-\xi \in \partial_C f(x)$.

For $g = \lvert \cdot \rvert$, $\partial_L g(0) = \partial g(0) = [-1, 1]$ by part 5 of @prop:vrnl-limiting-subgradients, so $-\partial_L g(0) = [-1, 1]$. But $\partial_L (-g)(0) = \{ -1, 1 \}$ by @exr:vrnl-minus-abs.
:::

::: solution exr:vrnl-min-smooth
Let $y$ be near $x$. If $f_1(y) < f_2(y)$, then $g = f_1$ near $y$, and $\hat\partial g(y) = \{ \nabla f_1(y) \}$ by @lem:vrnl-smooth-sum. The case $f_2(y) < f_1(y)$ is the same. If $f_1(y) = f_2(y)$ and $v \in \hat\partial g(y)$, then $g \le f_i$ with equality at $y$ gives $f_i(u) - f_i(y) - \langle v, u - y \rangle \ge g(u) - g(y) - \langle v, u - y \rangle$. So $v \in \hat\partial f_i(y) = \{ \nabla f_i(y) \}$ for $i = 1, 2$.

So every Fréchet subgradient near $x$ is $\nabla f_1(y)$ or $\nabla f_2(y)$ at a point $y$ near $x$. As $g$ is continuous, part 1 of @prop:vrnl-limiting-subgradients gives $\partial_L g(x) \subseteq \{ \nabla f_1(x), \nabla f_2(x) \}$. The function $f_1 - f_2$ vanishes at $x$ with a gradient $d \ne 0$, so $f_1 < f_2$ at $x - t d$ and $f_1 > f_2$ at $x + t d$ for small $t > 0$. At these points the subgradients are $\nabla f_1(x - t d) \to \nabla f_1(x)$ and $\nabla f_2(x + t d) \to \nabla f_2(x)$. So both gradients are in $\partial_L g(x)$. The function $g$ is locally Lipschitz, and @thm:vrnl-clarke-hull gives $\partial_C g(x) = \operatorname{conv} \{ \nabla f_1(x), \nabla f_2(x) \}$.
:::

::: solution exr:vrnl-sphere
Put $F(x) = \lVert x \rVert^2 - 1$, a $C^1$ map with $F'(x) h = 2 \langle x, h \rangle$. For $x \in S$ this map is onto $\mathbb{R}$, and $F$ is strictly differentiable by @prop:bder-c1-strict. @cor:vrnl-tangent-space gives $T_S(x) = \{ h : \langle x, h \rangle = 0 \}$.

Let $v = \alpha x$. For $u \in S$, $\langle v, u - x \rangle = \alpha (\langle x, u \rangle - 1) = -\frac{\alpha}{2} \lVert u - x \rVert^2$, so $v \in \hat N_S(x)$. Conversely let $v \in \hat N_S(x)$, and write $v = \alpha x + w$ with $\langle w, x \rangle = 0$. If $w \ne 0$, put $e = w / \lVert w \rVert$ and $u_t = \cos t \, x + \sin t \, e \in S$. Then $\langle v, u_t - x \rangle = \alpha (\cos t - 1) + \lVert w \rVert \sin t$ and $\lVert u_t - x \rVert = 2 \sin(t/2)$. The quotient tends to $\lVert w \rVert > 0$ as $t \downarrow 0$, a contradiction. So $\hat N_S(x) = \mathbb{R} x$. A limit of $v_k = \alpha_k x_k$ with $x_k \to x$ in $S$ has $\alpha_k = \langle v_k, x_k \rangle \to \langle v, x \rangle$, so $v = \langle v, x \rangle x$. Thus $N_S(x) = \mathbb{R} x$.
:::

::: solution exr:vrnl-smooth-coderivative
Let $F$ be $C^1$ on an open $U \ni \bar x$, and let $W = U \times \mathbb{R}^m$. The map $\Psi(x, y) = (x, y - F(x))$ is a $C^1$ bijection of $W$ onto itself, with the $C^1$ inverse $(x, z) \mapsto (x, z + F(x))$. It maps $G \cap W$ onto $U \times \{ 0 \}$, which near $(\bar x, 0)$ is the subspace $\mathbb{R}^n \times \{ 0 \}$. By part 5 of @prop:vrnl-limiting-subgradients its normal cone there is $\{ 0 \} \times \mathbb{R}^m$. The derivative is
$$ \Psi'(\bar x, \bar y) = \begin{pmatrix} I & 0 \\ -F'(\bar x) & I \end{pmatrix} , \qquad \Psi'(\bar x, \bar y)^{\mathsf T} (0, z) = (-F'(\bar x)^{\mathsf T} z, z) . $$
@lem:vrnl-diffeo gives $N_G(\bar x, \bar y) = \{ (-F'(\bar x)^{\mathsf T} z, z) : z \in \mathbb{R}^m \}$. So $(v, -w) \in N_G(\bar x, \bar y)$ exactly when $z = -w$ and $v = F'(\bar x)^{\mathsf T} w$.
:::

::: solution exr:vrnl-kappa-compute
For the first system, $g(x) \le y$ means $-y_1 \le x_2 \le x_1^2 + y_2$, so $\mathrm{Lo}(y, a) = -y_1$ and $\mathrm{Hi}(y, a) = a^2 + y_2$. For the second, put $q = 2 + y_1 - a^2$. The set is empty over $a$ when $q < 0$. Otherwise $\mathrm{Lo}(y, a) = -\sqrt q$ and $\mathrm{Hi}(y, a) = \min(\sqrt q, 2 + y_2 - a)$.

With $n = 7$, `KappaGrid` gives $5.5678$ for $r = 0.1$ and $7.8103$ for $r = 0.05$ for the first system. It gives $0.7071$ for both radii for the second.

In the first system both constraints are active at $0$, with the gradients $(0, -1)$ and $(0, 1)$. No $d$ has $-d_2 < 0$ and $d_2 < 0$, so MFCQ fails, and by @cor:vrnl-mfcq the system is not regular. The grid pair $x = 0$, $y = (0, -r/3)$ shows the growth. The solution set is $\{ 0 \le x_2 \le x_1^2 - r/3 \}$, at the distance $\sqrt{r/3}$ from $0$, while the residual is $r/3$. The ratio is $\sqrt{3/r}$, that is $5.477$ and $7.746$, and the grid values grow by about the factor $\sqrt 2$ when $r$ is halved.

In the second system both constraints are active at $(1, 1)$, with the parallel gradients $(2, 2)$ and $(1, 1)$. The direction $d = (-1, -1)$ gives $-4 < 0$ and $-2 < 0$, so MFCQ holds and the system is regular, although the gradients are linearly dependent. The grid pair $x = (1, 1)$, $y = (r, -r)$ gives the residual $r$. The nearest solution is $(1 - r/2, 1 - r/2)$ at the distance $r/\sqrt 2$, which gives the ratio $1/\sqrt 2$.
:::

::: solution exr:vrnl-exact-penalty
Take $U$, $V$ of @eq:vrnl-regular with $0 \in V$, and $\delta > 0$ such that $f$ is Lipschitz with the constant $L$ on $B(\bar x, \delta)$ and $f(z) \ge f(\bar x)$ for $z \in F^{-1}(0) \cap B(\bar x, \delta)$. Fix $\kappa'$ with $\kappa < \kappa'$ and $L \kappa' < \mu$. As $F$ is continuous with $F(\bar x) = 0$, there is $\rho \le \delta/2$ with $B(\bar x, \rho) \subseteq U$ and $\kappa' \lVert F(x) \rVert < \delta/2$ for $\lVert x - \bar x \rVert < \rho$.

Let $\lVert x - \bar x \rVert < \rho$. If $F(x) = 0$, then $f(x) \ge f(\bar x)$. Otherwise $\operatorname{dist}(x, F^{-1}(0)) \le \kappa \lVert F(x) \rVert < \kappa' \lVert F(x) \rVert$, so some $z \in F^{-1}(0)$ has $\lVert x - z \rVert < \kappa' \lVert F(x) \rVert < \delta/2$. Then $z \in B(\bar x, \delta)$ and
$$ f(x) + \mu \lVert F(x) \rVert \ge f(z) - L \lVert x - z \rVert + \mu \lVert F(x) \rVert \ge f(\bar x) + (\mu - L \kappa') \lVert F(x) \rVert \ge f(\bar x) . $$
:::

::: solution exr:vrnl-penalty-epi
Put $f_k = f + k \operatorname{dist}(\cdot, C)^2$ and $g = f + \iota_C$. For the second condition take $x_k = x$. If $x \in C$, then $f_k(x) = f(x) = g(x)$. If $x \notin C$, then $g(x) = +\infty$ and there is nothing to prove.

For the first condition let $x_k \to x$. If $x \in C$, then $f_k(x_k) \ge f(x_k)$, and lower semicontinuity gives $\liminf f_k(x_k) \ge f(x) = g(x)$. If $x \notin C$, then $\operatorname{dist}(x_k, C) \to \operatorname{dist}(x, C) > 0$, and $f$ is bounded below near $x$ since it is lower semicontinuous with values in $(-\infty, +\infty]$. So $f_k(x_k) \to +\infty = g(x)$.
:::

::: solution exr:vrnl-everywhere-square
The integrand has absolute value $1$, so $\lvert f(x) - f(y) \rvert \le \lvert x - y \rvert$. By the theorem of Lebesgue there is a null set $N$ such that outside $N$, $f$ is differentiable with $f' = 1$ on $E$ and $f' = -1$ off $E$. Fix $x$. Each interval $(x - 1/k, x + 1/k)$ meets $E \setminus N$ and $(\mathbb{R} \setminus E) \setminus N$, since these sets have positive measure there. So there are $x_k \to x$ outside $N$ with $f'(x_k) = 1$, and $x_k' \to x$ outside $N$ with $f'(x_k') = -1$. Every limit of derivatives outside $N$ lies in $\{ -1, 1 \}$. @thm:vrnl-gradient-formula gives $\partial_C f(x) = \operatorname{conv} \{ -1, 1 \} = [-1, 1]$.

To build $E$, list the open intervals with rational end points as $I_1, I_2, \dots$. Suppose disjoint closed nowhere dense sets $A_1, B_1, \dots, A_{j-1}, B_{j-1}$ of positive measure are chosen. Their union is closed and nowhere dense, so $I_j$ minus the union contains an open interval $J$. Choose in $J$ two disjoint closed nowhere dense sets $A_j$, $B_j$ of positive measure, for example two Cantor sets of positive measure in the two halves of $J$. Put $E = \bigcup_j A_j$. Each open interval $I$ contains some $I_j$, and $E \cap I \supseteq A_j$ and $I \setminus E \supseteq B_j$ have positive measure.
:::

::: solution exr:vrnl-perturbation
Put $\bar y = F(\bar x)$ and $G = F + g$. Fix $\kappa' > \kappa$ with $q = \kappa' \mu < 1$. Let $U \supseteq B(\bar x, \alpha)$ and $V \supseteq B(\bar y, \beta)$ be neighborhoods for @eq:vrnl-regular with $\kappa$, and let $g$ be Lipschitz with the constant $\mu$ on $B(\bar x, \alpha)$. Shrink $\alpha$ so that $\mu \alpha < \beta$. By the continuity of $G$, choose $\varepsilon > 0$ so small that $\lVert x - \bar x \rVert < \varepsilon$ and $\lVert y - G(\bar x) \rVert < \varepsilon$ give $r_0 = \lVert G(x) - y \rVert$ with $\varepsilon + \kappa' r_0 / (1 - q) < \alpha$ and $\varepsilon + \mu \alpha < \beta$.

Fix such $x$, $y$, and put $x_0 = x$. Let $x_0, \dots, x_j$ lie in $B(\bar x, \alpha)$. Then $y_j = y - g(x_j)$ has $\lVert y_j - \bar y \rVert \le \lVert y - G(\bar x) \rVert + \lVert g(\bar x) - g(x_j) \rVert < \varepsilon + \mu \alpha < \beta$, so $y_j \in V$. If $x_j \in F^{-1}(y_j)$, then $G(x_j) = y$, and we stop. Otherwise @eq:vrnl-regular gives $x_{j+1} \in F^{-1}(y_j)$ with $\lVert x_{j+1} - x_j \rVert \le \kappa' \lVert F(x_j) - y_j \rVert = \kappa' \lVert G(x_j) - y \rVert$. For $j \ge 1$, $F(x_j) = y - g(x_{j-1})$, so
$$ \lVert G(x_j) - y \rVert = \lVert g(x_j) - g(x_{j-1}) \rVert \le \mu \lVert x_j - x_{j-1} \rVert , \qquad \lVert x_{j+1} - x_j \rVert \le q \lVert x_j - x_{j-1} \rVert . $$
So $\lVert x_{j+1} - x_j \rVert \le q^j \kappa' r_0$, and $\lVert x_{j+1} - x \rVert \le \kappa' r_0 / (1 - q)$. Then $\lVert x_{j+1} - \bar x \rVert < \varepsilon + \kappa' r_0 / (1 - q) < \alpha$, and the induction goes on. The sequence is Cauchy, with a limit $z$ in $B(\bar x, \alpha)$. By continuity $F(z) = y - g(z)$, so $G(z) = y$, and
$$ \operatorname{dist}(x, G^{-1}(y)) \le \lVert z - x \rVert \le \frac{\kappa'}{1 - \kappa' \mu} \lVert G(x) - y \rVert . $$
As $\kappa' \downarrow \kappa$, the constant $\kappa'/(1 - \kappa' \mu)$ decreases to $\kappa/(1 - \kappa \mu)$.
:::

::: solution exr:vrnl-product-set
1. The set $C$ is the union of the closed quadrants $\{ x_1 \ge 0 \ge x_2 \}$ and $\{ x_1 \le 0 \le x_2 \}$. It contains $(\pm t, 0)$ and $(0, \pm t)$, so $\hat N_C(0) = \{ 0 \}$ as in @exr:vrnl-square-corner. At $(t, 0)$ with $t > 0$ the set is locally $\{ x_2 \le 0 \}$, with the normals $\mathbb{R}_+ (0, 1)$. At $(-t, 0)$ it is $\{ x_2 \ge 0 \}$, with $\mathbb{R}_+ (0, -1)$. At $(0, t)$ it is $\{ x_1 \le 0 \}$, with $\mathbb{R}_+ (1, 0)$, and at $(0, -t)$ it is $\{ x_1 \ge 0 \}$, with $\mathbb{R}_+ (-1, 0)$. At interior points the only normal is $0$. So $N_C(0) = \{ v : v_1 v_2 = 0 \}$, the two axes. It contains $(1, 0)$ and $(0, 1)$ but not their sum, so it is not convex.
2. The graph is the epigraph of $h(x) = x_1 x_2$, a closed set. The map $\Psi(x, y) = (x, y - h(x))$ carries it onto $\mathbb{R}^2 \times [0, \infty)$, whose normal cone at $(0, 0)$ is $\{ 0 \} \times (-\infty, 0]$. As $\nabla h(0) = 0$, $\Psi'(0, 0) = I$, and @lem:vrnl-diffeo gives $N_{\operatorname{gra} F}(0, 0) = \{ 0 \} \times (-\infty, 0]$. So $(v, -w)$ is a normal exactly when $v = 0$ and $w \ge 0$, and $0 \in D^* F(0 \mid 0)(1)$. By @thm:vrnl-mordukhovich, $F$ is not metrically regular. Directly, $F^{-1}(-\varepsilon) = \{ x_1 x_2 \le -\varepsilon \}$, and $\lVert x \rVert^2 \ge 2 \lvert x_1 x_2 \rvert$ gives the distance $\sqrt{2 \varepsilon}$ from $0$, attained at $(\sqrt\varepsilon, -\sqrt\varepsilon)$. Since $\operatorname{dist}(-\varepsilon, F(0)) = \varepsilon$, the ratio $\sqrt{2/\varepsilon}$ is unbounded.
:::

::: solution exr:vrnl-distance
1. Let $v \in \hat\partial d_C(x)$. For $u \in C$, $d_C(u) = 0$, so $\langle v, u - x \rangle \le o(\lVert u - x \rVert)$ and $v \in \hat N_C(x)$. With $u = x + t v$, $d_C(u) \le t \lVert v \rVert$ gives $t \lVert v \rVert \ge t \lVert v \rVert^2 - o(t)$, so $\lVert v \rVert \le 1$. Conversely let $v \in \hat N_C(x)$ with $\lVert v \rVert \le 1$. For $u$ near $x$ take a nearest point $p_u \in C$, which exists since $C$ is closed. Then $\lVert p_u - x \rVert \le \lVert p_u - u \rVert + \lVert u - x \rVert \le 2 \lVert u - x \rVert$, and
$$ \langle v, u - x \rangle = \langle v, u - p_u \rangle + \langle v, p_u - x \rangle \le d_C(u) + o(\lVert u - x \rVert) . $$
So $v \in \hat\partial d_C(x)$.
2. Let $p$ be a nearest point, and $u_t = x + t(p - x)$ for $t \in [0, 1]$. Then $d_C(u_t) \le \lVert u_t - p \rVert = (1 - t) d_C(x)$, so $-t d_C(x) \ge d_C(u_t) - d_C(x) \ge t \langle v, p - x \rangle - o(t)$. Hence $\langle v, x - p \rangle \ge d_C(x) = \lVert x - p \rVert$. As $d_C$ is $1$-Lipschitz, $\lVert v \rVert \le 1$, and equality in the Cauchy-Schwarz inequality gives $v = (x - p)/d_C(x)$. For $u \in C$, $\lVert x - u \rVert^2 \ge \lVert x - p \rVert^2$ expands to $\langle x - p, u - p \rangle \le \frac12 \lVert u - p \rVert^2$, so $x - p \in \hat N_C(p)$.
3. Let $v_k \in \hat\partial d_C(x_k)$, $x_k \to \bar x$ and $v_k \to v$. If $x_k \in C$, then $v_k \in \hat N_C(x_k) \cap \overline{B}$ by part 1. If $x_k \notin C$, then by part 2 $v_k$ is a positive multiple of a Fréchet normal at a nearest point $p_k$, with $\lVert p_k - \bar x \rVert \le 2 \lVert x_k - \bar x \rVert$, and $\lVert v_k \rVert = 1$. In both cases $v_k \in \hat N_C(c_k) \cap \overline{B}$ with $c_k \to \bar x$ in $C$, so $v \in N_C(\bar x) \cap \overline{B}$. By part 1 of @prop:vrnl-limiting-subgradients, $\partial_L d_C(\bar x) \subseteq N_C(\bar x) \cap \overline{B}$. Conversely let $v = \lim v_k$ with $v_k \in \hat N_C(x_k)$, $x_k \to \bar x$ in $C$, and $\lVert v \rVert \le 1$. Then $v_k / \max(1, \lVert v_k \rVert) \in \hat\partial d_C(x_k)$ by part 1, it tends to $v$, and $d_C(x_k) = 0 = d_C(\bar x)$. So $v \in \partial_L d_C(\bar x)$.
:::

::: solution exr:vrnl-kl-rate
We use the notation of the proof of @thm:vrnl-finite-length. In case B, let $k \ge N$.

1. Here $\varphi'(s) = c$, and @eq:vrnl-kl with condition 2 gives $1 \le c b \Delta_k$ for $k \ge N$. This contradicts $\Delta_k \to 0$. So case B is impossible, and case A says that the sequence is constant from some index on.
2. In case A, $S_k = 0$ for large $k$. In case B, summing @eq:vrnl-length-step from $k$ on, with $\Phi_i \to 0$, gives $2 S_k \le \Delta_k + S_k + \frac{b}{a} \Phi_k$, so $S_k \le \Delta_k + \frac{b}{a} \Phi_k$. The KL inequality gives $1 \le c (1 - \theta) r_k^{-\theta} b \Delta_k$, so $r_k^\theta \le c (1 - \theta) b \Delta_k$. For $r_k < 1$ and $\theta \le \frac12$ we have $r_k^{1 - \theta} \le r_k^\theta$, so $\Phi_k = c r_k^{1 - \theta} \le c^2 (1 - \theta) b \Delta_k$. Hence $S_k \le M \Delta_k = M (S_{k-1} - S_k)$, which is $S_k \le \frac{M}{1 + M} S_{k-1}$. So $S_k \le C q^k$ with $q = M/(1 + M)$, and $\lVert x_k - \tilde x \rVert \le S_k$.
:::

::: solution exr:vrnl-mexican-hat
1. As $0 \le g(r) < 1$ for $r < 1$, $1 - g \sin(\theta - s) \ge 1 - g > 0$, and $e^{-s} > 0$. So $f > 0$ inside the disc and $f = 0$ on the circle.
2. Put $u = \theta - s(r)$. On the curve, $u = 0$, and
$$ \partial_r f = -s' e^{-s} (1 - g) , \qquad \partial_\theta f = -e^{-s} g . $$
The flow $x' = -\nabla f(x)$ reads $r' = -\partial_r f$ and $\theta' = -r^{-2} \partial_\theta f$ in polar coordinates. Let $r(t)$ solve the scalar equation $r' = s'(r) e^{-s(r)} (1 - g(r))$, and put $\theta(t) = s(r(t))$. Then $\theta' = s' r' = s'^2 e^{-s} (1 - g)$, and this equals $e^{-s} g / r^2$ exactly when $g/(1 - g) = r^2 s'^2$. Here $1 - g = (1 - r^2)^4 / (4 r^4 + (1 - r^2)^4)$, so $g/(1 - g) = 4 r^4 / (1 - r^2)^4$, and $s' = 2 r / (1 - r^2)^2$ gives the same value for $r^2 s'^2$. By uniqueness, $(r(t), \theta(t))$ is the gradient curve, and $r' > 0$.
3. The solution stays in the closed disc, so it exists for all $t \ge 0$. It cannot reach the circle at a finite time $T$: the points of the circle are critical, and by uniqueness the solution through $x(T)$ would be constant. So $r(t) < 1$ increases to a limit $r^* \le 1$. If $r^* < 1$, then $r' = s' e^{-s} (1 - g)$ is bounded below by a positive number on $[r_0, r^*]$, which is impossible. So $r(t) \to 1$ and $\theta(t) = s(r(t)) \to \infty$, and every point of the circle is a limit point. The length is at least $\int r \theta' \, dt \ge r_0 \int_0^\infty \theta' \, dt = \infty$.
4. Let $p$ be a point of the circle, and suppose that @eq:vrnl-kl holds at $p$ with $\eta$, $U \supseteq B(p, \rho)$ with $\rho < 1$, and $\varphi$. Since $f$ is $C^1$, $\partial_L f = \{ \nabla f \}$. While $x(t) \in B(p, \rho)$ and $0 < f(x(t)) < \eta$,
$$ \frac{d}{dt} \varphi(f(x(t))) = -\varphi'(f(x(t))) \lVert \nabla f(x(t)) \rVert^2 \le -\lVert \nabla f(x(t)) \rVert = -\lVert x'(t) \rVert . $$
As $f(x(t)) = e^{-s(r(t))} \to 0$, choose $T$ with $f(x(t)) < \eta$ and $\varphi(f(x(t))) < \rho/2$ for $t \ge T$. Since $p$ is a limit point, some $t_1 \ge T$ has $x(t_1) \in B(p, \rho/2)$. Since $r \to 1$ and $\theta \to \infty$, the curve later comes near $-p$, at the distance about $2 > \rho$ from $p$. So it leaves $B(p, \rho)$, and we let $t_2$ be the first exit time after $t_1$. The arc on $[t_1, t_2]$ has length at least $\rho/2$, and by the inequality at most $\varphi(f(x(t_1))) < \rho/2$. This contradiction shows that the KL property fails at $p$.
:::

::: solution exr:vrnl-lean
We take $\varepsilon/2$ for each function, the smaller of the two $\delta$, and add the two bounds.

```lean
import Mathlib

def ClarkeBound {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f : E → ℝ) (x v : E) (c : ℝ) : Prop :=
  ∀ ε > 0, ∃ δ > 0, ∀ y, ‖y - x‖ < δ → ∀ t : ℝ, 0 < t → t < δ →
    (f (y + t • v) - f y) / t ≤ c + ε

theorem ClarkeBound.add {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {f g : E → ℝ} {x v : E} {a b : ℝ}
    (hf : ClarkeBound f x v a) (hg : ClarkeBound g x v b) :
    ClarkeBound (f + g) x v (a + b) := by
  intro ε hε
  obtain ⟨δ₁, hδ₁, h₁⟩ := hf (ε / 2) (by positivity)
  obtain ⟨δ₂, hδ₂, h₂⟩ := hg (ε / 2) (by positivity)
  refine ⟨min δ₁ δ₂, lt_min hδ₁ hδ₂, fun y hy t ht htδ => ?_⟩
  have e1 := h₁ y (lt_of_lt_of_le hy (min_le_left _ _)) t ht (lt_of_lt_of_le htδ (min_le_left _ _))
  have e2 := h₂ y (lt_of_lt_of_le hy (min_le_right _ _)) t ht (lt_of_lt_of_le htδ (min_le_right _ _))
  have : ((f + g) (y + t • v) - (f + g) y) / t
      = (f (y + t • v) - f y) / t + (g (y + t • v) - g y) / t := by
    simp only [Pi.add_apply]; ring
  rw [this]; linarith
```
:::
