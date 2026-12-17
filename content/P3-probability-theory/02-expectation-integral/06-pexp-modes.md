---
title: The modes of convergence
---

P1 compared three modes of convergence: [[almost-sure-convergence]], [[convergence-in-probability]] and [[convergence-in-distribution]]. With the integral we add a fourth one, convergence in mean, and we can complete the diagram. A simulation of four sequences shows each mode and each failure.

::: example ex:pexp-four-sequences (Four sequences on many paths)
The program simulates $20\,000$ paths of each of four sequences, with the seeds $20$ to $23$:

- the spikes $X_n = n \, \mathbf{1}\{U < 1/n\}$, with the limit $0$;
- the typewriter of P1 (@ex:lln-typewriter), indexed from $n = 1$: for $n = 2^k + j$ with $0 \le j < 2^k$, $X_n$ is the indicator of $[j 2^{-k}, (j + 1) 2^{-k})$, with the limit $0$;
- independent indicators with $\mathbb{P}(X_n = 1) = 1/n$, with the limit $0$;
- the flip of P1 (@ex:lln-flip): $X_n = 1 - X$ for a fair coin $X \in \{0, 1\}$, with the limit $X$.

For each $n$ it reports the fraction of paths with $|X_n - X| > \frac12$, the sample mean of $|X_n - X|$, and the fraction of paths with $|X_k - X| \le \frac12$ for each $k$ from $n$ to $4n$.

| sequence | $n$ | $\mathbb{P}(\lvert X_n - X\rvert > \frac12)$ | $\mathbb{E}\lvert X_n - X\rvert$ | settled on $[n, 4n]$ |
| --- | --- | --- | --- | --- |
| spikes | $16$ | $0.0652$ | $1.0432$ | $0.9348$ |
| spikes | $256$ | $0.0037$ | $0.9600$ | $0.9962$ |
| typewriter | $16$ | $0.0646$ | $0.0646$ | $0$ |
| typewriter | $256$ | $0.0040$ | $0.0040$ | $0$ |
| independent | $16$ | $0.0622$ | $0.0622$ | $0.2312$ |
| independent | $256$ | $0.0039$ | $0.0039$ | $0.2503$ |
| flip | $16$ | $1$ | $1$ | $0$ |
| flip | $256$ | $1$ | $1$ | $0$ |

The spikes converge in probability and almost surely, but their mean distance stays near $1$. The typewriter and the independent indicators converge in probability and in mean, and they do not settle. The flip does not converge in probability at all.
:::

## Convergence in mean

::: definition def:pexp-convergence-mean (Convergence in mean)
Let $p \ge 1$, and let $X_1, X_2, \ldots$ and $X$ be random variables on one probability space with finite moments of order $p$. Then $X_n \to X$ in $L^p$, or in mean of order $p$, when
$$ \mathbb{E}|X_n - X|^p \to 0 . $$
For $p = 1$ this is **convergence in mean**, and for $p = 2$ it is convergence in mean square.
:::

In the language of N6 this is convergence in the norm of the space $L^p$ of the probability space. On a probability space the modes are ordered: by Lyapunov's inequality (@prop:pexp-lyapunov), convergence in $L^p$ gives convergence in $L^q$ for each $q < p$.

The four modes meet in one diagram. @fig:pexp-modes shows it, with the condition for each way back and the counterexample that shows that the condition is needed.

::: figure fig:pexp-modes {fig=p3-pexp-modes width=1.0}
The modes of convergence. A solid arrow is an implication of @thm:pexp-modes. Its note says when the arrow can be reversed, and names the sequence of @ex:pexp-four-sequences that shows that the reverse arrow fails in general. The dashed arrows between almost sure convergence and convergence in $L^p$ fail in both directions.
:::

::: theorem thm:pexp-modes (The modes of convergence)
Let $X_1, X_2, \ldots$ and $X$ be random variables on one probability space, and let $p \ge 1$.

1. If $X_n \to X$ almost surely, then $X_n \to X$ in probability.
2. If $X_n \to X$ in $L^p$, then $X_n \to X$ in probability.
3. If $X_n \to X$ in probability, then $X_n \to X$ in distribution.
4. If $X_n \to X$ in probability, then a subsequence converges almost surely.
5. If $X_n \to X$ in probability and $(|X_n|^p)$ is uniformly integrable, then $X_n \to X$ in $L^p$.
6. If $X_n \to c$ in distribution for a constant $c$, then $X_n \to c$ in probability.

No other implication holds in general. The spikes converge almost surely and not in $L^1$; the typewriter converges in each $L^p$ and not almost surely; the flip converges in distribution and not in probability.
:::

::: proof
Part 1 is @prop:as-implies-probability of P1, and part 3 is @prop:lln-probability-implies-distribution. For part 2, Markov's inequality applied to $|X_n - X|^p$ gives
$$ \mathbb{P}(|X_n - X| > \varepsilon) \le \frac{\mathbb{E}|X_n - X|^p}{\varepsilon^p} \to 0 . $$
Part 4 is @prop:pexp-subsequence below.

For part 5, first take $p = 1$: this is Vitali's theorem (@thm:pexp-vitali). For $p > 1$, put $Y_n = |X_n - X|^p$. Then $Y_n \to 0$ in probability. Along a subsequence $X_{n_k} \to X$ almost surely, so $|X|^p$ is integrable by Fatou's lemma, as in the proof of @thm:pexp-vitali. Since $Y_n \le 2^{p - 1}(|X_n|^p + |X|^p)$ by the convexity of $x \mapsto x^p$, the family $(Y_n)$ is uniformly integrable, by part 2 of @prop:pexp-ui-forms. Vitali's theorem gives $\mathbb{E}[Y_n] \to 0$.

For part 6, let $\varepsilon > 0$. The distribution function of the constant $c$ is continuous at $c - \varepsilon$ and at $c + \varepsilon$, so
$$ \mathbb{P}(|X_n - c| > \varepsilon) \le F_n(c - \varepsilon) + 1 - F_n(c + \varepsilon) \to 0 + 1 - 1 = 0 . $$

The counterexamples: the spikes have $\mathbb{E}|X_n| = 1$, and they tend to $0$ almost surely. For the typewriter, $\mathbb{E}|X_n|^p = 2^{-k} \to 0$, and each point is hit once in each block $2^k \le n < 2^{k + 1}$, so $X_n(\omega)$ converges for no $\omega$. The flip has $|X_n - X| = 1$ and $X_n$ has the law of $X$.
:::

@fig:pexp-typewriter draws the typewriter as a picture of the sample space against $n$. The dashed line is one sample point $\omega$, and it meets one bar in each block.

::: figure fig:pexp-typewriter {fig=p3-pexp-typewriter width=1.0}
The typewriter sequence for $n = 1, \ldots, 63$. Column $n$ is the interval of $\omega$ where $X_n = 1$, of length $2^{-k}$ for $2^k \le n < 2^{k + 1}$. The intervals sweep $[0, 1)$ once in each block. The point $\omega = 0.3$ (dashed) is hit once in each of the six blocks, at the dots, so $X_n(0.3) = 1$ for infinitely many $n$.
:::

The simulation of @ex:pexp-four-sequences follows the next algorithm. It needs whole paths, not only the law of each $X_n$, since almost sure convergence is a property of paths.

::: algorithm alg:pexp-modes (Simulate the modes of convergence)
Input: a way to draw one path $n \mapsto X_n(\omega)$ and its limit $X(\omega)$, an index $n$, a number $m$ of paths and a tolerance $\varepsilon$.

1. Set three counters to $0$: far, mean and settled.
2. Repeat $m$ times: draw a path. Let $d = |X_n(\omega) - X(\omega)|$. Add $d$ to mean, and add $1$ to far if $d > \varepsilon$. Add $1$ to settled if $|X_k(\omega) - X(\omega)| \le \varepsilon$ for each $k$ from $n$ to $4n$.
3. Return far$/m$, mean$/m$ and settled$/m$, the estimates of $\mathbb{P}(|X_n - X| > \varepsilon)$, of $\mathbb{E}|X_n - X|$ and of the probability that the path stays close on $[n, 4n]$.
:::

```go file=examples/P3/integrability/integrability.go region=modes
var st ModeStats
for range m {
    x := md.Path(rng)
    lim := 0.0
    if md.Name == "flip" {
        lim = 1 - x(1) // the coin x itself
    }
    d := math.Abs(x(n) - lim)
    st.Mean += d
    if d > eps {
        st.Far++
    }
    settled := true
    for k := n; k <= 4*n && settled; k++ {
        settled = math.Abs(x(k)-lim) <= eps
    }
    if settled {
        st.Settled++
    }
}
fm := float64(m)
return ModeStats{st.Far / fm, st.Mean / fm, st.Settled / fm}
```

The settled column needs care. A window $[n, 4n]$ is finite, and almost sure convergence is about all $k \ge n$. For the independent indicators the probability that no $X_k$ with $n \le k \le 4n$ equals $1$ is
$$ \prod_{k = n}^{4n} \Big(1 - \frac1k\Big) = \frac{n - 1}{4n} , $$
by a telescoping product, which is $0.2344$ for $n = 16$ and $0.2490$ for $n = 256$, near the simulated values. On the window $[n, N]$ the product is $(n - 1)/N$, which tends to $0$ as $N \to \infty$. So almost every path has a $1$ after each index, and the sequence does not converge almost surely. Chapter 3 proves this with the second lemma of Borel and Cantelli.

## Subsequences

Convergence in probability does not give almost sure convergence, but it gives it along a subsequence. The proof chooses the subsequence so fast that the first lemma of Borel and Cantelli applies (N6, @prop:mct-borel-cantelli). N6 proves the same result for convergence in measure (@prop:lsp-riesz-subsequence).

::: proposition prop:pexp-subsequence (A subsequence converges almost surely)
1. If $X_n \to X$ in probability, then there are indices $n_1 < n_2 < \cdots$ with $X_{n_k} \to X$ almost surely.
2. $X_n \to X$ in probability if and only if each subsequence of $(X_n)$ has a further subsequence that converges to $X$ almost surely.
:::

::: proof
1. Choose $n_k > n_{k - 1}$ with $\mathbb{P}(|X_{n_k} - X| > 2^{-k}) < 2^{-k}$. The sum of these probabilities is finite, so by the lemma of Borel and Cantelli, almost surely only finitely many of the events occur. On this event of probability $1$, $|X_{n_k} - X| \le 2^{-k}$ for each large $k$, so $X_{n_k} \to X$.

2. If $X_n \to X$ in probability, so does each subsequence, and part 1 applies to it. Conversely, suppose that $X_n$ does not tend to $X$ in probability. Then there are $\varepsilon > 0$, $\eta > 0$ and a subsequence with $\mathbb{P}(|X_{n_j} - X| > \varepsilon) \ge \eta$ for each $j$. A further subsequence of it converges almost surely, so in probability by part 1 of @thm:pexp-modes, and this contradicts the bound $\eta$.
:::

For the typewriter, the subsequence $n_k = 2^k$ gives the intervals $[0, 2^{-k})$, and $X_{2^k}(\omega) = 0$ as soon as $2^{-k} \le \omega$. So $X_{2^k} \to 0$ at each $\omega > 0$.

Part 2 is a property that each convergence in a metric space has: a sequence converges to $x$ if each subsequence has a further subsequence that converges to $x$. In fact convergence in probability comes from a distance.

::: proposition prop:pexp-metric-probability (A distance for convergence in probability)
For random variables $X$ and $Y$ put $d(X, Y) = \mathbb{E}\big[\min(|X - Y|, 1)\big]$. Then $d$ is a distance on the random variables, if we identify variables that are equal almost surely, and $X_n \to X$ in probability if and only if $d(X_n, X) \to 0$.
:::

::: proof
The function $t \mapsto \min(t, 1)$ is nondecreasing and subadditive on $[0, \infty)$, so $\min(|X - Z|, 1) \le \min(|X - Y|, 1) + \min(|Y - Z|, 1)$, and the triangle inequality follows by taking means. If $d(X, Y) = 0$, then $X = Y$ almost surely. For $0 < \varepsilon < 1$,
$$ \varepsilon \, \mathbb{P}(|X - Y| > \varepsilon) \le d(X, Y) \le \varepsilon + \mathbb{P}(|X - Y| > \varepsilon) . $$
The left inequality is Markov's inequality for $\min(|X - Y|, 1)$, and the right one splits the mean on the event $\{|X - Y| > \varepsilon\}$. Both directions of the equivalence follow.
:::

There is no such distance for almost sure convergence. If there were one, the typewriter would converge almost surely to $0$, by part 2 of @prop:pexp-subsequence and the fact that a sequence in a metric space converges when each subsequence has a further subsequence with the same limit. @exr:pexp-metric-probability asks for the details.

::: pitfall pit:pexp-flip (In distribution is not about values)
The flip $X_n = 1 - X$ has the same law as $X$ for each $n$, so it converges in distribution to $X$, and also to $1 - X$ and to each other fair coin on any space. A limit in distribution is a law, not a random variable. Only part 6 of @thm:pexp-modes goes back, and only to a constant.
:::

::: check chk:pexp-modes
1. Let $X_n = \sqrt{n} \, \mathbf{1}\{U < 1/n\}$. In which of the four modes does $X_n \to 0$? Check $L^1$ and $L^2$.
2. For the typewriter, $X_{2^k} \to 0$ at each $\omega > 0$. What happens at $\omega = 0$? Find a subsequence that tends to $0$ at each $\omega \in [0, 1)$.
3. Compute $d(X_n, 0)$ for the spikes, with $d$ from @prop:pexp-metric-probability.
:::
