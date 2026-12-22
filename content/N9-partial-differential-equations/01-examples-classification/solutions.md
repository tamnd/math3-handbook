---
title: Solutions
---

## Check yourself

::: answer chk:pcl-opening
1. For fixed $x$ the function $u - y^2$ of $y$ has derivative $0$, so $u(x, y) = y^2 + h(x)$ with $h$ of class $C^1$. The line $y = x$ crosses each vertical line once. The values $u(x, x) = \varphi(x)$ give $h(x) = \varphi(x) - x^2$, so they select one solution for each $\varphi \in C^1(\mathbb{R})$.
2. The order is $3$. The term $u_{xxx}$ has the coefficient $1$, and the product $u u_x$ contains no derivative of order $3$. So the equation is semilinear, and it is not linear.
3. No. The function $u = \frac{x}{1 + t}$ solves the equation for $t > -1$, since $u_t = -\frac{x}{(1 + t)^2}$ and $u u_x = \frac{x}{(1 + t)^2}$. For $w = u + u$ we get $w_t + w w_x = 2u_t + 4 u u_x = 2 u u_x \ne 0$ for $x \ne 0$.
:::

::: answer chk:pcl-models
1. The flux is $\mathbf{F} = u b - k \nabla u$. For constant $b$ and $k$ and no source the balance law gives $u_t + b \cdot \nabla u = k \Delta u$.
2. The left side is $a u$ and the right side is $-3b^2 u$. So $a = -3b^2$. For $b = 0$ the function is $0$, and it solves the equation for each $a$.
3. The normal $\nu$ points out of the box. If $\mathbf{F} \cdot \nu > 0$, the quantity leaves, and the amount inside decreases.
:::

::: answer chk:pcl-two-variables
1. Here $a = 1$, $b = x$, $c = y$ and $b^2 - ac = x^2 - y$. At $(2, 1)$ it is $3$: hyperbolic. At $(1, 1)$ it is $0$: parabolic. At $(0, 1)$ it is $-1$: elliptic.
2. The equation for the slope is $y'^2 - 4 = 0$, so the characteristics are the lines $y - 2x = \text{const}$ and $y + 2x = \text{const}$. With $\xi = y - 2x$ and $\eta = y + 2x$ the equation becomes $v_{\xi\eta} = 0$. So $u = F(y - 2x) + G(y + 2x)$ with $F$ and $G$ of class $C^2$.
3. The heat equation has $b^2 - ac = 0$ and the new form has $b^2 - ac = -1$. By @prop:pcl-invariant the sign cannot change.
:::

::: answer chk:pcl-symbol
1. The matrix has the block $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ for $x$ and $y$, with the eigenvalues $3$ and $-1$, and the entry $2$ for $z$. The signs are $(+, +, -)$, so the equation is hyperbolic.
2. No. The normal is $(0, 1)$, and $\sigma = y \cdot 0^2 + 1^2 = 1 \ne 0$.
3. The order is $4$, so $\partial_t^2$ is a lower term. The symbol is $|\xi|^4$, with $\xi$ the space part of the normal. It is $0$ only for $\xi = 0$, so the characteristic planes are $t = \text{const}$.
:::

::: answer chk:pcl-well-posed
1. A solution does not depend on $x$, so it exists only for constant $g$: the first property fails. For $g = 0$ each function $h(y)$ with $h(0) = 0$ is a solution, so the second fails. The third property speaks of the solution for given data, so it has no meaning here.
2. The size of $g_n^{(k)}$ is now $n^{k-1}$. It tends to $0$ only for $k = 0$. The size of $u_n$ is $\frac{\sinh n|y|}{n^2}$, which still tends to $\infty$. So part 3 stays true, and the problem is not well posed for the sup norm of $g$.
3. The error is $10^{-16} \sinh(n)/n$. For $n = 41$ it is $0.78$ and for $n = 42$ it is $2.1$. So $n$ is about $41$.
:::

::: answer chk:pcl-kovalevskaya
1. $C = 3$ and $T = \frac{1}{3e} = 0.123$.
2. In Step 1. One derivative costs the factor $1/\varepsilon = k/\delta$, so $k$ uses of $L$ cost at most $(Ck/\delta)^k$, and $k!$ repays this. With derivatives of order $2$ the cost would grow like $k^{2k}$. In Step 4 the order plays no part.
3. Yes. Written as $u_{xx} = u_t$, the equation is solved for the second derivative in $x$, and the right side has order $1$ in $t$. The line $x = 0$ is not characteristic. @cor:pcl-second-order, with $x$ in the part of the time, gives one holomorphic solution near each point of the line.
:::

::: answer chk:pcl-limits
1. All derivatives of even order of $e^{-x}$ are $e^{-x}$. So the series is $\sum_k \frac{t^k}{k!} e^{-x} = e^{t - x}$, and it converges for all $t$.
2. The line $t = 0$ is characteristic. In the form $u_t = Lu$ the operator $L$ has order $2$, not order $1$. The coefficients and the data can be analytic.
3. The function $f$ is of class $C^\infty$ but not real analytic.
:::

::: answer chk:pcl-computing
1. The type does not change if one multiplies the equation by $10^{-20}$ or by $10^{20}$, and rounding errors are proportional to the size of the entries. With $\varepsilon$ only, the small equation would have only zero eigenvalues.
2. $G = \sinh(10)/100 \approx e^{10}/200 = 110$.
3. No. For $M = I$ and $J = 2I$ the eigenvalues are $1$ and $4$. Only the signs agree. If $J$ is orthogonal, the eigenvalues are equal.
:::

## Exercises

::: solution exr:pcl-six-equations
1. Order $1$, linear and homogeneous: all coefficients depend only on $x$.
2. Order $2$, semilinear: the second derivatives have constant coefficients, and $\sin u$ is not linear in $u$.
3. Order $3$, linear.
4. Order $2$, quasilinear: the second derivatives occur linearly, with coefficients that contain $u_x$ and $u_y$.
5. Order $2$, fully nonlinear: it contains products of second derivatives.
6. Order $1$, fully nonlinear: the first derivatives are the highest ones, and they occur as squares.
:::

::: solution exr:pcl-type-constant
Here $a = 1$, $b = 2$, $c = 1$ and $b^2 - ac = 3 > 0$, so the equation is hyperbolic. The slopes solve $y'^2 - 4y' + 1 = 0$, so $y' = 2 \pm \sqrt 3$. The characteristics are the lines $y - (2 + \sqrt 3) x = \text{const}$ and $y - (2 - \sqrt 3) x = \text{const}$.

Let $\xi = y - (2 + \sqrt 3)x$ and $\eta = y - (2 - \sqrt 3)x$. This is an invertible linear change with $A = C = 0$ and $B \ne 0$. So $v_{\xi\eta} = 0$ on the whole plane, and as in @ex:pcl-wave-variables
$$ u(x, y) = F \big( y - (2 + \sqrt 3) x \big) + G \big( y - (2 - \sqrt 3) x \big) , \qquad F, G \in C^2(\mathbb{R}) . $$
:::

::: solution exr:pcl-mixed-derivative
For fixed $x$ the function $y \mapsto u_x(x, y)$ is constant, so $u_x(x, y) = u_x(x, 0)$. Integrate in $x$ from $0$: $u(x, y) - u(0, y) = u(x, 0) - u(0, 0)$. So
$$ u(x, y) = u(x, 0) + u(0, y) - u(0, 0) , $$
and all solutions are $F(x) + G(y)$ with $F$, $G$ of class $C^2$. With the given data the solution is $u(x, y) = f(x) + g(y) - f(0)$. It has $u(x, 0) = f(x) + g(0) - f(0) = f(x)$ and $u(0, y) = g(y)$. By the formula it is the only one.
:::

::: solution exr:pcl-heat-solution
We have $u_t = -e^{-t} \sin x$ and $u_{xx} = -e^{-t} \sin x$, so $u_t = u_{xx}$. For $w = e^{at} \cos bx$ we get $w_t = aw$ and $w_{xx} = -b^2 w$. At $x = 0$ the function $w$ is not $0$, so $w$ is a solution if and only if $a = -b^2$.
:::

::: solution exr:pcl-parabolic-form
1. Here $a = 1$, $b = -1$, $c = 1$ and $b^2 - ac = 0$. The slope is $y' = b/a = -1$, so $\xi = x + y$ is constant on the characteristics. With $\eta = x$ we have $\xi_x = \xi_y = \eta_x = 1$ and $\eta_y = 0$. So $A = 1 - 2 + 1 = 0$, $B = 1 - 1 = 0$ and $C = 1$. Since $u_x = v_\xi + v_\eta$, the canonical form is
$$ v_{\eta\eta} = v_\xi + v_\eta . $$
2. Let $E = e^{\eta/2 - \xi/4}$ and $v = Ew$. Then $v_\xi = E(w_\xi - \frac14 w)$, $v_\eta = E(w_\eta + \frac12 w)$ and $v_{\eta\eta} = E(w_{\eta\eta} + w_\eta + \frac14 w)$. Put this in and divide by $E$:
$$ w_{\eta\eta} + w_\eta + \tfrac14 w = w_\xi - \tfrac14 w + w_\eta + \tfrac12 w . $$
All terms except $w_{\eta\eta}$ and $w_\xi$ cancel, so $w_\xi = w_{\eta\eta}$.
:::

::: solution exr:pcl-hyperbolic-form
Here $a = 1$, $b = 0$, $c = -x^2$ and $b^2 - ac = x^2 > 0$. The slopes are $y' = \pm x$, so the characteristics are the parabolas $y \mp \frac12 x^2 = \text{const}$. Let $\xi = y - \frac12 x^2$ and $\eta = y + \frac12 x^2$. Then $\xi_x = -x$, $\eta_x = x$, $\xi_y = \eta_y = 1$, and
$$ A = C = x^2 - x^2 = 0 , \qquad B = -x^2 - x^2 = -2x^2 . $$
The lower terms come from $\xi_{xx} = -1$ and $\eta_{xx} = 1$. So the equation becomes $-4x^2 v_{\xi\eta} - v_\xi + v_\eta = 0$. Since $x^2 = \eta - \xi$, the canonical form is
$$ v_{\xi\eta} = \frac{v_\eta - v_\xi}{4(\eta - \xi)} , \qquad \eta > \xi . $$
:::

::: solution exr:pcl-invariant
1. Write $(p_1, q_1) = (\xi_x, \xi_y)$ and $(p_2, q_2) = (\eta_x, \eta_y)$. The terms of $B^2 - AC$ are:
   - $a^2$: $p_1^2 p_2^2 - p_1^2 p_2^2 = 0$, and $c^2$ in the same way;
   - $ab$: $2p_1 p_2 (p_1 q_2 + q_1 p_2) - 2p_1^2 p_2 q_2 - 2p_1 q_1 p_2^2 = 0$;
   - $bc$: $2q_1 q_2 (p_1 q_2 + q_1 p_2) - 2p_1 q_1 q_2^2 - 2q_1^2 p_2 q_2 = 0$;
   - $b^2$: $(p_1 q_2 + q_1 p_2)^2 - 4 p_1 q_1 p_2 q_2 = (p_1 q_2 - q_1 p_2)^2$;
   - $ac$: $2 p_1 p_2 q_1 q_2 - p_1^2 q_2^2 - q_1^2 p_2^2 = -(p_1 q_2 - q_1 p_2)^2$.

   The sum is $(p_1 q_2 - q_1 p_2)^2 (b^2 - ac)$, and $p_1 q_2 - q_1 p_2 = \det J$.
2. Let $d = b^2 - ac$. Then $a Q(p, q) = (ap + bq)^2 - d q^2$. If $d < 0$, then $a \ne 0$, and $Q(p, q) = 0$ gives $q = 0$ and $ap = 0$, so $p = q = 0$. If $d \ge 0$ and $a = 0$, then $Q(1, 0) = 0$. If $d \ge 0$ and $a \ne 0$, take $p = -b + \sqrt d$ and $q = a \ne 0$. Then $ap + bq = a\sqrt d$ and $aQ = a^2 d - d a^2 = 0$. So the statement holds.

   The new form is $Q'(r) = r^{\mathsf T} J M J^{\mathsf T} r = Q(J^{\mathsf T} r)$ for a column $r \in \mathbb{R}^2$. If $Q$ is $0$ only at $0$ and $Q'(r) = 0$, then $J^{\mathsf T} r = 0$, and $r = 0$ since $J$ is invertible.
:::

::: solution exr:pcl-variable-conduction
1. The density of heat is $\kappa u$, and the flux is $-\lambda(x) u_x$. For $u$ with $u_t$ and $u_{xx}$ continuous, @prop:pcl-balance with $n = 1$ gives $\kappa u_t = (\lambda u_x)_x = \lambda u_{xx} + \lambda' u_x$. The only term of order $2$ is $\lambda u_{xx}$, so $b^2 - ac = 0$, and the equation is parabolic.
2. If $u_t = 0$, then $\lambda u_x$ is a constant $C$, so $u(x) = C \int_0^x \frac{ds}{\lambda(s)}$ with $u(0) = 0$. The value at $1$ gives
$$ u(x) = \frac{\int_0^x ds/\lambda(s)}{\int_0^1 ds/\lambda(s)} . $$
For $\lambda = 1 + x$ this is $u(x) = \frac{\log(1 + x)}{\log 2}$.
:::

::: solution exr:pcl-backward-heat
1. The function $u_n(x, t) = \frac1n e^{n^2 (T - t)} \sin nx$ has $(u_n)_t = -n^2 u_n = (u_n)_{xx}$ and $u_n(x, T) = g_n(x)$. For $T = 1$ and $n = 10$ the size at $t = 0$ is $\frac{1}{10} e^{100} = 2.7 \cdot 10^{42}$.
2. Suppose that the problem is well posed. The solution for $g = 0$ is $0$, and the solution for $g_n$ is $u_n$, by uniqueness. Here $\sup |g_n| = \frac1n \to 0$, but for each $t < T$ we have $\sup_x |u_n(x, t)| = \frac1n e^{n^2(T - t)} \to \infty$. This contradicts the third property.
3. Take $g_n(x) = e^{-n} \sin nx$. The derivative of order $k$ has the size $n^k e^{-n} \to 0$. The solution has the size $e^{n^2(T - t) - n}$, which tends to $\infty$ for each $t < T$.
:::

::: solution exr:pcl-cauchy-data
1. On $S$ we have $z = 0$ and $\partial_\nu z = 0$. The derivative of $z$ in each tangent direction is $0$, since $z = 0$ on $S$. So $\nabla z = 0$ on $S$. Let $\tau$ be tangent to $S$ at $P$, and let $\gamma$ be a $C^1$ curve in $S$ with $\gamma(0) = P$ and $\gamma'(0) = \tau$. Differentiate $\nabla z(\gamma(s)) = 0$ at $s = 0$ to get $H\tau = 0$.

   For $\tau \perp \nu$ we have $\tau \cdot H\nu = H\tau \cdot \nu = 0$, since $H$ is symmetric. So $H\nu = \mu\nu$ for a number $\mu$. The matrices $H$ and $\mu\nu\nu^{\mathsf T}$ agree on $\nu$ and on all $\tau \perp \nu$, so they are equal. At $P$ the terms of order at most $1$ of $Lz$ are $0$, so
$$ 0 = (Lz)(P) = \sum_{i,j} a_{ij}(P) \mu \nu_i \nu_j = \mu \, \sigma(P, \nu) . $$
   Since $\sigma(P, \nu) \ne 0$, we get $\mu = 0$ and $H = 0$.
2. Let $z = \varphi^2$, which is of class $C^2$. On $S$, $z = 0$ and $\nabla z = 2\varphi \nabla\varphi = 0$, so the Cauchy data are $0$. The second derivatives on $S$ are $2\varphi \varphi_{x_i x_j} + 2 \varphi_{x_i} \varphi_{x_j} = 2 \varphi_{x_i} \varphi_{x_j}$. They are not all $0$, since $\nabla \varphi \ne 0$. At $P$, $(Lz)(P) = 2 \sigma(P, \nabla\varphi(P)) = 0$.
:::

::: solution exr:pcl-light-cone
1. The condition is $\varphi_t^2 = c^2 |\nabla\varphi|^2$. Let $\alpha \in [0, \frac{\pi}{2}]$ be the angle between the normal $(\nabla\varphi, \varphi_t)$ and the $t$-axis. Then $\tan \alpha = |\nabla\varphi| / |\varphi_t|$. The tangent plane makes the angle $\beta = \frac{\pi}{2} - \alpha$ with the $t$-axis, so $\tan\beta = |\varphi_t| / |\nabla\varphi|$. (If $\nabla\varphi = 0$, then $\beta = \frac{\pi}{2}$, and the surface is not characteristic there, since $\varphi_t \ne 0$.) So the condition is $\tan\beta = c$. For $c = 1$ it is $\beta = 45$ degrees, and in general $\beta = \arctan c$.
2. With $\varphi = t - \psi(x)$ the condition is $1 = c^2 |\nabla\psi|^2$. If $\psi = h(|x|)$ with $h \in C^2$, then $|\nabla\psi| = |h'|$, so $h' = \pm\frac1c$ with one sign, by continuity. So $\psi(x) = t_0 \pm \frac{|x|}{c}$. These are the two halves of the cone with its tip at $(0, t_0)$.
:::

::: solution exr:pcl-shift-series
1. Here $L = \partial_x$, and the series is $\sum_k \frac{t^k}{k!} u_0^{(k)}(x)$. This is the Taylor series of $u_0$ at $x$ with the increment $t$, so the sum is $u_0(x + t)$. It must converge for $|t| < R - |x|$, since $u_0$ is holomorphic in the disc of this radius about $x$. For $|x| < R - \delta$ this includes all $|t| \le \delta$.
2. We have $u_0^{(k)}(x) = k!\,(1 - x)^{-k-1}$, and the series is $\frac{1}{1 - x} \sum_k \big( \frac{t}{1 - x} \big)^k$. It converges if and only if $|t| < |1 - x|$. The sum is $\frac{1}{1 - x - t}$.
3. Here $C = 1$, so $T = \delta/e$, and the true bound is at least $\delta$. The loss comes from Step 2. It uses Cauchy's estimate for one derivative $k$ times, which gives $\frac{k^k}{\delta^k}$, up to $e^k \frac{k!}{\delta^k}$. For $L = \partial_x$ one can use the estimate for the derivative of order $k$ at once: $|u_0^{(k)}(x)| \le \frac{k!}{\delta^k} \sup |u_0|$ (@thm:cif-estimates). Then the series converges for $|t| < \delta$.
:::

::: solution exr:pcl-heat-diverges
1. We have $\frac{1}{x - i} = \frac{x + i}{x^2 + 1}$, with the imaginary part $\frac{1}{1 + x^2}$. The derivative of order $2k$ of $\frac{1}{x - i}$ is $(2k)!\,(x - i)^{-2k-1}$. For real $x$ the derivative of the imaginary part is the imaginary part of the derivative. Since $x - i = \rho e^{-i\theta}$, we get $(2k)!\,\rho^{-2k-1} e^{i(2k+1)\theta}$, and its imaginary part is the claim.
2. Let $s_k = \sin((2k+1)\theta)$ and $c_k = \cos((2k+1)\theta)$. Then $s_{k+1} = s_k \cos 2\theta + c_k \sin 2\theta$. Suppose that $s_k \to 0$. Then $|c_k| \to 1$, and the equation gives $\sin 2\theta = 0$. Since $0 < \theta < \pi$, we have $\theta = \frac{\pi}{2}$. But then $|s_k| = 1$ for all $k$, a contradiction.
3. By part 2 there are an $\varepsilon > 0$ and infinitely many $k$ with $|s_k| \ge \varepsilon$. We have $\frac{(2k)!}{k!} = (k + 1)(k + 2) \cdots (2k) \ge k^k$. So for these $k$ the term of the series has at least the size
$$ \frac{|t|^k}{k!} (2k)!\,\rho^{-2k-1} \varepsilon \ge \frac{\varepsilon}{\rho} \Big( \frac{k |t|}{\rho^2} \Big)^k , $$
which tends to $\infty$ for $t \ne 0$. The terms do not tend to $0$, so the series diverges.
:::

::: solution exr:pcl-ultrahyperbolic
1. The signs are $(+, +, -, -)$, with $n = 4$. The equation is not elliptic, not parabolic since $n_0 = 0$, and not hyperbolic since $n_+ = n_- = 2$. It has none of the three types. The plane $x_1 - y_1 = 0$ has the normal $(1, 0, -1, 0)$ with $\sigma = 1 - 1 = 0$, so it is characteristic. The plane $y_2 = 0$ has $\sigma = -1$, so it is not.
2. The function $u_n = \frac{e^{-\sqrt n}}{n} \sin(n y_1) \sinh(n y_2)$ has $(u_n)_{y_1 y_1} = -n^2 u_n$ and $(u_n)_{y_2 y_2} = n^2 u_n$, and it does not depend on $x$. So it solves the equation. Its data on $y_2 = 0$ are $u = 0$ and $u_{y_2} = e^{-\sqrt n} \sin n y_1$. They are the data of @prop:pcl-hadamard, and the solution has the same size. So the proof there applies word for word.
3. @prop:pcl-cauchy-data holds on $y_2 = 0$. For analytic data @cor:pcl-second-order gives a solution near the plane. Holmgren's theorem gives uniqueness in $C^2$. The chapter does not say for which data that are not analytic there is a solution, or which other data give a well-posed problem.
:::

::: solution exr:pcl-majorants
1. Let $\rho < r < \rho_0$. By Cauchy's estimates each of the three series has coefficients of size at most $K r^{-k} \le K \rho^{-k}$, where $K$ bounds $|a|$, $|b|$ and $|u_0|$ on $|x| = r$. The coefficients of $\frac{M}{1 - x/\rho}$ are $M \rho^{-k}$. Take $M = K$.
2. Let $a = \sum a_i x^i$ and $b = \sum b_i x^i$. The coefficients of $t^j x^k$ on both sides of the equation give
$$ (j + 1)\, c_{j+1, k} = \sum_{i=0}^{k} \big( a_i (k - i + 1)\, c_{j, k-i+1} + b_i\, c_{j, k-i} \big) , $$
and $c_{0k}$ is the coefficient of $u_0$. So the $c_{jk}$ are fixed by induction on $j$. Only sums, products and divisions by $j + 1$ occur, so $c_{jk}$ is a polynomial with nonnegative coefficients. Replace $a$, $b$, $u_0$ by their majorants. The same polynomials give the coefficients $C_{jk}$ of $V$, and so $|c_{jk}| \le C_{jk}$.
3. Since $V_x + V = e^{-x} W_x$, the problem is $\big( 1 - \frac{x}{\rho} \big) W_t = M W_x$ with $W(0, x) = \frac{M e^x}{1 - x/\rho}$. We have $s_t = M$ and $s_x = 1 - \frac{x}{\rho}$, so each function $W = h(s)$ solves the equation. At $t = 0$, $s = x - \frac{x^2}{2\rho}$ gives $1 - \frac{x}{\rho} = \sqrt{1 - 2s/\rho}$ for small $x$, that is $x = X(s) = \rho \big( 1 - \sqrt{1 - 2s/\rho} \big)$. So
$$ V = \frac{M e^{X(s) - x}}{\sqrt{1 - 2s/\rho}} , \qquad s = x - \frac{x^2}{2\rho} + Mt . $$
This is holomorphic in $(t, x)$ as long as $|s| < \frac{\rho}{2}$, so near $(0, 0)$. Its power series there solves the problem for $V$, so by the uniqueness in part 2 it is $\sum C_{jk} t^j x^k$, and it converges absolutely near $(0, 0)$. By part 2 the series of $u$ converges there too. Its sum solves the equation, since the coefficients on both sides agree.
:::

::: solution exr:pcl-hadamard-lectures
1. The real part is $u_y$ and the imaginary part is $u_x$, both of class $C^1$. The Cauchy-Riemann equations are $(u_y)_x = (u_x)_y$ and $(u_y)_y = -(u_x)_x$. The first is the symmetry of second derivatives, and the second is $\Delta u = 0$.
2. The function $h$ extends continuously to $D^+ \cup I$. On $I$ we have $u = 0$, so $u_x = 0$ and $h(x) = g(x)$ is real. By part 2 of @thm:harm-schwarz-reflection $h$ extends to a holomorphic function on the disc $|z| < r$. Its Taylor series at a point of $I$ converges near this point, and for real $x$ its sum is $g(x)$. So $g$ is real analytic on $I$.
3. The function $|x|^3$ is of class $C^2$, but it is not real analytic near $0$: a power series that equals $x^3$ for small $x > 0$ is $x^3$, and this is not $|x|^3$ for $x < 0$. So there is no solution in $D^+$ for any $r > 0$. If $u$ is a solution below the line, then $-u(x, -y)$ is a solution above the line with the same data, so there is none below either. For polynomials $g_n \to g$ the solutions $u_n$ exist on the whole plane. By @prop:pcl-hadamard small changes of $g$ can give large changes of $u$, so the $u_n$ need not converge, and there is no contradiction.
:::

::: solution exr:pcl-mach
Here $a = 1 - M^2$, $b = 0$, $c = 1$, and the eigenvalues are $1 - M^2$ and $1$. The equation is elliptic for $M = 0, \dots, 0.8$ and parabolic for $M = 1$. There it is $u_{yy} = 0$, and the characteristics are the lines $x = \text{const}$. For $M > 1$ it is hyperbolic. The slopes solve $(1 - M^2) y'^2 + 1 = 0$, so $m = \frac{1}{\sqrt{M^2 - 1}}$.

| $M$ | Slope $m$ | Angle in degrees |
| --- | --- | --- |
| $1.2$ | $1.508$ | $56.4$ |
| $1.4$ | $1.021$ | $45.6$ |
| $1.6$ | $0.801$ | $38.7$ |
| $1.8$ | $0.668$ | $33.7$ |
| $2.0$ | $0.577$ | $30.0$ |

The angle $\theta$ has $\sin\theta = \frac1M$, since $\tan\theta = \frac{1}{\sqrt{M^2 - 1}}$. As $M \to 1$ from above, $\theta \to 90$ degrees, and the lines become normal to the flow. As $M \to \infty$, $\theta \to 0$, and the disturbance stays close to the direction of the flow. In exact arithmetic $M = 1$ is one point of the grid; with rounding the tolerance of @alg:pcl-type finds it.
:::

::: solution exr:pcl-lean-heat
`HasDerivAt.exp` contains the chain rule. Each `convert` leaves an equation between two forms of the same number, which `ring` closes.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Real

theorem heat_solution (x t : ℝ) :
    HasDerivAt (fun s => exp (-s) * sin x) (-(exp (-t) * sin x)) t ∧
    HasDerivAt (fun y => exp (-t) * sin y) (exp (-t) * cos x) x ∧
    HasDerivAt (fun y => exp (-t) * cos y) (-(exp (-t) * sin x)) x := by
  refine ⟨?_, (hasDerivAt_sin x).const_mul _, ?_⟩
  · have h : HasDerivAt (fun s : ℝ => exp (-s)) (exp (-t) * -1) t :=
      (hasDerivAt_id t).neg.exp
    convert h.mul_const (sin x) using 1
    ring
  · convert (hasDerivAt_cos x).const_mul (exp (-t)) using 1
    ring
```

The three parts say $u_t = -e^{-t} \sin x$, $u_x = e^{-t} \cos x$ and $(u_x)_x = -e^{-t} \sin x$. So $u_t = u_{xx}$ at each point.
:::
