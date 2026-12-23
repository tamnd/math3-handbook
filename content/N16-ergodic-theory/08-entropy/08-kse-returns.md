---
title: Entropy from one sequence
---

Suppose we do not know the measure. We see one long sequence $x_0 x_1 \dots x_{N-1}$ of a stationary source, for example a text. Can we read the entropy from it? We can count the frequencies of the words, or we can measure how long a word needs to come back.

## The return time of a word

In this section $\mu$ is a shift-invariant ergodic probability on the one-sided sequences over an alphabet of $k$ symbols, $\xi$ is the partition by $x_0$, and $h = h_\mu(\sigma)$. Let $R_n(x)$ be the least $r \ge 1$ such that
$$ x_r x_{r+1} \dots x_{r+n-1} = x_0 x_1 \dots x_{n-1} . $$ {#eq:kse-return}
The two words may overlap. By @thm:prc-poincare almost every $x$ has $R_n(x) < \infty$ for all $n$. Kac's theorem says that the mean of $R_n$ on a cylinder $C$ is $1 / \mu(C)$. For a typical word $\mu(C)$ is about $e^{-nh}$, so the word should come back after a time of about $e^{nh}$.

::: theorem thm:kse-return-times (Wyner and Ziv, Ornstein and Weiss)
For almost every $x$ we have $\frac1n \log R_n(x) \to h$.
:::

::: proof
Fix $\varepsilon > 0$ and write $w(x) = \xi_0^{n-1}(x)$ for the cylinder of the first $n$ symbols.

*Upper bound.* On a cylinder $C$ of length $n$ the function $R_n$ is the return time to $C$. So $\int_C R_n \, d\mu = 1$ by @thm:prc-kac, and Markov's inequality gives
$$ \mu\Big( C \cap \Big\{ R_n > \frac{e^{n \varepsilon}}{\mu(C)} \Big\} \Big) \le e^{-n\varepsilon} \mu(C) . $$
Add over the cylinders $C$. The sum of $e^{-n\varepsilon}$ over $n$ is finite, so by @prop:mct-borel-cantelli almost every $x$ has $\log R_n(x) \le n\varepsilon - \log \mu(w(x))$ for all large $n$. By @thm:kse-smb the upper limit of $\frac1n \log R_n(x)$ is at most $h + \varepsilon$.

*Lower bound.* Let $\mathcal{G}_n$ be the σ-algebra that the later symbols $x_n, x_{n+1}, \dots$ generate. Fix these later symbols, and let the first $n$ symbols run through all words. Then each $r$ is the return time of at most one word. Indeed, if $R_n(x) = r$, then $x_i = x_{i+r}$ for $i = n - 1, n - 2, \dots, 0$. In this order each letter $x_i$ is determined by later letters. There are $k^n$ words, so
$$ \sum_{C} \frac{1}{R_n} \le 1 + \frac12 + \dots + \frac{1}{k^n} \le 1 + n \log k , $$ {#eq:kse-one-word}
where the sum runs over the first $n$ symbols and the later symbols are fixed. Let $D_n$ be the set of the $x$ with $\mu(w(x) \mid \mathcal{G}_n)(x) \le e^{-n\varepsilon} / R_n(x)$. The measure of $D_n$ is the integral of its conditional probability given $\mathcal{G}_n$. This is a sum of $\mu(C \mid \mathcal{G}_n)$ over the cylinders $C$ whose points with the given later symbols lie in $D_n$. So by @eq:kse-one-word
$$ \mu(D_n) \le e^{-n\varepsilon} (1 + n \log k) . $$
These numbers have a finite sum. So almost every $x$ has $\log R_n(x) \ge -n\varepsilon + I(\xi_0^{n-1} \mid \mathcal{G}_n)(x)$ for all large $n$.

Let $g = I(\xi \mid \xi_1^\infty)$. It is integrable, and its integral is $h$ by part 2 of @prop:kse-rate and @thm:kse-kolmogorov-sinai. Parts 2 and 6 of @thm:kse-entropy-rules, used $n$ times, give
$$ I(\xi_0^{n-1} \mid \mathcal{G}_n) = \sum_{j=0}^{n-1} I(\sigma^{-j}\xi \mid \mathcal{G}_{j+1}) = \sum_{j=0}^{n-1} g \circ \sigma^j . $$ {#eq:kse-later}
By @thm:bkh-birkhoff the lower limit of $\frac1n \log R_n(x)$ is at least $h - \varepsilon$.
:::

Wyner and Ziv proved the convergence in probability [@wynerziv1989], and Ornstein and Weiss proved it almost everywhere [@ornsteinweiss1993].

## Three estimates

The first estimate uses the frequencies of the words.

::: algorithm alg:kse-block-entropy (Entropy from blocks)
*Input:* a sequence $x_0 \dots x_{N-1}$ and a length $n$. *Output:* two estimates of $h$.

1. For each word $w$ of length $n$ count its places among the $N - n + 1$ places of the sequence. Divide by $N - n + 1$ to get the frequency $f(w)$.
2. Put $\widehat{H}_n = -\sum_w f(w) \log f(w)$, and compute $\widehat{H}_{n-1}$ in the same way.
3. Return $\frac1n \widehat{H}_n$ and $\widehat{H}_n - \widehat{H}_{n-1}$.
:::

```go file=examples/N16/entropy/entropy.go region=block
// BlockEntropy returns the entropy of the frequencies of the words of
// length n in the sequence x.
func BlockEntropy(x []byte, n int) float64 {
    count := map[string]int{}
    total := len(x) - n + 1
    for i := range total {
        count[string(x[i:i+n])]++
    }
    h := 0.0
    for _, c := range count {
        h -= float64(c) * math.Log(float64(c)/float64(total))
    }
    return h / float64(total)
}
```

For fixed $n$ the ergodic theorem gives $\widehat{H}_n \to H(\xi_0^{n-1})$ as $N \to \infty$. By @prop:kse-rate the difference $\widehat{H}_n - \widehat{H}_{n-1}$ is then the better estimate. But the length $n$ cannot grow freely. Since $\phi$ is concave, the mean of $\phi(f(w))$ is at most $\phi$ of the mean. So the expectation of $\widehat{H}_n$ is at most $H(\xi_0^{n-1})$: the estimate is too low on average. The error is large as soon as most words appear once or never. There are at most $N$ places, so $\widehat{H}_n \le \log N$. For $n > \frac{\log N}{h}$ the estimate $\frac1n \widehat{H}_n$ measures the length of the sequence and not the entropy.

The second estimate is the mean of $\frac1n \log R_n$ over many starting places. The third comes from data compression. Cut the sequence into phrases, from left to right: each phrase is the shortest word that was not a phrase before. The sequence $0\,0\,1\,0\,1\,1\,0\,1\,0\,0$ becomes $0 \mid 01 \mid 011 \mid 010 \mid 0$, where the last phrase is not complete.

::: algorithm alg:kse-lempel-ziv (Entropy from phrases)
*Input:* a sequence $x_0 \dots x_{N-1}$. *Output:* an estimate of $h$.

1. Start with the list that has only the empty word, and let $w$ be the empty word.
2. For each symbol $s$ in turn: if the word $ws$ is in the list, replace $w$ by $ws$. If not, add $ws$ to the list and let $w$ be the empty word.
3. Let $c$ be the number of the words that were added, plus $1$ if $w$ is not empty. Return $\frac{c \log c}{N}$.
:::

```go file=examples/N16/entropy/entropy.go region=phrases
// Phrases returns the number of phrases of x. Each phrase is the shortest
// word that was not a phrase before.
func Phrases(x []byte) int {
    type step struct {
        phrase int
        symbol byte
    }
    number := map[step]int{}
    at, count := 0, 0
    for _, s := range x {
        next := number[step{at, s}]
        if next == 0 {
            count++
            number[step{at, s}] = count
        }
        at = next
    }
    if at != 0 {
        count++
    }
    return count
}
```

A computer can store a phrase as the number of an earlier phrase and one more symbol, with about $\log_2 c$ bits. This is the compression method of Ziv and Lempel of 1978 [@zivlempel1978]. For an ergodic source with a finite alphabet, $\frac{c \log c}{N} \to h$ almost everywhere as $N \to \infty$. We state this without proof; see [@shields1996].

::: example ex:kse-estimates (One million symbols)
We draw $N = 10^6$ symbols of the Markov shift of @ex:kse-rate, whose entropy is $0.5575$ bits (@fig:kse-returns). The return times use the first $10^5$ places as starts.

| $n$ | $\frac1n \widehat{H}_n$ | $\widehat{H}_n - \widehat{H}_{n-1}$ | mean of $\frac1n \log_2 R_n$ |
| --- | --- | --- | --- |
| $4$ | $0.5799$ | $0.5567$ | $0.4569$ |
| $8$ | $0.5683$ | $0.5566$ | $0.4800$ |
| $12$ | $0.5642$ | $0.5552$ | $0.4933$ |
| $16$ | $0.5606$ | $0.5445$ | $0.4979$ |
| $24$ | $0.5419$ | $0.4611$ | $0.4671$ |

The differences are best for small $n$. For $n = 24$ the sequence is too short: all three numbers fall, and $12$ percent of the starts have no return. The return times give low values for each $n$. Indeed, by Kac's theorem and Jensen's inequality the mean of $\log R_n$ is at most $H(\xi_0^{n-1})$. In this sequence the mean of $\log_2 R_n$ is below $H(\xi_0^{n-1}) / \log 2$ by $0.71$ bits for $n = 8$ and by $1.05$ bits for $n = 16$. So at $n = 16$ the plain mean is still $0.06$ bits below the entropy, though $\frac1{16}H(\xi_0^{15})$ is above it. A difference helps here too: the mean of $\log_2 R_{16}$ minus the mean of $\log_2 R_8$, divided by $8$, is $0.5158$. The phrases of the first $10^3, 10^4, 10^5, 10^6$ symbols give $0.7459$, $0.7328$, $0.6851$ and $0.6556$ bits.
:::

::: figure fig:kse-returns {fig=n16-kse-returns width=0.85}
The numbers $\frac1n \log_2 R_n$ for the starting places $0, 1000, 2000, 3000, 4000$ of one random sequence of the Markov shift, and their mean over the places $0, 100, \dots, 499900$ (thick). The level line is the entropy, $0.5575$ bits. A curve is at $0$ while the first $n + 1$ symbols from its place are equal, because then $R_n = 1$.
:::

::: check chk:kse-returns
1. Let the symbols be independent and fair, with two values. What is the mean of $R_{10}$?
2. Cut $1\,1\,1\,1\,1\,1\,1\,1\,1\,1$ into phrases as in @alg:kse-lempel-ziv. How does the number of phrases of a constant sequence of length $N$ grow, and what is the estimate for large $N$?
3. A sequence has $10^4$ symbols from an alphabet of $27$. For which $n$ is the bound $\widehat{H}_n \le \log N$ smaller than $n \log 27$?
:::
