---
title: The speed
---

For the coin with the chance $0.1$ and $n = 1000$, the least set of words with the probability $0.99$ needs $531.5$ bits, and $nH = 469.0$. The difference of $62.5$ bits is not small. @thm:aepr-source-coding says only that the difference is at most $300.7$. How large is it exactly, and how does it depend on $n$ and on the error?

The central limit theorem answers this. The exponent $\log \frac1{p(X^n)}$ is a sum of $n$ independent terms with the mean $H$ and the variance $V$. So it is close to a normal variable with the mean $nH$ and the standard deviation $\sqrt{nV}$, which is $30.1$ for the coin. To catch the part $0.99$ of the probability, we take the exponents up to $2.33$ standard deviations above the mean, which is about $70$ bits more. This gives about $469 + 70 = 539$ bits, which is much closer to the truth.

Let $\Phi$ be the distribution function of the standard normal law, and let
$$ Q(t) = 1 - \Phi(t) = \int_t^\infty \frac1{\sqrt{2\pi}} e^{-u^2/2} \, du $$ {#eq:aepr-q}
be the chance that a standard normal variable exceeds $t$. The function $Q$ is continuous, falls strictly, and takes each value in $(0, 1)$ exactly once. So it has an inverse. For $0 < \delta < 1$ the number $Q^{-1}(\delta)$ is the point that a standard normal variable exceeds with the probability $\delta$. For example $Q^{-1}(0.1) = 1.282$, $Q^{-1}(0.01) = 2.326$, $Q^{-1}(0.5) = 0$ and $Q^{-1}(0.9) = -1.282$.

::: theorem thm:aepr-second-order (Second order of the source coding theorem) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$ with $H = H(p)$ and $V = V(p) > 0$, and let $0 < \delta < 1$. Then
$$ \lim_{n \to \infty} \frac{\log N_n(\delta) - nH}{\sqrt n} = \sqrt V \, Q^{-1}(\delta) . $$ {#eq:aepr-second-order}
In other words, $\log N_n(\delta) = nH + \sqrt{nV} \, Q^{-1}(\delta) + r_n$ with $\frac{r_n}{\sqrt n} \to 0$.
:::

::: proof
Let $L = \log \frac1{p(X^n)}$ and $Z_n = \frac{L - nH}{\sqrt{nV}}$. With probability one $L$ is a sum of $n$ independent bounded terms with one law, the mean $H$ and the variance $V > 0$. A bounded variable has a finite moment generating function, so the central limit theorem (@thm:clt-mgf) applies. It says that $\mathbb{P}(Z_n \le t) \to \Phi(t)$, and that this holds uniformly in $t$. Since $\Phi$ is continuous, $\mathbb{P}(Z_n < t) \to \Phi(t)$ too. Fix a number $\eta > 0$ and write $t_0 = Q^{-1}(\delta)$.

*Upper half.* Let $A$ be the set of the words with $p(x^n) > 0$ and $\log \frac1{p(x^n)} \le nH + \sqrt{nV} \, (t_0 + \eta)$. Its probability is $\mathbb{P}(Z_n \le t_0 + \eta)$, which tends to $\Phi(t_0 + \eta) = 1 - Q(t_0 + \eta)$. This limit is larger than $1 - Q(t_0) = 1 - \delta$. So $p^n(A) \ge 1 - \delta$ for all large $n$. Each word of $A$ has at least the probability $2^{-nH - \sqrt{nV}(t_0 + \eta)}$. Hence, for large $n$,
$$ \log N_n(\delta) \le \log \lvert A \rvert \le nH + \sqrt{nV} \, (t_0 + \eta) . $$ {#eq:aepr-upper-half}

*Lower half.* Let $B$ be the set of the words with $p(x^n) > 0$ and $\log \frac1{p(x^n)} \ge nH + \sqrt{nV} \, (t_0 - \eta)$. Its probability is $1 - \mathbb{P}(Z_n < t_0 - \eta)$, which tends to $Q(t_0 - \eta) > \delta$. Let $\kappa = \frac12 (Q(t_0 - \eta) - \delta) > 0$. Then $p^n(B) \ge \delta + \kappa$ for all large $n$. For any set $A$ with $p^n(A) \ge 1 - \delta$ this gives
$$ p^n(A \cap B) \ge p^n(A) + p^n(B) - 1 \ge \kappa . $$
Each word of $B$ has at most the probability $2^{-nH - \sqrt{nV}(t_0 - \eta)}$. So $A$ has at least $\kappa \, 2^{nH + \sqrt{nV}(t_0 - \eta)}$ words, and for large $n$
$$ \log N_n(\delta) \ge nH + \sqrt{nV} \, (t_0 - \eta) - \log \frac1\kappa . $$ {#eq:aepr-lower-half}

Subtract $nH$ and divide by $\sqrt n$. The number $\kappa$ does not depend on $n$. So for large $n$ the quotient in @eq:aepr-second-order lies between $\sqrt V (t_0 - 2\eta)$ and $\sqrt V (t_0 + \eta)$. This holds for each $\eta > 0$, and the limit follows.
:::

The next table compares the exact numbers with the two approximations for the coin with the chance $0.1$. The exact numbers come from the program of @sec:aepr-typical.

| $n$ | $nH$ | $\delta = 0.01$: exact | $nH + \sqrt{nV} \, Q^{-1}$ | $\delta = 0.1$: exact | $nH + \sqrt{nV} \, Q^{-1}$ |
| --- | --- | --- | --- | --- | --- |
| $100$ | $46.9$ | $62.9$ | $69.0$ | $54.7$ | $59.1$ |
| $500$ | $234.5$ | $277.0$ | $284.0$ | $256.1$ | $261.7$ |
| $1000$ | $469.0$ | $531.5$ | $539.0$ | $501.1$ | $507.5$ |
| $5000$ | $2345.0$ | $2493.0$ | $2501.4$ | $2423.5$ | $2431.2$ |

The remaining error is $6.2$, $7.0$, $7.4$ and $8.4$ bits for $\delta = 0.01$. It grows, but much more slowly than $\sqrt n$. @fig:aepr-speed shows the same numbers for each letter. The first approximation is the horizontal line at $H$, and the second one follows the exact curve.

::: figure fig:aepr-speed {fig=p5-aepr-speed width=1.0}
The number of bits for each letter, $\frac1n \log N_n(0.01)$, for the coin with the chance $0.1$ and $n$ from $50$ to $2000$. Points: exact values. Solid curve: $H + \sqrt{V/n} \, Q^{-1}(0.01)$. Dashed line: the entropy $H = 0.469$. The vertical axis starts at $0.4$.
:::

## What the formula says

The sign of the correction depends on the error. For $\delta < \frac12$ we need more than $nH$ bits. For $\delta = \frac12$ the term of the order $\sqrt n$ is $0$. For $\delta > \frac12$ fewer than $nH$ bits are enough. For example, $N_{1000}(0.9)$ is $2^{424.3}$, and the formula gives $430.5$.

The formula also tells us how to choose the length of a block. Suppose that we accept $5$ percent more than the entropy, and the error $0.001$. For the coin with the chance $0.1$ we need $\sqrt{V/n} \, Q^{-1}(0.001) \le 0.05 \, H$. With $Q^{-1}(0.001) = 3.090$ this says
$$ n \ge \Bigl( \frac{3.090 \cdot 0.951}{0.05 \cdot 0.469} \Bigr)^2 \approx 15{,}700 . $$ {#eq:aepr-blocklength}
Blocks of a few hundred letters would not do. For a whole file with $10^6$ tosses the correction is only $2939$ bits beside $468{,}996$, which is $0.6$ percent. This is the reason that $H$ is the right number for long files, and that $V$ matters for short messages.

::: remark rem:aepr-zero-variance (When $V = 0$)
The variance is $0$ exactly if $\log \frac1{p(x)}$ has one value on the support of $p$. So $V(p) = 0$ exactly if $p$ is the uniform law on its support. Then there is no spread at all. If the support has $k$ letters, all $k^n$ possible words have the same probability $k^{-n}$, and $N_n(\delta) = \lceil (1 - \delta) k^n \rceil$. In this case the correction for a fixed $\delta$ stays bounded. @exr:aepr-zero-variance compares this with the theorem.
:::

The number $V$ is small if the law is nearly uniform on its support, and also if one letter has almost all of the probability. For coins it is largest near the chances $0.08$ and $0.92$, with the value $0.914$. A source with a small $V$ is easy to compress in short blocks.

::: check chk:aepr-speed
1. Which correction does the formula give for the law $(\frac12, \frac14, \frac18, \frac18)$ with $V = 0.6875$, $n = 1000$ and $\delta = 0.01$?
2. Two sources have the same entropy, but the second one has the larger varentropy. Which one needs more bits for $\delta = 0.01$ and large $n$? Which one for $\delta = 0.99$?
3. Where does the proof use $V > 0$?
:::
