---
title: Likelihood intervals
---

The Wald interval replaces the [[log-likelihood]] by a parabola at its top. When the log-likelihood is skewed, the parabola is a poor guide. A second interval uses the log-likelihood itself: it keeps the values of $\theta$ whose likelihood is not much below the maximum. Chapter 4 used this idea for the [[profile-likelihood|profile likelihood]] (@def:mle-profile), with the number 1.92. This section explains the number.

::: definition def:cint-likelihood-interval (Likelihood interval)
Let $\hat\theta_n$ maximize the log-likelihood $\ell_n$. The **likelihood interval** with the level $1 - \alpha$ is the set
$$ \bigl\{ \theta \in \Theta : 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\theta)\bigr) \le \chi^2_{1, \alpha} \bigr\} . $$
For $\alpha = 0.05$, $\chi^2_{1, 0.05} = 3.841 = 1.96^2$, so the set keeps the $\theta$ with $\ell_n(\theta) \ge \ell_n(\hat\theta_n) - 1.92$.
:::

::: lean def:cint-likelihood-interval
:::

If $\ell_n$ is concave, as in an exponential family (Chapter 3), the set is an interval. In general it may be a union of intervals, and the name is a habit.

::: proposition prop:cint-likelihood-asymptotic (The likelihood interval has the asymptotic level) {lean="none: rests on thm:mle-asymptotic-normal"}
Under the conditions of @thm:mle-asymptotic-normal, with $\theta_0$ the true value,
$$ P_{\theta_0}\Bigl( 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\theta_0)\bigr) \le \chi^2_{1,\alpha} \Bigr) \to 1 - \alpha . $$
:::

::: proof
Let $B_n$ be the event of the proof of @thm:mle-asymptotic-normal, on which $S_n(\hat\theta_n) = 0$ and $|\hat\theta_n - \theta_0| < \delta$; $P(B_n) \to 1$. On $B_n$, Taylor's theorem for $\ell_n$ at $\hat\theta_n$ gives a point $\tilde\theta_n$ between $\hat\theta_n$ and $\theta_0$ with
$$ \ell_n(\theta_0) = \ell_n(\hat\theta_n) + 0 + \tfrac12 \ell_n''(\tilde\theta_n)(\theta_0 - \hat\theta_n)^2 . $$
So $\Lambda_n = 2(\ell_n(\hat\theta_n) - \ell_n(\theta_0)) = Y_n \cdot Z_n^2$, where $Z_n = \sqrt{n I(\theta_0)} (\hat\theta_n - \theta_0)$ and $Y_n = -\frac{\ell_n''(\tilde\theta_n)}{n I(\theta_0)}$. Write $-\frac1n\ell_n''(\tilde\theta_n) = -\frac1n S_n'(\theta_0) - (\tilde\theta_n - \theta_0) \frac1n S_n''(\theta_n^{**})$ for a point $\theta_n^{**}$ between, by the mean value theorem. Parts 2 and 3 of that proof show that this tends to $I(\theta_0)$ in probability, so $Y_n \to 1$. Then $\sqrt{Y_n} \to 1$ as well, where $Y_n > 0$, and Slutsky's theorem (@thm:sdist-slutsky) gives $W_n = \sqrt{Y_n} Z_n \to \mathcal N(0, 1)$ in law. Now $\{\Lambda_n \le \chi^2_{1,\alpha}\} = \{|W_n| \le z_{\alpha/2}\}$ on $B_n$, since $\chi^2_{1,\alpha} = z_{\alpha/2}^2$. Its probability tends to $1 - \alpha$, and the events off $B_n$ do not change the limit.
:::

The statistic $2(\ell_n(\hat\theta_n) - \ell_n(\theta_0))$ is the likelihood ratio statistic of Chapter 6. Wilks's theorem there gives its limit law for several parameters.

::: example ex:cint-poisson-likelihood (Kenji's cars)
Kenji counts the cars that pass his window in ten one-minute periods, 12 cars in all. In the Poisson model, $\ell(\lambda) = 12 \ln\lambda - 10\lambda$ up to a constant, and $\hat\lambda = 1.2$. The likelihood interval solves
$$ 12 \ln\frac{\lambda}{1.2} - 10(\lambda - 1.2) \ge -1.92 , $$
which gives $[0.643, 2.013]$ by bisection. The Wald interval is $1.2 \pm 1.96 \sqrt{0.12} = [0.521, 1.879]$, symmetric about 1.2. The likelihood interval is longer on the right, like the log-likelihood (@fig:cint-likelihood). An exact interval for a Poisson mean, built like the Clopper-Pearson interval, is $[0.620, 2.096]$, and the likelihood interval is closer to it.
:::

::: figure fig:cint-likelihood {fig=p2-cint-likelihood width=1}
Kenji's cars: the log-likelihood $\ell(\lambda) - \ell(1.2)$ (accent) and its parabola at the top (dashed), which the Wald interval uses. The horizontal line at $-1.92$ cuts the log-likelihood at 0.643 and 2.013 and the parabola at 0.521 and 1.879.
:::

## Invariance

Let $\psi = g(\theta)$ for a strictly monotone $g$. The likelihood of $\psi$ at $g(\theta)$ is the likelihood of $\theta$, and the maximum is the same. So the likelihood interval for $\psi$ is the image of the interval for $\theta$. For Kenji's cars, the probability of a minute with no car is $e^{-\lambda}$, and its 95 percent likelihood interval is $[e^{-2.013}, e^{-0.643}] = [0.134, 0.526]$. The Wald interval lacks this property: the delta method applied to $e^{-\lambda}$ gives an interval that is not the image of the Wald interval for $\lambda$. We can choose the parameter in which the parabola fits best, but the likelihood interval spares us that choice.

::: pitfall pit:cint-wald-boundary (The Wald interval can leave the parameter space)
With 2 cars in ten minutes, $\hat\lambda = 0.2$ and the Wald interval is $0.2 \pm 0.277$, which contains negative rates. Cutting it at 0 hides the problem but does not fix the coverage. The likelihood interval for the same data is $[0.033, 0.618]$, inside $(0, \infty)$ by construction, since $\ell(\lambda) \to -\infty$ as $\lambda \to 0$.
:::

With several parameters, replace $\ell_n$ by the profile log-likelihood of the parameter of interest. For Sara's ten weights in Chapter 4, the profile interval for $\sigma$ is $[0.85, 2.08]$. The exact interval of @prop:cint-variance-interval for the same data is $[0.904, 2.399]$. The profile interval is too short and shifted to the left: the profile puts the estimate $\bar x$ in place of $\mu$ as if it were the true mean, and so ignores one degree of freedom. With ten values the difference is visible; with a hundred it is small.

::: check chk:cint-likelihood
1. For 7 successes in 20 trials, write the inequality that defines the 95 percent likelihood interval for $p$.
2. Show that the likelihood interval for the exponential rate from $n$ values with the sum $s$ is the image of the interval for the mean $\frac1\lambda$ under $x \mapsto \frac1x$.
3. Why does the likelihood interval for a Poisson mean never contain 0 when the total count is positive?
:::
