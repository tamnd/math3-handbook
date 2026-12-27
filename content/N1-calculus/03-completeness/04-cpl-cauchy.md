---
title: Cauchy sequences
---

To prove $a_n \to L$ from the definition, you need the number $L$. Often you do not have it. The partial sums of $\sum 1/k^2$ converge, but their limit $\pi^2/6$ was found a century after people knew that they converge. Cauchy's idea is to test the terms against each other instead of against a limit: a convergent sequence has terms that come close to each other.

::: definition def:cauchy-sequence (Cauchy sequence)
A sequence $(a_n)$ is a **Cauchy sequence** if for every $\varepsilon > 0$ there is an $N$ such that
$$ \lvert a_m - a_n \rvert < \varepsilon \quad \text{for all } m, n \ge N . $$
:::

::: lean def:cauchy-sequence
:::

In words: from some index on, any two terms are closer than $\varepsilon$. The definition does not mention a limit. It speaks only about the terms, so you can check it from the sequence that you have. @fig:cpl-cauchy-tail shows the condition for the partial sums $s_n = 1 - \tfrac12 + \tfrac13 - \dots \pm \tfrac1n$ of the alternating harmonic series.

::: figure fig:cpl-cauchy-tail {fig=n1-cauchy-tail width=1}
The partial sums $s_n$ of $1 - \tfrac12 + \tfrac13 - \tfrac14 + \dots$ for $n = 1, \dots, 30$. With $\varepsilon = 1/10$ and $N = 10$, all terms from $s_{10} \approx 0.6456$ on lie between $s_{10}$ and $s_{11} \approx 0.7365$, a band of height $1/11 < \varepsilon$. So any two terms of the tail differ by less than $\varepsilon$, and the figure needs no limit to show it.
:::

The sums in the figure move up and down by the steps $\tfrac1{11}, \tfrac1{12}, \tfrac1{13}, \dots$, and each step goes back over part of the one before. That keeps the tail from $s_{10}$ on in the band. Chapter 4 proves this for all alternating series with decreasing terms.

## Cauchy sequences and convergent sequences

::: proposition prop:cpl-convergent-cauchy (Convergent sequences are Cauchy)
Every convergent sequence is a Cauchy sequence.
:::

::: proof
Let $a_n \to L$ and $\varepsilon > 0$. Take $N$ with $\lvert a_n - L \rvert < \varepsilon/2$ for all $n \ge N$. For $m, n \ge N$ the triangle inequality (@thm:reals-triangle) gives
$$ \lvert a_m - a_n \rvert \le \lvert a_m - L \rvert + \lvert L - a_n \rvert < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$
:::

::: lean prop:cpl-convergent-cauchy
:::

::: proposition prop:cpl-cauchy-bounded (Cauchy sequences are bounded)
Every Cauchy sequence is bounded.
:::

::: proof
Take $\varepsilon = 1$ in the definition. There is an $N$ with $\lvert a_n - a_N \rvert < 1$ for all $n \ge N$, so $\lvert a_n \rvert < \lvert a_N \rvert + 1$ for these $n$. Then $\lvert a_n \rvert \le \max\{ \lvert a_1 \rvert, \dots, \lvert a_{N-1} \rvert, \lvert a_N \rvert + 1 \}$ for all $n$.
:::

::: lean prop:cpl-cauchy-bounded
:::

The converse of @prop:cpl-convergent-cauchy is the main result of this section. It needs completeness.

::: theorem thm:cauchy-criterion (Cauchy criterion)
A sequence of real numbers converges if and only if it is a Cauchy sequence.
:::

::: proof
One direction is @prop:cpl-convergent-cauchy. For the other, let $(a_n)$ be a Cauchy sequence. It is bounded by @prop:cpl-cauchy-bounded, so by @thm:bolzano-weierstrass it has a subsequence with $a_{n_k} \to x$ for some $x$. We show that the whole sequence tends to $x$.

Let $\varepsilon > 0$. Take $N$ with $\lvert a_m - a_n \rvert < \varepsilon/2$ for all $m, n \ge N$, and take $K$ with $\lvert a_{n_k} - x \rvert < \varepsilon/2$ for all $k \ge K$. Choose one $k \ge \max\{K, N\}$; then $n_k \ge k \ge N$ by @eq:cpl-nk-ge-k. For every $n \ge N$,
$$ \lvert a_n - x \rvert \le \lvert a_n - a_{n_k} \rvert + \lvert a_{n_k} - x \rvert < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$
:::

::: lean thm:cauchy-criterion
:::

The proof shows a pattern that comes back often: a Cauchy sequence with a convergent subsequence converges, and to the same limit. The terms of the sequence are close to the terms of the subsequence, and these are close to $x$.

## Using the criterion

::: example ex:cpl-squares-cauchy (The sums of 1/k² form a Cauchy sequence)
Let $s_n = \sum_{k=1}^{n} 1/k^2$. For $k \ge 2$ we have $1/k^2 < 1/(k(k-1)) = 1/(k-1) - 1/k$. So for $m > n$ the sum telescopes:
$$ 0 < s_m - s_n = \sum_{k=n+1}^{m} \frac{1}{k^2} < \sum_{k=n+1}^{m} \Bigl( \frac{1}{k-1} - \frac{1}{k} \Bigr) = \frac{1}{n} - \frac{1}{m} < \frac{1}{n} . $$
Given $\varepsilon > 0$, take $N > 1/\varepsilon$. Then $\lvert s_m - s_n \rvert < 1/N < \varepsilon$ for $m > n \ge N$. So $(s_n)$ is a Cauchy sequence and converges by @thm:cauchy-criterion. The proof gives the limit to within $1/n$ from $s_n$, without knowing it.
:::

::: example ex:cpl-harmonic-not-cauchy (The harmonic sums are not Cauchy)
Let $h_n = 1 + \tfrac12 + \dots + \tfrac1n$. The sum $h_{2n} - h_n$ has $n$ terms, each at least $1/(2n)$, so
$$ h_{2n} - h_n = \frac{1}{n+1} + \frac{1}{n+2} + \dots + \frac{1}{2n} \ge n \cdot \frac{1}{2n} = \frac12 . $$
For $\varepsilon = \tfrac12$ no $N$ works, since $m = 2N$ and $n = N$ give $\lvert h_m - h_n \rvert \ge \tfrac12$. So $(h_n)$ is not a Cauchy sequence, and it diverges. It is increasing, so it tends to $\infty$ by @cor:cpl-monotone-infinity.
:::

::: pitfall pit:cpl-steps-to-zero (Small steps are not enough)
The definition compares all pairs $m, n \ge N$, not only neighbours. In @ex:cpl-harmonic-not-cauchy the steps $h_{n+1} - h_n = 1/(n+1)$ tend to 0, but the sequence diverges. The same happens for $a_n = \sqrt{n}$, where $a_{n+1} - a_n = 1/(\sqrt{n+1} + \sqrt{n}) \to 0$.
:::

Small steps are enough when they shrink fast. The next test covers many sequences given by a recursion.

::: proposition prop:cpl-geometric-steps (Geometric steps give a Cauchy sequence)
If $C \ge 0$ and $0 \le r < 1$, and $\lvert a_{n+1} - a_n \rvert \le C r^n$ for all $n$, then $(a_n)$ is a Cauchy sequence. Its limit $L$ has $\lvert a_n - L \rvert \le C r^n / (1 - r)$.
:::

::: proof
For $m > n$, the triangle inequality and the sum of a geometric progression give
$$ \lvert a_m - a_n \rvert \le \sum_{k=n}^{m-1} \lvert a_{k+1} - a_k \rvert \le C (r^n + r^{n+1} + \dots + r^{m-1}) < \frac{C r^n}{1 - r} . $$
Since $r^n \to 0$ (@prop:geometric-sequence-limit), the right side is less than $\varepsilon$ for all $n \ge N$ with a suitable $N$. Let $m \to \infty$ in $\lvert a_m - a_n \rvert \le C r^n / (1 - r)$ to get the bound for $L$, with @prop:limit-preserves-le.
:::

::: lean prop:cpl-geometric-steps
:::

## The criterion fails in the rationals

The definition of a Cauchy sequence makes sense in $\mathbb{Q}$, since it uses only differences and absolute values. Heron's sequence $2, \tfrac32, \tfrac{17}{12}, \tfrac{577}{408}, \dots$ of @sec:cpl-monotone is a sequence of rational numbers. It converges in $\mathbb{R}$, so it is a Cauchy sequence by @prop:cpl-convergent-cauchy. But its limit $\sqrt{2}$ is not rational, so in $\mathbb{Q}$ it is a Cauchy sequence that does not converge. The Cauchy criterion is one more form of completeness. @exr:cpl-cauchy-implies-complete shows that, with the Archimedean property, it implies the completeness axiom.

Chapter 1 met this idea in @sec:constructions-of-r: Cantor and Méray built $\mathbb{R}$ from the Cauchy sequences of rationals, and there completeness becomes the theorem that each Cauchy sequence of the new numbers has a limit. The same idea completes other spaces with a distance, and later volumes use it.

::: check chk:cpl-cauchy
1. Write out what it means that $(a_n)$ is not a Cauchy sequence.
2. For $a_n = 1/n$, find an $N$ with $\lvert a_m - a_n \rvert < 0.01$ for all $m, n \ge N$.
3. Let $a_1 = 0$ and $a_{n+1} = a_n + (-1)^n / 3^n$. Use @prop:cpl-geometric-steps to show that $(a_n)$ converges, and bound $\lvert a_5 - L \rvert$.
:::
