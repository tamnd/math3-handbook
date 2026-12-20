---
title: Solutions
---

## Check yourself

::: answer chk:nest-heavy-ball
Here $f'(x) = \lambda x$, so $x_{k+1} = (1 + \beta - \alpha \lambda) x_k - \beta x_{k-1}$, and the pair $(x_{k+1}, x_k)$ is $M (x_k, x_{k-1})$ with $M = \begin{pmatrix} 1 + \beta - \alpha \lambda & -\beta \\ 1 & 0 \end{pmatrix}$, the block @eq:nest-block. For $\lambda = 4$, $\alpha = \frac14$ and $\beta = \frac14$ we get $M = \begin{pmatrix} \frac14 & -\frac14 \\ 1 & 0 \end{pmatrix}$, with the characteristic polynomial $z^2 - \frac14 z + \frac14$. Its discriminant $\frac{1}{16} - 1$ is negative, so the eigenvalues are $\frac18 \pm \frac{\sqrt{15}}{8} i$. Their modulus is $\sqrt{\frac{1}{64} + \frac{15}{64}} = \frac12 = \sqrt{\beta}$, so $\rho(M) = \frac12$, and the errors shrink by about the factor $\frac12$ per step. Gradient descent with the step $\frac14 = 1/\lambda$ has the factor $1 - \alpha \lambda = 0$: it reaches $x^* = 0$ in one step. With one eigenvalue a well chosen step is exact, and the momentum only slows the method. The momentum pays when one step must serve a whole interval $[\mu, L]$ of eigenvalues, as in @thm:nest-heavy-ball-quadratic.
:::

::: answer chk:nest-lower-bounds
With $L = 4$ the factor $\frac{L}{4}$ is $1$, so $A_3 = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix}$ and $b = e_1 = (1, 0, 0)$. The formula gives $x^* = (\frac34, \frac12, \frac14)$, and indeed $A_3 x^* = (\frac32 - \frac12, -\frac34 + 1 - \frac14, -\frac12 + \frac12) = (1, 0, 0)$. The value is $f_3^* = -\frac12 b^{\mathsf T} x^* = -\frac38$, and the formula $\frac{L}{8} (\frac{1}{n+1} - 1) = \frac12 (\frac14 - 1)$ gives the same. Also $\lVert x^* \rVert^2 = \frac{9 + 4 + 1}{16} = \frac78$, which is $\frac{n(2n+1)}{6(n+1)} = \frac{21}{24}$ and at most $\frac{n+1}{3} = \frac43$. From $x_0 = 0$ the first gradient is $\nabla f_3(0) = -b = -e_1$, so $x_1$ lies in the span of $e_1$, and only its first entry can be nonzero (@prop:nest-krylov-zeros). On these vectors $f_3(t, 0, 0) = t^2 - t = f_1(t)$, whose least value is $f_1^* = -\frac14$, at $t = \frac12$. So every first-order method has $f_3(x_1) - f_3^* \ge -\frac14 + \frac38 = \frac18$ after one step.
:::

::: answer chk:nest-method
The gradient is $(x, 4y)$. From $y_0 = x_0 = (1, 1)$, $x_1 = (1, 1) - \frac14 (1, 4) = (0.75, 0)$. Since $m_0 = 0$, $y_1 = x_1$ and $x_2 = (0.5625, 0)$. With $t_1 \approx 1.618$ and $t_2 \approx 2.194$ the momentum is $m_1 \approx 0.2818$, so $y_2 \approx 0.5625 - 0.2818 \cdot 0.1875 \approx (0.5097, 0)$ and $x_3 = \frac34 y_2 \approx (0.3823, 0)$. Then $f(x_3) \approx 0.0731$, far below the bound $2 \cdot 4 \cdot 2/16 = 1$. Gradient descent gives $(0.75^3, 0) = (0.4219, 0)$ with $f \approx 0.0890$.
:::

::: answer chk:nest-strong
With $\sqrt{\kappa} = 20$, $\beta = 19/21 \approx 0.905$ and the factor is $1 - 1/20 = 0.95$. The bound needs $k \ge \log(10^6)/(-\log 0.95) \approx 269.3$, so $270$ steps; the cruder estimate $\sqrt{\kappa} \log(10^6)$ gives $277$. Gradient descent with the factor $1 - 1/400$ needs $\log(10^6)/(-\log(1 - 1/400)) \approx 5519.3$, so $5520$ steps, about twenty times more.
:::

::: answer chk:nest-restart
The condition is $K + 1 \ge \sqrt{800} \approx 28.3$, so $K = 28$. Since $2^{-19} > 10^{-6} \ge 2^{-20}$, the proposition needs $20$ cycles, that is, $560$ steps. This guarantee is weaker than the $84$ steps that @alg:nest-agd-strong takes with $\mu$ known, but better than the $653$ steps of gradient descent, and it uses $\mu$ only to choose $K$.
:::

::: answer chk:nest-link-cg
Here $\kappa = 4$, $y(\lambda) = (5 - 2\lambda)/3$ and $\sigma = \frac53$, so $T_2(\sigma) = 2 \cdot \frac{25}{9} - 1 = \frac{41}{9}$ and
$$ c_2(\lambda) = \frac{2(5 - 2\lambda)^2/9 - 1}{41/9} = \frac{41 - 40\lambda + 8\lambda^2}{41} . $$
On $[1, 4]$ it takes the values $\frac{9}{41}$ at $\lambda = 1$, $-\frac{9}{41}$ at $\lambda = \frac52$ and $\frac{9}{41}$ at $\lambda = 4$, so its maximum modulus is $\frac{9}{41} \approx 0.220$. The bound @eq:nest-chebyshev-bound gives $2 (\frac13)^2 = \frac29 \approx 0.222$. Two gradient steps of the step $\frac25$ give $(1 - \frac{2\lambda}{5})^2$, with the maximum $(\frac35)^2 = 0.36$ at both ends. For the steps, write $c_2(\lambda) = (1 - h_0 \lambda)(1 - h_1 \lambda)$. Then $h_0 + h_1 = \frac{40}{41}$ and $h_0 h_1 = \frac{8}{41}$, so $h_{0,1} = (20 \pm 6\sqrt2)/41 \approx 0.695$ and $0.281$. These are the inverses of the roots $\lambda = (5 \pm 3/\sqrt2)/2$ of $c_2$. The step $0.695$ is larger than $2/L = 0.5$. On its own it multiplies the component of $\lambda = 4$ by $\lvert 1 - 4 \cdot 0.695 \rvert \approx 1.78$, and the other step makes up for it.
:::

## Exercises

::: solution exr:nest-t-values
From $t_{k+1} = (1 + \sqrt{1 + 4t_k^2})/2$:
$$ t_1 = 1.6180 , \quad t_2 = 2.1935 , \quad t_3 = 2.7498 , \quad t_4 = 3.2949 , \quad t_5 = 3.8326 . $$
The value $t_1 = (1 + \sqrt5)/2$ is the golden ratio. The momenta $(t_k - 1)/t_{k+1}$ for $k = 0, \dots, 4$ are $0$, $0.2818$, $0.4340$, $0.5311$ and $0.5988$, against $k/(k + 3) = 0$, $0.25$, $0.4$, $0.5$ and $0.5714$. The values $(k + 2)/2$ for $k = 1, \dots, 5$ are $1.5$, $2$, $2.5$, $3$ and $3.5$, a little below the $t_k$, and the difference grows slowly. Since the momentum at $k = 0$ is $0$, we get $y_1 = x_1$. So $x_1$ and $x_2$ are steps of gradient descent with the step $1/L$ from $x_0$ and $x_1$. From $x_3$ on, the momentum acts.
:::

::: solution exr:nest-t-lower
For $t \ge 0$ we have $\sqrt{1 + 4t^2} \ge \sqrt{4t^2} = 2t$, so $t_{k+1} \ge (1 + 2t_k)/2 = t_k + \frac12$. Since $t_0 = 1 = (0 + 2)/2$, induction gives $t_k \ge 1 + k/2 = (k + 2)/2$. By @thm:nest-convex-rate it suffices that $2/(k + 1)^2 \le 10^{-6}$, that is $(k + 1)^2 \ge 2 \cdot 10^6$, or $k + 1 \ge 1414.2$. So $k = 1414$ steps suffice. The bound $L \lVert x_0 - x^* \rVert^2/(2k)$ of gradient descent needs $1/(2k) \le 10^{-6}$, that is $k \ge 500000$ steps, about $350$ times as many.
:::

::: solution exr:nest-heavy-ball-step
Here $\nabla f(x) = 2x$, so the heavy ball is $x_{k+1} = x_k - \frac12 x_k + \frac12 (x_k - x_{k-1}) = x_k - \frac12 x_{k-1}$. From $x_0 = x_{-1} = 1$ it gives
$$ x_1 = 0.5 , \quad x_2 = 0 , \quad x_3 = -0.25 , \quad x_4 = -0.25 , \quad x_5 = -0.125 . $$
Gradient descent with the step $\frac14$ is $x_{k+1} = \frac12 x_k$, with $x_1 = 0.5$, $x_2 = 0.25$, $x_3 = 0.125$. With $\lambda = 2$ the polynomial @eq:nest-char is $z^2 - (1 + \frac12 - \frac12) z + \frac12 = z^2 - z + \frac12$, with the roots $(1 \pm i)/2$ of modulus $1/\sqrt2 \approx 0.707$. Gradient descent has the factor $0.5$, so the momentum hurts: the error of the heavy ball overshoots $0$ and decays more slowly. In one variable $\mu = L = 2$ and $\kappa = 1$. Then @eq:nest-heavy-ball-parameters gives $\beta = 0$ and $\alpha = \frac12$, and one step of gradient descent with the step $\frac12$ reaches $x^* = 0$. Momentum pays only when $\kappa$ is large.
:::

::: solution exr:nest-heavy-ball-roots
The heavy ball is $x_{k+1} = c x_k - \beta x_{k-1}$ with $c = 1 + \beta - \alpha\lambda$, and its characteristic polynomial is $p(z) = z^2 - cz + \beta$. From $x_0 = x_{-1}$ the solution is $x_k = A z_1^k + B z_2^k$ (or $(A + Bk) z_1^k$ for a double root), and $A = 0$ or $B = 0$ would force a root equal to $1$, that is $\alpha\lambda = 0$. So $x_k \to 0$ for every $x_0$ if and only if both roots have modulus less than $1$.

If the roots are complex, their product $\beta$ is $\lvert z \rvert^2$, so $\lvert z \rvert = \sqrt\beta < 1$. If they are real, both lie in $(-1, 1)$ if and only if $p(1) > 0$, $p(-1) > 0$ and the vertex $c/2$ lies in $(-1, 1)$. Here $p(1) = \alpha\lambda$ and $p(-1) = 2(1 + \beta) - \alpha\lambda$. If both are positive, then $\lvert c \rvert < 1 + \beta < 2$, so the vertex condition holds. If $\alpha\lambda \le 0$, then $p(1) \le 0$ and there is a real root at least $1$. If $\alpha\lambda \ge 2(1 + \beta)$, there is a real root at most $-1$. This proves the condition $0 < \alpha\lambda < 2(1 + \beta)$.

The roots are complex when $c^2 < 4\beta$, that is $\lvert 1 + \beta - \alpha\lambda \rvert < 2\sqrt\beta$, or
$$ (1 - \sqrt\beta)^2 < \alpha\lambda < (1 + \sqrt\beta)^2 . $$
Then both have the modulus $\sqrt\beta$. At the two ends the root is double, $\pm\sqrt\beta$, again of modulus $\sqrt\beta$. In the plane of $(\alpha\lambda, \beta)$ the region lies between the two parabolas $\alpha\lambda = (1 \mp \sqrt\beta)^2$, which meet at $(1, 0)$, inside the triangle $0 < \alpha\lambda < 2(1 + \beta)$, $0 \le \beta < 1$ of convergence.
:::

::: solution exr:nest-heavy-ball-optimal
The double root $\sqrt\beta$ at $\lambda = \mu$ means $p(z) = (z - \sqrt\beta)^2$, that is $1 + \beta - \alpha\mu = 2\sqrt\beta$, or $\alpha\mu = (1 - \sqrt\beta)^2$. The double root $-\sqrt\beta$ at $\lambda = L$ gives $1 + \beta - \alpha L = -2\sqrt\beta$, or $\alpha L = (1 + \sqrt\beta)^2$. Divide: $\kappa = \bigl( (1 + \sqrt\beta)/(1 - \sqrt\beta) \bigr)^2$, so $\sqrt\beta = (\sqrt\kappa - 1)/(\sqrt\kappa + 1) = (\sqrt L - \sqrt\mu)/(\sqrt L + \sqrt\mu)$. Then $1 + \sqrt\beta = 2\sqrt L/(\sqrt L + \sqrt\mu)$, and $\alpha = (1 + \sqrt\beta)^2/L = 4/(\sqrt L + \sqrt\mu)^2$. These are @eq:nest-heavy-ball-parameters.

The weights of @eq:nest-chebyshev-step satisfy $\omega_{k+1} = g(\omega_k)$ with $g(\omega) = 1/(1 - \omega/(4\sigma^2))$. The fixed points solve $\omega^2 - 4\sigma^2 \omega + 4\sigma^2 = 0$, so $\omega = 2\sigma(\sigma \mp \sqrt{\sigma^2 - 1})$. The map $g$ is increasing, $\omega_2 = g(2) < 2$, and the sequence decreases to the smaller fixed point
$$ \omega_\infty = \frac{2\sigma}{\sigma + \sqrt{\sigma^2 - 1}} = \frac{2(\kappa + 1)}{\kappa - 1} \cdot \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} = \frac{2(\kappa + 1)}{(\sqrt\kappa + 1)^2} , $$
with $\sigma + \sqrt{\sigma^2 - 1} = (\sqrt\kappa + 1)/(\sqrt\kappa - 1)$ from the proof of @thm:itm-cg-chebyshev. So $\beta_\infty = \omega_\infty - 1 = (\kappa - 2\sqrt\kappa + 1)/(\sqrt\kappa + 1)^2 = \bigl( (\sqrt\kappa - 1)/(\sqrt\kappa + 1) \bigr)^2$. With $\gamma = 2/(\mu + L) = 2/(\mu(\kappa + 1))$, $\alpha_\infty = \omega_\infty \gamma = 4/(\mu(\sqrt\kappa + 1)^2) = 4/(\sqrt L + \sqrt\mu)^2$.
:::

::: solution exr:nest-one-variable
1. Here $\nabla f(y) = y$, so $x_{k+1} = y_k - y_k/L = \theta y_k$ with $\theta = 1 - 1/\kappa$, and $y_k = (1 + \beta) x_k - \beta x_{k-1}$. Hence $x_{k+1} = \theta(1 + \beta) x_k - \theta\beta x_{k-1}$.
2. Write $r = 1 - 1/s$. Then $\theta = (1 - 1/s)(1 + 1/s)$ and $\beta = (1 - 1/s)/(1 + 1/s)$, so $\theta\beta = r^2$ and $\theta(1 + \beta) = (1 - 1/s)(1 + 1/s) \cdot 2/(1 + 1/s) = 2r$. The characteristic polynomial is $z^2 - 2rz + r^2 = (z - r)^2$, with the double root $r$. So $x_k = (A + Bk) r^k$. From $x_0 = 1$ we get $A = 1$, and from $x_1 = \theta x_0 = (1 - 1/s)(1 + 1/s)$ we get $(1 + B) r = r(1 + 1/s)$, so $B = 1/s$ and $x_k = (1 + k/s)(1 - 1/s)^k$.
3. For $\kappa = 100$, $f(x_k) = \frac12 \bigl( (1 + k/10) \, 0.9^k \bigr)^2$. This is $1.10 \cdot 10^{-6}$ at $k = 83$ and $9.08 \cdot 10^{-7}$ at $k = 84$, so the least $k$ is $84$. On @eq:gdes-valley the coordinate $x$ has $\mu = 1$ and the coordinate $y$ has $L = \kappa$. The method acts on each coordinate separately. The step $1/L$ multiplies the coordinate $y$ of $y_k$ by $1 - L/L = 0$, so the coordinate $y$ of every $x_k$ with $k \ge 1$ is $0$. Hence $f(x_k)$ on the valley equals the value of this exercise for $k \ge 1$.
:::

::: solution exr:nest-t-identity
From the definition, $2t_{k+1} - 1 = \sqrt{1 + 4t_k^2}$. Square: $4t_{k+1}^2 - 4t_{k+1} + 1 = 1 + 4t_k^2$, and divide by $4$. Next,
$$ t_{k+1} - t_k = \frac12 + \frac{\sqrt{1 + 4t_k^2} - 2t_k}{2} = \frac12 + \frac{1}{2 \bigl( \sqrt{1 + 4t_k^2} + 2t_k \bigr)} . $$
Since $t_k \ge (k + 2)/2 \to \infty$, the last term tends to $0$, so $t_{k+1} - t_k \to \frac12$. The average of the first $k$ differences tends to the same limit, so $(t_k - t_0)/k \to \frac12$ and $t_k/k \to \frac12$. Finally
$$ k(1 - m_k) = \frac{k}{t_{k+1}} \bigl( t_{k+1} - t_k + 1 \bigr) \to 2 \cdot \frac32 = 3 . $$
Numerically $k(1 - m_k)$ is $2.18$ at $k = 10$, $2.86$ at $k = 100$ and $2.98$ at $k = 1000$. The momentum $k/(k + 3)$ has $k(1 - m_k) = 3k/(k + 3)$, which also tends to $3$. So the two momenta agree to first order in $1/k$, and both tend to $1$.
:::

::: solution exr:nest-worst-smooth
By part 1 of @prop:nest-worst-function, $f_n(x) = \frac12 x^{\mathsf T} A_n x - b^{\mathsf T} x$ with $A_n = \frac{L}{4} T_n$, so its Hessian is the constant matrix $A_n$ and $\nabla f_n(x) = A_n x - b$. The form $x^{\mathsf T} T_n x = x_1^2 + \sum_{i=1}^{n-1} (x_i - x_{i+1})^2 + x_n^2$ is a sum of squares, so it is at least $0$. By $(s - t)^2 \le 2s^2 + 2t^2$ each square $(x_i - x_{i+1})^2$ is at most $2x_i^2 + 2x_{i+1}^2$. Then each $x_i^2$ gets a total coefficient of at most $4$: two from each of the two squares in which it appears, or $2 + 1$ at the ends. So $0 \le x^{\mathsf T} T_n x \le 4 \lVert x \rVert^2$ and $0 \le x^{\mathsf T} A_n x \le L \lVert x \rVert^2$, and the eigenvalues of the symmetric matrix $A_n$ lie in $[0, L]$. The Hessian is positive semidefinite, so $f_n$ is convex. For the gradient, $\lVert \nabla f_n(x) - \nabla f_n(y) \rVert = \lVert A_n (x - y) \rVert \le L \lVert x - y \rVert$, because the norm of a symmetric matrix is the largest modulus of its eigenvalues. So $f_n$ is L-smooth (@def:cvxf-l-smooth).
:::

::: solution exr:nest-chebyshev-steps
The polynomial $q(\lambda) = \prod_{j=1}^k (1 - \lambda/\lambda_j)$ has degree $k$, the roots $\lambda_1, \dots, \lambda_k$ and the value $1$ at $0$. The polynomial $c_k$ has the same roots and the same value at $0$, so $c_k / q$ is a constant, equal to $1$. By @eq:nest-poly a gradient step with the step $t$ multiplies the error by $I - tA$, and these matrices commute, so the order does not matter in exact arithmetic.

For $\mu = 1$, $L = 100$ and $k = 8$ the roots are $\lambda_j = 50.5 - 49.5\cos\bigl( (2j - 1)\pi/16 \bigr)$:
$$ 1.951 , \quad 9.342 , \quad 23.00 , \quad 40.84 , \quad 60.16 , \quad 78.00 , \quad 91.66 , \quad 99.05 . $$
The largest step is $1/1.951 \approx 0.513$, about $51$ times $1/L$ and $26$ times the bound $2/L$ of gradient descent. It multiplies the component of $\lambda = 100$ by $\lvert 1 - 100/1.951 \rvert \approx 50.3$. The other steps bring the product back to $1/T_8(\sigma) = 0.386$.

In floating point each step adds a rounding error, and the later steps multiply it by their factors. If the large steps come first, the intermediate errors grow. In the order of increasing $\lambda_j$, the largest value of the partial products on $[1, 100]$ is $50.3$, $488$, $1630$ and $2360$ after one to four steps. For large $k$ these numbers grow fast, and the rounding errors that they multiply can exceed the final error. Orders that mix large and small steps keep the partial products small. The three-term recurrence of the Chebyshev iteration avoids the problem, since it never forms the factors.
:::

::: solution exr:nest-heavy-ball-proof
Let $Q$ be orthogonal with $Q^{\mathsf T} A Q = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Conjugation by $\operatorname{diag}(Q, Q)$ and a permutation that puts the coordinates $i$ and $n + i$ next to each other make $T$ block diagonal, with the blocks $M(\lambda_i)$ of @eq:nest-block. So the eigenvalues of $T$ are the roots of @eq:nest-char for $\lambda = \lambda_1, \dots, \lambda_n$.

Write $s = \sqrt{L} + \sqrt{\mu}$ and $d = \sqrt{L} - \sqrt{\mu}$, so $\alpha = 4/s^2$ and $\beta = d^2/s^2$. Since $s^2 + d^2 = 2(L + \mu)$, the middle coefficient is $c(\lambda) = 1 + \beta - \alpha \lambda = (2(L + \mu) - 4\lambda)/s^2$. At $\lambda = \mu$ it is $2(L - \mu)/s^2 = 2d/s = 2\sqrt{\beta}$, and at $\lambda = L$ it is $-2\sqrt{\beta}$. The function $c$ is linear, so $\lvert c(\lambda) \rvert \le 2\sqrt{\beta}$ on $[\mu, L]$, and the discriminant $c(\lambda)^2 - 4\beta$ is at most zero. If it is zero, the polynomial has the double root $c(\lambda)/2 = \pm\sqrt{\beta}$. If it is negative, the roots are $\frac12 \big( c(\lambda) \pm i \sqrt{4\beta - c(\lambda)^2} \big)$, with the squared modulus $\frac14 \big( c(\lambda)^2 + 4\beta - c(\lambda)^2 \big) = \beta$. So every eigenvalue of $T$ has the modulus $\sqrt{\beta}$, and $\rho(T) = d/s = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ after division of $d$ and $s$ by $\sqrt{\mu}$.

For the bound, let $\varepsilon > 0$. By Gelfand's formula (@thm:man-gelfand), $\lVert T^k \rVert^{1/k} \to \rho(T)$, so there is $K$ with $\lVert T^k \rVert \le (\rho(T) + \varepsilon)^k$ for $k \ge K$. Let $C$ be the largest of $1$ and the numbers $\lVert T^k \rVert / (\rho(T) + \varepsilon)^k$ for $k < K$. Then $\lVert T^k \rVert \le C (\rho(T) + \varepsilon)^k$ for all $k$. Since $(e_k, e_{k-1}) = T^k (e_0, e_0)$ and $\lVert (e_0, e_0) \rVert = \sqrt{2} \lVert e_0 \rVert$, we get $\lVert e_k \rVert \le \sqrt{2} \, C (\rho(T) + \varepsilon)^k \lVert e_0 \rVert$. Put $C_\varepsilon = \sqrt{2} \, C$. The constant depends only on $T$, that is on $A$, $\alpha$ and $\beta$, and not on $x_0$.

To see that the $\varepsilon$ is needed, let $A v = L v$ with $\lVert v \rVert = 1$ and $e_0 = v$. Then $e_k = a_k v$ with $a_{k+1} = c(L) a_k - \beta a_{k-1}$, where $c(L) = -2r$, $\beta = r^2$ and $r = \sqrt\beta$. The characteristic polynomial $(z + r)^2$ has the double root $-r$, so $a_k = (A' + B'k)(-r)^k$. From $a_0 = 1$ we get $A' = 1$, and from $a_{-1} = 1$ we get $(1 - B')/(-r) = 1$, so $B' = 1 + r$. Hence
$$ a_k = \bigl( 1 + (1 + r) k \bigr) (-r)^k . $$
For $\kappa = 100$ this is $(1 + 20k/11)(-9/11)^k$, the polynomial of @sec:nest-link-c1. The ratio $\lVert e_k \rVert / (r^k \lVert e_0 \rVert) = 1 + (1 + r)k$ is unbounded, so no bound $C \rho(T)^k$ holds.
:::

::: solution exr:nest-lower-convex-proof
Let $m = 2k + 1$, let $P : \mathbb{R}^n \to \mathbb{R}^m$ keep the first $m$ coordinates, and put $f(x) = f_m(P(x - x_0))$. Its Hessian is $A_m$ in the upper left corner and zero elsewhere, so $f$ is convex and L-smooth by part 2 of @prop:nest-worst-function. Its least value is $f^* = f_m^*$, reached at $x^* = x_0 + (x^*_1, \dots, x^*_m, 0, \dots, 0)$, where $x^*_i = 1 - i/(m+1)$ is the minimizer of $f_m$ from part 3.

1. The zeros. The gradient of $f$ at $x_0 + z$ is $\nabla f_m(Pz)$ followed by $n - m$ zeros. The shifted points $y_j - x_0$ and $x_k - x_0$ lie in the span of these gradients, so the proof of @prop:nest-krylov-zeros applies to them word for word. Hence $x_k - x_0$ is zero in the coordinates $k + 1, \dots, n$.
2. The value at $x_k$. Let $u = P(x_k - x_0)$. By step 1 and $k < m$, the entries of $u$ past the coordinate $k$ are zero. Part 5 of @prop:nest-worst-function gives $f(x_k) = f_m(u) \ge f_k^* = \frac{L}{8} \big( \frac{1}{k+1} - 1 \big)$.
3. The comparison. By part 3, $f^* = f_m^* = \frac{L}{8} \big( \frac{1}{2k+2} - 1 \big)$, so $f(x_k) - f^* \ge \frac{L}{8} \big( \frac{1}{k+1} - \frac{1}{2(k+1)} \big) = \frac{L}{16 (k+1)}$. By part 4, $\lVert x_0 - x^* \rVert^2 = \sum_{i=1}^m (x^*_i)^2 \le \frac{m+1}{3} = \frac{2(k+1)}{3}$. So $\frac{3L \lVert x_0 - x^* \rVert^2}{32 (k+1)^2} \le \frac{3L}{32 (k+1)^2} \cdot \frac{2(k+1)}{3} = \frac{L}{16 (k+1)} \le f(x_k) - f^*$, which is @eq:nest-lower-convex.
:::

::: solution exr:nest-convex-rate-proof
First, the steps of the proof of @prop:nest-lyapunov in full.

Step 1. Let $g = \nabla f(y)$ and $y^+ = y - g/L$. The sufficient decrease @eq:cvxf-sufficient-decrease gives $f(y^+) \le f(y) - \frac{1}{2L} \lVert g \rVert^2$, and @eq:cvxf-first-order gives $f(x) \ge f(y) + \langle g, x - y \rangle$. Subtract: $f(x) - f(y^+) \ge \langle g, x - y \rangle + \frac{1}{2L} \lVert g \rVert^2$. Since $g = -L(y^+ - y)$, $\langle g, x - y \rangle = L \langle y^+ - y, y - x \rangle$ and $\frac{1}{2L} \lVert g \rVert^2 = \frac L2 \lVert y^+ - y \rVert^2$. This is @eq:nest-basic.

Step 2. With $y = y_k$ and $y^+ = x_{k+1}$, @eq:nest-basic against $x_k$ and against $x^*$ reads
$$ v_k - v_{k+1} \ge \frac L2 \lVert d \rVert^2 + L \langle d, y_k - x_k \rangle , \qquad -v_{k+1} \ge \frac L2 \lVert d \rVert^2 + L \langle d, y_k - x^* \rangle . $$
The first times $s - 1 \ge 0$ plus the second is the inequality of step 2.

Step 3. After the multiplication by $s$ the right side is $\frac L2 (s^2 \lVert d \rVert^2 + 2s \langle d, b \rangle) = \frac L2 (\lVert a \rVert^2 + 2 \langle a, b \rangle) = \frac L2 (\lVert a + b \rVert^2 - \lVert b \rVert^2)$. The update of $y$ in @eq:nest-agd with $k - 1$ in place of $k$ gives $t_k y_k = t_k x_k + (t_{k-1} - 1)(x_k - x_{k-1})$. So
$$ b = t_k x_k + (t_{k-1} - 1)(x_k - x_{k-1}) - (t_k - 1) x_k - x^* = t_{k-1} x_k - (t_{k-1} - 1) x_{k-1} - x^* = u_k , $$
and $a + b = s x_{k+1} - s y_k + s y_k - (s - 1) x_k - x^* = u_{k+1}$.

The bound on $E_1$. Since $t_0 = 1$, $u_1 = x_1 - x^*$ and $E_1 = \frac2L v_1 + \lVert x_1 - x^* \rVert^2$. @eq:nest-basic with $y = y_0 = x_0$ and $x = x^*$ gives
$$ -v_1 \ge \frac L2 \lVert x_1 - x_0 \rVert^2 + L \langle x_1 - x_0, x_0 - x^* \rangle = \frac L2 \bigl( \lVert x_1 - x^* \rVert^2 - \lVert x_0 - x^* \rVert^2 \bigr) . $$
Multiply by $2/L$ and rearrange: $E_1 \le \lVert x_0 - x^* \rVert^2$.

Now the general sequence. Repeat the proof with the new sequence. Step 1 does not use the sequence. Step 2 uses only $s = t_k \ge 1$, so that the weight $s - 1$ is not negative. In step 3 the left side after the multiplication by $s$ is $s(s - 1) v_k - s^2 v_{k+1}$. Now $s(s - 1) = t_k^2 - t_k \le t_{k-1}^2$ and $v_k \ge 0$, so
$$ t_{k-1}^2 v_k - t_k^2 v_{k+1} \ge s(s - 1) v_k - s^2 v_{k+1} \ge \frac L2 \bigl( \lVert u_{k+1} \rVert^2 - \lVert u_k \rVert^2 \bigr) . $$
The names of $a + b$ and $b$ use only the update of $y_k$ in @eq:nest-agd, which has the same form. So $E_{k+1} \le E_k$, and since $t_0 = 1$ also $E_1 \le \lVert x_0 - x^* \rVert^2$. Then $\frac2L t_{k-1}^2 v_k \le E_k \le \lVert x_0 - x^* \rVert^2$ gives $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2/(2 t_{k-1}^2)$.

For $t_k = (k + 2)/2$: $t_0 = 1$, $t_k \ge 1$, and
$$ t_{k+1}^2 - t_{k+1} = \frac{(k + 3)^2}{4} - \frac{k + 3}{2} = \frac{(k + 3)(k + 1)}{4} = \frac{(k + 2)^2 - 1}{4} \le t_k^2 . $$
The momentum is $(t_k - 1)/t_{k+1} = (k/2)/((k + 3)/2) = k/(k + 3)$. With $t_{k-1} = (k + 1)/2$ the bound is $L \lVert x_0 - x^* \rVert^2 \cdot 4/(2(k + 1)^2) = 2L \lVert x_0 - x^* \rVert^2/(k + 1)^2$, the bound of @thm:nest-convex-rate.
:::

::: solution exr:nest-strong-rate-proof
1. Write $s = \sqrt\kappa = 1/q$, so $\beta = (1 - q)/(1 + q)$ and $z_k = x_k + (s - 1)(x_k - x_{k-1})$. Then $(1 + q) y_k = (1 + q) x_k + (1 - q)(x_k - x_{k-1})$, and $x_k + q z_k = (1 + q) x_k + q(s - 1)(x_k - x_{k-1})$. Since $q(s - 1) = 1 - q$, the two agree. This is the first identity, and it gives $z_k = (s + 1) y_k - s x_k$. For the second, $z_{k+1} = s x_{k+1} - (s - 1) x_k$ and $x_{k+1} = y_k - \nabla f(y_k)/L$, so $z_{k+1} = s y_k - (s/L) \nabla f(y_k) - (s - 1) x_k$. On the other side, $(1 - q) z_k + q y_k = (1 - q)(s + 1) y_k - (1 - q) s x_k + q y_k = s y_k - (s - 1) x_k$, since $(1 - q)(s + 1) = s - q$ and $(1 - q)s = s - 1$. Finally $q/\mu = 1/(\sqrt\kappa \, \mu) = \sqrt\kappa/L = s/L$.
2. Expand: $\lVert (1 - q) a + q b \rVert^2 = (1 - q)^2 \lVert a \rVert^2 + 2q(1 - q) \langle a, b \rangle + q^2 \lVert b \rVert^2$. Put $2\langle a, b \rangle = \lVert a \rVert^2 + \lVert b \rVert^2 - \lVert a - b \rVert^2$. The coefficient of $\lVert a \rVert^2$ becomes $(1 - q)^2 + q(1 - q) = 1 - q$, that of $\lVert b \rVert^2$ becomes $q(1 - q) + q^2 = q$, and $-q(1 - q) \lVert a - b \rVert^2$ remains.
3. Write $y = y_k$, $z = z_k$ and $g = \nabla f(y)$. By the second identity, $z_{k+1} - x^* = w - \frac{q}{\mu} g$ with $w = (1 - q)(z - x^*) + q (y - x^*) = (y - x^*) + (1 - q)(z - y)$. Since $\frac{q^2}{2\mu} = \frac{1}{2L}$ and by item 2,
$$ \frac{\mu}{2} \lVert z_{k+1} - x^* \rVert^2 = \frac{\mu}{2} \Bigl( (1 - q) \lVert z - x^* \rVert^2 + q \lVert y - x^* \rVert^2 - q (1 - q) \lVert z - y \rVert^2 \Bigr) - q \langle g, w \rangle + \frac{1}{2L} \lVert g \rVert^2 . $$
Strong convexity @eq:cvxf-strong-lower at $y$ toward $x^*$ gives $-q \langle g, y - x^* \rangle \le q (f^* - f(y)) - \frac{q\mu}{2} \lVert y - x^* \rVert^2$. The first identity gives $z - y = (y - x_k)/q$, so convexity at $y$ toward $x_k$ gives $-q (1 - q) \langle g, z - y \rangle = (1 - q) \langle g, x_k - y \rangle \le (1 - q)(f(x_k) - f(y))$. Add these bounds to $f(x_{k+1}) - f^* \le f(y) - f^* - \frac{1}{2L} \lVert g \rVert^2$:
$$ \Phi_{k+1} \le \bigl( 1 - q - (1 - q) \bigr) f(y) - (1 - q) f^* + (1 - q) f(x_k) + (1 - q) \frac{\mu}{2} \lVert z - x^* \rVert^2 - \frac{\mu}{2} q (1 - q) \lVert z - y \rVert^2 . $$
The terms in $\lVert g \rVert^2$ and in $\lVert y - x^* \rVert^2$ cancel, and the coefficient of $f(y)$ is $0$. What remains is $(1 - q) \Phi_k - \frac{\mu}{2} q (1 - q) \lVert z - y \rVert^2 \le (1 - q) \Phi_k$.
4. Strong convexity at $x^*$, where $\nabla f(x^*) = 0$, gives $f(x_0) \ge f^* + \frac{\mu}{2} \lVert x_0 - x^* \rVert^2$. So $\Phi_0 \le 2(f(x_0) - f^*)$, and with $1 - q \le e^{-q}$ the bound is below $\varepsilon$ once $k \ge \sqrt\kappa \log(2(f(x_0) - f^*)/\varepsilon)$. On the valley with $\kappa = 100$ from $(1, 1)$, $f(x_0) - f^* = 50.5$, so $10 \log(1.01 \cdot 10^8) \approx 184.3$, and $185$ steps suffice. The exact $\Phi_0 = 51.5$ gives $178$. The method needs $84$. On this quadratic the error of the slow coordinate is $(1 + k/10) \, 0.9^k$ by @exr:nest-one-variable, so $f$ falls with the factor $0.81 = (1 - q)^2$ per step, up to a polynomial factor. The bound has the factor $1 - q$, which holds for every function of the class.
:::

::: solution exr:nest-nesterov-1983
1. The search starts at $h_{k-1}$ and only halves, so $h_k \le h_{k-1}$. By the descent lemma, $f(y - hg) \le f(y) - h \lVert g \rVert^2 + \frac{L h^2}{2} \lVert g \rVert^2 \le f(y) - \frac h2 \lVert g \rVert^2$ when $h \le 1/L$. So every $h \le 1/L$ is accepted. If $h_{k-1} \le 1/L$, then $h_k = h_{k-1}$. Otherwise the halving reaches a first $h \le 1/L$, which is greater than $1/(2L)$, and it stops there or before. So $h_k \ge \min(h_{k-1}, 1/(2L))$, and by induction $h_k \ge \min(h_{-1}, 1/(2L))$.
2. With $y^+ = y - hg$ the test gives $f(y^+) \le f(y) - \frac{1}{2h} \lVert y^+ - y \rVert^2$, and convexity gives $f(x) \ge f(y) + \langle g, x - y \rangle$ with $g = -(y^+ - y)/h$. So @eq:nest-basic holds with $L$ replaced by $1/h$:
$$ f(x) - f(y^+) \ge \frac{1}{2h} \lVert y^+ - y \rVert^2 + \frac1h \langle y^+ - y, y - x \rangle . $$
Steps 2 and 3 of the proof of @prop:nest-lyapunov, with $h = h_k$ and a multiplication by $2h_k$, give
$$ 2h_k t_{k-1}^2 v_k - 2h_k t_k^2 v_{k+1} \ge \lVert u_{k+1} \rVert^2 - \lVert u_k \rVert^2 . $$
To get $E_{k+1} \le E_k$ we need $2h_k t_{k-1}^2 v_k \le 2h_{k-1} t_{k-1}^2 v_k$, that is $h_k \le h_{k-1}$. This is where the steps must not increase. If $h_k$ were larger than $h_{k-1}$, the weight of $v_k$ in the energy would jump up, and the energy could increase. The first step gives $E_1 = 2h_0 v_1 + \lVert x_1 - x^* \rVert^2 \le \lVert x_0 - x^* \rVert^2$ as before.
3. From $2h_{k-1} t_{k-1}^2 v_k \le \lVert x_0 - x^* \rVert^2$, with $h_{k-1} \ge 1/(2L)$ and $t_{k-1} \ge (k + 1)/2$,
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2 h_{k-1} t_{k-1}^2} \le \frac{4L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} , $$
twice the bound of @thm:nest-convex-rate. Each step tests at least one trial point. Each extra test halves the step, and the steps stay above $1/(2L)$, so the extra tests over the whole run number at most $\log_2(2L h_{-1})$. The method costs one gradient and about one function value per step.
:::

::: solution exr:nest-polyak-1964
1. The method is $(x_{k+1}, x_k) = \Psi(x_k, x_{k-1})$ with $\Psi(x, x') = \bigl( x - \alpha\nabla f(x) + \beta(x - x'), x \bigr)$. Since $f$ is twice continuously differentiable, $\Psi$ is continuously differentiable near $(x^*, x^*)$, it fixes this point, and its derivative there is
$$ T = \begin{pmatrix} (1 + \beta) I - \alpha H & -\beta I \\ I & 0 \end{pmatrix} , \qquad H = \nabla^2 f(x^*) , $$
the matrix @eq:nest-pair of the quadratic with $A = H$.
2. By @thm:nest-heavy-ball-quadratic, $\rho(T) = r$. Let $\varepsilon > 0$ and $\rho' = r + \varepsilon/2$. By Gelfand's formula there is $K$ with $\lVert T^K \rVert \le \rho'^K$. The norm $\lVert w \rVert_* = \sum_{j=0}^{K-1} \lVert T^j w \rVert / \rho'^j$ satisfies $\lVert T w \rVert_* = \rho' \bigl( \lVert w \rVert_* - \lVert w \rVert + \lVert T^K w \rVert/\rho'^K \bigr) \le \rho' \lVert w \rVert_*$. Write $w = (x, x') - (x^*, x^*)$. By the definition of the derivative, $\Psi(x, x') - (x^*, x^*) = T w + o(\lVert w \rVert)$. So there is $\delta > 0$ with $\lVert \Psi(x, x') - (x^*, x^*) \rVert_* \le (r + \varepsilon) \lVert w \rVert_*$ when $\lVert w \rVert_* \le \delta$. This ball is mapped into itself, and the iterates from a start in it satisfy $\lVert w_k \rVert_* \le (r + \varepsilon)^k \lVert w_0 \rVert_*$. Since all norms on $\mathbb{R}^{2n}$ are equivalent, $\lVert x_k - x^* \rVert \le C (r + \varepsilon)^k$.
3. With $\alpha = h^2$ we get $h = 2/(\sqrt L + \sqrt\mu)$, and $1 - \beta = 4\sqrt{L\mu}/(\sqrt L + \sqrt\mu)^2$. So
$$ a = \frac{1 - \beta}{h} = \frac{2\sqrt{L\mu}}{\sqrt L + \sqrt\mu} = 2\sqrt\mu \cdot \frac{\sqrt\kappa}{\sqrt\kappa + 1} . $$
The motion $\ddot x + a\dot x + \mu x = 0$ has the exponents $s = \bigl( -a \pm \sqrt{a^2 - 4\mu} \bigr)/2$. For $a \le 2\sqrt\mu$ their real part is $-a/2$, and for $a > 2\sqrt\mu$ the slower one is greater than $-\sqrt\mu$. So the critical friction $a = 2\sqrt\mu$ gives the fastest decay, $e^{-\sqrt\mu \, t}$. The best parameters use almost this friction, smaller by the factor $\sqrt\kappa/(\sqrt\kappa + 1)$. Per step the decay is about $e^{-\sqrt\mu \, h} \approx 1 - 2/\sqrt\kappa$, the factor $r$.
:::

::: solution exr:nest-counts-kappa
The counts are those of @sec:nest-strong (`TestCountsKappa`):

| $\kappa$ | gradient descent | ratio to $\kappa$ | @alg:nest-agd-strong | ratio to $\sqrt\kappa$ |
| --- | --- | --- | --- | --- |
| $10$ | $63$ | $6.30$ | $23$ | $7.27$ |
| $100$ | $653$ | $6.53$ | $84$ | $8.40$ |
| $1000$ | $6558$ | $6.558$ | $275$ | $8.70$ |
| $10^4$ | $65609$ | $6.561$ | $880$ | $8.80$ |

For both methods the coordinate $y$ is $0$ after one step, as in @exr:nest-one-variable, so the counts follow from the coordinate $x$. Gradient descent gives $f(x_k) = \frac12 (1 - 1/\kappa)^{2k}$, so the count is about $\kappa \log(5 \cdot 10^5)/2 = 6.561\kappa$. Nesterov's method gives $f(x_k) = \frac12 (1 + k/s)^2 (1 - 1/s)^{2k}$ with $s = \sqrt\kappa$. With $k = cs$ and large $s$ this is about $\frac12 (1 + c)^2 e^{-2c}$, and it reaches $10^{-6}$ when $c - \log(1 + c) = 6.561$, that is $c \approx 8.85$. The ratios tend to $6.561$ and $8.85$. The second ratio is larger than the first because of the polynomial factor $(1 + k/s)^2$.
:::

::: solution exr:nest-logistic-restart
We used numpy with `default_rng(0)`: first $A$ ($1000 \times 20$), then $w_0$, then the noise. Then $L = 0.3162$, and the ridge term gives $\mu = 10^{-3}$ and $\kappa \approx 316$. At the minimizer the least eigenvalue of the Hessian is $0.0035$. Fifty Newton steps give $f^* = 0.126439$, with a gradient of norm below $10^{-16}$. Each method ran $3000$ steps from $w = 0$. The step after which $f - f^*$ stays below $\varepsilon$ is:

| $\varepsilon$ | gradient descent | @eq:nest-agd | restart |
| --- | --- | --- | --- |
| $10^{-4}$ | $217$ | $50$ | $26$ |
| $10^{-8}$ | $625$ | $373$ | $62$ |
| $10^{-12}$ | $1037$ | $940$ | $106$ |

At $k = 100$ the gaps are $1.8 \cdot 10^{-3}$, $8.9 \cdot 10^{-6}$ and $3.0 \cdot 10^{-14}$. The plain method reaches $1.65 \cdot 10^{-9}$ at $k = 59$, but then its gap rises to $3.6 \cdot 10^{-5}$ at $k = 72$. Its values rise at $878$ of the $3000$ steps. Its momentum tends to $1$, so near the minimizer, where $f$ is strongly convex, it behaves like a mass with too little friction and oscillates. This makes the count to stay below $\varepsilon$ much larger than the first time below it ($59$ for $10^{-8}$, $327$ for $10^{-12}$). The restart resets $t = 1$ and $y = x$ when $f$ rises. As in @sec:nest-restart, $k$ counts the step at which $f$ rises. It first restarts at the steps $k = 28$, $64$ and $100$, and the gaps $f(x_{k+1}) - f^*$ are $6.2 \cdot 10^{-6}$, $2.5 \cdot 10^{-9}$ and $1.1 \cdot 10^{-12}$: about three digits per $36$ steps. The later restarts happen near the rounding level $10^{-15}$. Gradient descent gains about one digit per $100$ steps. The restart gets a linear rate without knowing $\mu$.
:::

::: solution exr:nest-lean-t-sequence
Let $s = \sqrt{1 + 4t^2}$. Then $s^2 = 1 + 4t^2$ by `Real.sq_sqrt`, since $1 + 4t^2 \ge 0$, and the left side is $(s^2 - 1)/4 = t^2$. `nlinarith` finds this from the hypothesis $s^2 = 1 + 4t^2$.

```lean
import Mathlib

theorem nest_t_sequence (t : ℝ) :
    ((1 + Real.sqrt (1 + 4 * t ^ 2)) / 2) ^ 2
      - (1 + Real.sqrt (1 + 4 * t ^ 2)) / 2 = t ^ 2 := by
  have h := Real.sq_sqrt (show (0 : ℝ) ≤ 1 + 4 * t ^ 2 by positivity)
  nlinarith [h]
```
:::
