---
title: Summary
---

- In the standard stochastic epidemic, $n$ susceptible and $m$ infected persons mix uniformly, each pair makes contacts at the rate $\lambda/n$, and the infectious times are independent with a law $L$ on $[0, \infty)$ (@def:epst-standard). Sellke's construction with exponential thresholds of mean 1 and the pressure $(\lambda/n) \int I$ has the same law of the events and of the final size (@thm:epst-sellke).
- The final size has the law of $\min\{ k \ge 0 : Q_{(k+1)} > (\lambda/n) W_{k+m} \}$, with $W_k = I_1 + \dots + I_k$. So it depends on $\lambda$ and $L$ only through the law of $\lambda I$, and a latent time does not change it (@cor:epst-final-index).
- For thresholds of any law, independent of the $I_j$, and for $\theta \ge 0$, $E[e^{-\theta W_{T'+m}} \varphi(\theta)^{-(T'+m)}] = 1$ (@lem:epst-wald). The numbers $P_k = P(T = k)$ solve the triangular system @eq:epst-final-law, which determines them (@thm:epst-final-law). In floating point numbers of double precision it fails: for $R_0 = 2$ and the exponential law a probability is negative at $n = 60$, and at $n = 100$ the numbers reach the size $10^9$.
- Let $m$ be fixed, $0 < E I < \infty$ and $n \to \infty$. Then $P(T_n = k) \to P(N_m = k + m)$ for the branching process with the mixed Poisson offspring law of mean $R_0$. If $R_0 \le 1$, $T_n$ converges in law and is bounded in probability. If $R_0 > 1$, then for $0 < \varepsilon < z$, $P(T_n \le \varepsilon n) \to q^m$ and $P(|T_n/n - z| < \varepsilon) \to 1 - q^m$ (@thm:epst-threshold).
- For $R_0 > 1$, $q$ is the smallest root of $\varphi(\lambda (1 - s)) = s$. It is $1/R_0$ for an exponential law and $1 - z$ for a constant law, and the constant law gives the smallest $q$ among all laws with the same $R_0$ (@cor:epst-extinction).
- Let $\lambda > 0$, $0 < E I < \infty$ and $m_n/n \to \mu > 0$. Then $T_n/n \to z$ in probability, where $z$ solves @eq:epst-final-mu (@thm:epst-lln). If also $\operatorname{Var} I < \infty$ and $\sqrt n (m_n/n - \mu) \to 0$, then $\sqrt n (T_n/n - z)$ converges in law to $N(0, \sigma^2)$ with $\sigma^2$ of @eq:epst-clt-variance (@thm:epst-clt).
- For a minimal chain on a finite set and $f$ with values in $\mathbb{R}^d$, $f(X_t) - f(X_0) - \int_0^t Q f(X_s) \, ds$ is a martingale, with $E \sup_{s \le t} |M_s|^2 \le 4 t \max_x a(x)$, where $a(x) = \sum_{y \ne x} Q(x, y) |f(y) - f(x)|^2$ (@lem:epst-chain-martingale).
- Let $X_n$ be density-dependent chains (@def:epst-density-dependent), and let $x$ solve $x' = b(x)$ on $[0, t_1]$. If $b$ is Lipschitz on compact subsets of an open set that holds the path, the rates are bounded on compact sets, $b^{(n)} \to b$ uniformly on compact sets and $x_n(0) \to x_0$ in probability, then $\sup_{t \le t_1} |x_n(t) - x(t)| \to 0$ in probability. With global bounds $L$, $B$ and $\Lambda_n$ on a set $D$, the bound @eq:epst-kurtz-bound holds (@thm:epst-kurtz).
- In the SIS chain with the rates $\lambda i (n - i)/n$ and $i$, the mean time to extinction from $k$ persons is $D_1 + \dots + D_k$, and from one person it is @eq:epst-sis-mean (@prop:epst-sis-exact).
- For $0 < \lambda < 1$, $E_1 \tau_n \to \lambda^{-1} \ln(1/(1 - \lambda))$. For $\lambda > 1$, $\frac1n \ln E_1 \tau_n \to \kappa(\lambda) = \ln \lambda - 1 + 1/\lambda > 0$ (@thm:epst-sis).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $n$ | the number of susceptible persons at the start | @sec:epst-sellke |
| $m$ | the number of infected persons at the start | @sec:epst-sellke |
| $\lambda$ | $n$ times the contact rate per pair; in @sec:epst-sis the rate of the SIS chain | @sec:epst-sellke |
| $L$ | the law of the infectious time; in @sec:epst-kurtz a set of jumps and a Lipschitz constant | @sec:epst-sellke |
| $I$ | an infectious time, and the count $I(t)$ of infectious persons | @sec:epst-sellke |
| $\varphi$ | the Laplace transform $\theta \mapsto E e^{-\theta I}$ | @sec:epst-sellke |
| $R_0$ | the basic reproduction number $\lambda E I$ | @sec:epst-sellke |
| $\tau$ | with an index, a random time | @sec:epst-sellke |
| $T$ | the final size, without the first cases | @sec:epst-sellke |
| $Q_{(k)}$ | the thresholds in increasing order | @sec:epst-sellke |
| $W_k$ | the sum $I_1 + \dots + I_k$ | @sec:epst-sellke |
| $A$ | the pressure | @sec:epst-sellke |
| $P_k$ | the probability $P(T = k)$ | @sec:epst-exact-law |
| $\theta_\ell$ | the point $\lambda (n - \ell)/n$ | @sec:epst-exact-law |
| $\xi$ | a variable with the offspring law, mixed Poisson with the mean $\lambda I$ | @sec:epst-threshold |
| $N_m$ | the total progeny of the branching process with $m$ ancestors | @sec:epst-threshold |
| $q$ | the extinction probability of the branching process | @sec:epst-threshold |
| $z$ | the final fraction of a major outbreak | @sec:epst-threshold |
| $C_n(a)$ | the number of thresholds at most $a$ | @sec:epst-threshold |
| $\mu$ | the limit of $m_n/n$ | @sec:epst-final-size-clt |
| $\rho$ | the fraction $1 - z$ that escapes | @sec:epst-final-size-clt |
| $F$ | the function $1 - e^{-a}$; in @sec:epst-kurtz a finite set | @sec:epst-final-size-clt |
| $\sigma^2$ | the variance of the normal limit | @sec:epst-final-size-clt |
| $X_n$, $x_n$ | a density-dependent chain and its density $X_n/n$ | @sec:epst-kurtz |
| $\beta_\ell$ | the rate of the jump $\ell$, divided by $n$ | @sec:epst-kurtz |
| $b$ | the drift; in @sec:epst-sis with an index, a rate of infection | @sec:epst-kurtz |
| $\Delta_n(t)$ | the distance $\lvert x_n(t) - x(t) \rvert$ | @sec:epst-kurtz |
| $E_k$ | the mean for the start $I(0) = k$ | @sec:epst-sis |
| $D_i$ | a term of the mean time in @prop:epst-sis-exact | @sec:epst-sis |
| $\kappa(\lambda)$ | the limit $\ln \lambda - 1 + 1/\lambda$ | @sec:epst-sis |
