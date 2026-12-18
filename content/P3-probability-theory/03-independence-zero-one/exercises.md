---
title: Exercises
---

::: exercise exr:indep-two-events {level=1}
1. Let $A$ and $B$ be events with $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$. Show that the σ-algebras $\sigma(A) = \{\varnothing, A, A^c, \Omega\}$ and $\sigma(B)$ are independent.
2. For the events $E_1$, $E_2$ and $E_3$ of @ex:indep-xor, show that each two of the σ-algebras $\sigma(E_1)$, $\sigma(E_2)$ and $\sigma(E_3)$ are independent, and that the three are not.
:::

::: exercise exr:indep-xor-family {level=1}
1. For $k = 2$, write the three bits $Y_S$ of @def:indep-pairwise-family for each of the four seeds, and check @prop:indep-xor by counting.
2. For $k = 3$, find the sets $\{S, T, U\}$ of three distinct masks with $Y_U = Y_S \oplus Y_T$. Show that there are $7$ of them.
3. Show that three distinct masks that do not form such a set give three mutually independent bits.
:::

::: exercise exr:indep-tail-examples {level=1}
Find the tail σ-algebra of each sequence.

1. $X_n = c_n$ for constants $c_n$.
2. $X_n = X$ for all $n$, for one random variable $X$.
3. $X_n = \mathbf{1}\{X > n\}$, for a random variable $X$ with values in $(0, \infty)$.

Which of the three sequences are independent? What does part 3 show about the converse of Kolmogorov's 0-1 law?
:::

::: exercise exr:indep-joint-cdf {level=2}
1. Use @thm:indep-pi-system to show that real random variables $X$ and $Y$ are independent if and only if $\mathbb{P}(X \le x, Y \le y) = \mathbb{P}(X \le x) \, \mathbb{P}(Y \le y)$ for all $x, y \in \mathbb{R}$.
2. Let $(X, Y)$ have the density $f(x, y)$ on $\mathbb{R}^2$. Show that $X$ and $Y$ are independent if and only if $f(x, y) = g(x) h(y)$ for almost all $(x, y)$, for the densities $g$ and $h$ of $X$ and $Y$.
3. Is the joint distribution function $F(x, y) = \min(x, y)$ on $[0, 1]^2$ the one of an independent pair? Which pair has it?
:::

::: exercise exr:indep-pairwise-variance {level=2}
Take $k = 10$ and the sum $Z$ of the $n = 1023$ bits of the pairwise independent family.

1. Compute $\mathbb{E}[Z]$ and $\operatorname{Var}(Z)$ with @prop:indep-variance-pairwise.
2. Bound $\mathbb{P}(|Z/n - \frac12| \ge 0.1)$ with Chebyshev's inequality.
3. Find the exact law of $Z$ and the exact value of the probability in part 2. Compare it with the bound, and with the value for $1023$ mutually independent fair bits, which is below $10^{-9}$.
:::

::: exercise exr:indep-positive-io {level=2}
Let $S_n = X_1 + \cdots + X_n$ for steps $X_n = \pm 1$.

1. Show that $\{S_n > 0 \text{ for infinitely many } n\}$ is an exchangeable event.
2. Show that it is not a tail event. Hint: find two sequences of steps that differ only in the first step, such that one is in the event and the other is not.
3. For fair independent steps, use @prop:indep-walk-return-01 to find its probability.
:::

::: exercise exr:indep-limsup-tail {level=2}
Let $X_1, X_2, \ldots$ be real random variables, with $S_n = X_1 + \cdots + X_n$.

1. Show that $\limsup_n X_n$ and $\limsup_n S_n / n$ are tail variables.
2. Show that $\limsup_n S_n / \sqrt{n}$ is a tail variable. Hint: for fixed $k$, $S_k / \sqrt{n} \to 0$.
3. Show that $\limsup_n S_n$ is not always a tail variable, and that it is measurable for the exchangeable σ-algebra.
4. For i.i.d. $X_n$, which of these variables are constant almost surely?
:::

::: exercise exr:indep-max-cut {level=2}
1. Let $G$ be a graph with $m$ edges and $v$ vertices, with $v < 2^k$. Colour vertex $j$ with the bit $Y_S$ of the mask $s = j + 1$ of the pairwise family of $k$ bits. Show that the mean of the cut over the $2^k$ seeds is exactly $m / 2$.
2. Do this for the cycle with $5$ vertices and $k = 3$. Find the cuts of the $8$ seeds, their mean and the best one. Is the best one a largest cut of the cycle?
:::

::: exercise exr:indep-radius-laws {level=2}
Find the radius of convergence of $\sum_n X_n z^n$ almost surely for independent coefficients with each of these laws.

1. The Cauchy law, with the density $\frac{1}{\pi (1 + x^2)}$.
2. The law with $\mathbb{P}(|X_1| > t) = 1 / \log t$ for $t \ge e$.
3. The law with $\mathbb{P}(X_1 = 0) = 1 - \frac1{100}$ and $\mathbb{P}(X_1 = 1) = \frac1{100}$.
:::

::: exercise exr:indep-infinite-mean {level=2}
Let $X_1, X_2, \ldots$ be i.i.d. with $\mathbb{E}|X_1| = \infty$.

1. Show that $\sum_n \mathbb{P}(|X_n| > Kn) = \infty$ for each $K > 0$.
2. Deduce that $\limsup_n |X_n| / n = \infty$ almost surely.
3. Deduce that $S_n / n$ does not converge to a finite limit, with probability $1$. Hint: $X_n / n = S_n / n - \frac{n - 1}{n} \cdot S_{n-1}/(n - 1)$.
:::

::: exercise exr:indep-grouping-proof {level=3}
1. Write out the proof of @thm:indep-grouping in full. Show in detail that the class $\mathcal{P}_k$ is a π-system that generates $\mathcal{G}_k$, and that the product rule holds for it.
2. Let $X_1, X_2, \ldots$ be independent. Show that $f(X_1, X_2)$, $g(X_3, X_4, X_5)$ and $h(X_6, X_7, \ldots)$ are independent for Borel functions $f$, $g$ and a function $h$ measurable for the product σ-algebra.
3. Show by an example that the theorem fails when the σ-algebras $\mathcal{F}_i$ are only pairwise independent, even for disjoint blocks.
:::

::: exercise exr:indep-kochen-stone {level=3}
Let $A_1, A_2, \ldots$ be events, $N_n = \sum_{k \le n} \mathbf{1}_{A_k}$ and $m_n = \mathbb{E}[N_n] \to \infty$.

1. Show that $\mathbb{P}(Z > 0) \ge \mathbb{E}[Z]^2 / \mathbb{E}[Z^2]$ for each random variable $Z \ge 0$ with $0 < \mathbb{E}[Z^2] < \infty$. Hint: apply the Cauchy-Schwarz inequality to $Z = Z \mathbf{1}\{Z > 0\}$.
2. Deduce that $\mathbb{P}(\limsup_n A_n) \ge \limsup_n m_n^2 / \mathbb{E}[N_n^2]$. This is the form of the second lemma of Erdős and Rényi, and of Kochen and Stone.
3. Show that part 2 contains part 1 of @thm:indep-borel-cantelli-pairwise.
:::

::: exercise exr:indep-hewitt-savage-iid {level=3}
1. Let $X_1$ be a fair bit and $X_n = 0$ for $n \ge 2$. Show that the $X_n$ are independent, that $\{X_n = 1 \text{ for some } n\}$ is exchangeable, and that its probability is $\frac12$. Which hypothesis of @thm:indep-hewitt-savage fails?
2. Find the step of the proof of @thm:indep-hewitt-savage that uses this hypothesis.
3. For i.i.d. real steps, show that $\{|S_n| \le 1 \text{ for infinitely many } n\}$ has the probability $0$ or $1$.
:::

::: exercise exr:indep-longest-run-biased {level=3}
Toss a coin with the probability $p \in (0, 1)$ of heads, and let $L_n$ be the longest run of heads in the first $n$ tosses. Show that $L_n / \log_{1/p} n \to 1$ almost surely. Follow the proof of @prop:indep-longest-run, with $2^{-r}$ replaced by $p^r$.
:::

::: exercise exr:indep-grundbegriffe {level=4 source=kolmogorov1933}
Kolmogorov proved his 0-1 law in an appendix of the Grundbegriffe der Wahrscheinlichkeitsrechnung of 1933. Read the appendix and state his theorem in the language of this chapter. He states it for a function of the sequence, with conditional probabilities. Compare his statement and proof with the proof of @thm:indep-kolmogorov-01, which uses the independence of $\mathcal{T}$ and $\sigma(X_1, X_2, \ldots)$. Then prove the 0-1 law for the event that a series $\sum_n X_n$ of independent variables converges, as Kolmogorov states it.
:::

::: exercise exr:indep-hewitt-savage-1955 {level=4 source=hewittsavage1955}
Edwin Hewitt and Leonard Savage published "Symmetric measures on Cartesian products" in 1955. Read the part of the paper on the 0-1 law, and compare its proof with the proof of @thm:indep-hewitt-savage by approximation. The main theorem of the paper extends de Finetti's theorem: an exchangeable sequence is a mixture of i.i.d. sequences. State it for sequences of bits, and show with the urn of Pólya, or with $X_n = B$ for one fair bit $B$, that an exchangeable sequence need not have a trivial exchangeable σ-algebra.
:::

::: exercise exr:indep-longest-run-compute {level=2 compute=true}
Use `LongestRunPrefixes` of `examples/P3/zeroone` to compute $L_n$ for $n = 10^3, 10^4, \ldots, 10^7$ on the ten seeds $2, \ldots, 11$, and the difference $L_n - \log_2 n$. Use the seeds of `newRNG` in the test file. Compute the exact mean $\mathbb{E}[L_n]$ with `MeanLongestRun` for $n = 10^3, 10^4, 10^5$, and compare it with $\log_2 n - \frac23$. How large is the spread of $L_n - \log_2 n$ over the seeds, and does it grow with $n$? What does this say about the speed of the convergence $L_n / \log_2 n \to 1$?
:::

::: exercise exr:indep-lean {level=2 lean=true}
In Mathlib, `iIndep m μ` says that the σ-algebras `m n` are independent under `μ`, and `limsup m atTop` is their tail σ-algebra. `iIndepSet s μ` says that the events `s n` are independent. Prove Kolmogorov's 0-1 law from the fact that the tail σ-algebra is independent of itself, and the 0-1 law for the event that infinitely many of independent events happen.

```lean
open MeasureTheory ProbabilityTheory Filter

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {m : ℕ → MeasurableSpace Ω} (h_le : ∀ n, m n ≤ m0) (h_indep : iIndep m μ)
    {t : Set Ω} (ht : MeasurableSet[limsup m atTop] t) :
    μ t = 0 ∨ μ t = 1 := by
  sorry

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {s : ℕ → Set Ω} (hs : ∀ n, MeasurableSet (s n)) (h : iIndepSet s μ) :
    μ (limsup s atTop) = 0 ∨ μ (limsup s atTop) = 1 := by
  sorry
```
:::
