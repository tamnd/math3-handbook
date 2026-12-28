---
title: Summary
---

- With $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$ and the utility $-1/y$, the best fixed fraction in the stock is $\pi = 0.75$ at every horizon (@ex:hjb-fraction).
- A control is a progressive process with values in $U$. Under @eq:hjb-lipschitz every bounded control and every Lipschitz feedback give one strong solution with all moments (@def:hjb-controlled-diffusion, @prop:hjb-state). The value function is $v = \inf_u J$ (@def:hjb-value-function).
- The dynamic programming principle cuts a problem at $t + h$ (@thm:hjb-dpp, stated). If $v$ is $C^{1, 2}$, the principle and Itô's formula give the Hamilton-Jacobi-Bellman equation $\partial_t v + \inf_u (\mathcal{L}^u v + f) = 0$, $v(T) = g$ (@def:hjb-equation, @prop:hjb-derivation).
- A solution $w$ of polynomial growth is at most every cost, and a Markov control that attains the infimum is optimal, with the value $w$ (@thm:hjb-verification). The proof does not use the principle.
- For the regulator $dX = (a X + b u) \, dt + \sigma \, dB$ with the costs $q x^2 + r u^2$ and $g_T x^2$, the value is $p(t) x^2 + \sigma^2 \int_t^T p$ with the Riccati equation $p' = -2 a p + b^2 p^2 / r - q$, and the feedback $-(b/r) p(t) x$ does not depend on $\sigma$ (@thm:hjb-lqr). With the discount $1$ and $a = 0$, $b = q = r = 1$, the value is $0.618 x^2 + 0.618 \sigma^2$ (@ex:hjb-golden).
- For the utility $y^{1 - \gamma}/(1 - \gamma)$ the optimal fraction is the constant $\pi^* = (\mu - r)/(\gamma \sigma^2)$, and the value is $e^{\lambda (T - t)} \Psi(x)$ (@thm:hjb-merton). The opening numbers give $\pi^* = 0.75$ and $\lambda = -0.0425$ (@ex:hjb-merton-value).
- Itô's formula holds for $C^1$ functions that are piecewise $C^2$ (@lem:hjb-ito-c1). A bounded solution of the variational inequality is the value of the stopping problem, and the first exit from $\{w > g\}$ is optimal (@thm:hjb-stopping-verification).
- The perpetual put with $r = 0.05$, $\sigma = 0.2$ and $K = 100$ is exercised at $x^* = \gamma K/(1 + \gamma) = 71.43$ and is worth $12.32$ at $100$ (@prop:hjb-perpetual-put, @ex:hjb-put). Stopping at another level $\ell \le x$ gives $(K - \ell)(x/\ell)^{-\gamma}$ (@exr:hjb-put-convex).
- The least time $1 - \lvert x \rvert$ to leave $(-1, 1)$ has a corner. It is a viscosity solution of $\lvert v' \rvert - 1 = 0$, and $\lvert x \rvert - 1$ is not (@def:hjb-viscosity-solution, @ex:hjb-kink). The value is the only bounded and uniformly continuous viscosity solution (@thm:hjb-value-viscosity, @thm:hjb-comparison, both stated).
- Without noise, with $b = u$ and $f = \frac12 \lvert u \rvert^2$, the value is the Hopf-Lax formula. With the noise $\sqrt{\varepsilon} \, dB$, the transform of Cole and Hopf gives $v_\varepsilon$, which tends to the Hopf-Lax value as $\varepsilon \to 0$ (@eq:hjb-cole-hopf, @ex:hjb-vanishing).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $U$ | the control set, a closed subset of $\mathbb{R}^k$ | @sec:hjb-controlled |
| $b(x, u)$, $\sigma(x, u)$ | the drift and the diffusion matrix of the controlled state | @sec:hjb-controlled |
| $f(x, u)$, $g(x)$ | the running cost and the final cost | @sec:hjb-controlled |
| $X^{t, x, u}$ | the state from $x$ at the time $t$ under the control $u$ | @sec:hjb-controlled |
| $J(t, x; u)$ | the mean cost $\mathbb{E} [\int_t^T f(X_s, u_s) \, ds + g(X_T)]$ | @sec:hjb-controlled |
| $v(t, x)$ | the value function $\inf_u J(t, x; u)$ | @sec:hjb-controlled |
| $\alpha$ | a Markov control, a feedback $u_s = \alpha(s, X_s)$ | @sec:hjb-controlled |
| $\mathcal{L}^u$ | the generator $b(x, u) \cdot \nabla + \frac12 \operatorname{tr}(\sigma \sigma^{\top}(x, u) D^2)$ | @sec:hjb-dpp |
| $H(x, p, A)$ | the Hamiltonian $\inf_u (b \cdot p + \frac12 \operatorname{tr}(\sigma \sigma^{\top} A) + f)$ | @sec:hjb-dpp |
| $p(t)$, $c(t)$ | the solution of the Riccati equation and $c(t) = \sigma^2 \int_t^T p(s) \, ds$ | @sec:hjb-lqr |
| $\Psi(y)$ | the utility $y^{1 - \gamma}/(1 - \gamma)$ | @sec:hjb-merton |
| $\gamma$ | the relative risk aversion in Section 10.6, and $2 r / \sigma^2$ in Section 10.7 | @sec:hjb-merton |
| $\pi$, $\pi^*$ | the fraction of wealth in the stock, and the optimal fraction $(\mu - r)/(\gamma \sigma^2)$ | @sec:hjb-merton |
| $\lambda$ | the rate $(1 - \gamma)(r + (\mu - r)^2/(2 \gamma \sigma^2))$ in the value of Merton | @sec:hjb-merton |
| $V(x)$ | the value of a stopping problem | @sec:hjb-stopping |
| $x^*$ | the exercise level $\gamma K/(1 + \gamma)$ of the perpetual put | @sec:hjb-stopping |
| $v_\varepsilon$ | the value with the noise $\sqrt{\varepsilon} \, dB$, given by the transform of Cole and Hopf | @sec:hjb-link-hamilton-jacobi |
