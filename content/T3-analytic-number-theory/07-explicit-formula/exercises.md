---
title: Exercises
---

::: exercise exr:anxf-kernel-one {level=1}
Let $b > 0$ and $T > 0$. Compute $\frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{ds}{s}$ exactly, and show that it tends to $\frac12$ for $T \to \infty$. Check the value for $b = 1$, $T = 5$ in the table of Section 7.2.
:::

::: exercise exr:anxf-residues {level=1}
Compute the residues of $-\frac{\zeta'}{\zeta}(s) \frac{x^s}{s}$ at $s = 0$ and at the trivial zeros. For $x = 2$ compare the sum of the first three residues at trivial zeros with the sum of all.
:::

::: exercise exr:anxf-amplitudes {level=1}
The zeros number 4 to 10 have the heights $30.4249$, $32.9351$, $37.5862$, $40.9187$, $43.3271$, $48.0052$ and $49.7738$. Find for each wave the amplitude, divided by $\sqrt x$, and the period in $\log x$.
:::

::: exercise exr:anxf-unbounded {level=1}
Show that $N(T + 1) - N(T)$ is not bounded.
:::

::: exercise exr:anxf-perron-mobius {level=2}
Apply @thm:anxf-perron to $M(x) = \sum_{n \le x} \mu(n)$ with $b = 1 + \frac{1}{\log x}$. Show that for $x \ge 2$ and $T \ge 2$ the error is $O\big( \frac{x \log x}{T} + 1 \big)$.
:::

::: exercise exr:anxf-log-mean {level=2}
Show that for $x > 1$, with half of the last term if $x$ is a prime power,
$$ \sum_{n \le x} \frac{\Lambda(n)}{n} = \log x - \gamma - \lim_{T \to \infty} \sum_{|\gamma_\rho| \le T} \frac{x^{\rho - 1}}{\rho - 1} + \sum_{k = 1}^\infty \frac{x^{-2k - 1}}{2k + 1} . $$
:::

::: exercise exr:anxf-psi-integral {level=2}
Show that for $x > 1$
$$ \int_1^x \psi(t) \, dt = \frac{x^2}{2} - \sum_\rho \frac{x^{\rho + 1}}{\rho(\rho + 1)} - x \log 2\pi + \frac{\zeta'}{\zeta}(-1) - \sum_{k = 1}^\infty \frac{x^{1 - 2k}}{2k(2k - 1)} , $$
where the sum over the zeros converges absolutely.
:::

::: exercise exr:anxf-square-sum {level=2}
Let $a = 2 + \gamma - \log 4\pi$, where $\gamma$ is Euler's constant.

1. Show that $2 \sum_\rho \operatorname{Re} \frac1\rho = a$, and that $\sum_\rho \frac{1}{|\rho|^2} = a = 0.0461914\ldots$ under the Riemann hypothesis. The sums run over the zeros above and below the real axis.
2. Suppose only that all zeros with $|\gamma_\rho| \le T$ have $\beta_\rho = \frac12$. Show that
$$ \sum_{|\gamma_\rho| > T} \frac{1}{\gamma_\rho^2} \le \Big( 1 + \frac{1}{T^2} \Big) \Big( a - \sum_{|\gamma_\rho| \le T} \frac{1}{|\rho|^2} \Big) . $$
3. The $649$ pairs up to $T = 1000$ give $0.0442601$. What is the bound in part 2?
:::

::: exercise exr:anxf-mobius-error {level=2}
Prove the part of @thm:anxf-prime-number-error for $M(x)$. Begin with @exr:anxf-perron-mobius, and move the integral to $\sigma = 1 - \frac{c}{2 \log(T + 2)}$.
:::

::: exercise exr:anxf-jump {level=2}
Let $f(x)$ be the limit of $\sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho}$ for $T \to \infty$. Describe $f$ near a prime power $p^k$: find the limits from both sides and the value at $p^k$. Why is the convergence not uniform there?
:::

::: exercise exr:anxf-landau-sum {level=2}
Let $x > 1$ be fixed, and let $\Lambda(x) = 0$ if $x$ is not an integer. Show that
$$ \sum_{0 < \gamma_\rho \le T} x^\rho = - \frac{T}{2\pi} \Lambda(x) + O_x(\log^2 T) \qquad (T \ge 2) . $$
Integrate $\frac{\zeta'}{\zeta}(s) \, x^s$ around the rectangle with $-1 \le \sigma \le 2$ and $1 \le t \le T_1$.
:::

::: exercise exr:anxf-half-plane {level=3}
Let $\Theta$ be the least upper bound of the numbers $\beta_\rho$.

1. Let $\frac12 \le \theta < 1$ and $\psi(x) = x + O(x^\theta)$. Show that $\Theta \le \theta$.
2. Show that $\psi(x) = x + O(x^\Theta \log^2 x)$.
3. Which $\theta$ are possible in part 1, if we know nothing about $\Theta$?
:::

::: exercise exr:anxf-region-from-error {level=3}
Suppose that $\psi(x) = x + O(x e^{-c \sqrt{\log x}})$ for some $c > 0$.

1. Split the series of $-\frac{\zeta'}{\zeta}(s)$ at $X$ with $\sqrt{\log X} = \frac2c \log(|t| + 2)$. Show that $\frac{\zeta'}{\zeta}(s) = O(\log^2 |t|)$ for $1 < \sigma \le 2$ and $|t| \ge 2$.
2. Deduce with @prop:anxf-local-sum that $\beta_\rho \le 1 - \frac{c'}{\log^2 |\gamma_\rho|}$ for all zeros, with some $c' > 0$.
3. Compare this region with the one that gave the error term.
:::

::: exercise exr:anxf-short-gaps {level=3}
Show that there is a constant $C$ such that every interval $[T, T + C]$ with $T \ge 0$ contains the height of a zero.
:::

::: exercise exr:anxf-mean-square {level=3}
Assume the Riemann hypothesis. Let $m_\rho$ be the order of the zero $\rho$. Show that
$$ \lim_{X \to \infty} \frac{1}{\log X} \int_2^X \Big( \frac{\psi(x) - x}{\sqrt x} \Big)^2 \, \frac{dx}{x} = \sum_\rho \frac{m_\rho^2}{|\rho|^2} , $$
where the last sum runs over the different zeros. Put $x = e^u$, use @eq:anxf-truncated with $T = X^2$, and multiply out the square.
:::

::: exercise exr:anxf-von-mangoldt {level=4 source=vonmangoldt1895}
Read von Mangoldt's paper of 1895, in which the formula for $\psi(x)$ is proved for the first time.

1. Which facts about the zeros does he take from Hadamard, and which does he prove?
2. How does he show that the sum over the zeros converges? Compare with @lem:anxf-good-heights and Perron's formula.
3. How does he get from this formula to Riemann's formula for the number of primes?
:::

::: exercise exr:anxf-compute {level=2 compute=true}
Compute $\psi_0(x)$ from the first $300$ pairs of zeros for $x = 2.1, 2.2, \dots, 1000$. Find the largest error. Then find the largest error for those $x$ that have a distance of at least $\frac12$ from every prime power. Compare with $\frac xT$, where $T = 541.8$.
:::

::: exercise exr:anxf-lean {level=2 lean=true}
Mathlib has a theorem that a compact set contains only finitely many zeros of the zeta function, `IsCompact.inter_riemannZetaZeros_finite`. Deduce in Lean that for each real $T$ there are only finitely many zeros with $0 \le \sigma \le 1$ and $|t| \le T$, so that $N(T)$ is a finite number.
:::

## Talk about it

- Explain to a friend how a list of numbers such as $14.13$, $21.02$ and $25.01$ can know the primes.
- "The Riemann hypothesis says that the primes are as regular as possible." Which theorem of this chapter makes this sentence precise?
- Project: make a sound from the first $50$ waves, with $\log x$ as the time. What do you hear at a prime power?
