---
title: The price of superefficiency
---

An estimator can beat the bound at one point. We compute what it pays, first for Hodges's estimator and then in general.

## The exact risk

Let $T_n$ be the estimator @eq:cvlm-hodges for the law $N(\theta, 1)$. Put $\mu = \sqrt n \, \theta$ and $c = n^{1/4}$. The variable $Y = \sqrt n \bar X$ has the law $N(\mu, 1)$, and $\sqrt n \, T_n$ is $Y$ if $\lvert Y \rvert \ge c$ and $0$ if not.

::: proposition prop:cvlm-hodges (The risk of Hodges's estimator) {lean="none: rests on eq:cvlm-hodges-risk, an exercise in calculus"}
Let $p_0 = \Phi(c - \mu) - \Phi(- c - \mu)$. Then $n E_\theta (T_n - \theta)^2 = r(\mu, c)$ with
$$ \begin{aligned} r(\mu, c) = 1 + (\mu^2 - 1) \, p_0 & + (c - \mu) \varphi_0(c - \mu) \\ & + (c + \mu) \varphi_0(c + \mu) . \end{aligned} $$ {#eq:cvlm-hodges-risk}
For $n \to \infty$ it goes to $0$ if $\theta = 0$, and to $1$ for each fixed $\theta \ne 0$. But for every $n$
$$ \sup_\theta \, n E_\theta (T_n - \theta)^2 \ge \tfrac12 \big( \sqrt n + 1 \big) . $$ {#eq:cvlm-hodges-worst}
:::

::: proof
Let $U = Y - \mu$, so $U \sim N(0, 1)$. The scaled error is $- \mu$ on the event $- c - \mu < U < c - \mu$, which has the chance $p_0$, and $U$ outside of it. The derivative of $- x \varphi_0(x)$ is $(x^2 - 1) \varphi_0(x)$. So the part of $E U^2$ on this event is
$$ p_0 - (c - \mu) \varphi_0(c - \mu) - (c + \mu) \varphi_0(c + \mu) . $$
Subtract this from $E U^2 = 1$ and add $\mu^2 p_0$. This is @eq:cvlm-hodges-risk.

*Limits.* For $\mu = 0$ we have $r(0, c) = 1 - p_0 + 2 c \varphi_0(c) \to 0$ as $c \to \infty$. For $\theta \ne 0$ the numbers $\lvert \mu \rvert - c$ grow like $\sqrt n$. The tail of the normal law makes $\mu^2 p_0$ and the last two terms go to $0$.

*The largest value.* Take $\mu = c$. Then $p_0 = \frac12 - \Phi(-2c)$, and
$$ r(c, c) = \tfrac12 (c^2 + 1) - (c^2 - 1) \Phi(-2c) + 2 c \varphi_0(2c) . $$
Since $\Phi(-x) \le \varphi_0(x)/x$ for $x > 0$, the middle term is at most $\frac{c}{2} \varphi_0(2c)$ in size, which is less than the last term. So $r(c, c) \ge \frac12 (c^2 + 1)$, and $c^2 = \sqrt n$.
:::

::: example ex:cvlm-hodges-100 (One hundred data)
Let $n = 100$, so $c = 3.162$. At $\theta = 0$ the value is $0.0186$. At the cut, $\mu = c$, it is $5.50$. The largest value is $5.58$ at $\mu = 2.966$, which is $\theta = 0.297$ or $0.94 \, n^{-1/4}$. The lower bound @eq:cvlm-hodges-worst is $5.5$.
:::

## Every superefficient estimator pays

::: proposition prop:cvlm-price (A risk that goes to 0 costs an infinite one) {lean="none: not in Mathlib"}
Let the model have local asymptotic normality at $\theta_0$, and let $\psi \colon \Theta \to \mathbb{R}$ have a derivative $\dot\psi \ne 0$ at $\theta_0$. Let $n E_{\theta_0} (T_n - \psi(\theta_0))^2 \to 0$. Then for every $h \in \mathbb{R}^k$
$$ \liminf_{n \to \infty} \, n E_{n,h} \big( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) \big)^2 \ge (\dot\psi h)^2 . $$ {#eq:cvlm-price}
So the supremum of $n E_\theta (T_n - \psi(\theta))^2$ over any fixed neighbourhood of $\theta_0$ goes to $\infty$.
:::

::: proof
By Chebyshev's inequality $S_n = \sqrt n \, (T_n - \psi(\theta_0)) \to 0$ in probability under $\theta_0$. The laws under $\theta_0 + h/\sqrt n$ are contiguous to those under $\theta_0$ (@cor:cgla-linear), so $S_n \to 0$ in probability under $\theta_0 + h/\sqrt n$ too. By @eq:cvlm-target the error with the new target goes to $- \dot\psi h$ in probability. Now @eq:cvlm-lsc with $\ell(x) = x^2$ gives @eq:cvlm-price.

For the last claim take $h = t \dot\psi^{\mathsf T}$ with $t > 0$. The points $\theta_0 + h/\sqrt n$ lie in each neighbourhood for large $n$, and $(\dot\psi h)^2 = t^2 \lvert \dot\psi \rvert^4$ is as large as we like.
:::

An estimator that says $\psi(\theta_0)$ too often cannot see that the parameter has moved. The proof is the definition of contiguity.

*A partial gain.* The proposition is about a risk that goes to $0$. An estimator can gain a part and pay a bounded price. In the normal model change $\bar X$ to $0$ only if $\lvert \bar X \rvert < c/\sqrt n$ with a fixed $c$. The risk is $r(\mu, c)$ for each $n$:

| $c$ | value at $\theta = 0$ | largest value | at $\mu =$ |
| --- | --- | --- | --- |
| $1$ | $0.801$ | $1.261$ | $1.73$ |
| $2$ | $0.261$ | $2.538$ | $2.19$ |

Both rules are superefficient at $0$. Their largest value is above $1$, as @thm:cvlm-minimax says.

## The rule of James and Stein

Let the data have the law $N(\theta, \mathbf{1}_3)$, and let $T_n = \big( 1 - \frac{1}{n \lvert \bar X \rvert^2} \big) \bar X$. Since $\sqrt n \bar X \sim N(h, \mathbf{1}_3)$ for $\theta = h/\sqrt n$, the vector $\sqrt n \, T_n$ is the James-Stein rule for one normal vector. By @eq:dcsn-james-stein-risk its risk is, for every $n$,
$$ n E_{n,h} \Big\lvert T_n - \frac{h}{\sqrt n} \Big\rvert^2 = 3 - E_h \frac{1}{\lvert X \rvert^2} , \qquad X \sim N(h, \mathbf{1}_3) . $$ {#eq:cvlm-stein}
From @eq:dcsn-poisson:

| $\lvert h \rvert^2$ | $0$ | $1$ | $4$ | $9$ | $25$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- |
| risk | $2.000$ | $2.275$ | $2.680$ | $2.869$ | $2.958$ | $2.990$ |

The risk of $\bar X$ is $3$ for every $h$. So $T_n$ is better at every $h$, although $\bar X$ is asymptotically efficient. No theorem is broken:

- $T_n$ is not regular at $0$, because the law of its error depends on $h$. So the convolution theorem does not speak about it.
- The minimax bound for the loss $\lvert x \rvert^2$ is $E \lvert Z \rvert^2 = 3$. The supremum of @eq:cvlm-stein over $h$ is $3$ too. $T_n$ reaches the bound and does not pass it.
- The gain is for the sum of three squares. For the single coordinates the bound of @thm:cvlm-minimax is $1$, and it holds for each of them.

At a fixed $\theta \ne 0$ the factor changes $\bar X$ only by a term of the order $\frac1n$. So $T_n$ has the limit law $N(0, \mathbf{1}_3)$ there, and it gains at $0$ only. By @thm:cvlm-almost-all an estimator with a limit law at every $\theta$ can be superefficient only on a set of measure $0$.

::: check chk:cvlm-superefficiency
1. Let $n = 100$. The value of @eq:cvlm-hodges-risk at $\mu = 10$ is near $1$. Why?
2. In @prop:cvlm-price let $\dot\psi = 0$. Give an estimator with $n E_{\theta_0} (T_n - \psi(\theta_0))^2 = 0$ for which the risk stays bounded for every $h$.
3. Can the James-Stein rule have a smaller risk than $\bar X$ at every $h$ for one of the three coordinates?
:::
