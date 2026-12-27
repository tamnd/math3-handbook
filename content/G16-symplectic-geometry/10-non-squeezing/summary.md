---
title: Summary
---

- A symplectic embedding is an injective smooth map with $\varphi^*\omega = \omega_0$ between sets of the same dimension (@def:nsqz-embedding).
- If $B^{2n}(r)$ has a symplectic embedding in $Z(R)$, then $r \le R$ (@thm:nsqz-gromov). So the shadow of a moved ball fits into no smaller disc (@cor:nsqz-shadow), and cylinders of different radii are not symplectomorphic (@cor:nsqz-cylinders).
- Maps that keep only the volume can squeeze, and so can symplectic maps over a plane with $\omega_0 = 0$ (@prop:nsqz-flexible).
- Gromov's proof puts a holomorphic sphere of the area $\pi R^2 + \varepsilon$ through the center of the ball (@sec:nsqz-curves).
- A function with compact support in $Z(1)$ that has its maximum $m > \pi$ on an open set, with $0 \le H \le m$, has an orbit of period $1$ that is not constant (@thm:nsqz-periodic). On a ball with $\pi r^2 > \pi$ there is a function without such an orbit, and this gives the theorem (@prop:nsqz-periodic-implies).
- Orbits of period $1$ are the critical points of the action. On Fourier sums its quadratic part is $\pi\sum_k k|x_k|^2$ (@lem:nsqz-action), and $\int|x|^4 \le (\sum_k k|x_k|^2)^2$ on $E_N^+$ (@lem:nsqz-l4).
- The extended function $K$ is $m - H$ inside and grows like $(\pi + \varepsilon)q$ outside. Orbits outside have an action of at most $0$ (@lem:nsqz-outside). The action is at least $\beta > 0$ on $\Gamma_N$ and at most $0$ on $\partial\Sigma_N$ (@lem:nsqz-linking-values).
- The gradient flow cannot pull $\Sigma_N$ off $\Gamma_N$ (@lem:nsqz-intersection). So there are critical points with values between $\beta$ and $\pi\rho^2$, for each $N$ (@prop:nsqz-critical-points).
- These points have a uniform limit, and it is the orbit (@prop:nsqz-limit).
- Two disjoint balls in $B^{2n}(R)$ satisfy $r_1^2 + r_2^2 \le R^2$ (@thm:nsqz-two-balls). In $B^4$ the best packings by $k$ equal balls are known for each $k$ (@thm:nsqz-packing-numbers).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $E_N$ | the loops $\sum_k x_ke^{-2\pi ikt}$ with $\lvert k\rvert \le N$ | @sec:nsqz-loops |
| $E_N^+$ | the part of $E_N$ with $k > 0$ | @sec:nsqz-loops |
| $E^0$ | the constant loops | @sec:nsqz-loops |
| $E_N^-$ | the part of $E_N$ with $k < 0$ | @sec:nsqz-loops |
| $P_N$ | the projection of continuous loops on $E_N$ | @sec:nsqz-loops |
| $\lVert . \rVert_2$ | the norm by the integral of $\lvert x\rvert^2$ | @sec:nsqz-loops |
| $\lVert . \rVert$ | the norm of a loop with the weights $2\pi\lvert k\rvert$ | @sec:nsqz-loops |
| $\Phi$ | the action $\int_x\lambda - \int K(x)$ of a loop $x$ | @sec:nsqz-loops |
| $\Phi_N$ | the restriction of $\Phi$ to $E_N$ | @sec:nsqz-loops |
| $q$ | the quadratic form $\lvert z_1\rvert^2 + M^{-2}\sum_{j \ge 2}\lvert z_j\rvert^2$ | @sec:nsqz-extension |
| $K$ | the function $m - H$ inside $\{ q < 1 \}$ and $f(q)$ outside | @sec:nsqz-extension |
| $\Gamma_N$ | the small sphere in $E_N^+$ | @sec:nsqz-extension |
| $\Sigma_N$ | the large half ball | @sec:nsqz-extension |
| $\beta$ | the lower bound of $\Phi$ on $\Gamma_N$ | @sec:nsqz-extension |
| $\rho$ | the size of $\Sigma_N$ | @sec:nsqz-extension |
| $\kappa$ | the distance of the frequencies at infinity from resonance | @sec:nsqz-linking |
