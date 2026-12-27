---
title: Summary
---

- The cube of $B_1$ is an integral: $B_1^3 = \int_0^1 3 (B_s^2 + 1 - s) \, dB_s$, since $B_t^3 + 3 (1 - t) B_t$ is a martingale (@eq:mrep-cube). On a path with the seed $2028$, $B_1^3 = 1.5002$ and the left sums end at $1.5335$ (@ex:mrep-cube).
- For the Brownian filtration (@def:mrep-brownian-filtration) every $F \in L^2(\mathcal{F}_T)$ is $\mathbb{E} F + \int_0^T H \, dB$ with one $H \in L^2(B^T)$ (@thm:mrep-ito). The proof shows that the linear span of the exponentials of the path is dense (@lem:mrep-dense). For $F = e^{B_1}$ the integrand is $e^{B_s + (1 - s)/2}$ (@ex:mrep-exp).
- Every martingale and every continuous local martingale of the Brownian filtration is continuous and equals $M_0 + \int H \, dB$ (@thm:mrep-martingale). The integrand of $\mathbf{1}_{\{B_1 > 0\}}$ is $\varphi(B_s/\sqrt{1 - s})/\sqrt{1 - s}$ (@ex:mrep-digital).
- The multiple integrals $I_n(f)$ of symmetric $f \in L^2([0, T]^n)$ satisfy $\mathbb{E} I_n(f) I_m(g) = \delta_{nm} \, n! \langle f, g \rangle$ (@def:mrep-multiple-integral). Products give Hermite polynomials, $I_n(\mathbf{1}_{[0, 1]^n}) = \mathrm{He}_n(B_1)$ (@prop:mrep-hermite), and $\mathrm{He}_3(B_1) = 3 \int_0^1 (B_s^2 - s) \, dB_s$ (@ex:mrep-hermite-three).
- $L^2(\mathcal{F}_T)$ is the orthogonal sum of the chaoses, with $\mathbb{E} F^2 = \sum_n n! \lVert f_n \rVert^2$ (@thm:mrep-chaos). For $e^{B_1 - 1/2} = \sum_n \mathrm{He}_n(B_1)/n!$ the chaos of order $n$ has the second moment $1/n!$, and the cut after the order $4$ leaves the error $0.099742$ in $L^2$ (@ex:mrep-exp-chaos).
- For a cylindrical $F = f(B_{t_1}, \dots, B_{t_n})$ the Malliavin derivative is $D_t F = \sum_i \partial_i f \, \mathbf{1}_{[0, t_i]}(t)$ (@def:mrep-malliavin), and $F = \mathbb{E} F + \int_0^T \mathbb{E}[D_t F \mid \mathcal{F}_t] \, dB_t$ (@thm:mrep-clark-ocone). For $F = B_1^3$ the simulated conditional mean at $(t, b) = (0.5, 0.3)$ is $1.7587$ against $1.77$ (@ex:mrep-cube-clark-ocone).
- Every stopping time of the Brownian filtration is predictable (@prop:mrep-predictable). A coin revealed at the time $1$ gives a martingale $\xi \mathbf{1}_{\{t \ge 1\}}$ of a larger filtration that is not an integral against $B$ (@ex:mrep-larger).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{F}^0_t$ | the natural filtration $\sigma(B_s : s \le t)$ of $B$ | @sec:mrep-ito-representation |
| $L^2(\mathcal{F}_T)$ | the square integrable variables that are measurable for $\mathcal{F}_T$, the functionals of the path up to the time $T$ | @sec:mrep-ito-representation |
| $I_n(f)$ | the multiple Wiener-Itô integral of order $n$ of a symmetric function $f$ | @sec:mrep-chaos |
| $f^{\otimes n}$ | the function $f(s_1) \cdots f(s_n)$ on $[0, T]^n$ | @sec:mrep-chaos |
| $\mathcal{H}_n$ | the Wiener chaos of order $n$, the space of the multiple integrals $I_n(f)$ | @sec:mrep-chaos |
| $\mathrm{He}_n$ | the Hermite polynomial of probability of degree $n$ | @sec:mrep-chaos |
| $D_t F$ | the Malliavin derivative at the time $t$ of a functional $F$ of a Brownian path | @sec:mrep-clark-ocone |
