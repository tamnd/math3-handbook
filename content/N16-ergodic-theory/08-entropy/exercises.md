---
title: Exercises
---

::: exercise exr:kse-dyadic {level=1}
Compute $H(\frac12, \frac14, \frac18, \frac18)$ in bits. Ask questions with the answers yes and no to find the cell of a point. How many questions do you need on average, if you ask well?
:::

::: exercise exr:kse-permutation {level=1}
Let $X$ be a finite set and $T$ a permutation of $X$ that preserves the probability $\mu$. Show that $h_\mu(T) = 0$.
:::

::: exercise exr:kse-die {level=1}
What is the entropy of the shift for a fair die, in nats and in bits? How many tosses of a fair coin carry the information of $1000$ throws of the die?
:::

::: exercise exr:kse-largest {level=1}
Which partitions with $k$ cells have the largest entropy? Which partitions with three cells have the largest entropy, if one cell must have the measure $\frac12$?
:::

::: exercise exr:kse-refines {level=2}
Let $\xi$ and $\eta$ be finite partitions. Prove from @eq:kse-conditional-sum that $H(\xi \mid \eta) = 0$ exactly if $\eta$ refines $\xi$ up to null sets.
:::

::: exercise exr:kse-metric {level=2}
Prove that $d(\xi, \eta) = H(\xi \mid \eta) + H(\eta \mid \xi)$ is a metric on the finite partitions, if we identify partitions that agree up to null sets. Prove that $\lvert h_\mu(T, \xi) - h_\mu(T, \eta) \rvert \le d(\xi, \eta)$.
:::

::: exercise exr:kse-small-generator {level=2}
Let $\xi$ be a generator with $k$ cells. Prove that $h_\mu(T) \le \log k$. Prove that equality holds exactly if each cell of $\xi_0^{n-1}$ has the measure $k^{-n}$, for each $n$.
:::

::: exercise exr:kse-diagonal {level=2}
Let $T(x, y) = (2x, 3y)$ on $\mathbb{T}^2$. Compute $h_m(T)$.
:::

::: exercise exr:kse-markov-zero {level=2}
Find all Markov shifts with two states, a positive stationary vector and the entropy $0$.
:::

::: exercise exr:kse-affine {level=3}
Let $\mu$ and $\nu$ be probabilities that $T$ preserves, let $0 < a < 1$, and let $\lambda = a\mu + (1 - a)\nu$. Prove that $h_\lambda(T) = a \, h_\mu(T) + (1 - a) \, h_\nu(T)$. Hint: compare $H_\lambda(\xi)$ with $a H_\mu(\xi) + (1 - a) H_\nu(\xi)$ from both sides.
:::

::: exercise exr:kse-zero {level=3}
Let $H(\xi) < \infty$. Prove that $h_\mu(T, \xi) = 0$ exactly if each cell of $\xi$ belongs to $\xi_1^\infty$ up to a null set. Conclude: if $h_\mu(T) = 0$, then each $B \in \mathcal{B}$ agrees up to a null set with a set $T^{-1}C$, $C \in \mathcal{B}$.
:::

::: exercise exr:kse-not-continuous {level=3}
Let $\sigma$ be the shift on $\Sigma_2$. Find measures $\mu_j \in M(\Sigma_2, \sigma)$ that converge weakly to a measure $\mu$ such that $h_{\mu_j}(\sigma)$ does not converge to $h_\mu(\sigma)$. Prove that $\limsup_j h_{\mu_j}(\sigma) \le h_\mu(\sigma)$ holds in all cases.
:::

::: exercise exr:kse-skew {level=3}
Let $T(x, y) = (x + \alpha, y + x)$ on $\mathbb{T}^2$. Prove that $h_m(T) = 0$. Hint: count the cells of $\xi_0^{n-1}$, where $\xi$ is a partition into squares.
:::

::: exercise exr:kse-typical {level=3}
Prove @cor:kse-typical.
:::

::: exercise exr:kse-abramov {level=4 source=abramov1959}
Prove Abramov's formula @eq:kse-abramov for an ergodic invertible system on a standard space and $\mu(A) > 0$. Hint: take a partition of $A$ that knows the return time, and compare the words of $T_A$ with the words of $T$.
:::

::: exercise exr:kse-krieger {level=4 source=krieger1970}
Let the system be ergodic, invertible and without atoms. Let $\eta$ be a finite partition with $h_\mu(T, \eta) < \log k$, and let $\varepsilon > 0$. Construct a partition $\xi$ with $k$ cells and an $N$ such that $\eta$ has a conditional entropy below $\varepsilon$ given the join of the $T^{-j}\xi$ with $\lvert j \rvert \le N$. Conclude that $h_\mu(T, \xi) > h_\mu(T, \eta) - \varepsilon$. Hint: use @thm:prc-rokhlin, and code the typical words of $\eta$ with $k$ symbols and a marker.
:::

::: exercise exr:kse-text {level=2 compute=true}
Estimate the entropy per letter of an English text, by @alg:kse-block-entropy and by return times. Use a text of about $30000$ symbols, with the $26$ letters and the space. Why do the two estimates differ, and which one do you trust for $n = 8$?
:::

::: exercise exr:kse-lean {level=2 lean=true}
Prove in Lean with Mathlib that a probability vector $p$ with $k$ entries satisfies $H(p) \le \log k$. The function $\phi$ is `Real.negMulLog`.
:::

## Talk about it

A program compresses a file of $10^6$ bytes to $4 \cdot 10^5$ bytes. A friend says: "So the entropy of this file is $3.2$ bits per byte." Does one file have an entropy? What does the compression show, and what does it not show?
