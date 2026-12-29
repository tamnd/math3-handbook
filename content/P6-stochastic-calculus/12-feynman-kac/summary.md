---
title: Summary
---

- The time $A_1$ that a Brownian path spends above $0$ on $[0, 1]$ has the arcsine law $\mathbb{P}(A_1 \le a) = \frac2\pi \arcsin \sqrt a$, so $\mathbb{P}(A_1 \le 0.1) = 0.2048$ (@eq:fkac-arcsine). With the seed $121$, $10000$ paths give $0.2083$ (@ex:fkac-arcsine-fraction).
- An Itô diffusion has the generator $\mathcal{L} f = b \cdot \nabla f + \frac12 \operatorname{tr}(a \nabla^2 f)$, and Dynkin's formula holds for it, also with time in the function (@def:fkac-generator, @thm:fkac-dynkin).
- $\partial_t P_t f = P_t \mathcal{L} f$ for $f \in C^2_c$, and a bounded solution of $\partial_t u = \mathcal{L} u$ with $u(0) = f$ is $u(t, x) = \mathbb{E}_x f(X_t)$ (@prop:fkac-backward-derivative, @thm:fkac-backward).
- A solution of polynomial growth of $\partial_t u = \mathcal{L} u - V u$, $u(0) = f$, is $u(t, x) = \mathbb{E}_x[e^{-\int_0^t V(X_s) \, ds} f(X_t)]$ (@thm:fkac-feynman-kac). For $X = B$ and $V, f \in C^2_b$ the mean solves the equation (@thm:fkac-existence), and a source term adds one integral (@cor:fkac-source). For $V(x) = x^2$, $\mathbb{E} \, e^{-\int_0^1 B_s^2 \, ds} = (\cosh \sqrt 2)^{-1/2} = 0.6776$ (@eq:fkac-quadratic).
- Kac's transform $\int_0^\infty e^{-\alpha t} \, \mathbb{E} \, e^{-\lambda A_t} \, dt = 1/\sqrt{\alpha(\alpha + \lambda)}$ gives the arcsine law a second time (@prop:fkac-kac-transform, @thm:fkac-arcsine).
- For a uniformly elliptic diffusion in a bounded domain, the exit time has a finite mean, and a solution of $\mathcal{L} u = -g$, $u = f$ on $\partial D$, is $u(x) = \mathbb{E}_x[f(X_\tau) + \int_0^\tau g(X_s) \, ds]$ (@prop:fkac-exit-finite, @thm:fkac-dirichlet). For the ball, $\mathbb{E}_x \tau = (R^2 - \lvert x \rvert^2)/d$ (@prop:fkac-ball-exit), and on $(-1, 1)$, $\mathbb{E}_0 e^{-\tau} = 0.4591$ (@ex:fkac-exit-laplace).
- The semigroup of an Itô diffusion is a Feller semigroup whose generator is $\mathcal{L}$ on $C^2_c$ (@prop:fkac-feller, @prop:fkac-generator-agrees). A smooth transition density solves the forward equation $\partial_t p = \mathcal{L}^* p$ (@thm:fkac-forward). For $dX = -X \, dt + dB$ from $1$, the law at $t = 1$ is normal with the mean $0.3679$ and the variance $0.4323$ (@ex:fkac-ou-density).
- The Gibbs law $e^{-U}/Z$ is invariant for the Langevin equation $dX = -\nabla U(X) \, dt + \sqrt 2 \, dB$ if $U \in C^3$ has bounded second and third derivatives (@prop:fkac-gibbs). For $U = x^2/2$, $P_t \mathrm{He}_n = e^{-nt} \mathrm{He}_n$ (@eq:fkac-hermite).
- A diffusion run backward in time is again a diffusion. For a constant $a$ its drift at the time $s$ is $-b + a \nabla \log p_{T - s}$, where the score $\nabla \log p_{T - s}$ is the gradient in $x$ of the log density at the time $T - s$ (@thm:fkac-time-reversal).
- For a bounded continuous $V$, $(e^{t\Delta/(2n)} e^{-tV/n})^n f$ is a mean over the values of $B$ at the times $kt/n$, and it tends to the formula of Feynman and Kac (@prop:fkac-product).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_t$ | the time $\int_0^t \mathbf{1}\{B_s > 0\} \, ds$ above $0$ up to $t$ | @sec:fkac-opening |
| $\mathbb{E}_x$, $\mathbb{P}_x$ | the mean and the law for the diffusion from $x$ | @sec:fkac-generator |
| $a$ | the diffusion matrix $\sigma \sigma^T$ | @sec:fkac-generator |
| $\mathcal{L}$ | the generator $b \cdot \nabla + \frac12 \operatorname{tr}(a \nabla^2)$ | @sec:fkac-generator |
| $P_t$ | the semigroup $P_t f(x) = \mathbb{E}_x f(X_t)$ | @sec:fkac-backward |
| $V$ | the potential of the weight $Z_s$ | @sec:fkac-feynman-kac |
| $Z_s$ | the weight $\exp(-\int_0^s V(X_r) \, dr)$ | @sec:fkac-feynman-kac |
| $\tau_D$ | the exit time of $D$ | @sec:fkac-dirichlet |
| $C_0$ | the continuous functions on $\mathbb{R}^d$ that tend to $0$ at infinity | @sec:fkac-semigroups |
| $A$, $D(A)$ | the generator of a Feller semigroup and its domain | @sec:fkac-semigroups |
| $p(t, x, y)$ | the transition density | @sec:fkac-semigroups |
| $\mathcal{L}^*$ | the adjoint $-\nabla \cdot (b \, \cdot) + \frac12 \sum_{i, j} \partial_{ij}(a_{ij} \, \cdot)$ | @sec:fkac-semigroups |
| $U$, $\pi$ | the potential of a Langevin diffusion and its Gibbs law $e^{-U}/Z$ | @sec:fkac-invariant |
| $\mathrm{He}_n$ | the Hermite polynomial of degree $n$ | @sec:fkac-invariant |
