---
title: No code pays less
---

The estimator of @sec:lziv-kt pays at most $\frac12 \log n + 1$ bits for an unknown coin. Can a cleverer law do better, say with $\frac14 \log n$ bits? For one coin it can: if the law $q$ is $p_{0.3}$ itself, it pays nothing for $\theta = 0.3$. But then it pays far more for other coins. We prove that each law pays about $\frac12 \log n$ bits at some coin, and even in the mean over all coins.

## The best law for a mean

Let $\theta$ be uniform on $[0, 1]$, and let us look for the law $q$ with the least mean redundancy $\int_0^1 D(p_\theta \,\Vert\, q) \, d\theta$. The candidate is the mean of the laws $p_\theta$. By @eq:lziv-uniform-mixture this is the law $q^*$ of @prop:lziv-two-part.

::: lemma lem:lziv-mixture (The mixture is best) {lean="none: not in Mathlib"}
Let $q$ be a law on $\{0, 1\}^n$. Then
$$ \int_0^1 D(p_\theta \,\Vert\, q) \, d\theta = \int_0^1 D(p_\theta \,\Vert\, q^*) \, d\theta + D(q^* \,\Vert\, q) . $$ {#eq:lziv-compensation}
:::

::: proof
If $q(x^n) = 0$ for some word, then $D(p_\theta \,\Vert\, q) = \infty$ for $0 < \theta < 1$, and $D(q^* \,\Vert\, q) = \infty$ too. Now let $q > 0$. For each $\theta$
$$ D(p_\theta \,\Vert\, q) - D(p_\theta \,\Vert\, q^*) = \sum_{x^n} p_\theta(x^n) \log \frac{q^*(x^n)}{q(x^n)} . $$
This is a finite sum of polynomials in $\theta$. The integral of $p_\theta(x^n)$ over $\theta$ is $q^*(x^n)$, so the integral of the right side is $D(q^* \,\Vert\, q)$.
:::

Since a divergence is at least 0 (@thm:mutu-nonnegative), no law has a smaller mean redundancy than $q^*$. So we need the redundancy of $q^*$ only, and it can be computed. Let $K$ be the number of ones in $n$ flips of the coin $\theta$. Then $p_\theta(x^n) \binom nk = \mathbb{P}(K = k)$ for each word with $k$ ones, so
$$ D(p_\theta \,\Vert\, q^*) = \mathbb{E} \log \Big( (n + 1) \binom nK p_\theta(X^n) \Big) = \log (n + 1) - H(K) . $$ {#eq:lziv-mixture-redundancy}
This has a clear meaning. The law $q^*$ pays $\log (n + 1)$ bits for the count, and a coder who knows $\theta$ would pay the entropy $H(K)$ for it. The count $K$ usually lies within a few times $\sqrt n$ of its mean, so $H(K)$ should be near $\log \sqrt n$.

::: lemma lem:lziv-binomial-entropy (Entropy of the count) {lean="none: not in Mathlib"}
Let $K$ have the binomial law with $n \ge 1$ flips and the chance $\theta$ in $[0, 1]$. Then $H(K) \le \frac12 \log n + 1.9$.
:::

::: proof
We compare the law of $K$ with weights in the shape of a bell. For $k = 0, \ldots, n$ let
$$ w(k) = e^{-2 (k - n \theta)^2 / n} , \qquad W = \sum_{k = 0}^n w(k) . $$
The numbers $w(k)/W$ are a law. Gibbs' inequality (@lem:entr-gibbs) gives
$$ H(K) \le \mathbb{E} \log \frac W{w(K)} = \log W + \frac{2 \log e}n \, \mathbb{E} (K - n \theta)^2 . $$
By @thm:binomial-mean-variance the last mean is $n \theta (1 - \theta) \le \frac n4$. So the second term is at most $\frac12 \log e$.

It remains to bound $W$. The function $w(t) = e^{-2 (t - n \theta)^2/n}$ rises up to $t = n \theta$ and falls after it. For an integer $k$ to the right of the top, $w(k)$ is at most the integral of $w$ over $[k - 1, k]$, if this interval also lies to the right of the top. The same holds on the left with $[k, k + 1]$. The one or two integers next to the top remain. If the top lies between $j$ and $j + 1$, the integral over $[j, j + 1]$ is at least the smaller one of $w(j)$ and $w(j + 1)$, and the larger one is at most 1. So
$$ W \le 1 + \int_{-\infty}^\infty e^{-2 (t - n \theta)^2/n} \, dt = 1 + \sqrt{\frac{\pi n}2} , $$
by @thm:normal-density-integrates with the variance $\frac n4$. Since $1 \le \sqrt n$, we get $\log W \le \frac12 \log n + \log \big( 1 + \sqrt{\pi/2} \big)$. The sum of the constants is $\log 2.2533 + \frac12 \log e = 1.172 + 0.721 < 1.9$.
:::

@fig:lziv-binomial shows the count for two values of $n$ and the entropy $H(K)$. For $\theta = \frac12$ the bound of the lemma is about 0.85 bits above the truth for large $n$.

::: figure fig:lziv-binomial {fig=p5-lziv-binomial panels=2 width=1.0}
Left: the chances of the counts for $\theta = 0.3$, with $n = 25$ (circles) and $n = 100$ (points), drawn against $k - 0.3 n$. Four times as many flips make the hill twice as wide and half as high, and this is one more bit of entropy. Right: the two costs of the count. The upper curve is $\log(n + 1)$, the lower one is $H(K)$ for $\theta = \frac12$. The gap is the redundancy of $q^*$ for $\theta = \frac12$.
:::

::: theorem thm:lziv-minimax-lower (The price of an unknown coin) {lean="none: not in Mathlib"}
Let $n \ge 1$, and let $q$ be any law on $\{0, 1\}^n$. Then
$$ \int_0^1 D(p_\theta \,\Vert\, q) \, d\theta \ge \frac12 \log n - 1.9 . $$ {#eq:lziv-lower}
So some coin $\theta$ has $D(p_\theta \,\Vert\, q) \ge \frac12 \log n - 1.9$. On the other side, the estimator of Krichevsky and Trofimov has $D(p_\theta \,\Vert\, q) \le \frac12 \log n + 1$ for all $\theta$.
:::

::: proof
By @lem:lziv-mixture the integral is at least $\int_0^1 D(p_\theta \,\Vert\, q^*) \, d\theta$. By @eq:lziv-mixture-redundancy and @lem:lziv-binomial-entropy the function under this integral is at least $\log(n + 1) - \frac12 \log n - 1.9 \ge \frac12 \log n - 1.9$. If all coins had a smaller redundancy, the integral would be smaller than the bound. The upper bound is @thm:lziv-kt with @eq:lziv-red-reg.
:::

The same holds for codes. For a uniquely decodable code with the lengths $\ell(x^n)$ there is a law $q$ with $\log \frac1{q(x^n)} \le \ell(x^n)$, as we saw in @sec:lziv-redundancy. So for some coin the mean length is at least $n h(\theta) + \frac12 \log n - 1.9$.

::: example ex:lziv-price (A thousand flips)
Let $n = 1000$. The theorem gives the lower bound $4.98 - 1.9 = 3.08$ bits. An exact computation of @eq:lziv-mixture-redundancy says more. The mean redundancy of $q^*$ is 4.38 bits, so each law on texts of 1000 bits has a coin with a redundancy of at least 4.38. The estimator never pays more than 5.81 bits. It pays this for $\theta = 0$, where the text of zeros is certain. So the best possible worst case lies between 4.38 and 5.81 bits.

These are extra bits for the whole text. For each letter the price of an unknown coin is about 0.005 bits.
:::

::: pitfall pit:lziv-price (The bound is for the worst coin)
The theorem does not say that each coin costs $\frac12 \log n$ bits. The law $p_{0.3}$ pays nothing at $\theta = 0.3$. A law can also prefer finitely many coins and pay a fixed number of bits at each of them. What cannot happen is a small price at all coins.
:::

## More unknown numbers

A coin has one unknown number. A source of independent letters from an alphabet with $m$ letters has $m - 1$ of them, since the chances have the sum 1. The estimator that adds $\frac12$ to the count of each letter has a regret of at most $\frac{m - 1}2 \log n$ plus a constant that depends on $m$ only. @exr:lziv-letters proves a bound of this form with the results of @sec:lziv-kt. In the other direction no law has a smaller first term. We state this without a proof: for each fixed $m$ the least possible worst redundancy is $\frac{m - 1}2 \log n$ plus a bounded number [@xiebarron2000].

A chain of bits with the order $k$ has $2^k$ unknown numbers, one for each context, and its price in @eq:lziv-contexts is about $2^k \cdot \frac12 \log n$. Rissanen proved a lower bound for general classes with $r$ smooth unknown numbers, under conditions that we do not list. For each $\varepsilon > 0$ the price of any code is at least $\frac{r - \varepsilon}2 \log n$, except for a set of values whose volume goes to 0 as $n$ grows [@rissanen1984]. The chains of order $k$ are such a class, with $r = 2^k$.

So a rich class is expensive. The class of all stationary sources contains the chains of all orders. By this lower bound, which we did not prove, no price $c \log n$ with a fixed number $c$ can hold for all of it. For each single source we can still reach the entropy rate. The next two sections do this with one method for all of them.

::: check chk:lziv-price
1. Compute $D(p_\theta \,\Vert\, q^*)$ for $n = 1$. For which coins is it largest?
2. Why is the mean over $\theta$ enough to find a bad coin?
3. A law $q$ gives half of its weight to $p_{0.3}$ and half to the estimator. How many bits does it pay at $\theta = 0.3$ at most, and how many at other coins?
:::
