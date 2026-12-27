---
title: Summary
---

- The transform of a locally integrable $f$ is a limit of integrals over $[0, T]$. If it converges at $s_0$, it converges for $\operatorname{Re} s > \operatorname{Re} s_0$, uniformly in sectors, and $F$ is holomorphic there (@thm:lopc-abscissa). The abscissa of convergence can be smaller than that of absolute convergence (@ex:lopc-abscissa).
- If $F$ converges at $s_0$ and $F(s_0 + n\ell) = 0$ for one $\ell > 0$ and all $n \ge 1$, then $f = 0$ almost everywhere (@thm:lopc-lerch). So a transform determines its function (@cor:lopc-unique).
- A convolution goes to a product (@thm:lopc-convolution). The limit of $f$ at $\infty$ gives the limit of $sF(s)$ at 0, and the limit of $f$ at 0 gives that of $sF(s)$ at $\infty$ (@prop:lopc-limits). The reverse is false without a condition.
- The integral of $\frac{1}{2\pi i} e^{st} F(s)$ over a vertical line gives the mean of $f(t+)$ and $f(t-)$, if $f$ has bounded variation near $t$ (@thm:lopc-bromwich). If $F$ is small on large half circles, the residues of $e^{st} F(s)$ give $f$ (@prop:lopc-residues). A cut gives an integral around it (@ex:lopc-bessel-loop).
- $\frac{(-1)^n}{n!} \big( \frac nt \big)^{n+1} F^{(n)}\big( \frac nt \big)$ tends to $f(t)$ where $f$ is continuous. The error is about $\frac1n \big( t f'(t) + \frac{t^2}{2} f''(t) \big)$ (@thm:lopc-post-widder).
- The functions with $(-1)^n F^{(n)} \ge 0$ on $(0, \infty)$ for all $n$ are the transforms of the positive measures on $[0, \infty)$ whose transform is finite for all $s > 0$ (@thm:lopc-bernstein).
- Expansions in powers of $\frac1s$ and into partial fractions make Heaviside's rules into statements on $F$ (@prop:lopc-heaviside). The integral of order $\alpha$ has the factor $s^{-\alpha}$, and $I^\alpha I^\beta = I^{\alpha + \beta}$ (@prop:lopc-fractional). Abel's equation has one solution, with an explicit formula (@thm:lopc-abel-equation).
- $\frac1s e^{-x\sqrt s}$ is the transform of $\operatorname{erfc}\big( \frac{x}{2\sqrt t} \big)$, the temperature in a half-line with a hot end (@prop:lopc-heat).
- If the first singularity of $F$ is at 0 and $F(s) \sim \sum a_n s^{\lambda_n - 1}$ there, then $f(t) \sim \sum \frac{a_n}{\Gamma(1 - \lambda_n)} t^{-\lambda_n}$ for large $t$, under the conditions of @thm:lopc-large-time. Look for other singular points first (@pit:lopc-other-singularities).
- For numbers one bends the line to the left and uses the trapezoidal rule (@ex:lopc-talbot). All singular points of $F$ must stay on the left side of the contour (@pit:lopc-talbot-poles).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{L}$ | the Laplace transform of a function $f$ on $[0, \infty)$, with the values $F(s)$ | @sec:lopc-opening |
| $\sigma_c$, $\sigma_a$ | the abscissas of convergence and of absolute convergence | @sec:lopc-opening |
| $S_\delta$ | the sector $\lvert\operatorname{Arg}(s - s_0)\rvert \le \frac\pi2 - \delta$ with its vertex $s_0$ | @sec:lopc-opening |
| $\Phi(t)$ | the integral of $e^{-s_0 u} f(u)$ over $[0, t]$ | @sec:lopc-opening |
| $\rho(t)$ | the integral of $e^{-s_0 u} f(u)$ over $[t, \infty)$ | @sec:lopc-opening |
| $f * g$ | the convolution on $[0, \infty)$ | @sec:lopc-rules |
| $L_n f(t)$ | the approximation of $f(t)$ by Post and Widder | @sec:lopc-post-widder |
| $k_n(v)$ | the gamma density in the formula of Post and Widder | @sec:lopc-post-widder |
| $\mu$ | the measure in Bernstein's theorem | @sec:lopc-monotone |
| $p$ | the symbol of Heaviside for $\frac{d}{dt}$ | @sec:lopc-operational |
| $I^\alpha f$ | the integral of order $\alpha > 0$ from 0 | @sec:lopc-operational |
| $\operatorname{erfc}$ | the complementary error function | @sec:lopc-heat |
| $H_{r,\eta}$ | the loop around the negative axis | @sec:lopc-heat |
| $N$ | the number of nodes of Talbot's rule | @sec:lopc-talbot |
| $s(\theta_k)$ | the nodes of Talbot's rule on the contour | @sec:lopc-talbot |
