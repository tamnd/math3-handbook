---
title: Solutions
---

## Check yourself

::: answer chk:cvlm-opening
1. The cut is $100^{-1/4} = 0.316$. So $T_n = 0$ for $\bar X = 0.31$ and $T_n = 0.32$ for $\bar X = 0.32$.
2. No. Now $\sqrt n \, T_n$ is $0$ exactly if $\lvert \sqrt n \bar X \rvert < 1$. At $\theta = 0$ this has the chance $0.683$ for every $n$.
3. At $\theta = 5$ only. There its error is $0$. At each other $\theta$ the scaled error has no limit law.
:::

::: answer chk:cvlm-regular
1. The scaled error of $T_n + 1/\sqrt n$ is that of $T_n$ plus $1$. So it is regular, and its limit law is that of $S + 1$ with $S \sim L$. For $T_n + 1/n$ the added number is $1/\sqrt n \to 0$. It is regular with the limit law $L$.
2. Here $s(x) = x$ and $E_0 [a s] = b \, E X^4 = 3 b$. So $b = \frac13$. The variance is $\frac19 E X^6 = \frac{15}{9} = 1.667$, larger than $1$.
3. The error with the new target is $- \sqrt n \, (\psi(\theta_0 + h/\sqrt n) - \psi(\theta_0)) \to - \dot\psi h = 0$ for every $h$. So $L$ is the mass $1$ at $0$.
:::

::: answer chk:cvlm-convolution
1. No. Here $\Sigma = 1$, so $e^{u^2/2} \varphi_L(u)$ must be the characteristic function of $M$, and its absolute value is at most $1$. But $\frac{e^{u^2/2}}{1 + u^2} \to \infty$ as $u \to \infty$.
2. In the limit $S = \dot\psi I^{-1} \Delta + R$. So given $\Delta$ the law of $S$ is $M$ shifted by $\dot\psi I^{-1} \Delta$. It is the same for all values of $\Delta$ only if $\dot\psi = 0$. In that case $S = R$, and the two are independent for each regular estimator.
3. In step 2. There the limit law of $S_n$ under $\theta_0 + h/\sqrt n$ is replaced by a shift of $L$.
:::

::: answer chk:cvlm-anderson
1. No. The points $(1, 0)$ and $(0, 2)$ have the loss $1$. The point $(\frac12, 1)$ in the middle has the loss $\frac32$. So $\{\ell \le 1\}$ is not convex.
2. By @ex:cvlm-interval the first chance is $0.477$, for each of the two values of $W$. The second is $0.683$.
3. The last step. The product of the masses for $\theta$ and $-\theta$ is still bounded, but the two masses are not equal.
:::

::: answer chk:cvlm-gaussian-minimax
1. Here $Z \sim N(0, \frac14)$, so the minimax risk is $\frac12 \sqrt{2/\pi} = 0.399$.
2. The centre, $a = 3$. The loss is bowl-shaped, so @eq:cvlm-posterior-loss applies.
3. In Anderson's lemma. It is used for the Bayes risk with a normal prior and for $r_\tau \le E \, \ell(Z)$.
:::

::: answer chk:cvlm-local-minimax
1. The scaled error at $h$ goes to $- h$, so the limit of the risk is $h^2$. The supremum over all finite sets is $\infty$.
2. No. The constant $\psi(\theta_0)$ has the loss $\ell(0)$ at $h = 0$, and this is the least value of the loss.
3. For $\dot\psi \ne 0$ we have $P(Z \ne 0) = 1$, so the bound is $1$: no estimator hits the target. For $\dot\psi = 0$ it is $0$.
:::

::: answer chk:cvlm-efficient
1. Yes. We have $\sqrt n \, (T_n - \bar X) = n^{-1/4} \to 0$, so $T_n$ satisfies @eq:cvlm-efficient.
2. It is $s_1$. The bound is $I_{11}^{-1}$ in both cases, so it costs nothing.
3. For $\psi(\theta) = \cos \theta$, and for every other $\psi$ with $\psi(0) = 1$ and $\dot\psi(0) = 0$, because $\sqrt n \, (\cos T_n - 1) \to 0$ in probability. Since $\dot\psi = 0$, the bound is $\Sigma = 0$.
:::

::: answer chk:cvlm-superefficiency
1. The estimator differs from $\bar X$ only if $\lvert Y \rvert < 3.16$, where $Y \sim N(10, 1)$. The chance of this is less than $10^{-10}$.
2. The constant $T_n = \psi(\theta_0)$. Its scaled error under $\theta_0 + h/\sqrt n$ goes to $- \dot\psi h = 0$.
3. No. By the identity of Stein the first coordinate has the risk
$$ 1 + E_h \, \frac{5 X_1^2 - 2 \lvert X \rvert^2}{\lvert X \rvert^4} . $$
For $h = (t, 0, 0)$ and large $t$ this is about $1 + \frac{3}{t^2} > 1$.
:::

::: answer chk:cvlm-computing
1. For example $\frac12 \bar X$, for which $S = \frac12 \Delta$.
2. The errors are half as large.
3. A small $E S^2$ can also come from an estimator that is not regular, such as Hodges's estimator at $0$. And $E R^2$ shows directly how far a regular estimator is from the bound. Its simulated value has a small error if $R$ is small.
:::

::: answer chk:cvlm-beyond
1. We have $E_P g = 0$ and $E_P g^2 = 1$. So $E_P [(x - \mu_P) g] = E_P [(x - q) g] = E_P \lvert x - q \rvert$, and $v_g = (E_P \lvert x - q \rvert)^2$.
2. The law $(1 + tg) \, dP$ must be symmetric about the same centre. So $g$ is symmetric about it too.
3. For the limit $c \to \infty$. The function $\varphi_L$ must be the same for all $g_c$.
:::

## Exercises

::: solution exr:cvlm-median
The median of $X_1, \ldots, X_n$ is $\theta$ plus the median of $X_1 - \theta, \ldots, X_n - \theta$. These are independent with the law $N(0, 1)$. So the law of $T_n - \theta$ under $\theta$ does not depend on $\theta$. In particular $\sqrt n \, (T_n - \theta_0 - h/\sqrt n)$ has under $\theta_0 + h/\sqrt n$ the law of $\sqrt n \, T_n$ under $\theta = 0$.

By @prop:sdist-quantile-asymptotic with $p = \frac12$ and the density $\frac{1}{\sqrt{2\pi}}$ at the median it converges to $N(0, \frac14 \cdot 2\pi) = N(0, \frac\pi2)$. This is the same law for every $h$ and $\theta_0$.
:::

::: solution exr:cvlm-constant
The scaled error is the number $- \sqrt n \, (\psi(\theta_0 + h/\sqrt n) - \psi(\theta_0))$. By @eq:cvlm-target it goes to $- \dot\psi h$. So the limit law is the mass $1$ at $- \dot\psi h$. It is the same for all $h$ if and only if $\dot\psi = 0$. Only then $T_n$ is regular, with $L$ the mass $1$ at $0$.
:::

::: solution exr:cvlm-square
Here $\dot\psi = 2 \theta_0 = 0$ and $I = 1$, so $\Sigma = 0$. Let $\theta = h/\sqrt n$ and $Y = \sqrt n \bar X \sim N(h, 1)$. Then
$$ \sqrt n \, (\bar X^2 - \theta^2) = \frac{Y^2 - h^2}{\sqrt n} \to 0 \quad \text{in probability}. $$
So $\bar X^2$ is regular at $0$ with the limit law $N(0, 0)$, and it reaches the bound.

With the factor $n$ the error is $Y^2 - h^2$ for every $n$. Its law is that of $(U + h)^2 - h^2 = U^2 + 2 h U$ with $U \sim N(0, 1)$. This law depends on $h$: its variance is $2 + 4 h^2$.
:::

::: solution exr:cvlm-poisson
The score is $s(x) = \frac{x}{\theta_0} - 1$, so $I = \frac{\theta_0}{\theta_0^2} = \frac{1}{\theta_0}$ and $\Sigma = \theta_0$. The bound is $E \lvert Z \rvert = \sqrt{2 \theta_0/\pi}$ with $Z \sim N(0, \theta_0)$. For $\theta_0 = 2$ it is $1.128$.
:::

::: solution exr:cvlm-weights
We have $T_n = (1 + \frac1n) \bar X$ and $\sqrt n \, (T_n - \bar X) = \bar X/\sqrt n$. Under $\theta_0$ the mean $\bar X$ goes to $\theta_0$ in probability, so this difference goes to $0$. Then $T_n$ satisfies @eq:cvlm-efficient because $\bar X$ does.

With the second weights $\sqrt n \, (T_n - \bar X) = \bar X$, and this goes to $\theta_0$ in probability under $\theta_0$. By contiguity it does so under each $\theta_0 + h/\sqrt n$. So the scaled error has the limit law $N(\theta_0, \Sigma)$ for every $h$. The estimator is regular, and $M$ is the mass $1$ at $\theta_0$. It is asymptotically efficient only if $\theta_0 = 0$.
:::

::: solution exr:cvlm-half
Let $m_1$ and $m_2$ be the means of the two halves, and let $\theta$ be the true parameter. The variables $U_i = \sqrt{n/2} \, (m_i - \theta)$ are independent with the law $N(0, 1)$. The scaled error of $T_n = m_1$ is $\sqrt 2 \, U_1$. So it has the law $L = N(0, 2)$ for every $\theta$. Since $\Sigma = 1$, @eq:cvlm-convolution gives $M = N(0, 1)$.

Let $\theta = \theta_0$. Then
$$ \begin{aligned} \Delta_n &= \sqrt n \, (\bar X - \theta_0) = \frac{U_1 + U_2}{\sqrt 2} , \\ R &= \sqrt 2 \, U_1 - \Delta_n = \frac{U_1 - U_2}{\sqrt 2} = \frac{\sqrt n}{2} (m_1 - m_2) . \end{aligned} $$
The pair $(R, \Delta_n)$ is normal with the covariance $\frac12 (1 - 1) = 0$. So $R$ and $\Delta_n$ are independent, for each even $n$.
:::

::: solution exr:cvlm-log-concave
1. Let $f(x) = p(x) \mathbf{1}\{x + \theta \in C\}$, $g(x) = p(x) \mathbf{1}\{x - \theta \in C\}$ and $q(x) = p(x) \mathbf{1}\{x \in C\}$. If $f(x) g(y) \ne 0$, then $\frac{x + y}{2} \in C$, and the condition on $p$ is @eq:cvlm-pl-condition for $\lambda = \frac12$. So $P(Z \in C)^2 \ge P(Z + \theta \in C) \, P(Z - \theta \in C)$. The law of $Z$ and the set $C$ are symmetric, so the two factors are equal.
2. The chance is the mass of $[-1 - \theta, 1 - \theta]$. For $\theta = 0$ it is $1 - e^{-1} = 0.632$. For $\theta = 1$ it is $\frac12 (1 - e^{-2}) = 0.432$. For $\theta = 2$ it is $\frac12 (e^{-1} - e^{-3}) = 0.159$.
3. Let $p = \frac12$ for $2 \le \lvert x \rvert \le 3$ and $p = 0$ elsewhere, and $C = [-\frac12, \frac12]$. Then $P(Z \in C) = 0$. For $\theta = \frac52$ the event $Z + \theta \in C$ is $-3 \le Z \le -2$, with the chance $\frac12$.
:::

::: solution exr:cvlm-losses
1. Bowl-shaped: the sets are $[-\sqrt c, \sqrt c]$ for $c < 1$ and $\mathbb{R}$ for $c \ge 1$. It is not convex, since it is bounded and not constant.
2. Bowl-shaped: the sets are $[-c^2, c^2]$. It is not convex: at $\frac12$ it is $0.707$, more than the mean $\frac12$ of its values at $0$ and $1$.
3. Not bowl-shaped. The points $(1, 0)$ and $(0, 1)$ have the value $1$, but the point in the middle has the value $2 \sqrt{1/2} = 1.414$.
4. Not bowl-shaped. The set $\{\lvert x - 1 \rvert \le c\}$ is not symmetric about $0$. This function is convex.
:::

::: solution exr:cvlm-cut-zero
Put $Y = \sqrt n \bar X$ and $U = Y - h \sim N(0, 1)$ under $h/\sqrt n$.

1. For $\theta_0 = 0$ the scaled error is $\max\{Y, 0\} - h = \max\{U, -h\}$. Its law depends on $h$, for example its least value is $-h$. So $T_n$ is not regular at $0$. For $\theta_0 > 0$ the chance of $\bar X < 0$ goes to $0$ under each $\theta_0 + h/\sqrt n$. So $T_n$ is regular there with the limit law $N(0, 1)$.
2. An antiderivative of $x^2 \varphi_0(x)$ is $\Phi(x) - x \varphi_0(x)$. So the value is
$$ E \max\{U, -h\}^2 = h^2 \Phi(-h) + \Phi(h) - h \varphi_0(h) . $$
For $h \ge 0$ we have $\lvert \max\{U, -h\} \rvert \le \lvert U \rvert$, so the value is at most $1$. It goes to $1$ as $h \to \infty$. The supremum over $h \ge 0$ is $1$. For $h < 0$ the error is at least $\lvert h \rvert$, so the value is at least $h^2$, and the supremum is $\infty$.
3. No. With $\Theta = [0, \infty)$ the point $0$ is not an inner point of $\Theta$. The points $h/\sqrt n$ with $h < 0$ are not in $\Theta$. For $\theta_0 > 0$ the theorem applies.
:::

::: solution exr:cvlm-correlation
Under $P_{t,g}$ the mean of a function $b$ is $E_P b + t E_P [b g]$. The five means of $x$, $y$, $x^2$, $y^2$ and $xy$ are $0, 0, 1, 1, \rho$ at $t = 0$. The correlation is the function $\varphi$ of @ex:dlth-correlation of these means. Its derivative there is $(0, 0, -\frac\rho2, -\frac\rho2, 1)$. So the derivative of the correlation at $t = 0$ is $E_P [a g]$ with
$$ a(x, y) = x y - \tfrac\rho2 (x^2 + y^2) , \qquad E_P a = \rho - \rho = 0 . $$
The bound for the curve is $(E_P [a g])^2/E_P g^2$. As in @thm:cvlm-mean its supremum over the bounded $g$ is $E_P a^2$, and this is the bound without a model.

*A normal law.* With $E x^2 y^2 = 1 + 2 \rho^2$, $E x^3 y = 3 \rho$ and $E x^4 = 3$
$$ E_P a^2 = 1 + 2 \rho^2 - 6 \rho^2 + \tfrac{\rho^2}{4} (6 + 2 + 4 \rho^2) = (1 - \rho^2)^2 . $$

*The estimator.* By @eq:dlth-correlation the sample correlation is asymptotically linear with this $a$. The derivative along each curve is $E_P [a g]$, so @eq:cvlm-condition holds. By @prop:cvlm-linear-regular it is regular along all curves, with $L = N(0, E_P a^2)$.
:::

::: solution exr:cvlm-not-symmetric
1. Let $Z = A U$ and $p$ be as in the proof of @lem:cvlm-anderson. Put $f(x) = p(x) \mathbf{1}\{Ax + \theta \in C\}$, $g(x) = p(x) \mathbf{1}\{Ax + \theta' \in C\}$ and $q(x) = p(x) \mathbf{1}\{Ax + (1 - \lambda) \theta + \lambda \theta' \in C\}$. If $f(x) g(y) \ne 0$, then $C$ contains
$$ (1 - \lambda)(Ax + \theta) + \lambda (Ay + \theta') = A z + (1 - \lambda) \theta + \lambda \theta' $$
with $z = (1 - \lambda) x + \lambda y$. Since $\lvert z \rvert^2 \le (1 - \lambda) \lvert x \rvert^2 + \lambda \lvert y \rvert^2$, we have $p(z) \ge p(x)^{1 - \lambda} p(y)^\lambda$. So @eq:cvlm-pl gives the claim.
2. The chance of $0 \le Z + \theta \le 2$ is that of $\lvert Z + \theta - 1 \rvert \le 1$. By @eq:cvlm-anderson for $[-1, 1]$ it is largest for $\theta = 1$, where it is $0.683$. But $F(0) = P(0 \le Z \le 2) = 0.477$.
3. For $0 \le s < t$ let $\lambda = \frac12 (1 - \frac st)$. Then $(1 - \lambda) t \theta + \lambda (- t \theta) = s \theta$. Since $C$ and the law of $Z$ are symmetric, $F(- t \theta) = F(t \theta)$. So part 1 gives $F(s \theta) \ge F(t \theta)^{1 - \lambda} F(- t \theta)^\lambda = F(t \theta)$.
:::

::: solution exr:cvlm-uniform
1. Let $S_n = n (T_n - \theta_0)$ and $Y_n = n (\theta_0 - \max X_i)$. Under $\theta_0$ the laws of $S_n$ converge to $L$ and those of $Y_n$ to the law of $Y$. So the pairs are tight, and along a subsequence $(S_n, Y_n) \Rightarrow (S, Y)$. The function $x \mapsto \mathbf{1}\{x > h\}$ is continuous off $h$, and $P(Y = h) = 0$. So by @prop:cgla-uniform the pair of $S_n$ and the likelihood ratio of $\theta_0 - \frac hn$ converges to $(S, V)$ with $V = e^{h/\theta_0} \mathbf{1}\{Y > h\}$.

   The laws under $\theta_0 - \frac hn$ are contiguous to those under $\theta_0$. By @thm:cgla-third-lemma $S_n$ has under $\theta_0 - \frac hn$ the limit law $B \mapsto E[\mathbf{1}_B(S) V]$. Regularity says that this is the law of $S' - h$ with $S' \sim L$. The means of $e^{iux}$ give
$$ e^{h/\theta_0} E \big[ e^{iuS} \mathbf{1}\{Y > h\} \big] = e^{-iuh} \varphi_L(u) . $$
2. Fix $u$. The right side in part 1 is the integral of the function
$$ \varphi_L(u) \big( iu + \tfrac{1}{\theta_0} \big) e^{-iux - x/\theta_0} $$
over $(h, \infty)$. The intervals $(h, \infty)$ with $h \ge 0$ generate the Borel sets of $(0, \infty)$. So for every Borel set $B$ the number $E [e^{iuS} \mathbf{1}\{Y \in B\}]$ is the integral over $B$. The density of $Y$ is $\frac{1}{\theta_0} e^{-x/\theta_0}$. So for each bounded Borel function $b$
$$ E \big[ e^{iuS} b(Y) \big] = \varphi_L(u) (1 + iu \theta_0) \, E \big[ e^{-iuY} b(Y) \big] . $$
Take $b(x) = e^{i(u + v) x}$. Then
$$ E \, e^{iu(S + Y) + ivY} = \varphi_L(u) (1 + iu \theta_0) \, E \, e^{ivY} . $$
This is a function of $u$ times a function of $v$. For $v = 0$ the first factor is the characteristic function of $S + Y$. By @prop:chf-vector-uniqueness $S + Y$ and $Y$ are independent. Let $M$ be the law of $S + Y$. Then $S = - Y + (S + Y)$ has the law of $- Y$ convolved with $M$.
3. For the largest value $S_n = - Y_n$, so $S + Y = 0$ and $M$ is the mass $1$ at $0$. The mean square of $L$ is $E \, Y^2 = 2 \theta_0^2$. For $\frac{n + 1}{n} \max X_i$ we have $S_n = - Y_n + \max X_i$, and $\max X_i \to \theta_0$. So $M$ is the mass $1$ at $\theta_0$. The mean square of $L$ is $E (\theta_0 - Y)^2 = \theta_0^2$, which is smaller. Here noise that is not centred lowers the mean square, because $- Y$ does not have the mean $0$.
:::

::: solution exr:cvlm-ball
1. The risk of $b X$ at $h$ is $E (b (X - h) - (1 - b) h)^2 = b^2 + (1 - b)^2 h^2$. For $\lvert h \rvert \le c$ it is at most $b^2 + (1 - b)^2 c^2$. This is least for $b = \frac{c^2}{1 + c^2}$, and then it is $\frac{c^4 + c^2}{(1 + c^2)^2} = \frac{c^2}{1 + c^2}$.
2. The estimator $T_n = b \bar X$ with this $b$. Under $h/\sqrt n$ the variable $\sqrt n \bar X$ has the law $N(h, 1)$. So $n E_{n,h} (T_n - h/\sqrt n)^2$ is the risk of part 1 for every $n$. The theorem takes the supremum over all finite sets $J \subset \mathbb{R}$. For $\lvert h \rvert > c$ the risk $b^2 + (1 - b)^2 h^2$ grows without bound.
:::

::: solution exr:cvlm-van-trees
1. For small $\lvert t \rvert$ the model $t \mapsto P_{\theta_0 + tv}$ satisfies the information conditions with the information $v^{\mathsf T} I(\theta_0 + tv) \, v$. The target $t \mapsto \psi(\theta_0 + tv)$ has the derivative $\dot\psi v$ at $t = 0$. So @cor:unbi-local gives for $v \ne 0$ and $\lvert t \rvert \le c/\sqrt n$ the bound
$$ \frac{(\dot\psi v)^2}{v^{\mathsf T} I v + \pi^2/c^2} \to \frac{(\dot\psi v)^2}{v^{\mathsf T} I v} \qquad \text{as } c \to \infty . $$
2. Let $B$ be a symmetric invertible matrix with $B^2 = I$. By the Cauchy-Schwarz inequality
$$ (\dot\psi v)^2 = (\dot\psi B^{-1} \cdot B v)^2 \le (\dot\psi I^{-1} \dot\psi^{\mathsf T}) \, (v^{\mathsf T} I v) . $$
For $v = I^{-1} \dot\psi^{\mathsf T}$ equality holds. If $\dot\psi = 0$, both sides are $0$ for every $v$.
3. The bound is the same number $\Sigma = E Z^2$.

   - *Conditions.* This proof needs the information conditions near $\theta_0$ and a continuous derivative of $\psi$. @thm:cvlm-minimax needs local asymptotic normality at $\theta_0$ and a derivative at $\theta_0$ only.
   - *Losses.* This proof is for the squared loss of a real target. The theorem has all bowl-shaped losses and targets in $\mathbb{R}^m$.
   - *Parameters.* Here the supremum is over the points $\theta_0 + tv$ with $\lvert t \rvert \le c/\sqrt n$, and $c \to \infty$ after $n \to \infty$. The theorem has finite sets $J$, which is a sharper statement.
:::

::: solution exr:cvlm-almost-all
Let $g_n = g = 0$ outside of $\Theta$. The densities are jointly measurable, so $g_n$ is a Borel function (@thm:fub-tonelli), and $\lvert g_n \rvert \le 1$. By hypothesis $g_n(\theta) \to g(\theta)$ for every $\theta$. So $g$ is a Borel function with $\lvert g \rvert \le 1$.

1. Let $\delta_n = h/\sqrt n$, and let $K' \subset \Theta$ be a compact interval that contains $K$ in its interior. For large $n$ the interval $K + \delta_n$ lies in $K'$. Then
$$ \begin{aligned} \int_K \lvert g_n(\theta + \delta_n) - g(\theta) \rvert \, d\theta & \le \int_{K'} \lvert g_n(\theta) - g(\theta) \rvert \, d\theta \\ & \quad + \int_K \lvert g(\theta + \delta_n) - g(\theta) \rvert \, d\theta . \end{aligned} $$
The first integral goes to $0$ by dominated convergence. The second goes to $0$ because translations are continuous in $L^1$: this holds for continuous functions with compact support, and these are dense.
2. A sequence that goes to $0$ in $L^1(K)$ has a subsequence that goes to $0$ almost everywhere. Number the pairs $(u, h)$ of rational numbers. Take a subsequence for the first pair, from it one for the second pair, and so on. The diagonal sequence works for all pairs. The countable union of the exceptional sets has measure $0$.
3. Let $\theta_0 \in K$ be a point where the convergence of part 2 holds. Put $S_n = \sqrt n \, (T_n - \theta_0)$. Along the subsequence, for all rational $u$ and $h$,
$$ E_{n,h} \, e^{iu S_n} = e^{iuh} g_n(\theta_0 + \tfrac{h}{\sqrt n}) \to e^{iuh} \varphi_L(u) , \qquad L = L_{\theta_0} . $$
As in step 1 of the proof of @thm:cvlm-convolution there is a further subsequence with $(S_n, \Delta_n) \Rightarrow (S, \Delta)$ under $\theta_0$ and $S \sim L$. The third lemma gives the limit $E [e^{iuS} V]$ for the same means. So @eq:cvlm-identity holds for rational $u$ and $h$. Both sides are continuous in $(u, h)$, the left side by dominated convergence, since $E e^{r \lvert \Delta \rvert} < \infty$ for every $r$. So the identity holds for all real $u$ and $h$.

   Steps 3 and 4 of that proof use this identity only. They give $L = N(0, I(\theta_0)^{-1}) * M$ with a law $M$. The open set $\Theta \subseteq \mathbb{R}$ is a countable union of compact intervals $K$. So the claim holds for almost every $\theta \in \Theta$.
:::

::: solution exr:cvlm-cut-third
With $\mu = \sqrt n \, \theta$ the risk is $r(\mu, c)$ of @eq:cvlm-hodges-risk, now with $c = \sqrt n \cdot n^{-1/3} = n^{1/6}$. The function `CutRisk` of Section 12.9 and a search over $\mu$ (`WorstCut` in the program) give:

| $n$ | $c$ | value at $\theta = 0$ | largest value |
| --- | --- | --- | --- |
| $100$ | $2.154$ | $0.2000$ | $2.840$ |
| $10^4$ | $4.642$ | $8.11 \cdot 10^{-5}$ | $12.35$ |
| $10^6$ | $10$ | $0.0000$ | $68.89$ |

For the cut $n^{-1/4}$ and $n = 10^4$ the table of Section 12.1 has the same number $68.9$. The risk depends on $n$ only through $c$ and $\mu$, and $(10^6)^{1/6} = 10 = (10^4)^{1/4}$.

Since $c \to \infty$, this estimator is superefficient at $0$ too. Its cut is smaller, so for the same $n$ it gains less at $0$ and pays less near it. By @prop:cvlm-price its largest risk still goes to $\infty$.
:::

::: solution exr:cvlm-interval-lean
Let $A$ be the moved interval and $B = [-c, c]$. The sets $A \setminus B$ and $B \setminus A$ have the same length. On the first set the density is at most its value at $c$. On the second set it is at least this value. So $A \setminus B$ has at most the mass of $B \setminus A$. Add the mass of $A \cap B$.

```lean
import Mathlib

open ProbabilityTheory MeasureTheory Set

example (c t : ℝ) (hc : 0 ≤ c) :
    gaussianReal 0 1 (Icc (t - c) (t + c)) ≤ gaussianReal 0 1 (Icc (-c) c) := by
  set A := Icc (t - c) (t + c)
  set B := Icc (-c) c
  have hA : MeasurableSet A := measurableSet_Icc
  have hB : MeasurableSet B := measurableSet_Icc
  -- the density falls when the distance from 0 grows
  have mono (x y : ℝ) (h : |x| ≤ |y|) :
      gaussianPDF 0 1 y ≤ gaussianPDF 0 1 x := by
    have h2 : x ^ 2 ≤ y ^ 2 := sq_le_sq.mpr h
    apply ENNReal.ofReal_le_ofReal
    refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr ?_) (by positivity)
    simp only [sub_zero, NNReal.coe_one]
    linarith
  -- the parts that differ have the same length
  have len : volume (A \ B) = volume (B \ A) := by
    have h1 := measure_inter_add_sdiff (μ := volume) A hB
    have h2 := measure_inter_add_sdiff (μ := volume) B hA
    have h3 : volume A = volume B := by
      simp only [A, B, Real.volume_Icc]; congr 1; ring
    have h4 : volume (A ∩ B) ≠ ⊤ :=
      measure_ne_top_of_subset inter_subset_right (by simp [B])
    rw [h3, ← h2, inter_comm B A] at h1
    exact (ENNReal.add_right_inj h4).mp h1
  have key : gaussianReal 0 1 (A \ B) ≤ gaussianReal 0 1 (B \ A) := by
    rw [gaussianReal_apply 0 one_ne_zero, gaussianReal_apply 0 one_ne_zero]
    calc ∫⁻ x in A \ B, gaussianPDF 0 1 x
        ≤ ∫⁻ _ in A \ B, gaussianPDF 0 1 c := by
          refine setLIntegral_mono measurable_const fun x hx => mono c x ?_
          rw [abs_of_nonneg hc]
          exact (not_le.mp fun h => hx.2 (abs_le.mp h)).le
      _ = ∫⁻ _ in B \ A, gaussianPDF 0 1 c := by
          rw [setLIntegral_const, setLIntegral_const, len]
      _ ≤ ∫⁻ x in B \ A, gaussianPDF 0 1 x := by
          refine setLIntegral_mono (measurable_gaussianPDF 0 1) fun x hx =>
            mono x c ?_
          rw [abs_of_nonneg hc]
          exact abs_le.mpr hx.1
  rw [← measure_inter_add_sdiff A hB, ← measure_inter_add_sdiff B hA, inter_comm B A]
  gcongr
```
:::
