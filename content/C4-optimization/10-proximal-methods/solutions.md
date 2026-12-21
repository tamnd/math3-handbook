---
title: Solutions
---

## Check yourself

::: answer chk:prox-subgradient
Here $R = G = \sqrt5$, so $\alpha_k = 1/\sqrt{k}$. From $x_0 = (2, 1)$ with $g_0 = (1, 2)$ we get $x_1 = (1, -1)$ and $f(x_1) = 3$. At $x_1$ the subgradient is $(1, -2)$ and $\alpha_2 = 0.70711$, so $x_2 = (0.29289, 0.41421)$ and $f(x_2) = 1.12132$. At $x_2$ the subgradient is $(1, 2)$ and $\alpha_3 = 0.57735$, so $x_3 = (-0.28446, -0.74049)$ and $f(x_3) = 1.76544$. The values are $4$, $3$, $1.121$ and $1.765$: $f$ goes up at step $3$. The squared distances to $x^* = 0$ are $5$, $2$, $0.2574$ and $0.6292$, so the distance also goes up at step $3$. In @eq:prox-subgradient-one-step, the distance falls for sure when $f(x_{k-1}) - f^* > \alpha_k G^2/2$. At step $1$, $4 > 2.5$, and at step $2$, $3 > 1.768$. At step $3$, $f(x_2) = 1.121$ is below $\alpha_3 G^2/2 = 1.443$, so the inequality allows the increase. The point $x_2$ is already close to $x^*$, and the step is too long for it.
:::

::: answer chk:prox-operator
For $v = -2$ and $\lambda = \frac12$, try a point $p < 0$, where $f(p) = -p$ and $\partial f(p) = \{-1\}$. The condition $(v - p)/\lambda = -1$ gives $p = v + \lambda = -1.5$, which is negative, so $\operatorname{prox}_{\lambda f}(-2) = -1.5$. The test: $(-2 + 1.5)/\frac12 = -1 \in \partial f(-1.5)$. For the 1-norm with $\lambda = 1$, @prop:prox-soft-thresholding gives $S_1(1.5, -0.2, -4) = (0.5, 0, -3)$. For $\frac12 \lVert x \rVert^2$, @eq:prox-quadratic with $A = I$ and $b = 0$ gives $v/(1 + \lambda) = (0.75, -0.1, -2)$. The 1-norm moves each entry by $1$ and sets the small one to $0$; the square divides each entry by $2$.
:::

::: answer chk:prox-moreau
By @eq:prox-soft, $\operatorname{prox}_f(3) = 2$ and $\operatorname{prox}_f(0.5) = 0$. So $M_f(3) = \lvert 2 \rvert + \frac12 (3 - 2)^2 = 2.5$ and $M_f(0.5) = 0 + \frac12 \cdot 0.25 = 0.125$. By @eq:prox-envelope-gradient the derivatives are $3 - 2 = 1$ and $0.5 - 0 = 0.5$, which agrees with @eq:prox-huber. The conjugate of $\lvert x \rvert$ is the indicator of $[-1, 1]$, whose proximal operator is the projection onto $[-1, 1]$. So @eq:prox-moreau-decomposition reads $3 = 2 + 1$ and $0.5 = 0 + 0.5$. In one variable, a map is nonexpansive when its slopes lie in $[-1, 1]$, and firmly nonexpansive when they lie in $[0, 1]$. The map $2x$ has slope $2$ and is neither. The map $-x$ is nonexpansive but not firmly nonexpansive, since its slope is $-1$. The map $\frac12 x$ is firmly nonexpansive.
:::

::: answer chk:prox-gradient
Here $A^{\mathsf T} A = \operatorname{diag}(1, 4)$, so $L = 4$, and $A^{\mathsf T} b = (3, 4)$, so $\lambda_{\max} = 4$. A step of @eq:prox-ista is $x^+ = S_{1/4}\big( x - \frac14 A^{\mathsf T}(Ax - b) \big)$. From $x_0 = 0$ the gradient step gives $(\frac34, 1)$ and $x_1 = (0.5, 0.75)$. From $x_1$, $A^{\mathsf T}(Ax_1 - b) = (-2.5, -1)$, the gradient step gives $(1.125, 1)$, and $x_2 = (0.875, 0.75)$. The problem is separable. The first entry minimizes $\frac12 (x - 3)^2 + \lvert x \rvert$, so it is $2$. The second minimizes $\frac12 (2x - 2)^2 + \lvert x \rvert$, so $4x - 4 + 1 = 0$ and it is $0.75$. In the second entry the gradient step gives $x - (4x - 4)/4 = 1$ from every $x$, so it is exact after one step. In the first, the step gives $x + (3 - x)/4$, and for positive values $x^+ = \frac34 x + \frac12$. So $x^+ - 2 = \frac34 (x - 2)$.
:::

::: answer chk:prox-fista
With $t_0 = 1$, $t_1 = (1 + \sqrt5)/2 \approx 1.618$ and $t_2 = (1 + \sqrt{1 + 4 t_1^2})/2 \approx 2.1935$. The momentum coefficients are $(t_0 - 1)/t_1 = 0$ and $(t_1 - 1)/t_2 \approx 0.2818$. For $A = I$, $L = 1$ and the step from $y$ is $S_\lambda(y - (y - b)) = S_\lambda(b)$, which is the solution $x^*$ by @prop:prox-soft-thresholding. So $x_1 = x^*$ from every $x_0$. Since $y_0 = x_0$ and the first momentum coefficient is $0$, $y_1 = x_1 = x^*$. Every later step gives $x_{k+1} = S_\lambda(b) = x^*$, so $x_{k+1} - x_k = 0$ and $y_{k+1} = x^*$.
:::

::: answer chk:prox-admm
Here $f(x) = \frac12 (x - 3)^2$ and $g(z) = \lvert z \rvert$. The $x$ step minimizes $\frac12 (x - 3)^2 + \frac12 (x - z_k + u_k)^2$, so $x_{k+1} = (3 + z_k - u_k)/2$. The $z$ step is $z_{k+1} = S_1(x_{k+1} + u_k)$, and $u_{k+1} = u_k + x_{k+1} - z_{k+1}$. Step 1: $x_1 = 1.5$, $z_1 = S_1(1.5) = 0.5$ and $u_1 = 1$. Step 2: $x_2 = 1.25$, $z_2 = S_1(2.25) = 1.25$ and $u_2 = 1$. Step 3: $x_3 = 1.625$, $z_3 = 1.625$ and $u_3 = 1$. From step 2 on, $u_k = 1$ and $z_k = x_k$, so $x_{k+1} = 1 + x_k/2$ and $x_{k+1} - 2 = (x_k - 2)/2$: the error halves at each step. The limits are $x = z = 2$ and $y = \rho u = 1$. The solution of $\frac12 (x - 3)^2 + \lvert x \rvert$ is $2$ by @eq:prox-soft, and $1 \in \partial \lvert z \rvert$ at $z = 2$. The condition $-B^{\mathsf T} y \in \partial g(z)$ with $B = -1$ says the same.
:::

## Exercises

::: solution exr:prox-abs-values
By @eq:prox-soft with $\lambda = 1$, the values are $S_1(3) = 2$, $S_1(0.5) = 0$ and $S_1(-2) = -1$. The tests by @eq:prox-characterization: $3 - 2 = 1 \in \partial \lvert x \rvert (2) = \{1\}$; $0.5 - 0 = 0.5 \in \partial \lvert x \rvert (0) = [-1, 1]$; $-2 - (-1) = -1 \in \partial \lvert x \rvert (-1) = \{-1\}$.
:::

::: solution exr:prox-max-subgradient
The two lines cross at $x = 1$, where both are $1$. A number $g$ is a subgradient at $1$ when $f(x) \ge 1 + g(x - 1)$ for all $x$. For $x > 1$, $f(x) = 2x - 1$ and the condition is $2(x - 1) \ge g(x - 1)$, so $g \le 2$. For $x < 1$, $f(x) = x$ and the condition is $x - 1 \ge g(x - 1)$; dividing by $x - 1 < 0$ gives $g \ge 1$. So $\partial f(1) = [1, 2]$. Near $0$ the function is $x$, which is differentiable, so $\partial f(0) = \{1\}$. Near $2$ it is $2x - 1$, so $\partial f(2) = \{2\}$. No subdifferential contains $0$, so $f$ has no minimizer by @prop:cvxf-optimality-subgradient. Indeed $f(x) = x \to -\infty$ as $x \to -\infty$.
:::

::: solution exr:prox-ista-identity
With $A = I$ we get $L = 1$, and the gradient step from $x_0$ is $x_0 - (x_0 - b) = b$. So $x_1 = S_\lambda(b) = (2, 0, -1)$ for every $x_0$. The lasso is $\sum_i \big( \frac12 (x_i - b_i)^2 + \lambda \lvert x_i \rvert \big)$, and its minimizer is $\operatorname{prox}_{\lambda \lVert \cdot \rVert_1}(b) = S_\lambda(b)$ by @prop:prox-soft-thresholding. So one step solves it. In one variable with $b = 3$ and $\lambda = 1$ the solution is $S_1(3) = 2$.
:::

::: solution exr:prox-ball-box
By @prop:prox-indicator-projection the operator is the projection. The box is a product of intervals, and the indicator is the sum of the indicators of the intervals. By @prop:prox-separable the projection acts entry by entry: $p_i = \max(l_i, \min(u_i, v_i))$. For the ball, $p = v$ when $\lVert v \rVert \le r$ and $p = r v / \lVert v \rVert$ otherwise. Test the second case by @eq:prox-characterization. The subdifferential of $\iota_C$ at $p$ with $\lVert p \rVert = r$ contains $t p$ for each $t \ge 0$: for $x \in C$, $\langle t p, x - p \rangle = t (\langle p, x \rangle - r^2) \le 0$ by the Cauchy-Schwarz inequality. Here $(v - p)/\lambda = \frac{1}{\lambda} (\lVert v \rVert / r - 1) p$ with a positive factor, so the condition holds. The function $\lambda \iota_C$ equals $\iota_C$ for every $\lambda > 0$, since $\lambda \cdot 0 = 0$ and $\lambda \cdot \infty = \infty$. So the operator cannot depend on $\lambda$.
:::

::: solution exr:prox-quadratic-forms
1. Here $A = \mu I$ and $b = 0$ in @eq:prox-quadratic, so $\operatorname{prox}_{\lambda f}(v) = v / (1 + \lambda \mu)$.
2. Here $f(x) = \frac12 x^{\mathsf T} A^{\mathsf T} A x - (A^{\mathsf T} b)^{\mathsf T} x + \frac12 \lVert b \rVert^2$. The constant does not change the minimizer, and @eq:prox-quadratic gives $\operatorname{prox}_{\lambda f}(v) = (I + \lambda A^{\mathsf T} A)^{-1} (v + \lambda A^{\mathsf T} b)$. The matrix $I + \lambda A^{\mathsf T} A$ does not depend on $v$. One Cholesky factorization of it gives each later value by two triangular solves, which cost $O(n^2)$ in place of $O(n^3)$. ADMM for the lasso uses this.
3. By @eq:prox-characterization, $p$ is the value when $v - p \in \lambda (\partial \lvert p \rvert + \mu p)$, that is, $v - (1 + \lambda \mu) p \in \lambda \partial \lvert p \rvert$. Put $q = (1 + \lambda \mu) p$. Since $\partial \lvert p \rvert = \partial \lvert q \rvert$, the condition reads $v - q \in \lambda \partial \lvert q \rvert$, so $q = S_\lambda(v)$ and $p = S_\lambda(v)/(1 + \lambda \mu)$.
:::

::: solution exr:prox-envelope-interval
Let $h(x) = \lvert x \rvert + (x - v)^2/(2\lambda)$, which is strictly convex. For $x > 0$, $h'(x) = 1 + (x - v)/\lambda$ vanishes at $x = v - \lambda$, which is positive when $v > \lambda$, and there $h = v - \lambda + \lambda/2 = v - \lambda/2$. For $x < 0$, in the same way, $x = v + \lambda$ when $v < -\lambda$, with $h = -v - \lambda/2$. If $\lvert v \rvert \le \lambda$, then $h'(x) = 1 + (x - v)/\lambda > 0$ for $x > 0$ and $h'(x) = -1 + (x - v)/\lambda < 0$ for $x < 0$, so the minimizer is $0$ and the minimum is $v^2/(2\lambda)$. This is @eq:prox-huber.

By @prop:prox-indicator-projection the minimizer in @eq:prox-envelope is $P_C(v)$, where $\iota_C = 0$. So $M_{\lambda \iota_C}(v) = \frac{1}{2\lambda} \lvert v - P_C(v) \rvert^2 = \frac{1}{2\lambda} \operatorname{dist}(v, C)^2$. This is $0$ on $[-1, 1]$ and $\frac{1}{2\lambda} (\lvert v \rvert - 1)^2$ outside. By @eq:prox-envelope-gradient the derivative is $(v - P_C(v))/\lambda$, that is, $0$ on $[-1, 1]$ and $(v - \operatorname{sign}(v))/\lambda$ outside. For $\lambda = 1$ and $\lvert v \rvert \le 1$, @eq:prox-huber gives $\frac12 v^2 + 0 = \frac12 v^2$. For $\lvert v \rvert > 1$ it gives $\lvert v \rvert - \frac12 + \frac12 (\lvert v \rvert - 1)^2 = \frac12 v^2$. The pair is $f = \lvert \cdot \rvert$ and $f^* = \iota_{[-1, 1]}$. @exr:prox-moreau-paper proves the identity $M_f + M_{f^*} = \frac12 \lVert v \rVert^2$ in general.
:::

::: solution exr:prox-lasso-orthonormal
If $A^{\mathsf T} A = I$, then $\lVert Ax - b \rVert^2 = \lVert x \rVert^2 - 2 \langle x, A^{\mathsf T} b \rangle + \lVert b \rVert^2 = \lVert x - A^{\mathsf T} b \rVert^2 + \lVert b \rVert^2 - \lVert A^{\mathsf T} b \rVert^2$. So the lasso has the minimizer $\operatorname{prox}_{\lambda \lVert \cdot \rVert_1}(A^{\mathsf T} b) = S_\lambda(A^{\mathsf T} b)$. Its entry $j$ is nonzero exactly when $\lvert a_j^{\mathsf T} b \rvert > \lambda$. So $x = 0$ exactly when $\lambda \ge \max_j \lvert a_j^{\mathsf T} b \rvert = \lambda_{\max}$, and as $\lambda$ decreases, entry $j$ enters at $\lambda = \lvert a_j^{\mathsf T} b \rvert$, the largest first. In @fig:prox-lasso-path the first entry is $x_6$, the index where $\lvert a_j^{\mathsf T} b \rvert = \lambda_{\max} = 0.3463747$. In general, the condition of optimality $A^{\mathsf T}(b - Ax) \in \lambda \partial \lVert x \rVert_1$ (@prop:cvxf-optimality-subgradient) allows $x_j \ne 0$ only when $\lvert a_j^{\mathsf T} (b - Ax) \rvert = \lambda$. For a small $x$ the left side is close to $\lvert a_j^{\mathsf T} b \rvert$, which is below $\lambda$ for every other $j$ when $\lambda$ is close to $\lambda_{\max}$. The later entries come in a different order from the numbers $\lvert a_j^{\mathsf T} b \rvert$, since $Ax$ changes the correlations.

For a general $A$: the function $\frac12 \lVert Ax - b \rVert^2$ is differentiable and $\lambda \lVert x \rVert_1$ is finite, so by @prop:cvxf-subdifferential-rules and @prop:cvxf-optimality-subgradient a point $x$ solves the lasso exactly when $A^{\mathsf T}(b - Ax) \in \lambda \partial \lVert x \rVert_1$. At $x = 0$ the subdifferential $\partial \lVert 0 \rVert_1$ is the box $[-1, 1]^n$. So $0$ is a solution exactly when every entry of $A^{\mathsf T} b$ lies in $[-\lambda, \lambda]$, that is, when $\lVert A^{\mathsf T} b \rVert_\infty \le \lambda$.
:::

::: solution exr:prox-interval-firm
Let $P(x) = \max(a, \min(b, x))$. The maps $x \mapsto \min(b, x)$ and $x \mapsto \max(a, x)$ are nondecreasing, and each changes by at most $\lvert x - y \rvert$ between $x$ and $y$. So for $x > y$ the composition satisfies $0 \le P(x) - P(y) \le x - y$. Multiply by $P(x) - P(y) \ge 0$: $(P(x) - P(y))^2 \le (P(x) - P(y))(x - y)$, which is @eq:prox-firmly. The case $x < y$ follows by symmetry. By @eq:prox-firmly-sum the map $I - P$ is firmly nonexpansive too. Its slopes are $1$ outside $[a, b]$ and $0$ inside, and both lie in $[0, 1]$.
:::

::: solution exr:prox-l1-decomposition
By @def:cvxf-conjugate, $f^*(y) = \sup_x \sum_i (y_i x_i - \lvert x_i \rvert)$. If $\lvert y_i \rvert \le 1$ for all $i$, each term is at most $0$, and $x = 0$ gives $0$, so $f^*(y) = 0$. If $\lvert y_i \rvert > 1$, take $x_i = t \operatorname{sign}(y_i)$ and the other entries $0$: the value $t (\lvert y_i \rvert - 1)$ tends to $\infty$. So $f^*$ is the indicator of the box $\lVert y \rVert_\infty \le 1$, whose proximal operator is the projection by @prop:prox-indicator-projection. Entry by entry, @eq:prox-moreau-decomposition reads $v_i = S_1(v_i) + \max(-1, \min(1, v_i))$: for $v_i > 1$ it is $(v_i - 1) + 1$, for $\lvert v_i \rvert \le 1$ it is $0 + v_i$, and for $v_i < -1$ it is $(v_i + 1) - 1$. Scale: $S_\lambda(v) = \lambda S_1(v/\lambda)$, so $v - S_\lambda(v) = \lambda \big( v/\lambda - S_1(v/\lambda) \big)$, which is $\lambda$ times the projection of $v/\lambda$ onto the unit box, the projection of $v$ onto the box of radius $\lambda$.
:::

::: solution exr:prox-subgradient-rate-proof
Let $x^*$ be a minimizer. The step @eq:prox-subgradient-one-step holds for each $j \ge 1$, with $\lVert g_{j-1} \rVert \le G$:
$$ \lVert x_j - x^* \rVert^2 \le \lVert x_{j-1} - x^* \rVert^2 - 2 \alpha_j \big( f(x_{j-1}) - f^* \big) + \alpha_j^2 G^2 . $$
Add these for $j = 1, \dots, k$. The distances telescope:
$$ \lVert x_k - x^* \rVert^2 \le \lVert x_0 - x^* \rVert^2 - 2 \sum_{j=1}^k \alpha_j \big( f(x_{j-1}) - f^* \big) + G^2 \sum_{j=1}^k \alpha_j^2 . $$
The left side is at least $0$ and $\lVert x_0 - x^* \rVert^2 \le R^2$, so $2 \sum_j \alpha_j (f(x_{j-1}) - f^*) \le R^2 + G^2 \sum_j \alpha_j^2$. Each $f(x_{j-1}) - f^*$ with $1 \le j \le k$ is at least $m_k = \min_{0 \le i \le k} f(x_i) - f^*$, and the $\alpha_j$ are positive, so $2 m_k \sum_j \alpha_j \le R^2 + G^2 \sum_j \alpha_j^2$. Divide by $2 \sum_j \alpha_j$ to get @eq:prox-subgradient-rate.

For the fixed step $\alpha_j = R/(G\sqrt{k})$, the numerator is $R^2 + G^2 k R^2/(G^2 k) = 2R^2$ and the denominator is $2k R/(G \sqrt{k}) = 2R\sqrt{k}/G$. The quotient is $RG/\sqrt{k}$. For $\alpha_j = R/(G\sqrt{j})$, the numerator is $R^2 (1 + \sum_{j=1}^k 1/j)$. Since $1/j \le \int_{j-1}^j dt/t$ for $j \ge 2$, $\sum_{j=1}^k 1/j \le 1 + \ln k$, and the numerator is at most $R^2 (2 + \ln k)$. Each $1/\sqrt{j}$ is at least $1/\sqrt{k}$, so $\sum_{j=1}^k 1/\sqrt{j} \ge \sqrt{k}$ and the denominator is at least $2 R \sqrt{k}/G$. The quotient is at most $RG (2 + \ln k)/(2\sqrt{k})$.
:::

::: solution exr:prox-firmly-nonexpansive-proof
Let $x, y \in \mathbb{R}^n$, $p = \operatorname{prox}_{\lambda f}(x)$ and $q = \operatorname{prox}_{\lambda f}(y)$. Both points lie in $\operatorname{dom} f$, since they minimize functions with finite values somewhere. By @prop:prox-characterization, $(x - p)/\lambda \in \partial f(p)$ and $(y - q)/\lambda \in \partial f(q)$. The subgradient inequality of @def:cvxf-subgradient gives
$$ f(q) \ge f(p) + \frac{1}{\lambda} \langle x - p, q - p \rangle , \qquad f(p) \ge f(q) + \frac{1}{\lambda} \langle y - q, p - q \rangle . $$
The values $f(p)$ and $f(q)$ are finite. Add the two inequalities and multiply by $\lambda > 0$:
$$ 0 \ge \langle x - p, q - p \rangle + \langle y - q, p - q \rangle = - \langle (x - y) - (p - q), p - q \rangle . $$
So $\langle x - y, p - q \rangle \ge \lVert p - q \rVert^2$, which is @eq:prox-firmly. By the Cauchy-Schwarz inequality, $\lVert p - q \rVert^2 \le \lVert x - y \rVert \lVert p - q \rVert$, and $\lVert p - q \rVert \le \lVert x - y \rVert$ after division by $\lVert p - q \rVert$ when $p \ne q$.
:::

::: solution exr:prox-moreau-smooth-proof
By @prop:prox-well-defined the minimum in @eq:prox-envelope exists for each $v$, so $M = M_{\lambda f}$ has finite values. Write $T = \operatorname{prox}_{\lambda f}$.

*Convexity.* The function $\phi(x, v) = f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ is convex in $(x, v)$: $f(x)$ is convex, and $\lVert x - v \rVert^2$ is a convex function of a linear map of $(x, v)$. By @prop:cvxf-partial-min its minimum over $x$, which is $M$, is convex.

*The gradient.* Let $v, w \in \mathbb{R}^n$, $p = T(v)$, $q = T(w)$, $g = (v - p)/\lambda$ and $h = (w - q)/\lambda$. The point $p$ is a candidate in the definition of $M(w)$, so
$$ M(w) \le f(p) + \frac{1}{2\lambda} \lVert (p - v) + (v - w) \rVert^2 = M(v) + \langle g, w - v \rangle + \frac{1}{2\lambda} \lVert w - v \rVert^2 . $$
In the same way, with $v$ and $w$ exchanged, $M(v) \le M(w) + \langle h, v - w \rangle + \frac{1}{2\lambda} \lVert w - v \rVert^2$. So
$$ M(w) \ge M(v) + \langle g, w - v \rangle + \langle h - g, w - v \rangle - \frac{1}{2\lambda} \lVert w - v \rVert^2 . $$
By @thm:prox-firmly-nonexpansive and @eq:prox-firmly-sum, the map $I - T$ is firmly nonexpansive, so $\langle (w - q) - (v - p), w - v \rangle \ge 0$, that is, $\langle h - g, w - v \rangle \ge 0$. Together,
$$ \big\lvert M(w) - M(v) - \langle g, w - v \rangle \big\rvert \le \frac{1}{2\lambda} \lVert w - v \rVert^2 . $$
The right side divided by $\lVert w - v \rVert$ tends to $0$ as $w \to v$. So $M$ is differentiable at $v$ with $\nabla M(v) = g$, which is @eq:prox-envelope-gradient.

*The constant.* $\lVert \nabla M(v) - \nabla M(w) \rVert = \frac{1}{\lambda} \lVert (v - T v) - (w - T w) \rVert \le \frac{1}{\lambda} \lVert v - w \rVert$, since $I - T$ is nonexpansive.

*The minimizers.* $M$ is convex and differentiable, so $v$ minimizes $M$ exactly when $\nabla M(v) = 0$ (@prop:cvxf-optimality-subgradient), that is, when $T v = v$. By @prop:prox-fixed-points this holds exactly when $v$ minimizes $f$. For the values: the choice $x = v$ gives $M(v) \le f(v)$, and $M(v) = f(Tv) + \frac{1}{2\lambda} \lVert Tv - v \rVert^2 \ge f(Tv) \ge \inf f$. So $\inf M = \inf f$. At a minimizer $v$ of $f$, $Tv = v$ and $M(v) = f(v) = f^*$.
:::

::: solution exr:prox-gradient-rate-proof
Write $d_j = x_{j+1} - x_j$. Apply @eq:prox-basic with $y = x_j$, so that $y^+ = x_{j+1}$.

*The values do not increase.* With $x = x_j$, the inner product vanishes and $F(x_j) - F(x_{j+1}) \ge \frac{L}{2} \lVert d_j \rVert^2 \ge 0$.

*The rate.* With $x = x^*$,
$$ F^* - F(x_{j+1}) \ge \frac{L}{2} \lVert d_j \rVert^2 + L \langle d_j, x_j - x^* \rangle = \frac{L}{2} \big( \lVert x_{j+1} - x^* \rVert^2 - \lVert x_j - x^* \rVert^2 \big) , $$
since $\lVert d_j + (x_j - x^*) \rVert^2 = \lVert d_j \rVert^2 + 2 \langle d_j, x_j - x^* \rangle + \lVert x_j - x^* \rVert^2$. So $F(x_{j+1}) - F^* \le \frac{L}{2} ( \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 )$. Add over $j = 0, \dots, k - 1$. The right sides telescope to at most $\frac{L}{2} \lVert x_0 - x^* \rVert^2$. On the left, each $F(x_j) - F^*$ with $1 \le j \le k$ is at least $F(x_k) - F^*$, since the values do not increase. So $k (F(x_k) - F^*) \le \frac{L}{2} \lVert x_0 - x^* \rVert^2$, which is @eq:prox-gradient-rate.

*Strong convexity.* Now @eq:prox-basic holds with the extra term $\frac{\mu}{2} \lVert x - y \rVert^2$ on the right. With $x = x^*$ and $y = x_j$,
$$ F^* - F(x_{j+1}) \ge \frac{L}{2} \big( \lVert x_{j+1} - x^* \rVert^2 - \lVert x_j - x^* \rVert^2 \big) + \frac{\mu}{2} \lVert x_j - x^* \rVert^2 . $$
The left side is at most $0$. So $L \lVert x_{j+1} - x^* \rVert^2 \le (L - \mu) \lVert x_j - x^* \rVert^2$, and $k$ such steps give the bound with $(1 - \mu/L)^k$.
:::

::: solution exr:prox-moreau-paper
1. $\iota_K^*(y) = \sup_{x \in K} \langle y, x \rangle$. If $y \in K^\circ$, every term is at most $0$ and $x = 0$ gives $0$. If $\langle y, x \rangle > 0$ for some $x \in K$, the points $t x \in K$ give values that tend to $\infty$. So $\iota_K^* = \iota_{K^\circ}$, and by @prop:prox-indicator-projection, @eq:prox-moreau-decomposition reads $v = P_K(v) + P_{K^\circ}(v)$. Let $p = P_K(v)$ and $q = v - p = P_{K^\circ}(v)$. The obtuse angle condition @eq:cvxs-obtuse at $p$, with the points $0$ and $2p$ of $K$, gives $\langle q, -p \rangle \le 0$ and $\langle q, p \rangle \le 0$. So $\langle p, q \rangle = 0$.
2. Let $p = \operatorname{prox}_f(v)$ and $q = v - p = \operatorname{prox}_{f^*}(v)$. By @eq:prox-characterization, $q \in \partial f(p)$, so the Fenchel-Young inequality @eq:cvxf-fenchel-young holds with equality: $f(p) + f^*(q) = \langle p, q \rangle$. Then $M_f(v) + M_{f^*}(v) = f(p) + \frac12 \lVert q \rVert^2 + f^*(q) + \frac12 \lVert p \rVert^2 = \frac12 \lVert p + q \rVert^2 = \frac12 \lVert v \rVert^2$. The step $f^*(q) + \frac12 \lVert v - q \rVert^2 = M_{f^*}(v)$ uses that $q = \operatorname{prox}_{f^*}(v)$.
3. For $K = \{ x : x \ge 0 \}$ the polar cone is $\{ y : y \le 0 \}$. The decomposition is $v = \max(v, 0) + \min(v, 0)$ entry by entry, the positive and the negative part, and the two parts are orthogonal.
:::

::: solution exr:prox-point-paper
1. The step is @eq:prox-gradient with $F = f$, the smooth part $0$ and $L = 1/\lambda_j$, so @eq:prox-basic holds with $L = 1/\lambda_j$. As in @exr:prox-gradient-rate-proof, $x = x_j$ shows that $f(x_{j+1}) \le f(x_j)$, and $x = x^*$ gives $\lambda_j (f(x_{j+1}) - f^*) \le \frac12 (\lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2)$. Add over $j < k$ and use $f(x_k) \le f(x_{j+1})$: $(\sum_{j<k} \lambda_j)(f(x_k) - f^*) \le \frac12 \lVert x_0 - x^* \rVert^2$. So the method converges whenever $\sum_j \lambda_j = \infty$, with any steps, large or small.
2. Let $\hat x_{k+1} = \operatorname{prox}_{\lambda_k f}(x_k)$. The minimizer $x^*$ is a fixed point of the operator (@prop:prox-fixed-points), and the operator is nonexpansive (@thm:prox-firmly-nonexpansive). So $\lVert x_{k+1} - x^* \rVert \le \lVert x_{k+1} - \hat x_{k+1} \rVert + \lVert \hat x_{k+1} - x^* \rVert \le \varepsilon_k + \lVert x_k - x^* \rVert$. By induction $\lVert x_k - x^* \rVert \le \lVert x_0 - x^* \rVert + \sum_j \varepsilon_j$. Rockafellar proved that the iterates also converge.
3. The method of multipliers of Chapter 9. A proximal step on the dual function in the multiplier $y$ is a minimization of the augmented Lagrangian in $x$ followed by the update of $y$ by $\rho$ times the residual. Rockafellar worked this out in a second paper of the same year.
:::

::: solution exr:prox-lasso-counts
For $\lambda = 0.1 \lambda_{\max}$, ISTA needs $602$ steps, ISTA with backtracking $423$ (it ends with the estimate $L = 2$), FISTA $139$ and FISTA with restart $80$ (`TestLassoCounts`). For $0.05 \lambda_{\max}$ the counts of ISTA, FISTA and FISTA with restart are $880$, $155$ and $97$. For $0.2 \lambda_{\max}$ they are $193$, $80$ and $58$. A larger $\lambda$ makes all methods faster here. Near the solution the methods converge linearly at a speed set by the columns of $A$ on the support. In a computation with the same data, the supports have $23$, $25$ and $20$ entries, and the smallest eigenvalue of $A_S^{\mathsf T} A_S$ on the support $S$ is $0.030$, $0.028$ and $0.058$. So the case $0.2$ is the best conditioned. The case $0.05$ is slower than $0.1$ with a similar conditioning, because the iterates need more steps to find the support. FISTA with restart is the fastest in all three cases.
:::

::: solution exr:prox-consensus-rho
Both residuals fall below $10^{-6}$ after $413$, $46$ and $109$ steps for $\rho = 0.1$, $1$ and $10$, and the limit $z$ agrees with the least squares solution of the $50$ stacked equations to $10^{-12}$ (`TestConsensus`). For $\rho = 0.1$ the primal residual is the larger one at every step from step $5$ to the end: the penalty is weak, the copies $x_i$ fit their own data, and they agree slowly. For $\rho = 10$ the dual residual is the larger one at all these steps: the copies agree at once, but $z$ moves slowly toward the fit of the data. The choice $\rho = 1$ keeps the two in balance.
:::

::: solution exr:prox-lean-projicc
`Set.coe_projIcc` writes the projection as $\max(a, \min(b, x))$, and `abs_le` turns the goal into two linear bounds. Split on the order of $x$ and $y$ to remove the absolute value on the right. Then unfold `max` and `min` and let `linarith` close each case.

```lean
import Mathlib

theorem prox_projIcc_nonexpansive (a b : ℝ) (h : a ≤ b) (x y : ℝ) :
    |(Set.projIcc a b h x : ℝ) - Set.projIcc a b h y| ≤ |x - y| := by
  rw [Set.coe_projIcc, Set.coe_projIcc, abs_le]
  rcases le_total x y with hxy | hxy <;>
  [rw [abs_of_nonpos (by linarith)]; rw [abs_of_nonneg (by linarith)]] <;>
  constructor <;> simp only [max_def, min_def] <;> split_ifs <;> linarith
```

Mathlib has this fact as `Set.abs_projIcc_sub_projIcc`, and `LipschitzWith.projIcc` states it as a Lipschitz bound with the constant $1$.
:::
