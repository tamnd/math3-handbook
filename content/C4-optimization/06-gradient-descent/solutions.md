---
title: Solutions
---

## Check yourself

::: answer chk:gdes-descent
The gradient is $\nabla f(x, y) = (2x, 4y)$, so $\nabla f(1, 1) = (2, 4)$ and $\langle (2, 4), (1, -1) \rangle = -2 < 0$. So $d$ is a descent direction. The Hessian is $\operatorname{diag}(2, 4)$, so $L = 4$. By @prop:gdes-one-step, $f$ falls for $0 < t < 2/L = \frac12$, and the best guarantee is at $t = 1/L = \frac14$, with the decrease at least $\lVert \nabla f \rVert^2 / (2L) = 20/8 = 2.5$. Indeed the step goes from $(1, 1)$ to $(1, 1) - \frac14 (2, 4) = (\frac12, 0)$, and $f$ falls from $3$ to $\frac14$, by $2.75$.
:::

::: answer chk:gdes-convex
The theorem gives $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2 / (2k) = 2 \cdot 9 / (2k) = 9/k$. This is at most $10^{-2}$ for $k \ge 900$. By @prop:gdes-monotone-distance the distances $\lVert x_k - x^* \rVert$ never grow, so all iterates lie in the closed ball with center $x^*$ and radius $3$. For any other minimizer the same argument holds with its own distance as the radius.
:::

::: answer chk:gdes-strong
The Hessian is $\begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix}$ at every point, with the eigenvalues $2$ and $6$. So $\mu = 2$, $L = 6$ and $\kappa = 3$. By @prop:gdes-optimal-step the best fixed step is $2/(\mu + L) = \frac14$, and the distance shrinks by the factor $(\kappa - 1)/(\kappa + 1) = \frac12$ in each step. Since $2^{-20} < 10^{-6} < 2^{-19}$, twenty steps reduce the distance by the factor $10^{-6}$. Part 3 of @cor:gdes-iteration-count gives the bound $2 \log 10^6 \approx 27.6$, so $28$ steps, a little more.
:::

::: answer chk:gdes-least-squares
The singular values of $A$ are $2$ and $\frac12$, so $L = 4$, $\mu = \frac14$ and $\kappa = 16$, the square of $\kappa(A) = 4$. The minimizer is $A^{-1} b = (1, 2)$. With $t = \frac14$ the filter factors are $1 - (1 - \frac14 \cdot 4)^k = 1$ for $k \ge 1$ and $1 - (1 - \frac14 \cdot \frac14)^k = 1 - (\frac{15}{16})^k$. So $x_k = \big( 1, \, 2 (1 - (\frac{15}{16})^k) \big)$ for $k \ge 1$: the first coordinate is exact after one step. The second is at least $1$ when $(\frac{15}{16})^k \le \frac12$, that is, $k \ge \log 2 / \log \frac{16}{15} \approx 10.7$, so after $11$ steps.
:::

::: answer chk:gdes-line-search
Here $g = f'(1) = 2$ and $\lVert g \rVert^2 = 4$. The trial $t = 1$ gives $f(1 - 2) = 1$, which is more than $1 - \frac12 \cdot 1 \cdot 4 = -1$, so it is rejected. The trial $t = \frac12$ gives $f(0) = 0 \le 1 - \frac12 \cdot \frac12 \cdot 4 = 0$, so it is accepted, and $x_1 = 0$, the minimizer. With $L = 2$ the bound is $\min(t_0, 2\beta(1 - c)/L) = \min(1, \frac14) = \frac14$, and the accepted step $\frac12$ is above it. The step $\frac12$ is also the largest step $2(1 - c)/L$ that part 1 of the proposition guarantees.
:::

::: answer chk:gdes-projected
The function increases on $C$, since its minimizer $-1$ lies outside $C$, so the minimizer on $C$ is $x^* = 0$, with $f'(0) = 1 \ne 0$. The condition @eq:kkt-variational holds: $f'(0) (y - 0) \ge 0$ for all $y \ge 0$. At $x = 0$, $P_C(0 - 1) = 0$, so $G_1(0) = 0$ although $f'(0) = 1$. At $x = 2$, $f'(2) = 3$ and $P_C(2 - 3) = 0$, so $G_1(2) = 2 < 3 = f'(2)$. The projected step goes from $2$ to $x^*$ in one step, and $\lvert G_1(x) \rvert \le \lvert f'(x) \rvert$ in both cases.
:::

::: answer chk:gdes-practice
Here $\mu = 1$ and $L = 100$. By @eq:gdes-stop-bounds the test guarantees $f(x_k) - f^* \le \frac12 (10^{-3})^2 = 5 \cdot 10^{-7}$ and $\lVert x_k - x^* \rVert \le 10^{-3}$. The Hessian is $\mathrm{diag}(1, 100)$, so the Jacobi scaling is $D = \mathrm{diag}(1, \frac{1}{10})$, and $DAD = I$. With $x = Dz$, that is $z = (x, 10y)$, the scaled function is $h(z) = \frac12 (z_1^2 + z_2^2)$, with $\kappa = 1$. Gradient descent with $t = 1$ maps every $z$ to $z - z = 0$, so it reaches the minimum in one step. In the variable $x$ this is @eq:gdes-scaled: $x - DD^{\mathsf T} \nabla f(x) = (x - x, \, y - 100y/100) = 0$.
:::

::: answer chk:gdes-link-c1
Write $A = 0.1 I + 0.9 \, \mathbf{1} \mathbf{1}^{\mathsf T}$. The vector $\mathbf{1}$ is an eigenvector with the eigenvalue $0.1 + 0.9 \cdot 3 = 2.8$, and every vector orthogonal to $\mathbf{1}$ is an eigenvector with the eigenvalue $0.1$. All eigenvalues are positive, so $A$ is positive definite. The diagonal of $A$ is $I$, so $\mathrm{diag}(A)^{-1} A = A$, with the eigenvalues $2.8$, $0.1$ and $0.1$. The largest is above $2$, so the iteration matrix $I - A$ of the Jacobi iteration has the eigenvalue $-1.8$. The iteration diverges from every start whose error has a nonzero component along $\mathbf{1}$. In the words of this chapter, the step $t = 1$ is longer than $2/L = 2/2.8$. The Gauss-Seidel iteration converges for every start, by @prop:itm-gauss-seidel-spd, since $A$ is symmetric positive definite.
:::

## Exercises

::: solution exr:gdes-one-step
The gradient is $\nabla f = (2x, 8y)$, which is $(2, 8)$ at $(1, 1)$. The step gives $(1 - 0.2, \, 1 - 0.8) = (0.8, 0.2)$, and $f$ falls from $5$ to $0.64 + 0.16 = 0.8$. The Hessian is $\mathrm{diag}(2, 8)$, so $L = 8$. The bound of @prop:gdes-one-step is $5 - 0.1 \, (1 - 0.4) \cdot 68 = 0.92$, and indeed $0.8 \le 0.92$. With $g = (2, 8)$ and the Hessian $H$, exact line search takes $t = g^{\mathsf T} g / g^{\mathsf T} H g = 68/520 = 17/130 \approx 0.131$. It reaches $f = 5 - 68^2/(2 \cdot 520) = 36/65 \approx 0.554$.
:::

::: solution exr:gdes-largest-step
The gradient is $(x, 10y)$, so $x_k = (1 - t)^k x_0$ and $y_k = (1 - 10t)^k y_0$. Both tend to $0$ for every start if and only if $\lvert 1 - t \rvert < 1$ and $\lvert 1 - 10t \rvert < 1$, that is, $0 < t < 0.2 = 2/L$. For $t = 0.2$ the first coordinate tends to $0$, but $y_k = (-1)^k y_0$ jumps between $y_0$ and $-y_0$, and $f(x_k) \to 5 y_0^2$. From $(10, 1)$ the value tends to $5$, as in @fig:gdes-step-sizes. For a start with $y_0 = 0$ only the factor $1 - t$ matters, and every $t \in (0, 2)$ converges.
:::

::: solution exr:gdes-ls-constant
Here
$$ A^{\mathsf T} A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} , $$
with the trace $3$ and the determinant $1$, so its eigenvalues are $(3 \pm \sqrt5)/2 = \varphi^{\pm 2}$. By @prop:gdes-least-squares-constants, $L = \varphi^2 \approx 2.618$, $\mu = \varphi^{-2} \approx 0.382$ and $\kappa = \varphi^4 \approx 6.854$. The singular values of $A$ are $\varphi$ and $\varphi^{-1}$, so $\kappa(A) = \varphi^2$ and $\kappa = \kappa(A)^2$.
:::

::: solution exr:gdes-quadratic-steps
Since $b = A x^*$, the gradient is $\nabla f(x) = A(x - x^*)$, and $x_{k+1} - x^* = x_k - x^* - tA(x_k - x^*) = (I - tA)(x_k - x^*)$. Induction gives the formula. Write $x_0 - x^* = \sum_i c_i v_i$ with an orthonormal basis of eigenvectors $v_i$. Then
$$ x_k - x^* = \sum_{i=1}^n (1 - t\lambda_i)^k c_i v_i . $$
This tends to $0$ for all $c$ if and only if $\lvert 1 - t \lambda_i \rvert < 1$ for all $i$, that is, $0 < t\lambda_i < 2$. Since $0 < \lambda_i \le L$, this means $0 < t < 2/L$. If $t > 2/L$, then $1 - tL < -1$. When $x_0 - x^*$ has a nonzero component $c$ along a unit eigenvector of $L$, the norm $\lVert x_k - x^* \rVert \ge \lvert 1 - tL \rvert^k \lvert c \rvert$ tends to $\infty$.
:::

::: solution exr:gdes-optimal-step
1. Let $t_0 = 2/(\mu + L)$. For $0 < t \le t_0$ we have $t \le 1/\mu$, and $1 - t\mu \ge 1 - tL$ and $1 - t\mu \ge tL - 1$. So $q(t) = 1 - t\mu$, which decreases. For $t \ge t_0$ the same comparisons give $q(t) = tL - 1$, which increases. So $q$ is least at $t_0$, with $q(t_0) = 1 - 2\mu/(\mu + L) = (L - \mu)/(L + \mu) = (\kappa - 1)/(\kappa + 1)$.
2. With the notation of @exr:gdes-quadratic-steps and $q = q(t_0)$, @prop:itm-quadratic gives
$$ f(x_k) - f^* = \frac12 \sum_i \lambda_i c_i^2 (1 - t_0 \lambda_i)^{2k} \le q^{2k} \cdot \frac12 \sum_i \lambda_i c_i^2 = q^{2k} \bigl( f(x_0) - f^* \bigr) . $$
3. For the tolerance $\varepsilon$ the counts are about $\log(1/\varepsilon) / \bigl( -2 \log(1 - 1/\kappa) \bigr)$ and $\log(1/\varepsilon) / \bigl( 2 \log \frac{\kappa + 1}{\kappa - 1} \bigr)$. As $\kappa \to \infty$, $-\log(1 - 1/\kappa) \sim 1/\kappa$ and $\log \frac{\kappa + 1}{\kappa - 1} \sim 2/\kappa$, so the ratio tends to $2$. For $\kappa = 10$ the ratio of the logarithms is $\log(11/9) / \log(10/9) \approx 1.90$, close to $52/28 \approx 1.86$.
:::

::: solution exr:gdes-exact-worst
Here $A = \mathrm{diag}(1, \kappa)$ and $g = \nabla f(\kappa, 1) = (\kappa, \kappa)$. The exact step is
$$ t = \frac{g^{\mathsf T} g}{g^{\mathsf T} A g} = \frac{2\kappa^2}{\kappa^2 + \kappa^3} = \frac{2}{\kappa + 1} . $$
Then $x_1 = \bigl( \kappa - \frac{2\kappa}{\kappa + 1}, \, 1 - \frac{2\kappa}{\kappa + 1} \bigr) = \frac{\kappa - 1}{\kappa + 1} (\kappa, -1)$. The map $(x, y) \mapsto (x, -y)$ leaves $f$ unchanged, and $f$ is homogeneous of degree $2$. So the step from $(\kappa, -1)$ is the mirror image of the first step, and $x_k = q^k (\kappa, (-1)^k)$ with $q = (\kappa - 1)/(\kappa + 1)$. Hence $f(x_k) = q^{2k} f(x_0)$, with $f^* = 0$: every step attains the bound of @prop:gdes-exact-line-search. From $(1, 0)$ the gradient is $(1, 0)$, the step is $t = 1$, and $x_1 = 0$. From $(0, 1)$ the gradient is $(0, \kappa)$, the step is $\kappa^2/\kappa^3 = 1/\kappa$, and again $x_1 = 0$. In both cases the gradient is an eigenvector of $A$.
:::

::: solution exr:gdes-box-two-steps
The gradient is $(x - 2, \, 4(y + \frac12))$ and the Hessian is $\mathrm{diag}(1, 4)$, so $L = 4$ and $t = \frac14$. The projection onto the box clips each coordinate to $[0, 1]$.

| $k$ | $x_k$ | $\nabla f(x_k)$ | $x_k - t \nabla f(x_k)$ | $f(x_k)$ |
| --- | --- | --- | --- | --- |
| $0$ | $(0, 1)$ | $(-2, 6)$ | $(0.5, -0.5)$ | $6.5$ |
| $1$ | $(0.5, 0)$ | $(-1.5, 2)$ | $(0.875, -0.5)$ | $1.625$ |
| $2$ | $(0.875, 0)$ | $(-1.125, 2)$ | $(1.15625, -0.5)$ | $1.1328$ |

The third projection gives $x_3 = (1, 0)$, with $f = 1$. At $x^* = (1, 0)$ the gradient is $(-1, 2)$, and $x^* - t \nabla f(x^*) = (1.25, -0.5)$ projects back to $(1, 0)$. So $G_t(x^*) = 0$, and $x^*$ is the minimizer by @exr:gdes-mapping-zero. Minus the gradient there points out of the box at both active sides, as @eq:kkt-variational requires.
:::

::: solution exr:gdes-mapping-zero
1. $G_t(x) = 0$ means $x = P_C(y)$ with $y = x - t \nabla f(x)$. By part 2 of @thm:cvxs-projection, a point $x \in C$ is $P_C(y)$ if and only if $\langle y - x, z - x \rangle \le 0$ for all $z \in C$. Here $y - x = -t \nabla f(x)$ with $t > 0$, so the condition reads $\langle \nabla f(x), z - x \rangle \ge 0$ for all $z \in C$. This is @eq:kkt-variational. By parts 2 and 3 of @thm:kkt-variational, it holds if and only if $x$ minimizes the convex $f$ over $C$. The answer does not depend on $t$.
2. Since $x \in C$, we have $x = P_C(x)$. So $t G_t(x) = P_C(x) - P_C(x - t \nabla f(x))$, and @prop:cvxs-nonexpansive gives $t \lVert G_t(x) \rVert \le \lVert t \nabla f(x) \rVert$.
:::

::: solution exr:gdes-pl-nonconvex
1. $f''(x) = 2 + 6 \cos 2x$ takes values in $[-4, 8]$, and $f''(\pi/2) = -4 < 0$, so $f$ is not convex. Since $\lvert f'' \rvert \le 8$, the mean value theorem shows that $f'$ is $8$-Lipschitz. Put $s = 2x$, so $f'(x) = s + 3 \sin s$. For $0 < s \le \pi$ we have $-3 \sin s \le 0 < s$, and for $s > \pi$ we have $\lvert 3 \sin s \rvert \le 3 < s$. So $f'(x) > 0$ for $x > 0$, and $f'(x) < 0$ for $x < 0$, since $f'$ is odd. The only critical point is $0$, with $f(0) = 0 = f^*$, since $f \ge x^2$.
2. Let $r(x) = f'(x)^2 / (2 f(x))$ for $x \ne 0$. It is continuous and positive by part 1. Near $0$, $f'(x) = 8x + O(x^3)$ and $f(x) = 4x^2 + O(x^4)$, so $r(x) \to 8$. As $\lvert x \rvert \to \infty$, $f'(x) \sim 2x$ and $f(x) \sim x^2$, so $r(x) \to 2$. A continuous positive function on $\mathbb{R} \setminus \{0\}$ with positive limits at $0$ and at $\pm\infty$ has a positive infimum $\mu$, and then @eq:cvxf-pl holds. A computation on a fine grid gives the least value $r \approx 0.1755$ at $x \approx \pm 2.20$, so $\mu = 0.175$ works.
3. The proof of @thm:gdes-strong-rate uses only @eq:cvxf-sufficient-decrease, which needs $L$-smoothness, and @eq:cvxf-pl. Both hold here, so $f(x_{k+1}) - f^* \le f(x_k) - f^* - \frac{1}{16} f'(x_k)^2 \le (1 - \mu/8) \bigl( f(x_k) - f^* \bigr)$. Hence $f(x_k) \le (1 - 0.175/8)^k f(x_0) \approx 0.978^k f(x_0)$, and $\lvert x_k \rvert \le \sqrt{f(x_k)}$ tends to $0$ linearly as well. In practice the run is faster. From $x_0 = 3$ the first steps lower $f$ slowly, from $9.06$ to $7.05$, $6.71$ and $6.39$. Near $0$, $f''(0) = 8 = L$, so the step $1/8$ is close to a Newton step there, and $\lvert x_{10} \rvert < 10^{-17}$.
:::

::: solution exr:gdes-convex-rate-proof
Write $g_j = \nabla f(x_j)$. Since $Lt \le 1$, @prop:gdes-one-step gives $f(x_{j+1}) \le f(x_j) - t(1 - Lt/2) \lVert g_j \rVert^2 \le f(x_j) - \frac{t}{2} \lVert g_j \rVert^2$. In particular the values do not increase. Convexity, @eq:cvxf-first-order with $y = x^*$, gives $f(x_j) \le f^* + \langle g_j, x_j - x^* \rangle$. So
$$ f(x_{j+1}) \le f^* + \langle g_j, x_j - x^* \rangle - \frac{t}{2} \lVert g_j \rVert^2 = f^* + \frac{1}{2t} \bigl( \lVert x_j - x^* \rVert^2 - \lVert x_j - x^* - t g_j \rVert^2 \bigr) , $$
by expanding the square. Since $x_j - t g_j = x_{j+1}$, this is the one-step inequality. Sum it over $j = 0, \dots, k-1$. The right side telescopes:
$$ \sum_{j=1}^{k} \bigl( f(x_j) - f^* \bigr) \le \frac{1}{2t} \bigl( \lVert x_0 - x^* \rVert^2 - \lVert x_k - x^* \rVert^2 \bigr) \le \frac{\lVert x_0 - x^* \rVert^2}{2t} . $$
The values do not increase, so the left side is at least $k \bigl( f(x_k) - f^* \bigr)$. With $t = 1/L$ this is @thm:gdes-convex-rate.
:::

::: solution exr:gdes-strong-rate-proof
Let $t = 2/(\mu + L)$, $x^+ = x - t \nabla f(x)$ and $g = \nabla f(x) - \nabla f(x^*) = \nabla f(x)$. Then
$$ \lVert x^+ - x^* \rVert^2 = \lVert x - x^* \rVert^2 - 2t \langle g, x - x^* \rangle + t^2 \lVert g \rVert^2 . $$
The given inequality with $y = x^*$ bounds the middle term, and
$$ \lVert x^+ - x^* \rVert^2 \le \Bigl( 1 - \frac{2t\mu L}{\mu + L} \Bigr) \lVert x - x^* \rVert^2 + t \Bigl( t - \frac{2}{\mu + L} \Bigr) \lVert g \rVert^2 . $$
The last term is $0$ for our $t$, and $1 - 4\mu L/(\mu + L)^2 = \bigl( (L - \mu)/(L + \mu) \bigr)^2$. So $\lVert x^+ - x^* \rVert \le \frac{\kappa - 1}{\kappa + 1} \lVert x - x^* \rVert$, and induction gives the claim. Only first derivatives were used.
:::

::: solution exr:gdes-backtracking-proof
Write $g_j = \nabla f(x_j)$. By @thm:gdes-backtracking each accepted step has $t_j \ge t_{\min}$, and the Armijo condition with $c = \frac12$ gives $f(x_{j+1}) \le f(x_j) - \frac{t_j}{2} \lVert g_j \rVert^2$. So the values do not increase. As in @exr:gdes-convex-rate-proof, convexity gives
$$ f(x_{j+1}) - f^* \le \frac{1}{2 t_j} D_j , \qquad D_j = \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 . $$
This step uses the Armijo condition, not $t_j \le 1/L$. The left side is at least $0$, so $D_j \ge 0$. Then $t_j \ge t_{\min}$ gives $\frac{1}{2t_j} D_j \le \frac{1}{2 t_{\min}} D_j$. Now the factor in front of $D_j$ is the same for all $j$, and the sum of the $D_j$ telescopes to $\lVert x_0 - x^* \rVert^2 - \lVert x_k - x^* \rVert^2$. As before, $k \bigl( f(x_k) - f^* \bigr) \le \lVert x_0 - x^* \rVert^2 / (2 t_{\min})$.
:::

::: solution exr:gdes-projected-rate-proof
1. Write $g = \nabla f(x)$ and $y = x - tg$, so $x^+ = P_C(y) = x - tG$. Three inequalities hold. The descent lemma @eq:cvxf-descent gives $f(x^+) \le f(x) + \langle g, x^+ - x \rangle + \frac{L}{2} \lVert x^+ - x \rVert^2$. Strong convexity @eq:cvxf-strong-lower gives $f(x) \le f(z) + \langle g, x - z \rangle - \frac{\mu}{2} \lVert x - z \rVert^2$. Part 2 of @thm:cvxs-projection gives $\langle y - x^+, z - x^+ \rangle \le 0$. Since $y - x^+ = t(G - g)$, the last one says $\langle g, x^+ - z \rangle \le \langle G, x^+ - z \rangle$. Add the first two:
$$ f(x^+) \le f(z) + \langle g, x^+ - z \rangle + \frac{L}{2} \lVert x^+ - x \rVert^2 - \frac{\mu}{2} \lVert x - z \rVert^2 \le f(z) + \langle G, x^+ - z \rangle + \frac{L t^2}{2} \lVert G \rVert^2 - \frac{\mu}{2} \lVert x - z \rVert^2 . $$
Now $\langle G, x^+ - z \rangle = \langle G, x - z \rangle - t \lVert G \rVert^2$ and $L t^2 / 2 = t/2$. This gives the claim. With $\mu = 0$ it is @prop:gdes-gradient-mapping.
2. Take $x = x_k$ and $z = x^*$. Since $f(x_{k+1}) \ge f^*$,
$$ 0 \le \langle G, x_k - x^* \rangle - \frac{t}{2} \lVert G \rVert^2 - \frac{\mu}{2} \lVert x_k - x^* \rVert^2 = \frac{1}{2t} \bigl( \lVert x_k - x^* \rVert^2 - \lVert x_{k+1} - x^* \rVert^2 \bigr) - \frac{\mu}{2} \lVert x_k - x^* \rVert^2 , $$
by the same expansion as in @exr:gdes-convex-rate-proof. Multiply by $2t$: $\lVert x_{k+1} - x^* \rVert^2 \le (1 - \mu t) \lVert x_k - x^* \rVert^2 = (1 - \mu/L) \lVert x_k - x^* \rVert^2$.
:::

::: solution exr:gdes-cauchy
1. The linear part $u - \theta \lVert \nabla u \rVert^2$ is zero for $\theta = u / \lVert \nabla u \rVert^2$. At a point with $\nabla u = 0$ the formula divides by zero, and the method stops. Such a point can have $u > 0$: it is then a critical point of $u$ that solves no equation. For $F(x) = x^2 + 1$ on $\mathbb{R}$, $u = (x^2 + 1)^2$ has $u'(0) = 0$ and $u(0) = 1$. Gradient descent on a sum of squares can stop at a local minimum of $u$ that is not a solution.
2. Here $u = (x^2 - 2)^2$ and $u' = 4x(x^2 - 2)$, so $\theta u' = u/u' = (x^2 - 2)/(4x)$. The step is $x - (x^2 - 2)/(4x)$, and Newton's method for $x^2 - 2 = 0$ takes $x - (x^2 - 2)/(2x)$. The map is $g(x) = 3x/4 + 1/(2x)$, and
$$ g(x) - \sqrt2 = \frac{(x - \sqrt2)(3x - \sqrt2)}{4x} . $$
For $x > 0$, $g(x) \ge 2\sqrt{3/8} = \sqrt{3/2}$ by the inequality of the means. So $x_k \ge \sqrt{3/2}$ for $k \ge 1$. For such $x$ the ratio $(3x - \sqrt2)/(4x) = \frac34 - \sqrt2/(4x)$ lies in $(0.46, 0.75)$. So $\lvert x_{k+1} - \sqrt2 \rvert \le 0.75 \lvert x_k - \sqrt2 \rvert$, the iterates converge to $\sqrt2$, and the ratio tends to $\frac34 - \frac14 = \frac12$.
3. $\nabla u = 2M^{\mathsf T}(Mx - c)$ and $\nabla^2 u = 2 M^{\mathsf T} M$. So $L = 2\sigma_{\max}(M)^2$, $\mu = 2\sigma_{\min}(M)^2$ and $\kappa = \kappa(M)^2$, as in @prop:gdes-least-squares-constants. Exact line search lowers $u$ at least as much as the step $1/L$ along the same ray. So the bound of @thm:gdes-strong-rate holds: $u(x_k) \le (1 - 1/\kappa(M)^2)^k u(x_0)$, since $u^* = 0$. The method is slow when $M$ is ill-conditioned, through the square of $\kappa(M)$.
:::

::: solution exr:gdes-armijo-rule
1. For $t \le 1/L$, @prop:gdes-one-step gives $f(x_k - t g_k) \le f(x_k) - t(1 - Lt/2) \lVert g_k \rVert^2 \le f(x_k) - \frac{t}{2} \lVert g_k \rVert^2$, so the condition holds. The trials halve the step, so the first accepted step is either $t_0$ or larger than half of a step that failed, and a step that fails is larger than $1/L$. So $t_k \ge \min(t_0, 1/(2L))$. Only finitely many halvings bring $t_0$ below $1/L$.
2. With $t_{\min} = \min(t_0, 1/(2L))$, the condition gives $f(x_{k+1}) \le f(x_k) - \frac{t_{\min}}{2} \lVert g_k \rVert^2$. Sum over $k = 0, \dots, N - 1$: $\frac{t_{\min}}{2} \sum_{k<N} \lVert g_k \rVert^2 \le f(x_0) - f(x_N) \le f(x_0) - \inf f$. So the series converges, and $g_k \to 0$. If $x_{k_j} \to \bar x$, then $\nabla f(\bar x) = \lim_j g_{k_j} = 0$, since $\nabla f$ is continuous.
3. The values do not increase, so all $x_k$ lie in the bounded set $\{ f \le f(x_0) \}$. Every subsequence has a further subsequence that converges, and by part 2 its limit is a critical point. For a convex $f$ a critical point is a minimizer, so the limit is $x^*$. A bounded sequence whose convergent subsequences all have the limit $x^*$ converges to $x^*$.
:::

::: solution exr:gdes-step-counts
From $(1, 1)$, $f(x_0) - f^* = (1 + \kappa)/2$. With the step $1/L$ the first step removes $y$, and $f(x_k) = \frac12 (1 - 1/\kappa)^{2k}$. With the step $2/(\mu + L)$ both coordinates are multiplied by $\pm q$ with $q = (\kappa - 1)/(\kappa + 1)$, and $f(x_k) = q^{2k} (1 + \kappa)/2$. The counts for $f < 10^{-6}$, and the bound $\kappa \log \bigl( (f(x_0) - f^*)/\varepsilon \bigr)$ with the natural logarithm:

| $\kappa$ | step $1/L$ | step $2/(\mu + L)$ | bound |
| --- | --- | --- | --- |
| $10$ | $63$ | $39$ | $156$ |
| $100$ | $653$ | $444$ | $1774$ |
| $1000$ | $6558$ | $5008$ | $20\,032$ |

The count $653$ is the one of `TestFixedKappa100`. The bound uses the factor $1 - 1/\kappa$ for $f$, which holds for every strongly convex $L$-smooth function. On a quadratic the step $1/L$ gives the factor $(1 - 1/\kappa)^2$, so it needs about half the steps, and it removes the part $\kappa/2$ of $f(x_0)$ at once. The step $2/(\mu + L)$ gives the factor $q^2 \approx 1 - 4/\kappa$, four times the rate of the bound, but it starts from the full $f(x_0)$.
:::

::: solution exr:gdes-hilbert
The largest and the smallest singular values of $H$ are $1.7519$ and $1.09 \cdot 10^{-13}$. The noise has the relative size $\lVert e \rVert / \lVert H \bar x \rVert = 0.01$. With the filter factors @eq:gdes-filter, the error $\lVert x_k - \bar x \rVert$ is
$$ \begin{gathered} \sqrt{10} \approx 3.16 \ (k = 0) , \quad 1.23 \ (10) , \quad 0.542 \ (100) , \quad 0.339 \ (1000) , \\ 0.321 \ (10^4) , \quad 1.16 \ (10^5) , \quad 4.77 \ (10^6) . \end{gathered} $$
The least error is $0.191$, at $k = 2949$; `TestSemiconvergence` checks the same numbers. The filter factor of $\sigma_i$ is close to $1$ once $k \sigma_i^2 / L \gg 1$, and close to $k \sigma_i^2 / L$ before. As $k$ grows, the iteration first fits the components of $\bar x$ along the large singular values. Later it reaches the small singular values, where the noise is divided by $\sigma_i$. The limit as $k \to \infty$ is the least squares solution $H^{-1} b$, whose error is about $2.9 \cdot 10^{11}$. Stopping near $k = 3000$ is a regularization, with the step count as its parameter.
:::

::: solution exr:gdes-lean-step
Clear the denominators, which are nonzero since $L > 0$, and then compare the polynomials.

```lean
import Mathlib

theorem descent_step (f g L : ℝ) (hL : 0 < L) :
    f - g * (g / L) + L / 2 * (g / L) ^ 2 = f - g ^ 2 / (2 * L) := by
  field_simp
  ring
```
:::
