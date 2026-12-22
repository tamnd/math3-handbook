---
title: Exercises
---

::: exercise exr:ztrf-taps {level=1}
Find the z-transform of the taps $(1, 2, 1)$ and its zeros. Which frequency does the filter remove?
:::

::: exercise exr:ztrf-growing {level=1}
Find the z-transform and the region of convergence of $x[n] = 2^n$ for $n \ge 0$, $x[n] = 0$ for $n < 0$. Does $x$ have a transform $\hat x$?
:::

::: exercise exr:ztrf-is-it-stable {level=1}
Is $y[n] = 1.5\, y[n-1] - 0.5\, y[n-2] + x[n]$ stable? Find a bounded input with an unbounded output, if there is one.
:::

::: exercise exr:ztrf-shift {level=2}
Prove @prop:ztrf-rules[(a)].
:::

::: exercise exr:ztrf-polynomial-factor {level=2}
Find a recursion with the impulse response $h[n] = n^2\, 2^{-n}$ for $n \ge 0$. Use @prop:ztrf-rules[(c)] twice.
:::

::: exercise exr:ztrf-triangle {level=2}
Use @alg:ztrf-schur-cohn to show that $y[n] = a_1 y[n-1] + a_2 y[n-2] + x[n]$ with real $a_1$, $a_2$ is stable if and only if $|a_2| < 1$ and $|a_1| < 1 - a_2$.
:::

::: exercise exr:ztrf-all-pass {level=2}
Prove @prop:ztrf-all-pass. For (b) compute $|z^{-1} - \bar p|^2 - |1 - p z^{-1}|^2$. For (c) write $H_p(e^{i\omega}) = e^{-i\omega}\, \bar u / u$ with $u = 1 - p e^{-i\omega}$.
:::

::: exercise exr:ztrf-notch-60 {level=2}
Write the recursion of the notch at 60 Hz for 8000 samples per second with $r = 0.99$. What is its gain at 50 Hz? After how many samples has $r^n$ fallen to $1$ percent, for $r = 0.99$ and for $r = 0.995$?
:::

::: exercise exr:ztrf-causal-or-stable {level=2}
Find the causal signal and the signal in $\ell^1$ with the transform $\frac{1}{(1 - 0.5/z)(1 - 2/z)}$. Is there one signal with both properties?
:::

::: exercise exr:ztrf-three-factors {level=2}
Find all real filters with three taps and the squared gain $33 + 40\cos\omega + 8\cos 2\omega$. Which of them has minimum phase?
:::

::: exercise exr:ztrf-energy {level=3}
Prove @eq:ztrf-energy-step, the case of one pair of zeros in @prop:ztrf-energy-delay. Write $h_n$ and $\tilde h_n$ with the taps $f_n$ and $f_{n-1}$ of $F$.
:::

::: exercise exr:ztrf-bilinear {level=3}
Prove @prop:ztrf-bilinear.
:::

::: exercise exr:ztrf-butterworth {level=3}
Prove @prop:ztrf-butterworth. Show first that $Q(s)\, Q(-s) = 1 + \big( \frac{s}{i\Omega_c} \big)^{2N}$ for all $s \in \mathbb{C}$.
:::

::: exercise exr:ztrf-sensitivity {level=3}
Prove @prop:ztrf-sensitivity. Count the roots near $p$ with Rouché's theorem. Then write $P(z) = (z - p)\, S(z)$ and compare the values at $p$ and at $\tilde p$.
:::

::: exercise exr:ztrf-schur-algorithm {level=4 source=schur1917b}
Let $f$ be holomorphic with $|f| \le 1$ in the open unit disc, and let $\gamma_0 = f(0)$ have $|\gamma_0| < 1$. Put $f_1(z) = \dfrac{f(z) - \gamma_0}{z\, (1 - \bar\gamma_0 f(z))}$.

1. Show that $|f_1| \le 1$ in the disc. So the step can be repeated, and it gives numbers $\gamma_0, \gamma_1, \dots$
2. Take $f = P/P^*$ for a monic $P$ with all roots in the open disc. Show that $f_1 = Q/Q^*$ with the $Q$ of @eq:ztrf-schur-step.
3. Read in the source for which $f$ the process ends, and write a report on what the numbers $\gamma_n$ say about $f$.
:::

::: exercise exr:ztrf-fejer-bound {level=4 source=fejer1916}
Let $1 + \lambda_1 \cos t + \dots + \lambda_n \cos nt \ge 0$ for all $t$. Fejér proves $|\lambda_1| \le 2\cos\frac{\pi}{n+2}$.

1. Prove the case $n = 1$ directly.
2. Use @thm:ztrf-fejer-riesz to write $\lambda_1$ with the taps of a factor. Then prove the bound, and find a sum with equality for $n = 2$.
3. Write a report on the other bounds in the paper that follow in this way.
:::

::: exercise exr:ztrf-rounding-run {level=2 compute=true}
Round the recursion coefficients of the filter of order 8 of Section 5.8 to $3$, $4$, $5$ and $6$ decimals, in the direct form and in the sections. Print the largest modulus of a pole in each case.
:::

::: exercise exr:ztrf-lean {level=2 lean=true}
Prove in Lean that $5 + 4\cos x = |2 + e^{ix}|^2$ for real $x$. Use `Complex.sq_norm` and `Complex.normSq_apply`.
:::

## Talk about it

- A friend says: "The filter has a pole at $2$, but the zero at $2$ cancels it. So it is safe." What do you answer?
- Why can one gain belong to several filters, and how would you hear the difference?
- Project: record a clap in a stairwell, estimate the delay and the size of the first echo, and remove it. Listen to what remains.
