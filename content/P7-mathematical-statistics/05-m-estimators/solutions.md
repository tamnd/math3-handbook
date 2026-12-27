---
title: Solutions
---

## Check yourself

::: answer chk:mzes-opening
1. The sum falls by $396$, so the mean falls by $6$ to $20.21$. The median stays $27$. The third estimate leaves the value out, so it stays $27.75$.
2. There are $28$ values below $27$, $6$ equal to $27$ and $32$ above. The sum is $32 - 28 = 4$.
3. We have $10.75/\sqrt{66} = 1.32$ and $5.08/\sqrt{64} = 0.64$, rounded to two decimals.
:::

::: answer chk:mzes-definition
1. Take $\psi_\theta(x) = \big( x - \mu, \, (x - \mu)^2 - v \big)$. The zero of the mean over the data is the pair $\big( \bar X, \, \frac1n \sum_i (x_i - \bar X)^2 \big)$.
2. At $\theta = 27$ the six values $27$ have the sign $0$, and the sum of the signs is $32 - 28 = 4$. For $\theta$ a little below $27$ it is $38 - 28 = 10$, and a little above $27$ it is $32 - 34 = -2$. So the sum changes its sign at $27$ and is never $0$ near $27$.
3. The target is the only zero of $\tau - F(\theta)$, the $\tau$-quantile $F^{-1}(\tau)$ of $P$.
:::

::: answer chk:mzes-consistency
1. No. We have $M(\theta) \to 0 = M(0)$ for $\theta \to \infty$, so the supremum over $\lvert \theta \rvert \ge \varepsilon$ is $M(0)$.
2. The compactness of $\Theta$ fails. The other conditions hold.
3. For the criterion $m_\theta = -\lvert x - \theta \rvert$ the mean $P m_\theta = -\frac12 (\lvert \theta \rvert + \lvert 1 - \theta \rvert)$ is largest on the whole interval $\Theta_0 = [0, 1]$. So the theorem says that the distance of the sample median from $[0, 1]$ goes to $0$. The median need not converge to one point.
:::

::: answer chk:mzes-normality
1. Here $V = 2$ and $S = 4 \sigma^2$, so the variance is $4 \sigma^2 / 4 = \sigma^2$. The factor does not change the zeros, and it cancels in $V^{-1} S V^{-\mathsf T}$.
2. In the step $P W = -\frac14 P W^2$. It needs $\int_{\mathcal{X}_0} p_t \, d\mu = 1$. In @pit:mzes-support this integral is $1 - \theta^2$.
3. The variance of the limit law is $2$, so the standard error is $\sqrt{2/200} = 0.1$.
:::

::: answer chk:mzes-misspecified
1. The score is $x - \theta$, so $V = 1$ and $S = 4$. The sandwich is $4$, the right variance of $\sqrt n \, (\bar X - \mu)$.
2. Both would be right in the limit, since then $V = S$.
3. The groups are the independent observations, so $n = 3$. The law of large numbers for $\hat S$ and the central limit theorem need many groups.
:::

::: answer chk:mzes-one-step
1. We have $\tilde V_n = 1$ and $P_n \psi_{\tilde\theta_n} = \bar X - \tilde\theta_n$, so $\hat\theta_n = \bar X$.
2. The first term. After the multiplication by $\sqrt n$ it is $o_P(1)$ times a factor of the order $n^{1/2 - 1/3} = n^{1/6}$, which grows.
3. It needs $1000 / 0.811$, about $1234$ data.
:::

::: answer chk:mzes-least-absolute
1. The uniform density is $1$ at the median $\frac12$, so the variance is $\frac14$. The other density is $\frac12$ at the median $0$, so the variance is $1$.
2. For $0 < \theta_0 < 1$ the function $\lambda$ is $0$ near $s = 0$. So its derivative is $0$ and not negative. For $\theta_0 = 0$ or $1$ the function $\lambda$ jumps at $s = 0$ and has no derivative.
3. Both conditions on the $z_i$ fail. The means $\frac1n \sum_{i \le n} 4^i$ go to $\infty$, and so does $2^n / \sqrt n$.
:::

::: answer chk:mzes-robustness
1. For the even $n$. For odd $n$ it is $\frac{n + 1}{2n} > \frac12$.
2. Here $g = \lfloor 6.6 \rfloor = 6$. The trimmed mean can bear $6$ wrong values and not $7$.
3. If one more value becomes $0$, then more than half of the data are equal. So the median and the MAD are $0$, and a division by this scale is impossible.
:::

::: answer chk:mzes-huber
1. For $\varepsilon \to 0$ we have $k \to \infty$, and $\psi_k(y) = y$ on a set that grows to the whole line. At each point $\psi_k / k \to 0$. The estimator becomes the mean. For $\varepsilon \to 1$ we have $k \to 0$ and $\psi_k / k \to \operatorname{sgn}$. The estimator becomes the median.
2. Because $F_0 = (1 - \varepsilon) \Phi + \varepsilon G$, and the part $\varepsilon G$ cannot be negative.
3. Since $G([-k, k]) = 0$, the price of $\psi_k$ is the largest one, $1.490$. For the mean the variance is $0.9 + 0.1 \cdot 100^2 = 1000.9$.
:::

::: answer chk:mzes-heavy-tails
1. The blocks $(1, 3)$, $(10, 20)$ and $(5, 7)$ have the means $2$, $15$ and $6$. The median is $6$.
2. We need $e^{-K/8} \le 0.01$, so $K \ge 8 \ln 100 = 36.8$. The least such divisor of $1008$ is $42$, with blocks of the size $24$. The bound is $2 \sigma \sqrt{42/1008} = 0.408 \sigma$.
3. In sorted data the values of one block are neighbours. Then the middle block mean is near the median of the law and not near $\mu$. The proof fails because the values in a block no longer have the law of the data.
:::

::: answer chk:mzes-computing
1. All weights are $1$, so it returns the mean.
2. The interval is $(21.40, 33.36)$. Below it are the $8$ values $-44, -2, 16, 16, 19, 20, 21, 21$. Above it are the $8$ values $34, 36, 36, 36, 36, 37, 39, 40$.
3. The proposition compares values of one function $L$, and $L$ depends on the cut. With a new scale in each round $L$ would be another function each time, and its values could grow.
:::

## Exercises

::: solution exr:mzes-three-zeros
The mean is $\frac{30}{5} = 6$, the median is $4$, and the trimmed mean is $\frac{2 + 4 + 5}{3} = 3.67$.

- Mean: all $w_i = 1$ and $\psi(u) = u$.
- Median: all $w_i = 1$ and $\psi(u) = \operatorname{sgn}(u)$. At $\theta = 4$ the sum is $-2 + 0 + 2 = 0$.
- Trimmed mean: $\psi(u) = u$, with $w_i = 0$ for the values $1$ and $18$ and $w_i = 1$ for the others.

Only the weights of the trimmed mean depend on the data, because the order of the data decides which values are cut. If $18$ becomes $180$, the mean becomes $\frac{192}{5} = 38.4$. The median and the trimmed mean do not change.
:::

::: solution exr:mzes-variance-influence
A variable with the law $(1 - t) P + t \delta_x$ has the mean $\mu + t (x - \mu)$. Its variance is the mean square minus the square of the mean. With $\mu = 0$ by a shift this is
$$ (1 - t) \sigma^2 + t x^2 - t^2 x^2 = (1 - t) \sigma^2 + t (1 - t) x^2 . $$
In general $x$ is replaced by $x - \mu$. The derivative at $t = 0$ is
$$ \operatorname{IF}(x) = (x - \mu)^2 - \sigma^2 . $$
It has no bound, so the gross error sensitivity is $\infty$.
:::

::: solution exr:mzes-gamma-shape
If the data are multiplied by a constant $c > 0$, then $\hat\mu_n$ is multiplied by $c$ and $\hat a_n = \hat\mu_n^2 / \hat v_n$ does not change, where $\hat v_n$ is the variance of the sample. So we may take $\mu = a$. The estimators $\hat\mu_n$ and $\hat a_n$ are consistent by the law of large numbers, and $\psi$ is a polynomial, so the classical conditions hold.

The derivatives of $\psi$ in $\mu$ and $a$ are the rows $(-1, 0)$ and $\big( -2a(x - \mu) - 2\mu, \, (x - \mu)^2 \big)$. At $\mu = a$ the variance is $a$, so
$$ V = \begin{pmatrix} 1 & 0 \\ 2a & -a \end{pmatrix} , \qquad V^{-1} = \begin{pmatrix} 1 & 0 \\ 2 & -\frac1a \end{pmatrix} . $$
The second entry of $V^{-1} \psi$ is, with $u = x - a$,
$$ 2u - \tfrac1a (a u^2 - a^2) = 2u - (u^2 - a) . $$
By @eq:mzes-linear the variance of the limit law of $\hat a_n$ is the variance of this variable. It is
$$ 4 E u^2 - 4 E u^3 + E u^4 - a^2 = 4a - 8a + 3a^2 + 6a - a^2 = 2a(a + 1) . $$
:::

::: solution exr:mzes-runaway
We have $P m_\theta = -\frac{\theta}{1 + \theta^2}$, which is $0$ at $\theta = 0$ and negative elsewhere. So $0$ is the only maximum point. The difference $P_n m_\theta - P m_\theta = \bar X \frac{\theta}{1 + \theta}$ has the supremum $\lvert \bar X \rvert$ of its absolute value, and this goes to $0$. The maximum is not separated, since $P m_\theta \to 0$ for $\theta \to \infty$.

*Let $\bar X > 0$.* For $\theta \to \infty$ the function $P_n m_\theta$ goes to $\bar X$, so its supremum is at least $\bar X$. Also $P_n m_\theta \le \bar X \frac{\theta}{1 + \theta}$. The condition on $\hat\theta_n$ gives $\bar X \frac{\hat\theta_n}{1 + \hat\theta_n} \ge \bar X (1 - \frac1n)$. So $\frac{1}{1 + \hat\theta_n} \le \frac1n$, that is, $\hat\theta_n \ge n - 1$.

*Let $\bar X \le 0$.* The value at $\theta = 0$ is $0$, so the condition gives
$$ - \frac{\hat\theta_n}{1 + \hat\theta_n^2} - \lvert \bar X \rvert \frac{\hat\theta_n}{1 + \hat\theta_n} \ge - \frac1n \lvert \bar X \rvert . $$
For $\bar X = 0$ this means $\hat\theta_n = 0$. For $\bar X < 0$ it gives $\frac{\hat\theta_n}{1 + \hat\theta_n} \le \frac1n$, so $\hat\theta_n \le \frac{1}{n - 1} < n - 1$ for $n \ge 3$.

So for $n \ge 3$ the event $\hat\theta_n \ge n - 1$ is the event $\bar X > 0$. By symmetry its chance is $\frac12 (1 - P(\bar X = 0))$. By the central limit theorem $P(\bar X = 0) \to 0$, so the chance goes to $\frac12$.
:::

::: solution exr:mzes-mean-variance
Take $\psi_\theta(x) = \big( x - \mu, \, (x - \mu)^2 - v \big)$ with $\theta = (\mu, v)$. The matrix $\dot\psi_\theta$ has the rows $(-1, 0)$ and $(-2(x - \mu), -1)$. For $\mu$ in a bounded set its norm is at most $c + 2 \lvert x \rvert$ with a constant $c$, so condition 2 holds. The other conditions hold because the fourth moment is finite. The zero is the pair $(\bar X, \hat v_n)$ with $\hat v_n = \frac1n \sum_i (X_i - \bar X)^2$, and it is consistent by the law of large numbers.

The mean of $\dot\psi$ at the target is minus the identity matrix, so $V = \mathbf{1}_2$. With the central moments $\mu_3$ and $\mu_4$
$$ \sqrt n \, \big( \bar X - \mu, \, \hat v_n - \sigma^2 \big) \Rightarrow N(0, S) , \qquad S = \begin{pmatrix} \sigma^2 & \mu_3 \\ \mu_3 & \mu_4 - \sigma^4 \end{pmatrix} . $$
With the factor $\frac{1}{n - 1}$ in place of $\frac1n$ the limit law is the same, since the difference is $O_P(\frac1n)$.

In the normal model the information about $(\mu, v)$ is the diagonal matrix with the entries $\frac{1}{\sigma^2}$ and $\frac{1}{2 \sigma^4}$. So the model gives the variances $\sigma^2$ and $2 \sigma^4$ and the covariance $0$. The two laws agree if and only if $\mu_3 = 0$ and $\mu_4 = 3 \sigma^4$. If $\mu_4$ is larger, the normal model gives a standard error of the variance that is too small.
:::

::: solution exr:mzes-uniform
*Part 1.* For $x > 0$ let $m_\theta(x) = -\ln \theta$ if $\theta \ge x$, and $-\infty$ if $\theta < x$. The set $\Theta = [a, b]$ is compact. As a function of $\theta$ this is continuous on $[x, \infty)$ and $-\infty$ before, so it is upper semicontinuous. The function $m_\theta^r(x)$ does not increase in $x$, so it is measurable. It is at most $-\ln a$, so its positive part has a finite mean. Under $P_{\theta_0}$ we have
$$ P m_\theta = \begin{cases} -\ln \theta, & \theta \ge \theta_0 , \\ -\infty, & \theta < \theta_0 , \end{cases} $$
since $X > \theta$ has a positive chance if $\theta < \theta_0$. So $\theta_0$ is the only maximum point, and @thm:mzes-wald gives the consistency. The estimator is $\hat\theta_n = \max(a, X_{(n)})$ with the largest value $X_{(n)}$.

*Part 2.* For $x < \theta$ the score is $-\frac1\theta$. Its mean at $\theta_0$ is $-\frac{1}{\theta_0} \ne 0$, so condition 1 fails. Condition 2 fails too: for $x < \theta_0$ near $\theta_0$ the density as a function of $\theta$ jumps at $\theta = x$, so the score has no value there.

For $t \ge 0$ and $n$ large
$$ P \big( n (\theta_0 - X_{(n)}) > t \big) = \Big( 1 - \frac{t}{n \theta_0} \Big)^n \to e^{-t/\theta_0} . $$
The chance of $X_{(n)} < a$ goes to $0$. So $n (\theta_0 - \hat\theta_n)$ converges to the exponential law with the mean $\theta_0$. The rate is $\frac1n$, and the limit law is not normal.
:::

::: solution exr:mzes-expectile
Let $\rho(u) = \lvert \tau - \mathbf{1}\{u < 0\} \rvert \, u^2$. Its derivative $\psi(u) = 2 \lvert \tau - \mathbf{1}\{u < 0\} \rvert \, u$ is continuous and strictly increasing, so $\rho$ is convex. The function $\theta \mapsto E \, \psi(X - \theta)$ is continuous, strictly decreasing, and it goes from $\infty$ to $-\infty$. So it has exactly one zero $e$. This is the only lowest point, and it solves
$$ \tau \, E (X - e)^+ = (1 - \tau) \, E (e - X)^+ . $$
We use part 2 of @thm:mzes-convex-normal with $\theta_0 = e$. The means of $\psi^2$ are finite because $X$ has a finite variance. The law has no mass at $e$, so $\lambda$ has at $0$ the derivative $-2V$ with
$$ V = \tau P(X > e) + (1 - \tau) P(X < e) > 0 . $$
Further $E \, \psi(X - e)^2 = 4S$ with
$$ S = \tau^2 E \big( (X - e)^+ \big)^2 + (1 - \tau)^2 E \big( (e - X)^+ \big)^2 . $$
The factors $2$ cancel, and the limit law is $\sqrt n \, (\hat e_n - e) \Rightarrow N(0, S/V^2)$. For $\tau = \frac12$ this is the central limit theorem for the mean.

For $N(0, 1)$ we have $E (X - e)^+ = \varphi_0(e) - e \Phi(-e)$ and $E (e - X)^+ = \varphi_0(e) + e \Phi(e)$. For $\tau = 0.9$ a bisection gives $e = 0.8616$. With $E ((X - e)^+)^2 = (1 + e^2) \Phi(-e) - e \varphi_0(e)$ we get $V = 0.2556$ and $S = 0.0988$, so the variance is $1.512$.
:::

::: solution exr:mzes-mom-breakdown
It is $\lceil \frac K2 \rceil / n$. Let $a$ be the largest absolute value of the block means before the change.

If fewer than $\frac K2$ values are changed, then fewer than $\frac K2$ blocks change. More than half of the block means lie in $[-a, a]$, and so does their median.

Now change one value in each of $\lceil \frac K2 \rceil$ blocks such that the mean of the block becomes $t > a$. For odd $K$ the median is $t$. For even $K$ it is the mean of $t$ and a number that is at least $-a$. So it is at least $\frac12 (t - a)$, and it grows with $t$.

For $n = 1008$ and $K = 56$ it is $\frac{28}{1008} = \frac{1}{36}$, about $2.8$ percent. The estimator is made for heavy tails, and not for a large share of wrong data.
:::

::: solution exr:mzes-overdispersion
For Poisson regression $A''(\eta) = e^\eta$, and $e^{x^{\mathsf T} \beta_0} = E(y \mid x)$. So with the matrices of Section 5.5
$$ S = E \operatorname{Var}(y \mid x) \, x x^{\mathsf T} = \phi \, E \, e^{x^{\mathsf T} \beta_0} x x^{\mathsf T} = \phi V , $$
and $V^{-1} S V^{-1} = \phi V^{-1}$. The usual covariance matrix comes from $V^{-1}$.

Let $\mu_x = E(y \mid x)$. The mean of $(y - \mu_x)^2 / \mu_x$ is $\phi$, so with $k = 2$ coefficients a natural estimate is
$$ \hat\phi = \frac{1}{n - k} \sum_{i = 1}^n \frac{(y_i - \hat\mu_i)^2}{\hat\mu_i} . $$
For the looms $\hat\mu_i$ is the mean of the group, and $\hat\phi = \frac{17}{34} \big( \frac{270.5}{36.39} + \frac{69.8}{21.67} \big) = 5.33$. The new standard error is $0.064 \cdot \sqrt{5.33} = 0.148$. The sandwich gives $0.136$. The two differ because the ratio of variance and mean is $7.4$ in the first group and $3.2$ in the second. The sandwich does not need a constant $\phi$.
:::

::: solution exr:mzes-two-starts
*Part 1.* By @thm:mzes-one-step both estimators satisfy $\sqrt n \, (\hat\theta_n - \theta_0) = V^{-1} G_n \psi_{\theta_0} + o_P(1)$ with the same first term. The difference of the two equations shows that $\sqrt n$ times the difference of the estimators is $o_P(1)$.

*Part 2.* The start converges to $\theta_0$, so $\tilde V_n \to V$ as in the proof of the theorem, and @eq:mzes-one-step-error holds. We bound its first term $\tilde V_n^{-1} (\tilde V_n - W_n) (\tilde\theta_n - \theta_0)$. The matrix $W_n$ is the mean of $-P_n \dot\psi_\theta$ over the segment from $\theta_0$ to $\tilde\theta_n$, and $\tilde V_n = - P_n \dot\psi_{\tilde\theta_n}$. So
$$ \lvert \tilde V_n - W_n \rvert \le P_n L \cdot \lvert \tilde\theta_n - \theta_0 \rvert . $$
Here $P_n L \to P L$ and $\tilde V_n^{-1} \to V^{-1}$, so both are $O_P(1)$. The first term of @eq:mzes-one-step-error is therefore at most $O_P(1) \, \lvert \tilde\theta_n - \theta_0 \rvert^2 = o_P(1/\sqrt n)$. The second term gives $V^{-1} G_n \psi_{\theta_0} + o_P(1)$ after the multiplication by $\sqrt n$. So @eq:mzes-linear holds for this start too.
:::

::: solution exr:mzes-random-design
The limit law is $\sqrt n \, (\hat\beta_n - \beta_0) \Rightarrow N \big( 0, \frac14 J^{-1} Q J^{-1} \big)$. We follow @ex:mzes-lad.

Let $h = \sqrt n \, (\beta - \beta_0)$ and $c_i = z_i^{\mathsf T} h / \sqrt n$. Given $z_i$ the error has a density, so $e_i \ne 0$ almost surely. The convex function $A_n(h) = \sum_i (\lvert e_i - c_i \rvert - \lvert e_i \rvert)$ is
$$ A_n(h) = - \sum_i c_i \operatorname{sgn}(e_i) + \sum_i R_i , \qquad R_i = 2 \int_0^{c_i} \big( \mathbf{1}\{e_i \le u\} - \mathbf{1}\{e_i \le 0\} \big) \, du . $$

*The mean of the remainders.* Let $F(u \mid z)$ be the distribution function of $e$ given $z$. Then
$$ n \, E(R_1 \mid z_1) = 2 n \int_0^{c_1} \big( F(u \mid z_1) - F(0 \mid z_1) \big) \, du . $$
For a fixed $z_1$ we have $c_1 \to 0$ and $F(u \mid z_1) - F(0 \mid z_1) = f(0 \mid z_1) \, u + o(u)$, since the density is continuous at $0$. So the right side goes to $f(0 \mid z_1) (z_1^{\mathsf T} h)^2$. Because $f \le C$, it is never more than $C (z_1^{\mathsf T} h)^2$. This has a finite mean, since $Q$ is finite. By dominated convergence $\sum_i E R_i = n E R_1 \to h^{\mathsf T} J h$.

*The variance.* We have $0 \le R_1 \le 2 \lvert c_1 \rvert \mathbf{1}\{\lvert e_1 \rvert \le \lvert c_1 \rvert\}$. The variance of $\sum_i R_i$ is at most
$$ n E R_1^2 \le 4 \, E \Big( (z_1^{\mathsf T} h)^2 \, \mathbf{1} \big\{ \lvert e_1 \rvert \le \lvert z_1^{\mathsf T} h \rvert / \sqrt n \big\} \Big) . $$
The indicator goes to $0$ almost surely, because $e_1 \ne 0$. So the mean goes to $0$ by dominated convergence. Hence $\sum_i R_i \to h^{\mathsf T} J h$ in probability.

*The limit law.* So @eq:mzes-quadratic holds with $V = 2J$ and $U_n = - \frac{1}{\sqrt n} \sum_i z_i \operatorname{sgn}(e_i)$. The matrix $J$ is positive semidefinite and invertible, so it is positive definite. The terms $z_i \operatorname{sgn}(e_i)$ are independent with one law. Their mean is $0$, because the median of $e$ given $z$ is $0$. Their covariance matrix is $E z z^{\mathsf T} = Q$. By the central limit theorem $U_n \Rightarrow N(0, Q)$. Part 1 of @thm:mzes-convex-normal gives $\sqrt n \, (\hat\beta_n - \beta_0) = - \frac12 J^{-1} U_n + o_P(1)$, and this is the claim.

If $f(0 \mid z) = f(0)$ does not depend on $z$, then $J = f(0) Q$, and the law is that of @eq:mzes-lad-law. In general the matrix is again a sandwich.
:::

::: solution exr:mzes-median-bias
*Part 1.* Let $F = (1 - \varepsilon) \Phi + \varepsilon G$, and let $\theta$ be a median of $F$. Then $F((-\infty, \theta)) \le \frac12$. This mass is at least $(1 - \varepsilon) \Phi(\theta)$. So $\Phi(\theta) \le \frac{1}{2(1 - \varepsilon)}$, that is, $\theta \le b$. The number $b$ is finite, since $\varepsilon < \frac12$. The same argument for the law of $-X$ gives $\theta \ge -b$.

Let $G$ have all its mass at a point $x > b$. Then $F((-\infty, b]) = (1 - \varepsilon) \Phi(b) = \frac12$, so $b$ is a median of $F$.

*Part 2.* Let $H$ have the density
$$ h(x) = (1 - \varepsilon) \max \big( \varphi_0(x - b), \, \varphi_0(x + b) \big) . $$
The first function is the larger one for $x > 0$, and the second one for $x < 0$. So the integral of $h$ is $(1 - \varepsilon) \cdot 2 \Phi(b) = 1$. The function $h - (1 - \varepsilon) \varphi_0(x - b)$ is not negative and has the integral $\varepsilon$. So it is $\varepsilon$ times the density of a law $G_1$, and $H = (1 - \varepsilon) N(b, 1) + \varepsilon G_1$. In the same way $H = (1 - \varepsilon) N(-b, 1) + \varepsilon G_2$.

Let $X$ have the law $H$. By the first form the law of $X - b$ lies in $\mathcal{Q}$, and by the second form the law of $X + b$ does. The values of $T$ at these two laws are $T(H) - b$ and $T(H) + b$. Their distance is $2b$, so at least one of them has the absolute value $b$ or more.

So no such $T$ has a smaller largest bias than the median.
:::

::: solution exr:mzes-huber-scale
Let $c_n = k \hat\sigma_n$ and $c_0 = k \sigma_0$, and let $\psi_c(u) = \max(-c, \min(c, u))$ be the derivative of Huber's loss $\rho_c$ with the cut $c$. The equation of the exercise is $\sum_i \psi_{c_n}(X_i - \theta) = 0$, because $\hat\sigma_n \psi(u / \hat\sigma_n) = \psi_{c_n}(u)$. For $h = \sqrt n \, (\theta - \theta_0)$ let
$$ A_n(h) = \sum_i \Big( \rho_{c_n} \big( Y_i - \tfrac{h}{\sqrt n} \big) - \rho_{c_n}(Y_i) \Big) , $$
and let $B_n(h)$ be the same sum with $c_0$ in place of $c_n$. Both are convex, and $\hat h_n = \sqrt n \, (\hat\theta_n - \theta_0)$ is a lowest point of $A_n$, since the derivative of $A_n$ is $0$ there.

*The known scale.* By symmetry $E \, \psi_{c_0}(Y_1) = 0$. The law of $Y_1$ has no mass at $\pm c_0$, so $\lambda(s) = E \, \psi_{c_0}(Y_1 - s)$ has the derivative $-p$ at $0$. The proof of part 2 of @thm:mzes-convex-normal shows for each $h$
$$ B_n(h) = \tfrac12 p h^2 + U_n h + o_P(1) , \qquad U_n = - \frac{1}{\sqrt n} \sum_i \psi_{c_0}(Y_i) . $$

*The difference.* Let $g = \psi_{c_n} - \psi_{c_0}$. The derivative of $\rho_c(Y - v/\sqrt n)$ in $v$ is $-\frac{1}{\sqrt n} \psi_c(Y - v/\sqrt n)$, so
$$ A_n(h) - B_n(h) = - \int_0^h \frac{1}{\sqrt n} \sum_i g \big( Y_i - \tfrac{v}{\sqrt n} \big) \, dv . $$
The function $g$ is $0$ where $\lvert u \rvert \le \min(c_n, c_0)$. It is $(c_n - c_0) \operatorname{sgn}(u)$ where $\lvert u \rvert \ge \max(c_n, c_0)$. Everywhere $\lvert g \rvert \le \lvert c_n - c_0 \rvert$. Let $j(y) = \operatorname{sgn}(y) \, \mathbf{1}\{\lvert y \rvert > c_0\}$ and $\delta_n = \lvert c_n - c_0 \rvert + \lvert h \rvert / \sqrt n$. If $\big\lvert \lvert y \rvert - c_0 \big\rvert > \delta_n$ and $\lvert v \rvert \le \lvert h \rvert$, then $y$ and $y - v/\sqrt n$ lie on the same side of both cuts, and $g(y - v/\sqrt n) = (c_n - c_0) \, j(y)$. For the other $y$ the two sides differ by at most $2 \lvert c_n - c_0 \rvert$. So for all $\lvert v \rvert \le \lvert h \rvert$
$$ \Big\lvert \frac{1}{\sqrt n} \sum_i g \big( Y_i - \tfrac{v}{\sqrt n} \big) \Big\rvert \le \sqrt n \, \lvert c_n - c_0 \rvert \, \big( \lvert P_n j \rvert + 2 q_n \big) , $$
where $P_n j = \frac1n \sum_i j(Y_i)$, and $q_n$ is the share of the $Y_i$ with $\big\lvert \lvert Y_i \rvert - c_0 \big\rvert \le \delta_n$.

By the hypothesis on the scale $\sqrt n \, \lvert c_n - c_0 \rvert = O_P(1)$. The function $j$ is odd, so $E \, j(Y_1) = 0$ by symmetry, and $P_n j \to 0$. For each $\delta > 0$ we have $\delta_n \le \delta$ with a chance that goes to $1$. Then $q_n$ is at most the share of the $Y_i$ with $\big\lvert \lvert Y_i \rvert - c_0 \big\rvert \le \delta$, and this share goes to the chance of the same event for $Y_1$. For $\delta \to 0$ this chance goes to $P(\lvert Y_1 \rvert = c_0) = 0$. So $q_n \to 0$ in probability, and $A_n(h) - B_n(h) = o_P(1)$ for each $h$.

*Conclusion.* So $A_n$ satisfies @eq:mzes-quadratic with $V = p$ and this $U_n$. Part 1 of @thm:mzes-convex-normal gives $\hat h_n = - U_n / p + o_P(1)$. By the central limit theorem $U_n \Rightarrow N(0, E \min(Y_1^2, c_0^2))$, and this is the claim.

*The symmetry* is used twice: for $E \, \psi_{c_0}(Y_1) = 0$, so that $\theta_0$ is the target, and for $E \, j(Y_1) = 0$. If the second mean is not $0$, then the term $\sqrt n \, (c_n - c_0) \, E \, j(Y_1)$ stays, and the error of the scale enters the limit law.
:::

::: solution exr:mzes-mean-tail
*Part 1.* Let $0 < q < 1$, and let $X$ be $a$ or $-a$ with the chance $\frac q2$ each and $0$ otherwise, with $a^2 q = \sigma^2$. The mean is $0$ and the variance is $\sigma^2$. The chance that exactly one of $X_1, \ldots, X_n$ is not $0$ is $n q (1 - q)^{n - 1}$. On this event $\lvert \bar X \rvert = \frac an = \frac{\sigma}{n \sqrt q}$.

Let $q = \frac xn$ with $0 < x \le 1$ and $q < 1$. Then $\lvert \bar X \rvert = \sigma / \sqrt{n x}$ on the event, and we claim that its chance is
$$ x \Big( 1 - \frac xn \Big)^{n - 1} \ge x e^{-x} . $$
Indeed $\ln(1 - y) \ge - \frac{y}{1 - y}$ for $0 \le y < 1$. With $y = \frac xn$ we get $(n - 1) \ln(1 - y) \ge - \frac{(n - 1) x}{n - x} \ge -x$, since $x \le 1$.

Take $x = 2 \delta$. It is at most $\ln 2 < 1$. The chance is at least $2 \delta e^{-2\delta} \ge \delta$, since $e^{-2\delta} \ge \frac12$ for $\delta \le \frac12 \ln 2$. On the event $\lvert \bar X \rvert = \sigma / \sqrt{2 n \delta}$. The law depends on $n$ and $\delta$.

*Part 2.* The function $x e^{-x}$ increases on $[0, 1]$ from $0$ to $e^{-1} = 0.368$. So for $\delta < e^{-1}$ there is exactly one $x(\delta) \in (0, 1)$ with $x e^{-x} = \delta$. By the claim $\lvert \bar X \rvert = \sigma / \sqrt{n \, x(\delta)}$ with a chance of at least $\delta$. We have $x(\delta) = e^{x(\delta)} \delta$ and $x(\delta) \to 0$ for $\delta \to 0$. So the factor $2$ can be replaced by $e^{x(\delta)} \to 1$, for every $n$. Chebyshev's inequality has the factor $1$, so it is sharp up to this factor.

*Part 3.* Suppose that a constant $C$ has this property. For small $\delta$ we have $\frac{1}{2 \delta} > C^2 \ln \frac1\delta$, because $\delta \ln \frac1\delta \to 0$. Then $\sigma / \sqrt{2 n \delta} > C \sigma \sqrt{\ln(1/\delta)/n}$. For $\delta < \frac12 \ln 2$ the chance in part 1 is at least $2 \delta e^{-2 \delta} > \delta$. So for this law the error is above $C \sigma \sqrt{\ln(1/\delta)/n}$ with a chance of more than $\delta$, and this is a contradiction.
:::

::: solution exr:mzes-coverage
A value of the gamma law with the shape $2$ and the mean $1$ is half the sum of two independent exponential variables with the mean $1$. The interval with the sandwich is $\bar X \pm 1.96 \sqrt{\hat v / n}$ with $\hat v = \frac1n \sum_i (x_i - \bar x)^2$: here $\hat V = \bar x^{-2}$ and $\hat S = \hat v \, \bar x^{-4}$. With $40000$ samples for each $n$ the shares are:

| $n$ | usual interval | with the sandwich |
| --- | --- | --- |
| $20$ | $0.983$ | $0.912$ |
| $50$ | $0.990$ | $0.934$ |
| $200$ | $0.993$ | $0.945$ |
| limit | $0.994$ | $0.950$ |

The usual interval is too long and contains $\theta_0$ too often. The interval with the sandwich has the right limit, but for a small $n$ it contains $\theta_0$ too seldom, because $\hat v$ is often too small for a skew law. The program is `TestGammaCoverage` in `examples/P7/mest/mest_test.go`.
:::

::: solution exr:mzes-lean
As in the text, an error of at least $\varepsilon$ forces $2 \Delta_n \ge \eta$. So the event lies in $\{\Delta_n \ge \frac\eta2\}$, and its measure goes to $0$.

```lean
open MeasureTheory Filter

example {Ω Θ : Type*} [MeasurableSpace Ω] [PseudoMetricSpace Θ] {μ : Measure Ω}
    (M : Θ → ℝ) (Mn : ℕ → Ω → Θ → ℝ) (θ₀ : Θ) (est : ℕ → Ω → Θ) (Δ : ℕ → Ω → ℝ)
    (hΔ : ∀ n ω θ, |Mn n ω θ - M θ| ≤ Δ n ω)
    (hlim : TendstoInMeasure μ Δ atTop (fun _ => 0))
    (hsep : ∀ ε > 0, ∃ η > 0, ∀ θ, ε ≤ dist θ θ₀ → M θ ≤ M θ₀ - η)
    (hest : ∀ n ω, Mn n ω θ₀ ≤ Mn n ω (est n ω)) :
    TendstoInMeasure μ est atTop (fun _ => θ₀) := by
  rw [tendstoInMeasure_iff_dist] at hlim ⊢
  intro ε hε
  obtain ⟨η, hη, h⟩ := hsep ε hε
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
    (hlim (η / 2) (half_pos hη)) (fun _ => zero_le) (fun n => measure_mono ?_)
  intro ω hω
  have h1 := h _ hω
  have h2 := abs_le.mp (hΔ n ω (est n ω))
  have h3 := abs_le.mp (hΔ n ω θ₀)
  have h4 := hest n ω
  show η / 2 ≤ dist (Δ n ω) 0
  rw [Real.dist_eq, sub_zero]
  linarith [h2.2, h3.1, le_abs_self (Δ n ω)]
```

Only $M_n(\theta_0) \le M_n(\hat\theta_n)$ is used, and not that $\hat\theta_n$ is a highest point. The measure $\mu$ need not be a probability, and no function needs to be measurable.
:::
