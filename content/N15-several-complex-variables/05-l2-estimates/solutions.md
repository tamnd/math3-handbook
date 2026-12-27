---
title: Solutions
---

## Check yourself

::: answer chk:dbar-opening
1. Take $u = \bar z - 1$. Since $\bar z$ is orthogonal to the constant 1, the integral is $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2} d\lambda + \int e^{-\lvert z \rvert^2} d\lambda = 2\pi$.
2. For $u = \lvert z \rvert^2$ the left side is $\int \lvert z \rvert^4 e^{-\lvert z \rvert^2} d\lambda = 2\pi$, and the right side is $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2} d\lambda = \pi$. So the inequality is false for this $u$. This is no answer to the question, since another solution can be smaller. For example $\lvert z \rvert^2 - 1$ has the integral $(2 - 2 + 1) \pi = \pi$.
3. Here $T^* f = (f_1, 0)$ and $\langle g, f \rangle = \bar f_2$. The inequality fails for each $f$ with $\lvert f_2 \rvert > C \lvert f_1 \rvert$. For $f = (0, 1)$ it fails for every $C$.
:::

::: answer chk:dbar-operators
1. That $S$ is closed gives that $\ker S$ is a closed subspace, so that $f = f_1 + f_2$ is possible. That $T$ is closed is used in the last step, by part 2 of @lem:dbar-double-adjoint.
2. All of $H_2$, because $\lvert (f, T u) \rvert \le \lVert f \rVert \, \lVert T \rVert \, \lVert u \rVert$.
3. $T(u - P u) = T u = g$. Each solution is $u - P u + h$ with $h \in \ker T$. Since $u - P u$ is orthogonal to $\ker T$, its norm squared is $\lVert u - P u \rVert^2 + \lVert h \rVert^2$, and this is least for $h = 0$.
:::

::: answer chk:dbar-one-variable
1. $\delta \alpha = \partial \bar z - \bar z \cdot \bar z = - \bar z^2$. Further $\delta \bar\partial \alpha = \delta 1 = - \bar z$ and $\bar\partial \delta \alpha = - 2 \bar z$. The difference is $\bar z = \varphi_{z \bar z} \, \alpha$ with $\varphi_{z \bar z} = 1$.
2. At the start it gives the positive minimum on $K$, so that $f$ is integrable on $K$. In the dual inequality we divide by $\sqrt{\varphi_{z \bar z}}$. For a finite $N$ we also need that $\varphi_{z \bar z}$ is not 0 where $f$ is not 0.
3. On the disc of radius $R$ take the weight $t \lvert z \rvert^2 / R^2$. Then $\varphi_{z \bar z} = t / R^2$, and the area gives another factor $R^2$. So the bound is $(e^t - 1) \pi R^4 / t^2$, with its least value $4.851 \, R^4$ at the same $t$.
:::

::: answer chk:dbar-weights
1. $\lvert f \rvert^2 = \lvert z_2 \rvert^2$. We have $\bar\partial f = d\bar z_2 \wedge d\bar z_1 = - d\bar z_1 \wedge d\bar z_2$, so $\lvert \bar\partial f \rvert^2 = 1$.
2. $\sum_j \big( \bar z_j f_j - \partial_j f_j \big)$, because $e^{\varphi} \partial_j(e^{-\varphi} f_j) = \partial_j f_j - \bar z_j f_j$.
3. The formula gives $- \partial (1 - z \bar z) = \bar z$. Further $(f, T \bar z) = \int_\Delta (1 - \lvert z \rvert^2) \, d\lambda = \pi - \frac{\pi}{2} = \frac{\pi}{2}$. This is equal to $(\bar z, \bar z) = \int_\Delta \lvert z \rvert^2 d\lambda = \frac{\pi}{2}$. The form is 0 on the boundary, and the difficulty of @ex:dbar-boundary-condition does not occur.
:::

::: answer chk:dbar-density
1. In both error terms of Step 1, for $T^*$ and for $S$. The function $\lvert f \rvert^2 e^{-\varphi_2}$ is one integrable bound for all $\nu$, and dominated convergence needs this.
2. A derivative commutes with a convolution, so $R_\varepsilon v = a \big( D_j (v * \kappa_\varepsilon) - (D_j v) * \kappa_\varepsilon \big) = 0$.
3. The second one. Its error is at most $\int \lvert \bar\partial \eta_\nu \rvert^2 \lvert f \rvert^2 d\lambda$. The functions $\lvert \bar\partial \eta_\nu \rvert$ grow near the circle for $\nu \to \infty$, and there is no integrable bound for all $\nu$. For $n = 1$ the operator $S$ is 0, and the first term tends to 0 by dominated convergence.
:::

::: answer chk:dbar-identity
1. For $n = 1$ we have $\bar\partial f = 0$, since there are no $(0, 2)$-forms. With $f = \alpha \, d\bar z$ the identity is exactly @lem:dbar-identity-one.
2. The left side is 0 and the Levi form is 0. So all $\bar\partial_k f_j$ are 0, and each $f_j$ is an entire function with compact support, after an extension by 0. Hence $f = 0$.
3. We get $T^* f = - \sum \delta_j f_j$, the formula for equal weights. The last term of the estimate is 0. For $\varepsilon \to 0$ the integral of the Levi form is at most $\lVert T^* f \rVert_\varphi^2 + \lVert S f \rVert_\varphi^2$, which also follows from the identity.
:::

::: answer chk:dbar-theorem
1. In Step 1. The function $p$ with a positive definite Levi form exists by @thm:plsh-exhaustion because $\Omega$ is pseudoconvex. Step 2 uses its Levi form to absorb $\lvert \partial \psi \rvert^2$.
2. The hypothesis is about $\lvert f \rvert_\varphi^2$, and we need $f \in L^2_{(0,1)}(\Omega, \varphi_2)$. The quotient $\lvert f \rvert^2 / \lvert f \rvert_\varphi^2$ can be as large as $\Lambda$, and $\Lambda$ need not be bounded on $\Omega$.
3. The matrix is diagonal with the entries 1 and 2. So $\lvert f \rvert_\varphi^2 = \frac{9}{1} + \frac{16}{2} = 17$.
4. The condition is $\lvert \bar f_1 w_1 + \bar f_2 w_2 \rvert^2 \le H \lvert w_1 \rvert^2$ for all $w$. With $w = (0, 1)$ we get $f_2 = 0$. For $f = a \, d\bar z_1$ the least function is $H = \lvert a \rvert^2$.
:::

::: answer chk:dbar-higher
1. There are no $(0, 3)$-forms, so $a \wedge f = 0$. The sum over $K = (1)$ and $K = (2)$ is $\lvert \bar a_2 f_{21} \rvert^2 + \lvert \bar a_1 f_{12} \rvert^2 = \lvert a \rvert^2 \lvert f_{12} \rvert^2$. So the equation is $0 = \lvert a \rvert^2 \lvert f \rvert^2 - \lvert a \rvert^2 \lvert f \rvert^2$.
2. For $K = (1)$ only $j = k = 2$ counts and gives $3 \lvert f_{12} \rvert^2$. For $K = (2)$ we get $1 \cdot \lvert f_{12} \rvert^2$. The sum is $4 \lvert f_{12} \rvert^2$. Here $c = 1$ and $q c = 2$, so $q c$ is not the best factor. The best one is the sum of the two eigenvalues.
3. The solution of least norm has a norm that is at most the norm of the solution of the theorem.
:::

::: answer chk:dbar-singular
1. For $s \ge 1$. We have $e^{-\varphi} = \lvert z \rvert^{-2s}$, and $\int_0^r \varrho^{1 - 2s} d\varrho$ is infinite exactly for $s \ge 1$. For $s < 1$ the function $u = 1$ has a finite integral.
2. There is $u \in C^\infty(\mathbb{C})$ with $\bar\partial u = g \, d\bar z$. It need not have compact support. If a solution has compact support, then $\int g \, d\lambda = \int \frac{\partial u}{\partial \bar z} d\lambda = 0$. So for $\int g \, d\lambda \ne 0$ there is no such solution.
3. The bound for $u_m$ has the weight $\varphi_{\varepsilon_m}$, and $e^{-\varphi_{\varepsilon_m}} \le e^{-\varphi}$. So we do not know that the integrals of $\lvert u_m \rvert^2 e^{-\varphi}$ are bounded. They can be infinite for each $m$.
:::

## Exercises

::: solution exr:dbar-gauss-adjoint
1. By @eq:dbar-delta-one $- \delta \alpha = \bar z \alpha - \partial \alpha = z^k \bar z^{m+1} - k z^{k-1} \bar z^m$, where the last term is 0 for $k = 0$.
2. By part 1 $- \delta \alpha = \bar z^2$. The right side is $(\bar z^2, \bar z^2)_\varphi = \int \lvert z \rvert^4 e^{-\lvert z \rvert^2} d\lambda = 2\pi$. The left side is $(\bar z, 2 \bar z)_\varphi = 2 \int \lvert z \rvert^2 e^{-\lvert z \rvert^2} d\lambda = 2\pi$. The functions do not have compact support, but the integrals over a large circle, which come from the integration by parts, tend to 0.
:::

::: solution exr:dbar-bar-form
One solution is $u = \frac12 \bar z^2$. For an entire function $h$ the product $\overline{h} \, \bar z^2$ is the conjugate of $z^2 h$, whose mean over each circle around 0 is 0. So $u$ is orthogonal to the entire functions in the space, and it is minimal. With
$$ \int_{\mathbb{C}} \lvert z \rvert^{2m} e^{-t \lvert z \rvert^2} \, d\lambda = \frac{\pi \, m!}{t^{m+1}} $$
the left side is $\frac14 \cdot \frac{2\pi}{t^3} = \frac{\pi}{2t^3}$, and the right side is $\frac1t \cdot \frac{\pi}{t^2} = \frac{\pi}{t^3}$. The quotient is $\frac12$. The substitution $z \to z / \sqrt t$ turns the weight into $e^{-\lvert z \rvert^2}$ and multiplies both sides by the same power of $t$.
:::

::: solution exr:dbar-monomials
1. The function $u = \frac{1}{k+1} \bar z^{k+1}$ is a solution. It is orthogonal to all entire functions $h$ in the space, since $z^{k+1} h$ has the mean 0 over circles. So it is minimal, and
$$ \lVert u \rVert_\varphi^2 = \frac{\pi \, (k+1)!}{(k+1)^2} = \frac{\pi \, k!}{k + 1} . $$
The bound is $\int \lvert z \rvert^{2k} e^{-\lvert z \rvert^2} d\lambda = \pi \, k!$. It is larger by the factor $k + 1$.
2. For $k = 0$ see @sec:dbar-opening. Let $k \ge 1$. All solutions are $z^k \bar z + h$ with $h$ entire. We try $u = z^k \bar z - c z^{k-1}$. Let $h = \sum c_m z^m$ be entire. The mean of $\bar h \, u$ over the circle of radius $r$ is $\bar c_{k-1} (r^{2k} - c \, r^{2k-2})$. Its integral with the weight is $\pi \bar c_{k-1} (k! - c \, (k-1)!)$, and this is 0 for $c = k$. So $u = z^k \bar z - k z^{k-1}$ is minimal. Since $u$ is orthogonal to $z^{k-1}$,
$$ \lVert u \rVert_\varphi^2 = \lVert z^k \bar z \rVert_\varphi^2 - k^2 \lVert z^{k-1} \rVert_\varphi^2 = \pi (k+1)! - k^2 \pi (k-1)! = \pi \, k! . $$
This is the right side of @eq:dbar-one-bound. So the constant 1 is sharp for each $z^k$.
:::

::: solution exr:dbar-log-levi
We have $\bar\partial \varphi = z / (1 + \lvert z \rvert^2)$ and
$$ \varphi_{z \bar z} = \frac{(1 + \lvert z \rvert^2) - z \bar z}{(1 + \lvert z \rvert^2)^2} = \frac{1}{(1 + \lvert z \rvert^2)^2} . $$
So the inverse is $(1 + \lvert z \rvert^2)^2$ and $\lvert f \rvert_\varphi^2 = (1 + \lvert z \rvert^2)^2 \lvert f \rvert^2$. The theorem gives a solution with
$$ \int_{\mathbb{C}} \frac{\lvert u \rvert^2}{1 + \lvert z \rvert^2} \, d\lambda \le \int_{\mathbb{C}} \lvert f \rvert^2 (1 + \lvert z \rvert^2) \, d\lambda . $$
For the given functions $\bar\partial u = f$, as in the computation of $\varphi_{z \bar z}$. With $s = \lvert z \rvert^2$ the left side is $\pi \int_0^\infty \frac{s}{(1+s)^3} ds = \pi (1 - \frac12) = \frac{\pi}{2}$, and the right side is $\pi \int_0^\infty \frac{ds}{(1+s)^3} = \frac{\pi}{2}$. They are equal.
:::

::: solution exr:dbar-derivative-domains
For $u, v \in H^1$ Fubini's theorem gives the rule
$$ \int_0^1 (\bar v \, u' + \overline{v'} \, u) \, dx = \overline{v(1)} \, u(1) - \overline{v(0)} \, u(0) . $$
*The operator $A_0$.* The domain contains $C^\infty_c(0, 1)$, so it is dense. If $f \in H^1$, the rule gives $(f, u') = (- f', u)$ for $u \in H^1_0$. So $f \in \operatorname{dom} A_0^*$ and $A_0^* f = - f'$. Now let $f \in \operatorname{dom} A_0^*$, $g = A_0^* f$ and $G(x) = \int_0^x g \, dt$. For $u \in H^1_0$ we have $(f, u') = (g, u) = - (G, u')$ by the rule. So $f + G$ is orthogonal to all $u'$ with $u \in H^1_0$. These are all $h \in L^2(0, 1)$ with $\int_0^1 h \, dx = 0$, the orthogonal complement of the constants. So $f + G$ is a constant, and $f \in H^1$.

*The operator $A$.* Since $\operatorname{dom} A \supseteq \operatorname{dom} A_0$, each $f \in \operatorname{dom} A^*$ is in $\operatorname{dom} A_0^* = H^1$, and $A^* f = - f'$. The rule then says $\overline{f(1)} \, u(1) - \overline{f(0)} \, u(0) = 0$ for all $u \in H^1$. With $u = x$ and $u = 1 - x$ we get $f(1) = f(0) = 0$. So $f \in H^1_0$. Conversely, for $f \in H^1_0$ the rule gives $f \in \operatorname{dom} A^*$.

*Comparison.* Both adjoints have the same formula $- \frac{d}{dx}$. The larger domain of $A$ puts a boundary condition on the domain of $A^*$. The function $f = 1$ is in $\operatorname{dom} A_0^*$, and it is not in $\operatorname{dom} A^*$. In @ex:dbar-boundary-condition the operator $T$ has the largest possible domain, like $A$, and $d\bar z$ plays the role of $f = 1$.
:::

::: solution exr:dbar-double-adjoint
*The domain is dense.* Let $g \in H_2$ be orthogonal to $\operatorname{dom} T^*$. Then $(T^* f, 0) = 0 = (f, g)$ for all $f \in \operatorname{dom} T^*$. By part 2 of @lem:dbar-double-adjoint with $u = 0$ we get $g = T 0 = 0$. So $\operatorname{dom} T^*$ is dense, by @thm:hilb-decomposition.

*Equality.* Now $T^{**} = (T^*)^*$ is defined. For $u \in \operatorname{dom} T$ and $f \in \operatorname{dom} T^*$ we have $(u, T^* f) = (T u, f)$. This is at most $\lVert T u \rVert \, \lVert f \rVert$ in absolute value, so $u \in \operatorname{dom} T^{**}$ and $T^{**} u = T u$. If $u \in \operatorname{dom} T^{**}$ and $g = T^{**} u$, then $(g, f) = (u, T^* f)$ for all $f \in \operatorname{dom} T^*$. We conjugate and use part 2 of the lemma: $u \in \operatorname{dom} T$ and $T u = g$.
:::

::: solution exr:dbar-range-not-closed
The range contains all finite sums of the $e_k$, so it is dense. The vector $g$ has the norm squared $\sum k^{-2} < \infty$. If $T u = g$, then $u_k = 1$ for all $k$, and this $u$ is not in $\ell^2$. So $g$ is not in the range. A dense subspace that is not the whole space is not closed.

*With the inequality.* $T$ is bounded with $T^* = T$, and we can take $S = 0$. For $f = \sum_{k \le m} k \, e_k$ we have $(g, f) = m$ and $\lVert T^* f \rVert = \lVert \sum_{k \le m} e_k \rVert = \sqrt m$. So @eq:dbar-dual-bound needs $C \ge \sqrt m$ for all $m$, and no $C$ is possible. The inequality is necessary for a solution.
:::

::: solution exr:dbar-parts
1. For real $\varphi$ the conjugate of $\partial_j(e^{-\varphi} v)$ is $\bar\partial_j(e^{-\varphi} \bar v)$. So the product rule gives
$$ \bar\partial_j \big( \bar v \, w \, e^{-\varphi} \big) = \bar v \, (\bar\partial_j w) \, e^{-\varphi} + \overline{\delta_j v} \; w \, e^{-\varphi} . $$
The function on the left is the derivative of a function of class $C^1$ with compact support, so its integral is 0. This is the first formula. We exchange $v$ and $w$ and conjugate: $(\bar\partial_j v, w)_\varphi = - (v, \delta_j w)_\varphi$. This is the second one.
2. Let $\eta \in C^\infty_c(\mathbb{C}^n)$ be real with $\eta = 1$ near 0, and $\eta_R(z) = \eta(z / R)$. Part 1 for $\eta_R v$ and $w$ says
$$ (\eta_R v, \bar\partial_j w)_\varphi = - (\eta_R \, \delta_j v, w)_\varphi - ((\partial_j \eta_R) \, v, w)_\varphi . $$
All functions here are polynomials times bounded functions, and $\lvert \partial_j \eta_R \rvert \le C / R$. A polynomial times $e^{-\lvert z \rvert^2}$ is integrable. So for $R \to \infty$ the last term tends to 0, and the others converge by @thm:mct-dominated. The second formula follows in the same way.
:::

::: solution exr:dbar-zero-origin
On $D = \mathbb{C} \setminus \{0\}$ let $\varphi = \lvert z \rvert^2 + \log \lvert z \rvert^2$. The logarithm is harmonic on $D$, so $\varphi_{z \bar z} = 1$, and $e^{-\varphi} = \lvert z \rvert^{-2} e^{-\lvert z \rvert^2}$. By @thm:dbar-one-variable there is $u$ on $D$ with $\bar\partial u = f$ on $D$ and $\int_D \lvert u \rvert^2 e^{-\varphi} d\lambda \le I$. By part 1 of @thm:dbar-smooth it is smooth on $D$.

*The point 0.* By @cor:hart-polydisc there is $v \in C^\infty(\mathbb{C})$ with $\bar\partial v = f$. The function $h = u - v$ is holomorphic on $D$. For $\lvert z \rvert < 1$ we have $\lvert u \rvert^2 \le e \, \lvert u \rvert^2 e^{-\varphi}$, so $h \in L^2(\Delta)$. For $0 < \lvert z \rvert < \frac12$ the disc of radius $\lvert z \rvert$ around $z$ lies in $D$, and by @eq:hsev-l2-mean
$$ \pi \lvert z \rvert^2 \, \lvert h(z) \rvert^2 \le \int_{\lvert \zeta \rvert < 2 \lvert z \rvert} \lvert h \rvert^2 \, d\lambda \to 0 \qquad (z \to 0) . $$
So $z \, h(z) \to 0$, and @thm:laur-riemann-removable extends $h$ to 0. Hence $u = v + h$ is smooth on $\mathbb{C}$ with $\bar\partial u = f$. Near 0 we have $e^{-\varphi} \ge e^{-1} \lvert z \rvert^{-2}$, which is not integrable on any neighborhood of 0. By @lem:dbar-vanish $u(0) = 0$.
:::

::: solution exr:dbar-poincare
Let $\Omega \subseteq B(a, R)$ and $\varphi = - t \lvert z - a \rvert^2$ with $t > 0$. By @eq:dbar-parts and @eq:dbar-commutator-n, as in the proof of @lem:dbar-identity-one,
$$ \lVert \delta_j \alpha \rVert_\varphi^2 = \lVert \bar\partial_j \alpha \rVert_\varphi^2 + \int_\Omega \varphi_{j \bar j} \, \lvert \alpha \rvert^2 e^{-\varphi} \, d\lambda = \lVert \bar\partial_j \alpha \rVert_\varphi^2 - t \, \lVert \alpha \rVert_\varphi^2 . $$
The left side is $\ge 0$. We sum over $j$ and get $n t \, \lVert \alpha \rVert_\varphi^2 \le \lVert \bar\partial \alpha \rVert_\varphi^2$. On $\Omega$ we have $1 \le e^{-\varphi} \le e^{t R^2}$, so
$$ \int_\Omega \lvert \alpha \rvert^2 \, d\lambda \le \frac{e^{t R^2}}{n t} \int_\Omega \lvert \bar\partial \alpha \rvert^2 \, d\lambda . $$
For $t = 1/R^2$ the factor is $e R^2 / n$, and this is its least value.
:::

::: solution exr:dbar-strip
Let $z = x + i y$ and $\varphi = 2 t y^2$ with $t > 0$. Then $\varphi_{z \bar z} = \frac14 \cdot 4 t = t$, and $e^{-2t} \le e^{-\varphi} \le 1$ on the strip. By @thm:dbar-one-variable
$$ \int_D \lvert u \rvert^2 \, d\lambda \le e^{2t} \int_D \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac{e^{2t}}{t} \int_D \lvert f \rvert^2 \, d\lambda . $$
The function $e^{2t} / t$ has its least value $2 e$ at $t = \frac12$.

For the rectangle $\lvert z \rvert^2 < M = L^2 + 1$. The weight $t \lvert z \rvert^2$ gives the factor $e^{tM} / t$, with the least value $e (L^2 + 1)$ at $t = 1 / M$. It grows with the length. The weight $2 t y^2$ is large only in the direction in which the strip is bounded.
:::

::: solution exr:dbar-ball
All solutions are $\bar z_1 + h$ with $h \in \mathcal{O}(B_n)$, by @lem:dbar-weyl. Let $h \in \mathcal{O}(B_n) \cap L^2(B_n)$. The function $z_1 h$ is holomorphic and integrable, and it is 0 at 0. By @eq:hsev-mean $\int_{B_n} z_1 h \, d\lambda = 0$. So $\bar z_1$ is orthogonal to $h$, and $\bar z_1$ is the minimal solution. By symmetry and with $\lambda(B_n) = \frac{\pi^n}{n!}$, so that $\lambda(\{ \lvert z \rvert < r \}) = \frac{\pi^n}{n!} r^{2n}$,
$$ \int_{B_n} \lvert z_1 \rvert^2 \, d\lambda = \frac1n \int_{B_n} \lvert z \rvert^2 \, d\lambda = \frac1n \cdot \frac{\pi^n}{n!} \int_0^1 r^2 \cdot 2n \, r^{2n - 1} \, dr = \frac{\pi^n}{n!} \cdot \frac{2}{2n + 2} = \frac{\pi^n}{(n+1)!} . $$
For $n = 1$ this is $\frac{\pi}{2}$.
:::

::: solution exr:dbar-compute
1. The derivative of $(e^t - 1)/t^2$ is 0 exactly if $t e^t = 2 (e^t - 1)$. The function $t e^t - 2 (e^t - 1)$ is 0 at 0. Its derivative $(t - 1) e^t$ is negative for $t < 1$ and positive for $t > 1$. So there is one zero with $t > 0$, and it is larger than 1. Bisection gives $t = 1.594$ and the bound $4.851$. For a general $f$ the weight $t \lvert z \rvert^2$ gives $\int_\Delta \lvert u \rvert^2 \le \frac{e^t}{t} \int_\Delta \lvert f \rvert^2$, and the least factor is $e = 2.718$, at $t = 1$.
2. The function $u = \sum_j \frac{a_j}{j+1} \bar z \lvert z \rvert^{2j}$ is a solution. For $h \in \mathcal{O}(\Delta)$ the mean of $\bar h u$ over each circle is 0. So $u$ is minimal, and
$$ \int_\Delta \lvert u \rvert^2 \, d\lambda = \pi \sum_{j,k=0}^m \frac{a_j \bar a_k}{(j+1)(k+1)(j+k+2)} , \qquad \int_\Delta \lvert f \rvert^2 \, d\lambda = \pi \sum_{j,k=0}^m \frac{a_j \bar a_k}{j + k + 1} . $$
The largest quotient is the largest eigenvalue of $B^{-1} A$ for the matrices $A$ and $B$ of the two sums. The program finds it by power iteration.

```go file=examples/N15/dbar/dbar.go region=bound
// Bound is the right side of the estimate for f = 1 on the disc.
func Bound(t float64) float64 { return math.Pi * math.Expm1(t) / (t * t) }

// BestT finds the zero of the derivative of Bound: t e^t = 2 (e^t - 1).
func BestT() float64 {
    lo, hi := 1.0, 2.0
    for range 60 {
        t := (lo + hi) / 2
        if t*math.Exp(t) < 2*math.Expm1(t) {
            lo = t
        } else {
            hi = t
        }
    }
    return lo
}

// Quotient returns the largest value of ∫|u|² / ∫|f|² on the disc for the
// least solutions u and f = Σ a_j |z|^(2j) with j <= m.
func Quotient(m int) float64 {
    x := make([]float64, m+1)
    x[0] = 1
    q := 0.0
    for range 200 { // power iteration for B⁻¹A
        y := make([]float64, m+1)
        rows := make([][]float64, m+1)
        for j := range rows {
            rows[j] = make([]float64, m+1)
            for k := range x {
                y[j] += x[k] / float64((j+k+2)*(j+1)*(k+1))
                rows[j][k] = 1 / float64(j+k+1)
            }
        }
        x = solve(rows, y)
        q = 0
        for _, v := range x {
            q = max(q, math.Abs(v))
        }
        for j := range x {
            x[j] /= q
        }
    }
    return q
}
```

It gives $0.5$, $0.68958$, $0.69166$, $0.69166$, $0.69166$ for $m = 0, \ldots, 4$. For $f = 1$ the bound of part 1 is $4.851 / \pi = 1.544$ in the place of $0.5$. For all $f$ the weights $t \lvert z \rvert^2$ give the factor $e = 2.718$, which is about $3.9$ times the largest quotient here.

The same package finds minimal solutions for each polynomial $f$ in $z$ and $\bar z$, with exact fractions. The powers of $z$ are orthogonal to each other on the disc and on the plane with the weight $e^{-\lvert z \rvert^2}$, so the projection is a sum.

```go file=examples/N15/dbar/dbar.go region=least
// Poly is a polynomial in z and z̄: the key {a, b} stands for z^a z̄^b.
type Poly map[[2]int]*big.Rat

func (p Poly) add(a, b int, c *big.Rat) {
    k := [2]int{a, b}
    if p[k] == nil {
        p[k] = new(big.Rat)
    }
    if p[k].Add(p[k], c); p[k].Sign() == 0 {
        delete(p, k)
    }
}

// Moment gives the integral of |z|^(2k) divided by π.
type Moment func(k int) *big.Rat

// Disc is the moment for the unit disc, Plane for the weight exp(-|z|²).
func Disc(k int) *big.Rat { return big.NewRat(1, int64(k)+1) }

func Plane(k int) *big.Rat {
    return new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(k)))
}

// Least returns the solution of du/dz̄ = f that is orthogonal to all powers
// of z. The powers of z are orthogonal to each other.
func Least(f Poly, mu Moment) Poly {
    u := Poly{}
    for k, c := range f {
        a, b := k[0], k[1]+1
        c = new(big.Rat).Mul(c, big.NewRat(1, int64(b)))
        u.add(a, b, c)
        if m := a - b; m >= 0 { // subtract the projection to z^m
            q := new(big.Rat).Quo(mu(a), mu(m))
            u.add(m, 0, q.Neg(q.Mul(q, c)))
        }
    }
    return u
}

// Norm2 returns the integral of |p|² divided by π.
func Norm2(p Poly, mu Moment) *big.Rat {
    s := new(big.Rat)
    for k, c := range p {
        for l, d := range p {
            if k[0]+l[1] == k[1]+l[0] {
                t := new(big.Rat).Mul(c, d)
                s.Add(s, t.Mul(t, mu(k[0]+l[1])))
            }
        }
    }
    return s
}
```

Its tests give the values $\pi, \pi$ for $f = 1$ on the plane, $\frac{\pi}{2}, \pi$ for $f = \bar z$ on the plane, and $\frac{\pi}{2}, \pi$ for $f = 1$ on the disc.
:::

::: solution exr:dbar-bounded
Let $a \in \Omega$ and $\varphi = \lvert z - a \rvert^2 / R^2$. Then $\varphi - \lvert z \rvert^2 / R^2$ is the real part of a polynomial of degree 1, so it is plurisubharmonic. By @thm:dbar-higher with $c = 1 / R^2$ there is a solution with
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac{R^2}{q} \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$
On $\Omega$ we have $\lvert z - a \rvert \le R$, so $e^{-1} \le e^{-\varphi} \le 1$. Hence $\int_\Omega \lvert u \rvert^2 d\lambda \le e \int_\Omega \lvert u \rvert^2 e^{-\varphi} d\lambda \le \frac{e R^2}{q} \int_\Omega \lvert f \rvert^2 d\lambda$.
:::

::: solution exr:dbar-exact-q
1. The coefficients of $f$ are constants, so the formula gives $(T^* f)_K = - \sum_j \delta_j f_{jK} = \sum_j \bar z_j f_{jK}$. This is not 0 only for $K = \{1, \ldots, q\} \setminus \{ i \}$ and $j = i$, and then $f_{iK} = (-1)^{i-1}$. So $T^* f = \sum_i (-1)^{i-1} \bar z_i \, d\bar z_K = q u$.
2. Let $\eta \in C^\infty_c(\mathbb{C}^n)$ be real with values in $[0, 1]$ and $\eta = 1$ near 0, and let $\eta_\nu(z) = \eta(z / \nu)$. The form $\eta_\nu f$ is smooth with compact support, so it is in $\operatorname{dom} T^*$, and
$$ (\eta_\nu f, f)_\varphi = (\eta_\nu f, \bar\partial v)_\varphi = (T^*(\eta_\nu f), v)_\varphi . $$
The coefficients of $T^*(\eta_\nu f)$ are $\eta_\nu (T^* f)_K - \sum_j (\partial_j \eta_\nu) f_{jK}$. Since $\lvert \partial_j \eta_\nu \rvert \le C / \nu$, these forms converge to $T^* f = q u$ in $L^2_{(0,q-1)}(\mathbb{C}^n, \varphi)$. For $\nu \to \infty$ we get $(f, f)_\varphi = (q u, v)_\varphi$.
3. We have $(f, f)_\varphi = \int e^{-\lvert z \rvert^2} d\lambda = \pi^n$ and $\lVert u \rVert_\varphi^2 = \frac{\pi^n}{q}$ by @ex:dbar-sharp-q. By the Cauchy-Schwarz inequality
$$ \pi^n = q \, (u, v)_\varphi \le q \, \Big( \frac{\pi^n}{q} \Big)^{1/2} \lVert v \rVert_\varphi , \qquad \text{so} \quad \lVert v \rVert_\varphi^2 \ge \frac{\pi^n}{q} . $$
In the case of equality $v = s u$ with a number $s$, and $\bar\partial v = f = \bar\partial u$ gives $s = 1$. So $u$ is the minimal solution, and no constant smaller than $\frac{1}{qc}$ is possible in @eq:dbar-higher.
:::

::: solution exr:dbar-entire-value
Let $e^{-\varphi}$ be integrable on $B(a, r)$ with $r \le 1$. In particular $\varphi$ is not $- \infty$ everywhere. Let $\chi \in C^\infty_c(B(a, r))$ with $0 \le \chi \le 1$ and $\chi = 1$ on $B(a, \frac r2)$. We solve $\bar\partial u = f$ for $f = \bar\partial \chi$ with the weight
$$ \Phi = \varphi + 2n \log \lvert z - a \rvert . $$
It is plurisubharmonic by @ex:plsh-standard. The form $f$ is 0 for $\lvert z - a \rvert < \frac r2$ and outside $B(a, r)$. Between them $\lvert z - a \rvert^{-2n} \le (2/r)^{2n}$. So $\int \lvert f \rvert^2 e^{-\Phi} d\lambda \le C \int_{B(a, r)} e^{-\varphi} d\lambda < \infty$. Part 3 of @thm:dbar-smooth gives a smooth $u$ with
$$ \int_{\mathbb{C}^n} \lvert u \rvert^2 e^{-\varphi} \, \lvert z - a \rvert^{-2n} \, (1 + \lvert z \rvert^2)^{-2} \, d\lambda < \infty . $$
Near $a$ the function $\varphi$ is bounded above, so there $e^{-\Phi} \ge c \, \lvert z - a \rvert^{-2n}$ with $c > 0$. The factor $(1 + \lvert z \rvert^2)^{-2}$ has a positive lower bound near $a$. By @lem:dbar-vanish $u(a) = 0$.

Let $F = \chi - u$. Then $\bar\partial F = 0$, so $F$ is entire, and $F(a) = 1$. There is $C'$ with $\lvert z - a \rvert^{2n} \le C' (1 + \lvert z \rvert^2)^n$ for all $z$. So
$$ \int_{\mathbb{C}^n} \lvert u \rvert^2 e^{-\varphi} \, (1 + \lvert z \rvert^2)^{-n-2} \, d\lambda \le C' \int_{\mathbb{C}^n} \lvert u \rvert^2 e^{-\varphi} \, \lvert z - a \rvert^{-2n} \, (1 + \lvert z \rvert^2)^{-2} \, d\lambda < \infty . $$
The integral of $\lvert \chi \rvert^2 e^{-\varphi}$ is finite by the choice of $r$. Since $\lvert F \rvert^2 \le 2 \lvert \chi \rvert^2 + 2 \lvert u \rvert^2$, the claim follows.
:::

::: solution exr:dbar-donnelly-fefferman
We write $\lVert g \rVert_*^2 = \int_\Omega \lvert g \rvert_\psi^2 e^{-\varphi} d\lambda$ for $(0, 1)$-forms $g$. At each point $\lvert \cdot \rvert_\psi$ is the norm of an inner product, so $\lVert \cdot \rVert_*$ satisfies the triangle inequality. Let $\lVert u \rVert^2 = \int_\Omega \lvert u \rvert^2 e^{-\varphi} d\lambda$ for functions.

1. We have $\bar\partial \psi = \frac{z}{1 - \lvert z \rvert^2} d\bar z$ and $\psi_{z \bar z} = \frac{1}{(1 - \lvert z \rvert^2)^2}$. So $\lvert \bar\partial \psi \rvert_\psi^2 = \lvert z \rvert^2 < 1$. For $\varphi = 0$ the theorem gives a solution on the disc with
$$ \int_\Delta \lvert u \rvert^2 \, d\lambda \le 4 \int_\Delta \lvert f \rvert^2 (1 - \lvert z \rvert^2)^2 \, d\lambda . $$
Here $f$ can grow at the circle, and need not be in $L^2(\Delta)$.
2. Since $\psi$ is bounded, the spaces $L^2(\Omega, \varphi + s\psi)$ for all real $s$ consist of the same functions. The Levi form of $\varphi + t\psi$ is at least $t L_\psi$, so $\lvert f \rvert_{\varphi + t\psi}^2 \le \frac1t \lvert f \rvert_\psi^2$ by the second description in @lem:dbar-levi-norm. By @thm:dbar-hormander there is a solution in this space, and so there is a minimal one, $u$. The product rule gives $\bar\partial v = e^{t\psi} (f + t u \, \bar\partial \psi)$ for $v = u e^{t\psi}$. For each $h \in \mathcal{O}(\Omega)$ in the space
$$ \int_\Omega \bar h \, v \, e^{-\varphi - 2t\psi} \, d\lambda = \int_\Omega \bar h \, u \, e^{-\varphi - t\psi} \, d\lambda = 0 . $$
So $v$ is the minimal solution for the weight $\varphi + 2t\psi$.
3. The Levi form of $\varphi + 2t\psi$ is at least $2t L_\psi$. The minimal solution satisfies the bound of @thm:dbar-hormander, so
$$ \lVert u \rVert^2 = \int_\Omega \lvert v \rvert^2 e^{-\varphi - 2t\psi} \, d\lambda \le \frac{1}{2t} \int_\Omega \lvert f + t u \, \bar\partial \psi \rvert_\psi^2 \, e^{-\varphi} \, d\lambda \le \frac{1}{2t} \big( \lVert f \rVert_* + t \lVert u \rVert \big)^2 , $$
because $\lvert \bar\partial \psi \rvert_\psi \le 1$. All these numbers are finite. We take the square root and solve for $\lVert u \rVert$:
$$ \big( \sqrt{2t} - t \big) \, \lVert u \rVert \le \lVert f \rVert_* . $$
For $0 < t < 2$ the factor is positive. Its largest value is $\frac12$, at $t = \frac12$. So $\lVert u \rVert^2 \le 4 \lVert f \rVert_*^2$.
4. Let $p$ be the function of @thm:plsh-exhaustion and $\Omega_m = \{ p < m \}$. These sets are pseudoconvex by part 5 of @prop:plsh-operations, and $\psi$ is bounded on each of them. By part 3 there are solutions $u_m$ on $\Omega_m$ with $\int_{\Omega_m} \lvert u_m \rvert^2 e^{-\varphi} d\lambda \le 4 \lVert f \rVert_*^2$. As in Step 4 of the proof of @thm:dbar-hormander, a subsequence converges weakly in $L^2(\Omega_b, \varphi)$ for all $b$. The limit is a solution with the same bound.
:::

::: solution exr:dbar-lean
The first theorem is the first part of the proof of @lem:dbar-functional. In the second one `s` is a linear map that chooses for each `y` in the range of $T^*$ a vector with $T^* s(y) = y$.

```lean
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.Normed.Module.HahnBanach

open ContinuousLinearMap InnerProductSpace

variable {H₁ H₂ H₃ : Type*}
  [NormedAddCommGroup H₁] [InnerProductSpace ℂ H₁] [CompleteSpace H₁]
  [NormedAddCommGroup H₂] [InnerProductSpace ℂ H₂] [CompleteSpace H₂]
  [NormedAddCommGroup H₃] [InnerProductSpace ℂ H₃]

theorem bound_all (T : H₁ →L[ℂ] H₂) (S : H₂ →L[ℂ] H₃) (hST : ∀ u, S (T u) = 0)
    {g : H₂} (hg : S g = 0) {C : ℝ}
    (h : ∀ f, S f = 0 → ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖) (f : H₂) :
    ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖ := by
  have : CompleteSpace (LinearMap.ker S.toLinearMap) := S.isClosed_ker.completeSpace_coe
  obtain ⟨f₁, h₁, f₂, h₂, rfl⟩ :=
    (LinearMap.ker S.toLinearMap).exists_add_mem_mem_orthogonal f
  have hT : adjoint T f₂ = 0 := by
    refine ext_inner_right ℂ fun u => ?_
    rw [adjoint_inner_left, inner_zero_left]
    exact (Submodule.mem_orthogonal' _ _).1 h₂ (T u) (hST u)
  have hf : inner ℂ g f₂ = 0 := (Submodule.mem_orthogonal _ _).1 h₂ g hg
  rw [inner_add_right, hf, add_zero, map_add, hT, add_zero]
  exact h f₁ h₁

theorem exists_solution (T : H₁ →L[ℂ] H₂) (S : H₂ →L[ℂ] H₃) (hST : ∀ u, S (T u) = 0)
    {g : H₂} (hg : S g = 0) {C : ℝ} (hC : 0 ≤ C)
    (h : ∀ f, S f = 0 → ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖) :
    ∃ u, T u = g ∧ ‖u‖ ≤ C := by
  have hb := bound_all T S hST hg h
  let A : H₂ →ₗ[ℂ] H₁ := (adjoint T).toLinearMap
  obtain ⟨s, hs⟩ := A.rangeRestrict.exists_rightInverse_of_surjective A.range_rangeRestrict
  have hs' : ∀ y, adjoint T (s y) = y := fun y =>
    congrArg Subtype.val (LinearMap.congr_fun hs y)
  let ℓ : LinearMap.range A →L[ℂ] ℂ :=
    ((innerSL ℂ g).toLinearMap ∘ₗ s).mkContinuous C fun y => by
      have := hb (s y)
      rw [hs'] at this
      exact this
  obtain ⟨L, hL, hn⟩ := exists_extension_norm_eq (LinearMap.range A) ℓ
  refine ⟨(toDual ℂ H₁).symm L, ?_, ?_⟩
  · refine ext_inner_right ℂ fun f => ?_
    rw [← adjoint_inner_right, toDual_symm_apply]
    have h1 : L (adjoint T f) = inner ℂ g (s ⟨adjoint T f, f, rfl⟩) := hL ⟨adjoint T f, f, rfl⟩
    have h2 := hb (s ⟨adjoint T f, f, rfl⟩ - f)
    rw [map_sub, hs', sub_self, norm_zero, mul_zero, inner_sub_right] at h2
    rw [h1]
    exact sub_eq_zero.1 (norm_le_zero_iff.1 h2)
  · rw [LinearIsometryEquiv.norm_map, hn]
    exact LinearMap.mkContinuous_norm_le _ hC _
```

The extension of the functional is the theorem of Hahn and Banach. In a Hilbert space the closure of the range and the orthogonal projection would do the same.
:::
