---
title: Summary
---

- $\zeta(s) = X(s) \zeta(1 - s)$. The zeros outside the [[critical-strip|critical strip]] are $-2, -4, \dots$, and the others are symmetric about the real axis and the critical line (@prop:anzf-zeros).
- For a $C^2$ function with decay, $\sum f(n + x) = \sum \hat f(n) e(nx)$ (@thm:anzf-poisson). This gives $\theta(\frac1t) = \sqrt t \, \theta(t)$, also with a shift (@cor:anzf-theta-shift).
- $\zeta(s)$ is a sum of $N$ powers, a few terms with Bernoulli numbers and an error with an explicit bound (@thm:anzf-zeta-em). For $|t| \le 2x$ the sum over $n \le x$ and one more term give it up to $O(x^{-\sigma})$ (@lem:anzf-approximation).
- $\log\Gamma(z) = (z - \frac12) \log z - z + \frac12 \log 2\pi + O_\delta(\frac{1}{|z|})$ in the sector $|\arg z| \le \pi - \delta$ (@thm:anzf-stirling). So $|X(s)|$ has the size $(\frac{|t|}{2\pi})^{1/2 - \sigma}$ (@prop:anzf-factor-size).
- A function of moderate growth in a strip is bounded by its bound on the edges (@thm:anzf-phragmen-lindelof). So $\zeta(\frac12 + it) = O_\varepsilon(|t|^{1/4 + \varepsilon})$ (@thm:anzf-convexity).
- Near $\sigma = 1$, $\zeta$ is $O(\log|t|)$ and $\zeta'$ is $O(\log^2|t|)$ (@prop:anzf-near-one).
- $\xi(s) = \frac12 e^{Bs} \prod_\rho (1 - \frac s\rho) e^{s/\rho}$, and there are infinitely many nontrivial zeros (@thm:anzf-product, @cor:anzf-infinitely-many).
- $\frac{\zeta'}{\zeta}$ is a sum over the zeros and simple terms, with $B = \frac12 \log 4\pi - 1 - \frac\gamma2$ (@cor:anzf-log-derivative).
- For $\sigma > \frac12$ the mean of $|\zeta(\sigma + it)|^2$ is $\zeta(2\sigma)$ (@thm:anzf-mean-square).
- $\zeta'(0) = -\frac12 \log 2\pi$, and there is no nontrivial zero with $|\gamma_\rho| \le 14$ (@prop:anzf-no-low-zero). The zeros $14.1347$, $21.0220$, $25.0109$ and others are changes of sign of $Z(t)$.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $X(s)$ | the factor in $\zeta(s) = X(s) \zeta(1 - s)$ | 2.1 |
| $\rho = \beta_\rho + i\gamma_\rho$ | a nontrivial zero | 2.1 |
| $\hat f(\xi)$ | $\int f(x) e(-\xi x) \, dx$ | 2.2 |
| $\tilde B_k(x)$ | periodic Bernoulli function | 2.3 |
| $T_k(s, N)$ | term of the Euler-Maclaurin formula | 2.3 |
| $\log\Gamma(z)$ | the logarithm that is real for $z > 0$ | 2.4 |
| $\xi(s)$ | Riemann's xi function | 2.6 |
| $B$ | constant in the product, $-0.0230957\ldots$ | 2.6 |
| $Z(t)$, $\vartheta(t)$ | Hardy's function and its angle | 2.8 |
