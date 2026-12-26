---
title: Exercises
---

::: exercise exr:ssde-ou-solve {level=1}
Solve $dX_t = -X_t \, dt + dB_t$ from $X_0 = x$ by the product rule for $e^t X_t$, without quoting @prop:ssde-ou, and find $\mathbb{E} X_t$.
:::

::: exercise exr:ssde-gbm-median {level=1}
For geometric Brownian motion @eq:ssde-gbm-solution from $S_0 = s$, show that the median of $S_t$ is $s e^{(\mu - \sigma^2/2) t}$, and that $\mathbb{P}(S_t > \mathbb{E} S_t) \to 0$ as $t \to \infty$ for every $\sigma \ne 0$.
:::

::: exercise exr:ssde-ou-variance {level=1}
For the solution of $dX_t = -\theta X_t \, dt + \sigma \, dB_t$ from $x$, compute $\operatorname{Cov}(X_s, X_t)$ for $s \le t$, and check that it tends to $\frac{\sigma^2}{2\theta} e^{-\theta (t - s)}$ as $s \to \infty$ with $t - s$ fixed.
:::

::: exercise exr:ssde-bridge-half {level=1}
From @eq:ssde-bridge and the Itô isometry, show that $\operatorname{Var} X_{1/2} = \frac14$, and compare with the covariance of @def:gpr-bridge.
:::

::: exercise exr:ssde-linear-gronwall {level=2}
Let $X$ and $X'$ be two solutions of $dX = (\alpha X + \beta) \, dt + \gamma X \, dB$ from the same $\xi$. Apply Itô's formula to $\Delta^2$ with $\Delta = X - X'$, stopped when $\lvert \Delta \rvert$ reaches $N$, and prove $X = X'$ with @lem:ssde-gronwall.
:::

::: exercise exr:ssde-picard-hermite {level=2}
For $dX = X \, dB$ from $1$, compute the Picard iterates $X^1$ and $X^2$ of @thm:ssde-existence. With the space-time polynomials $H_k$ of @ex:itof-space-time, show that $\partial_x H_{k + 1} = (k + 1) H_k$ and $\int_0^t H_k(s, B_s) \, dB_s = H_{k + 1}(t, B_t)/(k + 1)$. Deduce $X^n_t = \sum_{k \le n} H_k(t, B_t)/k!$, and identify the limit.
:::

::: exercise exr:ssde-linear-noise {level=2}
Show that the solution of @eq:ssde-linear from $\xi$ is
$$ X_t = U_t \Big( \xi + (\beta - \gamma \delta) \int_0^t U_s^{-1} \, ds + \delta \int_0^t U_s^{-1} \, dB_s \Big) , $$
with $U$ as in Section 5.6. Where does the term $-\gamma \delta$ come from?
:::

::: exercise exr:ssde-cir-moments {level=2}
Let $X \ge 0$ solve @eq:ssde-cir from $x$, and assume $\mathbb{E} \sup_{s \le t} X_s^2 < \infty$ for all $t$. Find $\mathbb{E} X_t$ and $\mathbb{E} X_t^2$, and the limits as $t \to \infty$.
:::

::: exercise exr:ssde-cubic {level=2}
Show with $V(x) = 1 + x^2$ that $dX = -X^3 \, dt + dB$ does not explode, although its drift does not grow at most linearly. Does $dX = X^3 \, dt + dB$ pass the same test?
:::

::: exercise exr:ssde-flow-constant {level=2}
Find the flow of $dX = b \, dt + dB$ with a constant $b$, and of $dX = -X \, dt + dB$. Show that in both cases $x \mapsto X^x_t$ is a homeomorphism of $\mathbb{R}$ for every $t$ and every $\omega$.
:::

::: exercise exr:ssde-em-gbm-formula {level=2}
For the scheme of Euler and Maruyama with $n$ steps of length $h = T/n$ for @eq:ssde-gbm-equation, show $S^h_T = S_0 \prod_k (1 + \mu h + \sigma \Delta B_k)$ and
$$ \mathbb{E} \lvert S_T - S^h_T \rvert^2 = S_0^2 \Big( e^{(2\mu + \sigma^2) T} - 2 e^{\mu T} \big( 1 + (\mu + \sigma^2) h \big)^n + \big( (1 + \mu h)^2 + \sigma^2 h \big)^n \Big) . $$
Deduce that the error is $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2} \, (1 + O(h))$.
:::

::: exercise exr:ssde-lamperti {level=2}
Let $d = m = 1$, let $\sigma > 0$ be in $C^1$, let $F(x) = \int_0^x dy/\sigma(y)$, and let $X$ solve $dX = b(X) \, dt + \sigma(X) \, dB$. Show that $Y = F(X)$ solves an equation with the diffusion coefficient $1$, and find its drift. For geometric Brownian motion, where $\sigma(x) = \sigma x$ vanishes at $0$, carry out the same computation on $(0, \infty)$ with $F(x) = (\log x)/\sigma$.
:::

::: exercise exr:ssde-cube {level=3}
Show that $X = 0$ and $X = B^3$ both solve $dX = 3 X^{1/3} \, dt + 3 X^{2/3} \, dB$ from $0$, with real cube roots. Which hypothesis of @thm:ssde-yamada fails?
:::

::: exercise exr:ssde-cir-feller {level=3}
Let $X$ solve @eq:ssde-cir from $x > 0$ with $\nu = 2\kappa\theta/\sigma^2 \ge 1$, and assume that $X \ge 0$. For $0 < a < x < b$ let $T_a$ and $T_b$ be the hitting times of $a$ and $b$. Show that $T_a \wedge T_b < \infty$ almost surely, that $\mathbb{P}(T_a < T_b) = (s(b) - s(x))/(s(b) - s(a))$ with the function $s$ of @ex:ssde-cir, and that $X$ never reaches $0$.
:::

::: exercise exr:ssde-ou-markov {level=3}
Prove the Markov property of the Ornstein-Uhlenbeck process directly from @eq:ssde-ou: write $X_{t + s}$ as $e^{-\theta s} X_t$ plus an integral over $[t, t + s]$, and find $P_s f(x)$ explicitly.
:::

::: exercise exr:ssde-holder-alpha {level=4}
Let $\sigma(x) = \lvert x \rvert^\alpha$ with $0 < \alpha < 1$, and consider $dX = \sigma(X) \, dB$ from $0$.
1. For $\alpha \ge \frac12$, show that $X = 0$ is the only solution.
2. For $\alpha < \frac12$, let $W$ be a Brownian motion from $0$, let $A_t = \int_0^t \lvert W_s \rvert^{-2\alpha} \, ds$, and let $X_t = W_{A^{-1}(t)}$. Show that $X$ solves the equation for the Brownian motion $\beta = \int \lvert X \rvert^{-\alpha} \mathbf{1}_{X \ne 0} \, dX$, and conclude that pathwise uniqueness fails.
:::

::: exercise exr:ssde-em-gbm-mc {level=2 compute=true}
With `GBMErrors` of `examples/P6/sde`, estimate the strong errors at $T = 1$ of the schemes of Euler and Maruyama and of Milstein for geometric Brownian motion with $\mu = 1$, $\sigma = 1$ and $S_0 = 1$, for $h = 2^{-4}, \dots, 2^{-10}$, with $4000$ paths and the seed $6$. Compare with `EulerGBMError`, and fit the slopes.
:::

::: exercise exr:ssde-gronwall-lean {level=2 lean=true}
Let $f : \mathbb{R} \to \mathbb{R}$ be differentiable with $\lvert f'(t) \rvert \le K \lvert f(t) \rvert$ for all $t$. Prove in Lean with Mathlib that $\lvert f(t) \rvert \le \lvert f(0) \rvert e^{K t}$ for $t \in [0, T]$, with `norm_le_gronwallBound_of_norm_deriv_right_le`.
:::

## Talk about it

- A model of a price says that the mean grows like $e^{\mu t}$ while almost every path tends to $0$ when $\mu < \frac12 \sigma^2$. Which of the two would you report to someone who holds the stock for thirty years?
- Picard's iteration proves existence for ordinary and for stochastic equations. Which step of the proof of @thm:ssde-existence has no counterpart for ordinary equations?
- The noise $\sqrt{\lvert x \rvert}$ is harmless in @thm:ssde-yamada, while the drift $\sqrt{\lvert x \rvert}$ destroys uniqueness. How can noise make a problem better behaved?
- Project: with `EulerMaruyama` of `examples/P6/sde`, simulate the equation of Cox, Ingersoll and Ross with $\kappa = \theta = 1$ and $\sigma = 2$. What happens when a step goes below $0$, and how would you change the scheme?
