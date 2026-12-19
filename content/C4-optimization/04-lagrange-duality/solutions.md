---
title: Solutions
---

## Check yourself

::: answer chk:ldual-function
The Lagrange function $x^2 + \lambda (2 - x)$ has its minimum over $x$ at $x = \lambda / 2$, so $q(\lambda) = 2\lambda - \frac14 \lambda^2$. This concave function is largest at $\lambda = 4$, with the value $4$. It equals $p^* = 4$, attained at $x = 2$.
:::

::: answer chk:ldual-weak
By @eq:ldual-running and the formula for $q$, $q(1.8) = (1 + 16.2 - 3.24)/2.8 = 13.96/2.8 \approx 4.9857$. Weak duality gives $q(1.8) \le p^* \le f(2.1) = 5.41$. So $f(2.1)$ is at most $5.41 - 4.9857 \approx 0.424$ above $p^*$. In fact $p^* = 5$, and the true distance is $0.41$.
:::

::: answer chk:ldual-saddle
For each $x$ the supremum of $\sin(x + y)$ over $y$ is $1$, so the right side is $1$. For each $y$ the infimum over $x$ is $-1$, so the left side is $-1$. The inequality $-1 \le 1$ is strict, and $F$ has no saddle point.
:::

::: answer chk:ldual-strong
Only $x = 0$ is feasible, so $p^* = 0$. For $\lambda > 0$ the function $x + \lambda x^2$ has its minimum $-\frac{1}{4\lambda}$ at $x = -\frac{1}{2\lambda}$, and $q(0) = -\infty$. So $d^* = \sup_{\lambda > 0} \big( -\frac{1}{4\lambda} \big) = 0 = p^*$, and there is no gap. No $\lambda$ attains the supremum, so there is no dual optimum. Slater's condition fails, since no $x$ has $x^2 < 0$.
:::

::: answer chk:ldual-sensitivity
The constraint reads $x \ge 1 - u$. For $u \le 1$ the minimum is at $x = 1 - u$, so $p^*(u) = (1 - u)^2$, and for $u \ge 1$ it is $0$ at $x = 0$. At $u = 0$ the KKT condition $2x - \lambda = 0$ at $x = 1$ gives $\lambda^* = 2$, which is $-\frac{d}{du} p^*(0)$. The bound @eq:ldual-sensitivity reads $p^*(u) \ge 1 - 2u$. At $u = -1$ it says $4 \ge 3$, and at $u = 2$ it says $0 \ge -3$.
:::

::: answer chk:ldual-fenchel
Take $f(x) = \frac12 x^2$ and $g(z) = \lvert z - 1 \rvert$. Then $f^*(y) = \frac12 y^2$, and $g^*(w) = \sup_z ( wz - \lvert z - 1 \rvert ) = w$ for $\lvert w \rvert \le 1$ and $+\infty$ otherwise. The dual is "maximize $y - \frac12 y^2$ subject to $\lvert y \rvert \le 1$", with $y^* = 1$ and $d^* = \frac12$. The primal function decreases for $x < 1$ and increases for $x > 1$, so $x^* = 1$ and $p^* = \frac12$. The conditions @eq:ldual-fenchel-kkt hold: $1 \in \partial f(1)$ and $-1 \in \partial g(1) = [-1, 1]$.
:::

::: answer chk:ldual-applications
With $y_1 = -1$ and $y_2 = 1$, the equation $\sum_k \lambda_k y_k = 0$ gives $\lambda_1 = \lambda_2 = c$, and $\sum_k \lambda_k y_k a_k = 2c$. The dual objective is $2c - 2c^2$, largest at $c = \frac12$. So $w^* = 1$, and $\beta^* = y_2 - w^* a_2 = -1$. The hyperplane is the point $1$, the strip is $[0, 2]$, and its width is $2 / \lvert w^* \rvert = 2$. Both values are $\frac12$.
:::

## Exercises

::: solution exr:ldual-one-constraint
For $\lambda = 0$ the infimum of $x$ is $-\infty$. For $\lambda > 0$ the function $x + \lambda (x^2 - 1)$ has its minimum at $x = -\frac{1}{2\lambda}$, so $q(\lambda) = -\frac{1}{4\lambda} - \lambda$. Its derivative $\frac{1}{4\lambda^2} - 1$ is zero at $\lambda = \frac12$, and $d^* = q(\frac12) = -1$. The minimizer is $x = -1$, so $p^* = -1 = d^*$.
:::

::: solution exr:ldual-weak-disc
For $\lambda > 0$ the minimum of $x + y + \lambda (x^2 + y^2 - 2)$ is at $x = y = -\frac{1}{2\lambda}$, so $q(\lambda) = -\frac{1}{2\lambda} - 2\lambda$. The maximum is at $\lambda^* = \frac12$, with $d^* = -2$. The point $(-1, -1)$ is feasible with $f = -2$, so $-2 = d^* \le p^* \le -2$, and the gap is $0$.
:::

::: solution exr:ldual-lp-inequality
The Lagrange function is $\langle c, x \rangle + \langle \lambda, Ax - b \rangle = \langle c + A^{\mathsf T} \lambda, x \rangle - \langle b, \lambda \rangle$. A linear function of $x$ is bounded below only when it is zero, so $q(\lambda) = -\langle b, \lambda \rangle$ when $A^{\mathsf T} \lambda + c = 0$ and $-\infty$ otherwise. As a minimization, the dual is "minimize $\langle b, \lambda \rangle$ subject to $A^{\mathsf T} \lambda + c = 0$ and $-\lambda \le 0$". Its Lagrange function with the multipliers $\nu$ and $\mu \ge 0$ is $\langle b + A \nu - \mu, \lambda \rangle + \langle c, \nu \rangle$. It is bounded below in $\lambda$ only when $\mu = b + A\nu$, and $\mu \ge 0$ means $A\nu \ge -b$. So the second dual is "maximize $\langle c, \nu \rangle$ subject to $A\nu \ge -b$". With $x = -\nu$ it is "maximize $-\langle c, x \rangle$ subject to $Ax \le b$", the first problem with the sign of the objective changed.
:::

::: solution exr:ldual-least-norm
The gradient of $q(\nu) = -\frac14 \lVert A^{\mathsf T} \nu \rVert^2 - \langle b, \nu \rangle$ is $-\frac12 A A^{\mathsf T} \nu - b$. The matrix $A A^{\mathsf T}$ is invertible since the rows are independent, so the gradient is zero at $\nu^* = -2 (A A^{\mathsf T})^{-1} b$, the maximizer of the concave $q$. The minimizer of the Lagrange function is $x = -\frac12 A^{\mathsf T} \nu^* = A^{\mathsf T} (A A^{\mathsf T})^{-1} b$, and $Ax^* = b$. Finally $d^* = -\langle b, (AA^{\mathsf T})^{-1} b \rangle + 2 \langle b, (AA^{\mathsf T})^{-1} b \rangle = \langle b, (AA^{\mathsf T})^{-1} b \rangle = \lVert x^* \rVert^2$.
:::

::: solution exr:ldual-partition-ones
Expand $(\sum_i x_i)^2 = \sum_i x_i^2 + \sum_{i \ne j} x_i x_j = n + \langle x, Wx \rangle$. For $n = 3$ the sum of three signs is odd, so $p^* = 1 - 3 = -2$. For $n = 4$ the sum can be $0$, so $p^* = -4$. The eigenvalues of $J - I$ are $n - 1$ and $-1$, so the bound is $-n$. The point $\nu = \mathbf 1$ is dual feasible, since $W + I = J$ is positive semidefinite, with the value $-n$. The dual problem does not change when the indices are permuted. So the average of the permuted copies of a dual feasible $\nu$ is again dual feasible, with a value at least as large, by concavity. It has the form $t \mathbf 1$, and $J + (t - 1) I \succeq 0$ needs $t \ge 1$, so its value $-nt$ is at most $-n$. Hence $d^* = -n$. For $n = 3$ the gap is $1$. For $n = 4$ there is no gap. In general the gap is $1$ for odd $n$ and $0$ for even $n$.
:::

::: solution exr:ldual-game
The row minima are $-1$ and $-2$, so $\max_i \min_j A_{ij} = -1$. The column maxima are $3$ and $1$, so $\min_j \max_i A_{ij} = 1$. These differ, so there is no saddle point with pure strategies. If the row player plays the rows with the weights $(s, 1 - s)$, the two columns give $5s - 2$ and $1 - 2s$. These are equal at $s = \frac37$, where both are $\frac17$. If the column player plays $(r, 1 - r)$, the rows give $4r - 1$ and $1 - 3r$, equal at $r = \frac27$ with the value $\frac17$. Each player secures $\frac17$, so this is the value of the game, and the strategies $(\frac37, \frac47)$ and $(\frac27, \frac57)$ are optimal.
:::

::: solution exr:ldual-five-points
Guess the support vectors $(1, 0)$, $(0, 1)$ and $(2, 2)$, the points nearest to the other class. With $\lambda_1 = \lambda_5 = 0$, the equation gives $\lambda_4 = \lambda_2 + \lambda_3$, and $w = (\lambda_2 + 2\lambda_3, \ 2\lambda_2 + \lambda_3)$. The dual objective $2(\lambda_2 + \lambda_3) - \frac12 \lVert w \rVert^2$ has the gradient $(2 - 5\lambda_2 - 4\lambda_3, \ 2 - 4\lambda_2 - 5\lambda_3)$, which is zero at $\lambda_2 = \lambda_3 = \frac29$. So $\lambda = (0, \frac29, \frac29, \frac49, 0)$, $w^* = (\frac23, \frac23)$ and $\beta^* = 1 - \langle w^*, (2, 2) \rangle = -\frac53$. The width is $2 / \lVert w^* \rVert = 3 / \sqrt2 \approx 2.12$. The values $y_k (\langle w^*, a_k \rangle + \beta^*)$ are $\frac53, 1, 1, 1, \frac73$, all at least $1$. So $(w^*, \beta^*)$ is feasible with the value $\frac49$, equal to the dual value, and the guess was right.
:::

::: solution exr:ldual-die
1. The Lagrange function is $\sum_k p_k \log p_k - \langle \theta, \sum_k p_k f_k - m \rangle + \nu (\sum_k p_k - 1)$. Its derivative in $p_k$ is $\log p_k + 1 - \langle \theta, f_k \rangle + \nu$, zero at $p_k = e^{\langle \theta, f_k \rangle - 1 - \nu}$. There the terms in $p_k$ add up to $-p_k$, so the infimum is $\langle \theta, m \rangle - e^{-1-\nu} Z(\theta) - \nu$. Its derivative in $\nu$ is zero at $e^{-1-\nu} Z(\theta) = 1$, that is, at $\nu = \log Z(\theta) - 1$, and the value there is $\langle \theta, m \rangle - \log Z(\theta)$.
2. At $\theta = 0$ the distribution $p_0$ is uniform, with the mean $3.5$, so $\nabla \phi(0) = 0$ and $\theta^* = 0$ by @prop:ldual-max-entropy.
3. With $r = e^{\theta}$, $p_\theta(k) = r^k / \sum_l r^l$, and the mean $4.5$ means $\sum_k (k - 4.5) r^k = 0$. The left side is $-6$ at $r = 1$ and $75$ at $r = 2$. It has only one root for $r > 0$, since $\phi$ is strictly convex in $\theta$. Bisection gives $r \approx 1.4493$.
:::

::: solution exr:ldual-diet-range
For $\varepsilon \le \frac12$ the corner $(1 + \varepsilon, 2 - \varepsilon)$ of the first two demands has $x + 3y = 7 - 2\varepsilon \ge 6$, the cost $7 + \varepsilon$, and the dual point $(1, 1, 0)$ still has the same value. For $\frac12 \le \varepsilon \le 8$ the first and third demands are active: $2x + y = 4 + \varepsilon$ and $x + 3y = 6$ give $((6 + 3\varepsilon)/5, (8 - \varepsilon)/5)$. Here $x + y = (14 + 2\varepsilon)/5 \ge 3$ and $y \ge 0$. The cost is $(34 + 7\varepsilon)/5$, and the dual point $(\frac75, 0, \frac15)$ is feasible with the same value. For $\varepsilon \ge 8$ the point $((4 + \varepsilon)/2, 0)$ is optimal with the cost $6 + \frac32 \varepsilon$ and the dual point $(\frac32, 0, 0)$. The price of $N_1$ rises from $1$ to $\frac75$ to $\frac32$, so the cost is a convex function of $\varepsilon$, as @prop:ldual-value-convex says.
:::

::: solution exr:ldual-lasso-scalar
For $x > 0$ the derivative is $x - b + \tau$, and for $x < 0$ it is $x - b - \tau$. So $x^* = b - \tau$ if $b > \tau$, $x^* = b + \tau$ if $b < -\tau$, and $x^* = 0$ if $\lvert b \rvert \le \tau$. The dual maximizes $by - \frac12 y^2$ over $\lvert y \rvert \le \tau$, so $y^*$ is $b$ cut to $[-\tau, \tau]$. In the three cases $y^* = \tau$, $-\tau$ and $b$, and each time $y^* = b - x^*$.
:::

::: solution exr:ldual-svm-compute
The program returns the multipliers $1.0204$, $0.8242$ and $0.1962$ at the indices of the three support vectors, and $0$ elsewhere, with $w$ and $\beta$ as stated to $10^{-9}$. After a point with $\lambda_k = 0$ is removed, the old $(w^*, \beta^*)$ and the remaining multipliers still satisfy the KKT conditions of the smaller problem. So by @prop:ldual-kkt-gap the answer is the same, and the program finds it again.
:::

::: solution exr:ldual-partition-compute
Trying all $4096$ points gives $p^* = -142$, and the smallest eigenvalue of $W$ is about $-12.923$, so the bound is about $-155.07$. If $\nu$ is dual feasible, then $\lambda_{\min}(W + \operatorname{diag} \nu) \ge 0$, so the expression with $\mu = \nu$ is at least $-\sum_i \nu_i$. Conversely, for any $\mu$ the point $\nu = \mu - \lambda_{\min}(W + \operatorname{diag} \mu) \mathbf 1$ is feasible with $-\sum_i \nu_i$ equal to the expression. So both maxima are $d^*$. The function $\mu \mapsto \lambda_{\min}(W + \operatorname{diag} \mu)$ is concave, a minimum of the linear functions $\langle v, (W + \operatorname{diag} \mu) v \rangle$ over unit vectors, and at $\mu$ the vector $(v_i^2)_i$ of an eigenvector $v$ is a supergradient. Steps of the length $1/k$ reach about $-143.17$, so the gap is at most $1.2$, much less than the $13$ of the eigenvalue bound.
:::

::: solution exr:ldual-lean-weak
```lean
import Mathlib

theorem weak_duality (f g : ℝ → ℝ) (lam x : ℝ) (hlam : 0 ≤ lam) (hx : g x ≤ 0)
    (hb : BddBelow (Set.range fun y => f y + lam * g y)) :
    ⨅ y, (f y + lam * g y) ≤ f x :=
  calc ⨅ y, (f y + lam * g y) ≤ f x + lam * g x := ciInf_le hb x
    _ ≤ f x := by linarith [mul_nonpos_of_nonneg_of_nonpos hlam hx]
```

The first step is the infimum below one value. The second is $\lambda g(x) \le 0$, the step of @thm:ldual-weak.
:::

::: solution exr:ldual-saddle-proof
Since $h_j(x^*) = 0$ and $g_i(x^*) \le 0$,
$$ f(x^*) = q(\lambda^*, \nu^*) \le \mathcal{L}(x^*, \lambda^*, \nu^*) = f(x^*) + \sum_i \lambda^*_i g_i(x^*) \le f(x^*) . $$
So $\sum_i \lambda^*_i g_i(x^*) = 0$, and since each term is at most $0$, each is $0$. Then $\mathcal{L}(x^*, \lambda^*, \nu^*) = f(x^*)$. For $\lambda \ge 0$ and any $\nu$, $\mathcal{L}(x^*, \lambda, \nu) = f(x^*) + \sum_i \lambda_i g_i(x^*) \le f(x^*)$, the first inequality of @eq:ldual-saddle. For $x \in D$, $\mathcal{L}(x, \lambda^*, \nu^*) \ge q(\lambda^*, \nu^*) = f(x^*)$, the second.
:::

::: solution exr:ldual-sensitivity-proof
Let $G(u, v) = p^*(u, v) - p^* + \langle \lambda^*, u \rangle + \langle \nu^*, v \rangle$. By @eq:ldual-sensitivity $G \ge 0$, and $G(0, 0) = 0$. So $(0, 0)$ is a minimizer of $G$. If $p^*$ is differentiable at $(0, 0)$, so is $G$, and its gradient there is zero by the rule of Fermat. The partial derivatives of $G$ are $\frac{\partial p^*}{\partial u_i} + \lambda^*_i$ and $\frac{\partial p^*}{\partial v_j} + \nu^*_j$.
:::

::: solution exr:ldual-subgradient-dual
One direction is @thm:ldual-sensitivity. For the other, let the inequality hold. A larger $u_i$ allows more points, so $p^*(t e_i, 0) \le p^*$ for $t > 0$, and $p^* - t \lambda_i \le p^*$ gives $\lambda_i \ge 0$. For $x \in D$, put $u = g(x)$ and $v = h(x)$. Then $x$ satisfies the constraints with $(u, v)$, so $f(x) \ge p^*(u, v) \ge p^* - \langle \lambda, g(x) \rangle - \langle \nu, h(x) \rangle$. So $\mathcal{L}(x, \lambda, \nu) \ge p^*$ for all $x \in D$, and $q(\lambda, \nu) \ge p^*$. With weak duality, $q(\lambda, \nu) = p^*$.
:::

::: solution exr:ldual-von-neumann
1. The set $K = \{ Ax + u : x \in \Delta_n , \ u \ge 0 \}$ is convex, and it is closed as the sum of a compact set and a closed cone. If $0 \in K$, then $Ax = -u \le 0$ for some $x \in \Delta_n$. If not, @thm:cvxs-separation gives a vector $y$ with $\langle y, z \rangle > 0$ for all $z \in K$. Since $u \ge 0$ can be as large as we like, $y \ge 0$, and $y \ne 0$, so we may scale $y$ into $\Delta_m$. With $x = e_j$ and $u = 0$, $\langle y, A e_j \rangle > 0$. Both cases cannot happen together: $y \ge 0$ and $Ax \le 0$ give $\langle y, Ax \rangle \le 0$, while the second case gives $\langle y, Ax \rangle = \sum_j x_j \langle y, A e_j \rangle > 0$.
2. For $x \in \Delta_n$ and $y \in \Delta_m$, $\langle y, (A - tJ) x \rangle = \langle y, Ax \rangle - t$. If some $x \in \Delta_n$ had $(A - tJ) x \le 0$, then $\max_y \langle y, Ax \rangle \le t < v$, which contradicts the definition of $v$. So part 1 gives $y \in \Delta_m$ with $\langle y, Ax \rangle > t$ for all $x \in \Delta_n$, and the left side of the theorem is greater than $t$. This holds for every $t < v$, so the left side is at least $v$, and the minimax inequality @prop:ldual-minimax-inequality gives the other direction.
:::

::: solution exr:ldual-cortes-vapnik
1. $\langle a, a \rangle = 2$ gives $K = 9$. Two different points of the four have $\langle a, b \rangle = 0$ or $-2$, and both give $K = 1$.
2. The kernel dual maximizes $\sum_k \lambda_k - \frac12 \sum_{k, l} \lambda_k \lambda_l y_k y_l K(a_k, a_l)$ subject to $\lambda \ge 0$ and $\sum_k \lambda_k y_k = 0$. Its gradient in $\lambda_k$ is $1 - y_k \sum_l \lambda_l y_l K(a_k, a_l)$. At $\lambda_l = c$ for all $l$, the sum is $c y_k (9 - 1) = 8c y_k$, since $\sum_l y_l = 0$. So the gradient is $1 - 8c$, zero at $c = \frac18$. The point is feasible, and it is optimal since the objective is concave and the gradient is zero.
3. Expand $(1 + \langle a_k, a \rangle)^2 = 1 + 2\langle a_k, a \rangle + \langle a_k, a \rangle^2$. The sums $\sum_k y_k$ and $\sum_k y_k a_k$ are $0$, and $\sum_k y_k \langle a_k, a \rangle^2 = 2(a_1 + a_2)^2 - 2(a_1 - a_2)^2 = 8 a_1 a_2$. So the sum is $\frac18 \cdot 8 a_1 a_2 = a_1 a_2$. Each point is a support vector, and $\beta = y_k - a_{k1} a_{k2} = 0$. The classifier $\operatorname{sign}(a_1 a_2)$ labels all four points correctly.
:::
