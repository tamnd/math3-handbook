---
title: Exercises
---

::: exercise exr:ltis-convolve {level=1}
Let $x = (1, 2, 3)$ and $h = (1, -1)$, both from the time $0$. Compute $x * h$ as a sum of shifted copies of $h$ and by the reversed response. Why do the output samples add up to $0$?
:::

::: exercise exr:ltis-six-systems {level=1}
Which of these systems are linear, and which are time-invariant? The first five act on all signals, and the last one on the signals in $\ell^1$.

1. $y[n] = x[n-2] - 3x[n]$
2. $y[n] = x[-n]$
3. $y[n] = x[n] + 1$
4. $y[n] = \lvert x[n] \rvert$
5. $y[n] = \cos\big(\frac{\pi n}{4}\big)\, x[n]$
6. $y[n] = \sum_{k \le n} x[k]$
:::

::: exercise exr:ltis-average-response {level=1}
Compute the frequency response of the causal average $y[n] = \frac13(x[n] + x[n-1] + x[n-2])$. Find its zeros in $[-\pi, \pi]$. Which periods does this filter remove from a record? Which periods does the average of twelve monthly values remove?
:::

::: exercise exr:ltis-chain {level=1}
Let $h = \frac{1}{16}(1, 4, 6, 4, 1)$ from the time $0$. Write its polynomial as a product. Find the gain of the filter, also in decibels at $\omega = \frac{\pi}{2}$.
:::

::: exercise exr:ltis-eigenvectors {level=2}
Prove parts (b) and (c) of @prop:ltis-eigenvectors.
:::

::: exercise exr:ltis-step-response {level=2}
Find the output $y$ of $y[n] = a\, y[n-1] + (1-a)\, x[n]$, started from rest, for the unit step $x = u$ and $0 < a < 1$. For $a = 0.9$, after how many samples does $y$ first reach $0.95$? Show that the step response of any stable causal filter tends to $\hat h(0)$.
:::

::: exercise exr:ltis-autocorrelation {level=2}
Prove @prop:ltis-autocorrelation. Use $r_x[k] = \langle S^k x, x \rangle$ and @prop:ltwo-polarized for (b). For the strict inequality in (c), look at the case of equality in the Cauchy-Schwarz inequality.
:::

::: exercise exr:ltis-remove-constant {level=2}
(a) Find the filter with two taps $h[0], h[1]$ that maps every constant to $0$ and passes the tone $(-1)^n$ unchanged. What is its gain?

(b) Let $0 < a < 1$. Show that the recursion $y[n] = a\, y[n-1] + \frac{1+a}{2}\,(x[n] - x[n-1])$ has the same two properties. Compare the gains of the two filters at $\omega = 0.5$ for $a = 0.9$.
:::

::: exercise exr:ltis-delay-at-zero {level=2}
Let $-1 < a < 1$. Show that the filter with the frequency response $\frac{1}{1 - a e^{-i\omega}}$ has the group delay $\frac{a}{1-a}$ at $\omega = 0$. Find the delay at $\omega = \pi$.
:::

::: exercise exr:ltis-noise-gain {level=2}
A smoother should keep constants, so $\sum_n h[n] = 1$. Let its input be a constant plus white noise with the variance $\sigma^2$.

(a) Show that a filter with $L$ taps cannot make the variance of the noise smaller than $\sigma^2/L$, and that the plain average is the only one that reaches this value.

(b) Let $0 < a < 1$. Show that the recursion with $h[n] = (1-a)\, a^n$ for $n \ge 0$ has the output variance $\frac{1-a}{1+a} \sigma^2$. For which $L$ does the average of $L$ samples give the same variance? Compare the delays of the two filters at $\omega = 0$.
:::

::: exercise exr:ltis-banach-limit {level=3}
Prove @prop:ltis-banach-limit. For the bound with complex signals, choose $\alpha$ so that $e^{i\alpha} L(x)$ is real and not negative.
:::

::: exercise exr:ltis-hilbert {level=3}
Prove @prop:ltis-hilbert-filter. Start from the function $m(\omega) = -i$ on $(0, \pi)$ and $m(\omega) = i$ on $(-\pi, 0)$, compute the signal with this transform, and use @thm:ltis-multiplier.
:::

::: exercise exr:ltis-unbounded {level=3}
Find an $h \in \ell^2$ for which $x \mapsto x * h$ does not map $\ell^2$ to $\ell^2$ boundedly. Show first that $x * h$ exists and is bounded for each $x \in \ell^2$. Which functions $\hat h$ give examples?
:::

::: exercise exr:ltis-colored-noise {level=3}
A record has $N$ samples, $y = A s + w \in \mathbb{C}^N$, where $s \ne 0$ is known. The noise $w$ has the mean $0$. The matrix $K$ of its covariances, $K_{jk} = \mathbb{E}\, w_j \overline{w_k}$, is positive definite. For $g \in \mathbb{C}^N$ consider the number $g^* y$, where $g^*$ is the conjugate transpose. Show that $\lvert g^* s \rvert^2 / \mathbb{E}\, \lvert g^* w \rvert^2 \le s^* K^{-1} s$, and find all $g \ne 0$ with equality. Which $g$ is best when the entries of $w$ are uncorrelated with the variances $\sigma_1^2, \dots, \sigma_N^2$?
:::

::: exercise exr:ltis-barker-report {level=4 source=barker1953}
Which sequences of $N$ signs have an autocorrelation of size at most $1$ for all $k \ne 0$? Write a report. Find such a sequence for each of the lengths 2, 3, 4, 5, 7 and 11. Show that reversing the order, changing all signs, and changing every second sign keep the property. State what is proved about odd lengths [@turyn1961] and about long codes [@borwein2014].
:::

::: exercise exr:ltis-radar-report {level=4 source=turin1960}
A radar receiver decides from the output of a matched filter whether there is an echo, and when it arrived. Write a report. Explain why the energy of the pulse, and not its shape, sets the chance to see the echo, and why the shape sets how exactly the time can be read. What changes when the target moves, so that the echo has another frequency?
:::

::: exercise exr:ltis-barker-search {level=2 compute=true}
Compute the autocorrelations of all $2^{13}$ sequences of 13 signs, and count those with $\lvert r[k] \rvert \le 1$ for $1 \le k \le 12$. Then do the same for each length from 2 to 16.
:::

::: exercise exr:ltis-lean-energy {level=2 lean=true}
The signal $h[n] = 2^{-n}$ for $n \ge 0$ has the energy $\frac43$. Prove this in Lean with `tsum_geometric_of_norm_lt_one`.

```lean
import Mathlib

theorem ltis_energy_half : ∑' n : ℕ, ((1 / 2 : ℝ) ^ n) ^ 2 = 4 / 3 := by
  sorry
```
:::

::: lean exr:ltis-lean-energy
:::

## Talk about it

- Explain to a friend why the answer to one knock gives the answer to every record. Where do you use that the system treats all times in the same way?
- Teach the matched filter in your own words, with a clap and its echo as the example.
- Project: smooth a record of your own, such as daily steps, with the three smoothers. Show the four plots.
