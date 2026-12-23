---
title: Exercises
---

::: exercise exr:anrh-four-points {level=1}
Let $\rho$ be a nontrivial zero. How many different numbers are among $\rho$, $\bar\rho$, $1 - \rho$ and $1 - \bar\rho$? Which of them have the same height?
:::

::: exercise exr:anrh-modulus {level=1}
Show that the Riemann hypothesis holds if and only if $|\rho| = |1 - \rho|$ for all nontrivial zeros.
:::

::: exercise exr:anrh-robin-values {level=1}
Compute both sides of @eq:anrh-robin for $n = 5040$ and $n = 10\,080$. Does one of these numbers disprove the hypothesis?
:::

::: exercise exr:anrh-sign-change {level=1}
Let $Z(a) Z(b) < 0$ with $0 < a < b$. Show that $\zeta$ has a zero of odd order at some $\frac12 + it$ with $a < t < b$. Which zeros on the line do sign changes miss?
:::

::: exercise exr:anrh-lcm {level=2}
Show that part 4 of @cor:anrh-equivalents is equivalent to part 2, also with the weaker error terms.
:::

::: exercise exr:anrh-liouville {level=2}
Let $\lambda(n) = (-1)^{\Omega(n)}$ and $L(x) = \sum_{n \le x} \lambda(n)$. Show that $L(x) = \sum_{d \le \sqrt x} M(x/d^2)$, and find a formula for $M$ in terms of $L$. Conclude that the Riemann hypothesis is equivalent to $L(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ for every $\varepsilon > 0$.
:::

::: exercise exr:anrh-hardy-interval {level=2}
Go through the proof of @thm:anrh-hardy with $[T, T + T^a]$ in place of $[T, 2T]$. For which $a < 1$ does it still give a zero? Which lower bound for $N_0(T)$ follows?
:::

::: exercise exr:anrh-few-zeros {level=2}
Let $0 < \delta < \frac12$. Show that $N(\frac12 + \delta, T) = O_\delta(T)$ by @lem:anrh-littlewood for $\zeta$ and @thm:anzf-mean-square. Do not use @thm:anrh-density.
:::

::: exercise exr:anrh-density-exponent {level=2}
Let $A \ge 2$ and $B$ be constants with $N(\sigma, T) = O(T^{A(1 - \sigma)} \log^B T)$ for $\frac12 \le \sigma \le 1$. Assume the region @eq:anzr-vinogradov-korobov. Show that @eq:anrh-hoheisel holds for each fixed $\theta$ with $1 - \frac1A < \theta < 1$. What does $A = \frac{12}{5}$ give?
:::

::: exercise exr:anrh-lindelof-density {level=2}
Assume the Lindelöf hypothesis. Take $X = T$ in the proof of @thm:anrh-density. Estimate the mean square of $f$ on $\sigma = \frac12$ and on $\sigma = 1 + \frac{1}{\log T}$. The logarithm of a mean square is almost a convex function of $\sigma$. Outline a proof of the density hypothesis [@ingham1937].
:::

::: exercise exr:anrh-least-prime {level=2}
Assume the generalized Riemann hypothesis. Show by @cor:anxf-grh-progressions that there is an absolute $C$ such that for $q \ge 2$ each class prime to $q$ contains a prime $p \le C \varphi(q)^2 \log^4 q$.
:::

::: exercise exr:anrh-moments {level=3}
Assume the Lindelöf hypothesis. Let $\sigma > \frac12$ and an integer $k \ge 1$ be fixed. Show that
$$ \lim_{T \to \infty} \frac1T \int_1^T |\zeta(\sigma + it)|^{2k} \, dt = \sum_{n = 1}^\infty \frac{d_k(n)^2}{n^{2\sigma}} , $$
where $d_k(n)$ is the number of ways to write $n$ as an ordered product of $k$ factors. Start with $\sum d_k(n) n^{-s} e^{-n/N}$ and $N = T^{1/4}$.
:::

::: exercise exr:anrh-hardy-theta {level=3}
This is Hardy's way to his theorem. Let $H(t) = \pi^{-s/2} \Gamma(\frac s2) \zeta(s)$ at $s = \frac12 + it$, and $\omega(z) = \sum_{n \ge 1} e^{-\pi n^2 z}$.

1. Show for $|\alpha| < \frac\pi4$ that $\int_0^\infty H(t) \cosh(\alpha t) \, dt = 2\pi e^{i\alpha/2} \big( \frac12 + \omega(e^{2i\alpha}) \big) - 2\pi \cos\frac\alpha2$.
2. Show that $\frac12 + \omega(i + \delta) = \delta^{-1/2} \big( \omega(\frac{1}{4\delta}) - \omega(\frac1\delta) \big)$. What happens to all derivatives for $\alpha \to \frac\pi4$?
3. Suppose that $H$ has one sign for $t \ge T_0$. Find $\int_0^\infty H(t) \, t^{2n} \cosh\frac{\pi t}{4} \, dt$, and derive a contradiction.
:::

::: exercise exr:anrh-log-zeta-sharp {level=3}
Assume the Riemann hypothesis, and let $\frac12 < \sigma < 1$. Show that $\log \zeta(\sigma + it) = O_{\varepsilon, \sigma}\big( (\log t)^{2 - 2\sigma + \varepsilon} \big)$ for $t \ge 2$.
:::

::: exercise exr:anrh-argument {level=3}
Assume the Riemann hypothesis. Show that $S(t) = O\big( \frac{\log t}{\log\log t} \big)$ for $t \ge 3$ in these steps. Let $y = \sqrt{\log t}$, $\sigma_1 = \frac12 + \frac{2}{\log y}$ and $f(\sigma) = \sum_\rho \operatorname{Re} \frac{1}{s - \rho}$.

1. Integrate $-\frac{\zeta'}{\zeta}(s + w) \, \frac{y^{2w} - y^w}{w^2 \log y}$ over $\operatorname{Re} w = 2$, and move the line to the left. Find a sum over $n \le y^2$ and a sum over zeros.
2. Show that $f(\sigma_1) = O(\log t)$, and bound $\frac{\zeta'}{\zeta}(s)$ for $\sigma \ge \sigma_1$.
3. Integrate from $\sigma = \frac12$ to $\infty$.
:::

::: exercise exr:anrh-montgomery {level=4 source=montgomery1973}
1. Show that $\frac{4}{4 + u^2} = \int_{-\infty}^\infty e^{-2|v|} e^{iuv} \, dv$. Conclude that $F(\alpha, T)$ in @eq:anrh-pair is real, even in $\alpha$ and never negative.
2. Read the paper. How does the theorem for $|\alpha| < 1$ imply that at least two thirds of the zeros are simple, if the Riemann hypothesis holds?
:::

::: exercise exr:anrh-compute {level=2 compute=true}
Write your own program for @alg:anrh-hardy-z and @alg:anrh-turing. Prove $N(200) = 79$, $N(300) = 138$ and $N(1000) = 649$. How far above $T$ must $x_m$ be?
:::

::: exercise exr:anrh-lean {level=2 lean=true}
Mathlib states the Riemann hypothesis as `RiemannHypothesis`. Prove in Lean that it implies: each zero of $\zeta$ with $0 < \operatorname{Re} s < 1$ has the real part $\frac12$.
:::

## Talk about it

- Which evidence for the hypothesis convinces you most: the computed zeros, Hardy's theorem or the bounds for $N(\sigma, T)$?
- Many papers start with "assume the Riemann hypothesis". What is such a theorem worth if the hypothesis is false?
- Project: compute the spacings @eq:anrh-spacing near a larger height, and compare their histogram with @fig:anrh-spacing.
