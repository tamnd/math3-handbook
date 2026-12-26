---
title: Typical words
---

The theorem describes a random word. Now we look at the set of all words that behave as the theorem says. We give this set a name and count it.

::: definition def:aepr-typical (Typical set) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$, $n \ge 1$ and $\varepsilon > 0$. The **typical set** $T_\varepsilon^n$ is the set of all words $x^n \in \mathcal{X}^n$ with $p(x^n) > 0$ and
$$ \Bigl\lvert \frac1n \log \frac1{p(x^n)} - H(p) \Bigr\rvert \le \varepsilon . $$ {#eq:aepr-typical}
In other words, $2^{-n(H(p) + \varepsilon)} \le p(x^n) \le 2^{-n(H(p) - \varepsilon)}$.
:::

For the coin with the chance $0.1$ and $n = 1000$, the set $T_{0.05}^{1000}$ is the band of @sec:aepr-opening: all words with $85$ to $115$ ones. For $n = 100$ and the same $\varepsilon$ it has only the words with $9$, $10$ or $11$ ones, and its probability is $0.382$. For $n = 5000$ it has the words with $422$ to $578$ ones, and its probability is $0.9998$.

::: theorem thm:aepr-typical-set (Size and probability of the typical set) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$ with $H = H(p)$ and $V = V(p)$, and let $\varepsilon > 0$.

1. $p^n(T_\varepsilon^n) \ge 1 - \frac V{n \varepsilon^2}$ for all $n \ge 1$. So the probability tends to $1$.
2. $T_\varepsilon^n$ has at most $2^{n(H + \varepsilon)}$ words, for all $n \ge 1$.
3. Let $0 < \delta < 1$. If $n \ge \frac V{\delta \varepsilon^2}$, then $T_\varepsilon^n$ has at least $(1 - \delta) \, 2^{n(H - \varepsilon)}$ words.
:::

::: proof
Part 1 is @eq:aepr-chebyshev, since a word outside $T_\varepsilon^n$ has the probability $0$ or differs from $H$ by more than $\varepsilon$.

For part 2, each word of the typical set has at least the probability $2^{-n(H + \varepsilon)}$, and together they have at most the probability $1$. So their number times $2^{-n(H + \varepsilon)}$ is at most $1$.

For part 3, the condition on $n$ says that $\frac V{n \varepsilon^2} \le \delta$. Then the words of the set have at least the probability $1 - \delta$ together, by part 1. Each has at most $2^{-n(H - \varepsilon)}$. So their number times $2^{-n(H - \varepsilon)}$ is at least $1 - \delta$.
:::

For the coin with $n = 1000$ and $\varepsilon = 0.05$ part 2 gives at most $2^{519.0}$ words. The true number is $2^{510.4}$. The exponent $H + \varepsilon$ in the bound cannot be replaced by $H$, since most words of the set are those with $115$ ones.

@fig:aepr-typical compares two ways to look at the words. If each word counts the same, then almost all words have about $500$ ones. If each word counts with its probability, then the mass is near $100$ ones. The typical set is nothing in the first picture and almost everything in the second.

::: figure fig:aepr-typical {fig=p5-aepr-typical width=1.0 panels=2}
The words of $1000$ bits, sorted by their number of ones. Left: each word counts the same, and the law is that of a fair coin. Right: each word counts with its probability for the coin with the chance $0.1$. The band from $85$ to $115$ ones is the typical set $T_{0.05}^{1000}$. It holds the part $2^{-489.6}$ of all words and $0.898$ of the probability.
:::

## The least number of words

The typical set is a good set, since it is small and has a large probability. Is there a much smaller one? For $0 < \delta < 1$ let
$$ N_n(\delta) = \min \{ \lvert A \rvert : A \subseteq \mathcal{X}^n, \ p^n(A) \ge 1 - \delta \} $$ {#eq:aepr-least}
be the least number of words that have at least the probability $1 - \delta$ together.

This number has a direct meaning for storage. Suppose that we store each word of $n$ letters as one of $M$ numbers, and that we read back a word from this number. Whatever the method is, at most $M$ words come back without an error, one for each number. So a method with an error probability of at most $\delta$ needs $M \ge N_n(\delta)$. And $M = N_n(\delta)$ is enough: give each word of a best set its own number. The number takes $\lceil \log N_n(\delta) \rceil$ bits.

::: theorem thm:aepr-source-coding (Source coding theorem for blocks) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$ with $H = H(p)$ and $V = V(p)$. For all $n \ge 1$ and $0 < \delta < 1$,
$$ nH - \sqrt{\frac{2nV}{1 - \delta}} - \log \frac2{1 - \delta} \ \le \ \log N_n(\delta) \ \le \ nH + \sqrt{\frac{nV}\delta} . $$ {#eq:aepr-source-coding}
So $\frac1n \log N_n(\delta) \to H(p)$ for each fixed $\delta$ in $(0, 1)$.
:::

::: proof
*A good set.* Put $s = \sqrt{nV/\delta}$. Let $A$ be the set of the words with $p(x^n) > 0$ and $\log \frac1{p(x^n)} \le nH + s$. If $V > 0$, then @eq:aepr-chebyshev with $\varepsilon = s/n$ gives $p^n(A) \ge 1 - \frac{nV}{s^2} = 1 - \delta$. If $V = 0$, then $\log \frac1{p(X^n)} = nH$ with probability one, and $p^n(A) = 1$. Each word of $A$ has at least the probability $2^{-(nH + s)}$, so $A$ has at most $2^{nH + s}$ words.

*No set is much smaller.* Put $t = \sqrt{2nV/(1 - \delta)}$. Let $B$ be the set of the words with $p(x^n) > 0$ and $\log \frac1{p(x^n)} \ge nH - t$. In the same way $p^n(B) \ge 1 - \frac{nV}{t^2} = 1 - \frac{1 - \delta}2$ if $V > 0$, and $p^n(B) = 1$ if $V = 0$. Now let $A$ be any set with $p^n(A) \ge 1 - \delta$. Then
$$ p^n(A \cap B) \ge (1 - \delta) - \frac{1 - \delta}2 = \frac{1 - \delta}2 . $$
Each word of $B$ has at most the probability $2^{-(nH - t)}$. So $A \cap B$ has at least $\frac{1 - \delta}2 \, 2^{nH - t}$ words, and $A$ has at least as many. This holds for a smallest $A$ too.

Divide by $n$. Both bounds tend to $H$.
:::

The limit does not depend on $\delta$. So a rate of $H + 0.01$ bits for each letter is enough for any small error, if $n$ is large. With $H - 0.01$ bits the error is not only positive. It tends to $1$, because $2^{n(H - 0.01)}$ is below $N_n(\delta)$ for each fixed $\delta < 1$ and all large $n$.

The theorem is a known one in a new form. Let $q$ be the uniform law on $\mathcal{X}$. Then $q^n(A) = \lvert A \rvert/\lvert \mathcal{X} \rvert^n$, so the smallest set of words is the best test of $p$ against $q$. Stein's lemma (@thm:mutu-stein) gives the exponent $D(p \,\Vert\, q) = \log \lvert \mathcal{X} \rvert - H(p)$, and this is the same statement.

For the coin with $n = 1000$ and $\delta = 0.01$ the bounds are $425.2$ and $769.7$. The exact value of $\log N$ is $531.5$. The program finds it as follows. The best set takes the words in the order of their probability, so for $a < \frac12$ first the word without ones, then all words with one $1$, and so on.

```go file=examples/P5/typical/typical.go region=least
// LogLeast returns log N, where N is the least number of words of n bits that
// have the probability 1 - da/db together. A bit is 1 with the chance
// a/b < 1/2. It also returns the number of ones in the last words of the set.
func LogLeast(n, a, b, da, db int64) (float64, int64) {
    // The set needs the weight ceil((db - da) b^n / db) in units of 1/b^n.
    need := ceilDiv(new(big.Int).Mul(big.NewInt(db-da), power(b, n)), big.NewInt(db))
    size := new(big.Int)
    for k := int64(0); ; k++ {
        c := new(big.Int).Binomial(n, k)
        one := wordWeight(n, k, a, b)
        all := new(big.Int).Mul(c, one)
        if all.Cmp(need) >= 0 {
            return Log2(size.Add(size, ceilDiv(need, one))), k
        }
        need.Sub(need, all)
        size.Add(size, c)
    }
}
```

So the best set for $\delta = 0.01$ holds all words with at most $122$ ones, and a part of the words with $123$ ones.

::: pitfall pit:aepr-most-likely (The typical set is not the set of the most likely words)
The word $00 \ldots 0$ is the most likely one, and it belongs to each best set. It does not belong to $T_{0.05}^{1000}$, since its exponent for each letter is $0.152$ and not near $0.469$. In general the typical set leaves out the words that are too likely as well as those that are too unlikely. This costs little: the words with fewer than $85$ ones have the probability $0.049$. And they save little: they are fewer than $2^{412}$ of $2^{510}$ words. The advantage of the typical set is that all its words have nearly the same exponent.
:::

The proofs used one property of the source: $\frac1n \log \frac1{p(X^n)}$ converges in probability to a constant.

::: remark rem:aepr-transfer (Other sources)
Let $X_1, X_2, \ldots$ be any random letters, let $p(x^n)$ be the probability of the word $x^n$, and suppose that $\frac1n \log \frac1{p(X^n)} \to H$ in probability for a number $H$. Define $T_\varepsilon^n$ and $N_n(\delta)$ as before with this $p$ and this $H$. Then the probability of $T_\varepsilon^n$ tends to $1$. For each $\delta$ and all large $n$, it has at most $2^{n(H + \varepsilon)}$ and at least $(1 - \delta) 2^{n(H - \varepsilon)}$ words, and $\frac1n \log N_n(\delta) \to H$. To see this, repeat the proofs with "for large $n$ the probability is at least $1 - \delta$" in place of Chebyshev's inequality. Sections 4.7 and 4.8 use this for sources with a memory.
:::

::: check chk:aepr-typical
1. Show that for the uniform law on $\mathcal{X}$ the typical set $T_\varepsilon^n$ is $\mathcal{X}^n$, for each $\varepsilon > 0$.
2. A source of independent letters has the entropy $2.1$ bits. Blocks of $n$ letters are stored with $2n$ bits. What happens to the error for $n \to \infty$?
3. Show that a set $A$ with $p^n(A) \ge 1 - \delta$ and the set $T_\varepsilon^n$ have at least the probability $1 - \delta - \frac V{n \varepsilon^2}$ in common.
:::
