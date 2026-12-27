---
title: Local asymptotic normality
---

Now we take a large sample from a smooth model and move the parameter by the order $1/\sqrt n$. The logarithm of the likelihood ratio becomes a linear function of a normal vector, minus a constant.

## The theorem

Let $X_1, X_2, \ldots$ be independent with the law $P_\theta$, and let $P_\theta^n$ be the law of $(X_1, \ldots, X_n)$. We write $s = s_{\theta_0}$ and $I = I(\theta_0)$. As before, $o_P(1)$ stands for random variables that go to $0$ in probability, here under $P_{\theta_0}^n$.

::: theorem thm:cgla-lan (Local asymptotic normality) {lean="none: not in Mathlib"}
Let the model be differentiable in quadratic mean at $\theta_0$, an inner point of $\Theta \subseteq \mathbb{R}^k$. Then under $P_{\theta_0}^n$
$$ \Delta_n = \frac{1}{\sqrt n} \sum_{i=1}^n s(X_i) \Rightarrow N(0, I) , $$ {#eq:cgla-delta}
and for all vectors $h_n \to h$ in $\mathbb{R}^k$
$$ \ln \frac{dP^n_{\theta_0 + h_n/\sqrt n}}{dP^n_{\theta_0}} = h^{\mathsf T} \Delta_n - \tfrac12 h^{\mathsf T} I h + o_P(1) . $$ {#eq:cgla-lan}
:::

A sequence of experiments with the properties @eq:cgla-delta and @eq:cgla-lan has **local asymptotic normality** at $\theta_0$. The matrix $I$ may be singular here.

*Plan of the proof.* Taylor's formula for $\ln p_\theta$ is not available, since there may be no derivative at a given $x$. We expand in $\sqrt{p_\theta}$.

1. Put $W_{ni} = 2 \big( \sqrt{p_{\theta_0 + h_n/\sqrt n}/p_{\theta_0}} \, (X_i) - 1 \big)$. In $L^2$ this is nearly $h^{\mathsf T} s(X_i)/\sqrt n$.
2. The sum of the $W_{ni}$ is $h^{\mathsf T} \Delta_n - \frac14 h^{\mathsf T} I h + o_P(1)$. The constant comes from the Hellinger distance.
3. The sum of the $W_{ni}^2$ goes to $h^{\mathsf T} I h$, and the largest $\lvert W_{ni} \rvert$ goes to $0$.
4. The logarithm is $2 \sum_i \ln(1 + \frac12 W_{ni})$. Its expansion $\sum_i W_{ni} - \frac14 \sum_i W_{ni}^2$ gives a second $\frac14 h^{\mathsf T} I h$.

::: proof
All chances and means are under $P_{\theta_0}$. Let $p = p_{\theta_0}$ and $q_n = p_{\theta_0 + h_n/\sqrt n}$, and let $g(x) = h^{\mathsf T} s(x)$. By @prop:cgla-dqm-score $E g(X_1) = 0$ and $E g(X_1)^2 = h^{\mathsf T} I h$. The central limit theorem (@thm:lind-multivariate) gives @eq:cgla-delta. The variable $W_{ni} \ge -2$ is defined where $p(X_i) > 0$, so with chance $1$.

*Step 1.* We show that
$$ e_n = E \big( \sqrt n \, W_{n1} - g(X_1) \big)^2 \to 0 . $$ {#eq:cgla-w-close}
We multiply the integral in @eq:cgla-dqm, taken over $\{p > 0\}$ and with $h_n/\sqrt n$ for $h$, by $4n$. This gives $E \big( \sqrt n \, W_{n1} - h_n^{\mathsf T} s(X_1) \big)^2 = 4n \cdot o(\lvert h_n \rvert^2/n) \to 0$. Also $E \big( (h_n - h)^{\mathsf T} s(X_1) \big)^2 \to 0$.

*Step 2.* The mean of $W_{n1}$ is $2 \int \sqrt{q_n p} \, d\mu - 2 = - H^2(P_{\theta_0 + h_n/\sqrt n}, P_{\theta_0})$. By @eq:cgla-hellinger $E \sum_i W_{ni} \to - \frac14 h^{\mathsf T} I h$. The variance of a sum of independent variables gives
$$ \operatorname{Var} \Big( \sum_{i=1}^n W_{ni} - h^{\mathsf T} \Delta_n \Big) \le n \, E \Big( W_{n1} - \frac{g(X_1)}{\sqrt n} \Big)^2 = e_n \to 0 . $$
By Chebyshev's inequality
$$ \sum_{i=1}^n W_{ni} = h^{\mathsf T} \Delta_n - \tfrac14 h^{\mathsf T} I h + o_P(1) . $$ {#eq:cgla-w-sum}

*Step 3.* By the Cauchy-Schwarz inequality and @eq:cgla-w-close
$$ E \big\lvert n W_{n1}^2 - g(X_1)^2 \big\rvert \le \sqrt{e_n} \, \Big( E \big( \sqrt n \, W_{n1} + g(X_1) \big)^2 \Big)^{1/2} \to 0 . $$
So $\sum_i W_{ni}^2$ and $\frac1n \sum_i g(X_i)^2$ differ by $o_P(1)$. The second one goes to $h^{\mathsf T} I h$ by the law of large numbers (@prop:slaw-iid-truncation). Now let $\varepsilon > 0$ and $c_n = \frac12 \varepsilon \sqrt n$. If $\sqrt n \, \lvert W_{n1} \rvert > 2 c_n$, then $\lvert g(X_1) \rvert > c_n$ or $\lvert \sqrt n \, W_{n1} - g(X_1) \rvert > c_n$. Hence
$$ \begin{aligned} P \Big( \max_{i \le n} \lvert W_{ni} \rvert > \varepsilon \Big) &\le n P \big( \sqrt n \, \lvert W_{n1} \rvert > 2 c_n \big) \\ &\le \frac{n}{c_n^2} \Big( E \big[ g(X_1)^2 \, \mathbf{1} \{ \lvert g(X_1) \rvert > c_n \} \big] + e_n \Big) . \end{aligned} $$
Here $n/c_n^2 = 4/\varepsilon^2$, and the bracket goes to $0$ by dominated convergence.

*Step 4.* For $\lvert x \rvert \le \frac12$ write $\ln(1 + x) = x - \frac12 x^2 + x^2 \varrho(x)$. Then $\varrho$ is continuous with $\varrho(0) = 0$. By step 3 the event $\max_i \lvert W_{ni} \rvert \le 1$ has a chance that goes to $1$. On this event all ratios $q_n/p$ at the data are positive, and
$$ \ln \prod_{i=1}^n \frac{q_n}{p}(X_i) = 2 \sum_{i=1}^n \ln \big( 1 + \tfrac12 W_{ni} \big) = \sum_{i=1}^n W_{ni} - \tfrac14 \sum_{i=1}^n W_{ni}^2 + r_n , $$
with $\lvert r_n \rvert \le \frac12 \max_i \lvert \varrho(\frac12 W_{ni}) \rvert \, \sum_i W_{ni}^2$. By step 3 the maximum is $o_P(1)$, and the sum converges in probability. So $r_n = o_P(1)$. With @eq:cgla-w-sum and the limit of the sum of squares we get $h^{\mathsf T} \Delta_n - \frac14 h^{\mathsf T} I h - \frac14 h^{\mathsf T} I h + o_P(1)$. This is @eq:cgla-lan.
:::

::: example ex:cgla-laplace-lan (The Laplace law)
For $\theta_0 = 0$ in @ex:cgla-laplace the theorem says
$$ \sum_{i=1}^n \Big( \lvert X_i \rvert - \Big\lvert X_i - \frac{h}{\sqrt n} \Big\rvert \Big) = \frac{h}{\sqrt n} \sum_{i=1}^n \operatorname{sgn} X_i - \frac{h^2}{2} + o_P(1) . $$
The left side is a function of $h$ with a corner at each point $\sqrt n \, X_i$. In the limit all corners together make a parabola (@fig:cgla-parabola). So a smooth limit does not need a smooth likelihood.
:::

::: figure fig:cgla-parabola {fig=p7-cgla-parabola width=0.98 panels=2}
The logarithm of the likelihood ratio $\ln (dP^n_{h/\sqrt n}/dP^n_0)$ (solid) and its parabola $h \Delta_n - \frac12 h^2$ (dashed) as functions of $h$, for one sample from the Laplace law. (a) $n = 20$. (b) $n = 200$. The marks on the axis are the points $\sqrt n \, X_i$, where the solid curve has corners.
:::

## What follows

::: corollary cor:cgla-linear (Statistics under a local alternative) {lean="none: rests on thm:cgla-lan"}
Let the model have local asymptotic normality at $\theta_0$, with $\Delta_n$ from @eq:cgla-delta, and let $h_n \to h$.

1. The laws $P^n_{\theta_0 + h_n/\sqrt n}$ and $P^n_{\theta_0}$ are mutually contiguous.
2. Let $\psi \colon \mathcal{X} \to \mathbb{R}^m$ with $E_{\theta_0} \psi = 0$ and $E_{\theta_0} \lvert \psi \rvert^2 < \infty$. Let $Y_n = n^{-1/2} \sum_i \psi(X_i) + o_P(1)$ under $\theta_0$. Then under $\theta_0 + h_n/\sqrt n$
$$ Y_n \Rightarrow N \big( E_{\theta_0} [ \psi \, s^{\mathsf T} ] \, h , \; E_{\theta_0} [ \psi \, \psi^{\mathsf T} ] \big) . $$ {#eq:cgla-linear}
:::

::: proof
*Part 1.* By @eq:cgla-lan the logarithm of the ratio converges to $N(-\frac12 \sigma^2, \sigma^2)$ with $\sigma^2 = h^{\mathsf T} I h$. So @cor:cgla-log-normal applies.

*Part 2.* By @thm:lind-multivariate for the vectors $(\psi, s)(X_i)$ the pair $(n^{-1/2} \sum_i \psi(X_i), \Delta_n)$ has a normal limit law under $\theta_0$. By @eq:cgla-lan $Y_n$ and the logarithm of the ratio have a joint normal limit law too, with the covariance $\tau = E_{\theta_0} [\psi \, s^{\mathsf T}] h$. Now use @cor:cgla-shift.
:::

- With $\psi = s$ we get $\Delta_n \Rightarrow N(Ih, I)$ under $\theta_0 + h_n/\sqrt n$. If $I$ is invertible, then $I^{-1} \Delta_n \Rightarrow N(h, I^{-1})$.
- For finitely many vectors $h_1, \ldots, h_J$ the ratios have a joint limit law, since all of them are functions of the same $\Delta_n$ up to $o_P(1)$.
- Every model with the information conditions has local asymptotic normality at each parameter, by @prop:cgla-dqm-sufficient. The uniform laws on $(0, \theta)$ do not have it, as Section 10.9 shows.

::: check chk:cgla-lan
1. Write @eq:cgla-lan for the model $N(\theta, 1)$. How large is the error?
2. Let $h^{\mathsf T} I h = 0$. What does @eq:cgla-lan say about the two laws?
3. In which step of the proof does the condition @eq:cgla-new-mass act?
:::
