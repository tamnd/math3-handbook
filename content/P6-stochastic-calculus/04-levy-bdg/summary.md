---
title: Summary
---

- Lévy's characterization: continuous local martingales $M^1, \dots, M^d$ from $0$ with $\langle M^i, M^j \rangle_t = \delta_{ij} t$ form a Brownian motion in $\mathbb{R}^d$ (@thm:bdg-levy). The proof shows with Itô's formula that $\exp(i u \cdot M_t + \lvert u \rvert^2 t/2)$ is a martingale, bounded on each interval $[0, T]$. So $\int \operatorname{sgn}(B) \, dB$ is a Brownian motion (@ex:bdg-sgn-bm), and a simulation of $10000$ paths gives $\mathbb{P}(Y_1 \le 1) = 0.8437$ against $\Phi(1) = 0.8413$ (@ex:bdg-sgn-sample).
- Every continuous local martingale is a time-changed Brownian motion: if $\langle M \rangle_\infty = \infty$, then $M_t = W_{\langle M \rangle_t}$ with the Brownian motion $W_s = M_{\tau_s}$ (@thm:bdg-dds). The path of $M$ is constant exactly where the bracket is (@lem:bdg-constancy). $M$ converges where $\langle M \rangle_\infty < \infty$ and oscillates between $-\infty$ and $\infty$ elsewhere (@cor:bdg-dds-convergence).
- An analytic map sends complex Brownian motion to complex Brownian motion with the clock $\int \lvert f'(Z_s) \rvert^2 \, ds$ (@thm:bdg-conformal). From $i$ the exit point of the upper half plane is Cauchy (@prop:bdg-cauchy-exit), and it falls in $[-1, 1]$ with probability $\frac12$; $100000$ walks on spheres give $0.4990$ (@ex:bdg-cauchy-half).
- The good-λ inequalities compare the tails of $M^*_\infty$ and $\langle M \rangle_\infty^{1/2}$ (@lem:bdg-good-lambda). They give the Burkholder-Davis-Gundy inequality $c_p \, \mathbb{E} \langle M \rangle_\tau^{p/2} \le \mathbb{E} (M^*_\tau)^p \le C_p \, \mathbb{E} \langle M \rangle_\tau^{p/2}$ for all $p > 0$ (@thm:bdg-bdg). For $p \ge 2$ Itô's formula gives the upper constant $K_p^{p/2}$ (@eq:bdg-ito-bound).
- If $\mathbb{E} \langle M \rangle_\infty^{1/2} < \infty$, then $M$ is a uniformly integrable martingale (@cor:bdg-martingale-criterion). So the hitting time $T$ of $1$ has $\mathbb{E} T^{1/2} = \infty$ (@ex:bdg-hitting-sqrt).
- For Brownian motion on $[0, 1]$, $\mathbb{E} \sup B = \sqrt{2/\pi} = 0.7979$ and $\mathbb{E} \sup \lvert B \rvert = \sqrt{\pi/2} = 1.2533$ (@eq:bdg-sup-mean, @prop:bdg-sup-abs). The second comes from the exit time $\tau$ of $(-1, 1)$, with $B^*_1$ equal in law to $\tau^{-1/2}$ and $\mathbb{E} e^{-\lambda \tau} = 1/\cosh \sqrt{2 \lambda}$. Bridge maxima on $100$ grid steps give $0.7967$ and $1.2535$ (@ex:bdg-sup-values), and $20000$ simulated exit times give $\mathbb{E} \tau = 0.9950$ (@ex:bdg-exit-time).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tau_s$ | the inverse $\inf\{t : \langle M \rangle_t > s\}$ of the bracket of a continuous local martingale $M$ | @sec:bdg-dds |
| $W_s$ | the Brownian motion $M_{\tau_s}$ of the time change | @sec:bdg-dds |
| $Z_t$ | a complex Brownian motion $B^1_t + i B^2_t$ | @sec:bdg-conformal |
| $M^*_t$ | the running maximum $\sup_{s \le t} \lvert M_s \rvert$ of a continuous local martingale $M$ | @sec:bdg-inequalities |
| $c_p$ | the lower constant of the Burkholder-Davis-Gundy inequality, with the upper constant $C_p$ | @sec:bdg-inequalities |
| $B^*_1$ | the maximum $\sup_{s \le 1} \lvert B_s \rvert$ of a Brownian motion $B$ on $[0, 1]$ | @sec:bdg-consequences |
