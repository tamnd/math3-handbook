---
title: The estimator of Krichevsky and Trofimov
---

The second method of @sec:lziv-opening adds a half to each count. Why a half, and what does it cost at most? First we compute the product of all chances of a text. Then we bound its regret for each single text.

::: definition def:lziv-kt (Estimator of Krichevsky and Trofimov) {lean="none: not in Mathlib"}
Let a word of bits have $a$ zeros and $b$ ones. The **Krichevsky-Trofimov estimator** gives the next bit the chances
$$ \text{for a 0: } \frac{a + \frac12}{a + b + 1} , \qquad \text{for a 1: } \frac{b + \frac12}{a + b + 1} . $$ {#eq:lziv-kt}
:::

::: proposition prop:lziv-kt-product (The product of the chances) {lean="none: not in Mathlib"}
Let a text have $a$ zeros and $b$ ones, in any order. The product of the chances of its bits is
$$ \kappa(a, b) = \frac{\frac12 \cdot \frac32 \cdots (a - \frac12) \cdot \frac12 \cdot \frac32 \cdots (b - \frac12)}{(a + b)!} , $$ {#eq:lziv-kt-product}
where an empty product is 1. It is also a mean over all coins:
$$ \kappa(a, b) = \int_0^1 \theta^b (1 - \theta)^a \, \frac{d\theta}{\pi \sqrt{\theta (1 - \theta)}} . $$ {#eq:lziv-kt-mixture}
:::

::: proof
The denominators of the chances are $1, 2, \ldots, a + b$, and their product is $(a + b)!$. The numerators of the zeros are $\frac12, \frac32, \ldots, a - \frac12$ in this order, wherever the zeros stand. The same holds for the ones. This proves the first formula.

Let $I(a, b)$ be the integral. With the beta function, $I(a, b) = \frac1\pi \mathrm{B}(b + \frac12, a + \frac12)$. By part 2 of @prop:cl-beta-function
$$ I(a, b + 1) = \frac{b + \frac12}{a + b + 1} \, I(a, b) , $$
and by the symmetry in part 1 the same holds for $a$. These are the factors of @eq:lziv-kt. It remains to see that $I(0, 0) = 1$. Substitute $\theta = \sin^2 u$ with $0 < u < \frac\pi2$. Then $d\theta = 2 \sin u \cos u \, du$ and $\sqrt{\theta (1 - \theta)} = \sin u \cos u$, so $I(0, 0) = \frac1\pi \int_0^{\pi/2} 2 \, du = 1$.
:::

So the learning code is a law on texts, and this law has two stages: draw a coin $\theta$ with the density $\frac1{\pi \sqrt{\theta(1 - \theta)}}$, then flip it $n$ times. The density has more weight near 0 and near 1, as @fig:lziv-beta shows. Such a mean of laws is called a mixture.

::: figure fig:lziv-beta {fig=p5-lziv-beta panels=2 width=1.0}
Left: the density $\frac{1}{\pi \sqrt{\theta (1 - \theta)}}$ of the coins in the mixture. The dashed line is the uniform density. Right: what each mixture believes about the coin after the word 00000001 with seven zeros and a one. Both have moved to the left, and the peak of the solid curve is nearer to 0.
:::

What if we use the uniform density? Then the same steps give the integral $\mathrm{B}(b + 1, a + 1)$, and the next bit is 1 with the chance $\frac{b + 1}{a + b + 2}$. By part 3 of @prop:cl-beta-function the product is
$$ \int_0^1 \theta^b (1 - \theta)^a \, d\theta = \frac{a! \, b!}{(a + b + 1)!} = \frac1{(n + 1) \binom nb} \qquad (n = a + b) . $$ {#eq:lziv-uniform-mixture}
This is the law $q^*$ of @prop:lziv-two-part. So counting first and adding 1 to each count are the same code, up to the rounding. The first form needs the whole text at the start, and the second form does not.

## The regret

The next theorem is the promise of the estimator. It holds for each text, and it needs no chance at all.

::: theorem thm:lziv-kt (Regret of the estimator) {lean="none: not in Mathlib"}
Let a text of $n \ge 1$ bits have $b$ ones. Then
$$ \log \frac1{\kappa(n - b, b)} \le n \, h\Big( \frac bn \Big) + \frac12 \log n + 1 . $$ {#eq:lziv-kt-regret}
Equality holds exactly for $n = 1$.
:::

::: proof
Let $a = n - b$. By @eq:lziv-best-coin the claim says that
$$ \Delta(a, b) = \sqrt n \, \kappa(a, b) \, \frac{n^n}{a^a b^b} $$
is at least $\frac12$. For $n = 1$ we have $\kappa = \frac12$ and $\Delta = \frac12$. We show that one more letter always makes $\Delta$ larger. Let the new letter be a 0; for a 1 change the roles of $a$ and $b$. By @eq:lziv-kt
$$ \frac{\Delta(a + 1, b)}{\Delta(a, b)} = \underbrace{\Big( 1 + \frac1n \Big)^{n + \frac12}}_{g(n)} \cdot \underbrace{\frac{(a + \frac12) \, a^a}{(a + 1)^{a + 1}}}_{f(a)} . $$
We claim that $\ln g(n) > 1$ and $\ln f(a) > -1$. Then the ratio is larger than 1.

We use the series $\frac12 \ln \frac{1 + s}{1 - s} = s + \frac{s^3}3 + \frac{s^5}5 + \cdots$ for $0 < s < 1$. For $s = \frac1{2n + 1}$ the quotient $\frac{1 + s}{1 - s}$ is $1 + \frac1n$, and $n + \frac12 = \frac1{2s}$. So
$$ \ln g(n) = \frac1{2s} \cdot 2 \Big( s + \frac{s^3}3 + \cdots \Big) = 1 + \frac{s^2}3 + \frac{s^4}5 + \cdots > 1 . $$

For $a = 0$ we have $f(0) = \frac12 > \frac1e$. For $a \ge 1$ put $s = \frac1{2a + 1}$. Then
$$ \ln f(a) = \Big( a + \frac12 \Big) \ln \frac a{a + 1} + \ln \frac{a + \frac12}{\sqrt{a (a + 1)}} . $$
The first term is $-1 - \frac{s^2}3 - \frac{s^4}5 - \cdots$ by the first computation. In the second term $\frac{a (a + 1)}{(a + \frac12)^2} = 1 - s^2$, so this term is $-\frac12 \ln(1 - s^2) = \frac{s^2}2 + \frac{s^4}4 + \cdots$. Since $\frac12 > \frac13$, $\frac14 > \frac15$ and so on, the sum is larger than $-1$.
:::

By @eq:lziv-red-reg the redundancy of the estimator is at most $\frac12 \log n + 1$ for each coin. For $n = 1000$ this is 5.98 bits.

::: example ex:lziv-kt (Ten bits)
A text has eight zeros and two ones. The best coin has the chance $\frac15$ for a 1, and it needs $10 \, h(0.2) = 7.22$ bits. The estimator gives
$$ \kappa(8, 2) = \frac{\frac12 \cdot \frac32 \cdots \frac{15}2 \cdot \frac12 \cdot \frac32}{10!} = \frac{429}{262144} , $$
so its cost is 9.26 bits. The regret is 2.04 bits, and the bound is $\frac12 \log 10 + 1 = 2.66$. All orders of the ten bits have the same cost.
:::

The program computes $\kappa$ with exact fractions. It goes through the text once and keeps two counts.

```go file=examples/P5/universal/universal.go region=estimator
// Estimate returns the product of the chances that the estimator gives to the
// bits of the word x, as an exact fraction.
func Estimate(x []int) *big.Rat {
    p := big.NewRat(1, 1)
    var seen [2]int64 // the numbers of zeros and ones so far
    for _, bit := range x {
        n := seen[0] + seen[1]
        p.Mul(p, big.NewRat(2*seen[bit]+1, 2*(n+1)))
        seen[bit]++
    }
    return p
}
```

A coder for long texts does not multiply fractions. It gives the counts to the arithmetic coder of @sec:srcd-arithmetic, one letter after the other, and its table of counts changes after each letter.

How good is the bound? @fig:lziv-regret shows the regret of both rules for $n = 50$. The estimator has the largest regret at the ends. For a text of $n$ zeros
$$ \kappa(n, 0) = \frac{1 \cdot 3 \cdots (2n - 1)}{2 \cdot 4 \cdots (2n)} = \binom{2n}n 4^{-n} , $$ {#eq:lziv-kt-zeros}
and by @thm:stirling this is close to $\frac1{\sqrt{\pi n}}$. So the regret is close to $\frac12 \log (\pi n) = \frac12 \log n + 0.83$. The same theorem gives about $\frac12 \log \frac{\pi n}2 = \frac12 \log n + 0.33$ in the middle.

::: figure fig:lziv-regret {fig=p5-lziv-regret width=1.0}
The regret for texts of 50 bits with $k$ ones. Points: the estimator with the start value $\frac12$. It lies between 3.16 and 3.65, below the bound 3.82 (dashed line). Circles: the rule that adds 1. It is a little better in the middle, 2.52, and worse at the ends, 5.67.
:::

The rule that adds 1 pays less for coins with a chance near $\frac12$ and up to $\log(n + 1)$ for nearly constant texts. The half is a good compromise for all texts at once. @exr:lziv-rule-one compares the two rules.

## Contexts

A text with a memory needs more than one pair of counts. Fix an order $k$. The context of a letter is the block of the $k$ letters before it. We keep one pair of counts for each context, and each pair has its own estimator. The first $k$ letters have no full context, so we give each of them the chance $\frac12$.

::: proposition prop:lziv-contexts (Estimator with contexts) {lean="none: not in Mathlib"}
Let $x^n$ be a text of $n > k$ bits, and let $Q(\cdot \mid s)$ be any law on $\{0, 1\}$ for each block $s$ of $k$ bits. The cost of $x^n$ for the estimator of order $k$ is at most
$$ \sum_{i = k + 1}^n \log \frac1{Q(x_i \mid x_{i-k} \ldots x_{i-1})} + k + 2^k \Big( \frac12 \log n + 1 \Big) . $$ {#eq:lziv-contexts}
:::

::: proof
Take the letters that follow the context $s$, and let there be $n_s$ of them. They are a text of their own, and the estimator of $s$ codes it. If $n_s \ge 1$, by @thm:lziv-kt its cost is at most $\frac12 \log n_s + 1$ more than the cost for the best coin, so also for the coin $Q(\cdot \mid s)$. Here $n_s \le n$, and there are $2^k$ contexts. The first $k$ letters cost $k$ bits.
:::

Let the source be a stationary chain in which the law of each letter depends on the last $k$ letters. With its true transition chances in the place of $Q$, the mean of the sum is $(n - k) \overline H$. The rest is at most $k + 2^k (\frac12 \log n + 1)$. After a division by $n$ it tends to 0. So for each $k$ the arithmetic code for this estimator is universal for all chains of bits of order $k$.

The factor $2^k$ is the price of a long memory. With $k = 10$ and $n = 1000$ there are more contexts than letters, and the bound says nothing. @exr:lziv-orders mixes the estimators of many orders into one.

::: check chk:lziv-kt
1. A text has five zeros so far. Which chance does the estimator give to a 1, and which chance does the rule that adds 1 give?
2. Compute $\kappa(2, 2)$. How many texts have two zeros and two ones, and which part of the whole probability do they get?
3. A text consists of 500 blocks 01. What is, up to about 20 bits, the cost of the estimator without contexts, and what is it with $k = 1$?
:::
