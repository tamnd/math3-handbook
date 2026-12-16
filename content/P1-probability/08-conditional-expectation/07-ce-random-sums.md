---
title: Random sums and Wald's identity
---

An insurance company gets $N$ claims in a year, and the claims have the sizes $X_1, X_2, \dots$ in euros. The total that the company pays is
$$ S = X_1 + X_2 + \cdots + X_N , $$
a sum with a random number of random terms, and $S = 0$ when $N = 0$. The die and the coins of the opening are a sum of this kind: $H$ is the sum of $N$ indicators of heads. @fig:ce-random-sum shows six games and the law of $H$.

::: figure fig:ce-random-sum {fig=p1-random-sum width=1}
A sum with a random number of terms. (a) Six games of the die and the coins: each row has $N$ tosses, a filled square for a head, and the total $H$ at the right. (b) The law of $H$, $\mathbb{P}(H = h) = \frac16 \sum_{n=1}^{6} \binom{n}{h} 2^{-n}$, with its mean $\frac74$ marked by a triangle.
:::

If $N$ were a fixed number $n$, the mean would be $n\mu$, where $\mu$ is the mean of one term. When $N$ is random but independent of the terms, condition on it. Given $N = n$, the sum is $X_1 + \cdots + X_n$, so its conditional mean is $n\mu$. The tower rule then gives $\mathbb{E}[S] = \mathbb{E}[N\mu] = \mathbb{E}[N] \, \mu$: the mean number of terms times the mean of one term. Abraham Wald proved this rule in 1944, in a stronger form that we discuss below [@wald1944].

## Wald's identity

::: theorem thm:wald-identity (Wald's identity)
Let $X_1, X_2, \dots$ be independent random variables with one common law and the mean $\mu$, and let $N$ be a random variable with values in $\{0, 1, 2, \dots\}$ and $\mathbb{E}[N] < \infty$, independent of the sequence $X_1, X_2, \dots$. Let $S = X_1 + \cdots + X_N$. Then
$$ \mathbb{E}[S] = \mathbb{E}[N] \, \mu . $$
If also $\operatorname{Var}(X_1) = \sigma^2 < \infty$ and $\mathbb{E}[N^2] < \infty$, then
$$ \operatorname{Var}(S) = \mathbb{E}[N] \, \sigma^2 + \mu^2 \operatorname{Var}(N) . $$
:::

::: proof
We give the proof when the $X_i$ are discrete; then $S$ is discrete, and the tools of Sections 1 to 4 apply to the pair $(N, S)$. The general case needs the tower rule for a discrete $N$ and any integrable $S$, which follows in the same way from the general integral of N6.

Fix $n$ with $\mathbb{P}(N = n) > 0$. The event $\{N = n\}$ is independent of $(X_1, \dots, X_n)$, so
$$ \mathbb{P}(S = s \mid N = n) = \frac{\mathbb{P}(N = n, \, X_1 + \cdots + X_n = s)}{\mathbb{P}(N = n)} = \mathbb{P}(X_1 + \cdots + X_n = s) . $$
Given $N = n$, the sum $S$ has the law of $S_n = X_1 + \cdots + X_n$. Hence $\mathbb{E}[S \mid N = n] = n\mu$ by @thm:linearity-expectation, and in the same way $\mathbb{E}\big[\sum_{i \le N} |X_i| \bigm| N = n\big] = n \, \mathbb{E}[|X_1|]$.

The tower rule needs $\mathbb{E}[|S|] < \infty$. For the nonnegative variable $T = \sum_{i \le N} |X_i|$, the proof of @thm:tower-rule works with no condition, because a double series of nonnegative terms may be summed in any order. So $\mathbb{E}[T] = \sum_n n \, \mathbb{E}[|X_1|] \, \mathbb{P}(N = n) = \mathbb{E}[N] \, \mathbb{E}[|X_1|] < \infty$. Since $|S| \le T$, the variable $S$ has an expectation, and the tower rule gives $\mathbb{E}[S] = \mathbb{E}[\mathbb{E}[S \mid N]] = \mathbb{E}[N\mu] = \mathbb{E}[N] \, \mu$.

For the variance, given $N = n$ the sum has the variance $n\sigma^2$, because the variances of independent variables add (@thm:variance-of-sum). So $\mathbb{E}[S^2 \mid N = n] = n\sigma^2 + n^2\mu^2$, and the same argument with nonnegative terms gives $\mathbb{E}[S^2] = \mathbb{E}[N] \sigma^2 + \mu^2 \mathbb{E}[N^2] < \infty$. Now @thm:total-variance with $\mathbb{E}[S \mid N] = N\mu$ and $\operatorname{Var}(S \mid N) = N\sigma^2$ gives
$$ \operatorname{Var}(S) = \mathbb{E}[N\sigma^2] + \operatorname{Var}(N\mu) = \mathbb{E}[N] \, \sigma^2 + \mu^2 \operatorname{Var}(N) . $$
:::

::: lean thm:wald-identity
:::

The variance has two parts again. The first, $\mathbb{E}[N] \sigma^2$, is the noise of the terms. The second, $\mu^2 \operatorname{Var}(N)$, comes from the uncertain number of terms. For the die and the coins, $\mu = \frac12$, $\sigma^2 = \frac14$, $\mathbb{E}[N] = \frac72$ and $\operatorname{Var}(N) = \frac{35}{12}$, so $\operatorname{Var}(H) = \frac78 + \frac{35}{48} = \frac{77}{48}$, as in Section 4.

::: example ex:ce-wald-examples (Random sums)
1. An insurer expects $\mathbb{E}[N] = 200$ claims with the variance $\operatorname{Var}(N) = 200$, as for a Poisson count (@def:poisson). The claims have the mean 1000 euros and the standard deviation 1500 euros. Then $\mathbb{E}[S] = 200\,000$ euros and $\operatorname{Var}(S) = 200 \cdot 1500^2 + 1000^2 \cdot 200 = 6.5 \cdot 10^8$, a standard deviation of about $25\,500$ euros.
2. A hen lays $N$ eggs, and each egg hatches with the probability $p$, independently. With the hatched chicks $K = \mathbf{1}_1 + \cdots + \mathbf{1}_N$, we get $\mathbb{E}[K] = p \, \mathbb{E}[N]$ and $\operatorname{Var}(K) = p(1 - p) \, \mathbb{E}[N] + p^2 \operatorname{Var}(N)$. For a Poisson $N$ with the mean $\lambda$, both equal $p\lambda$; @exr:ce-poisson-split shows that $K$ is then Poisson with the mean $p\lambda$.
:::

## When the count looks at the terms

In many uses, $N$ is not independent of the terms. A gambler plays until a rule says stop, and the rule looks at the results so far. Wald's own theorem covers this case. Call $N$ a stopping time when, for each $n$, the event $\{N = n\}$ is decided by $X_1, \dots, X_n$: you know when to stop without a look at the future. Wald showed that $\mathbb{E}[S] = \mathbb{E}[N] \, \mu$ still holds for a stopping time $N$ with $\mathbb{E}[N] < \infty$ [@wald1944]. The idea is to write $S = \sum_{i \ge 1} X_i \mathbf{1}_{\{N \ge i\}}$. The event $\{N \ge i\}$ is the complement of $\{N \le i - 1\}$, so it is decided by $X_1, \dots, X_{i-1}$, and it is independent of $X_i$. Hence each term has the mean $\mu \, \mathbb{P}(N \ge i)$, and the tail formula (@prop:tail-formula) adds these up to $\mu \, \mathbb{E}[N]$. @exr:ce-wald-proof asks you to complete the proof when $N$ is bounded.

::: example ex:ce-wald-stopping (Rolls until the first six)
Roll a fair die until the first 6, and let $S$ be the sum of all the rolls, the 6 included. The number of rolls $N$ is a stopping time with $\mathbb{E}[N] = 6$, so $\mathbb{E}[S] = 6 \cdot 3.5 = 21$. A check: the $N - 1$ rolls before the 6 are uniform on $\{1, \dots, 5\}$ with the mean 3, so $\mathbb{E}[S] = 3 \cdot 5 + 6 = 21$.
:::

A consequence concerns fair games. If each round of a game has the mean gain $\mu = 0$, then no stopping rule with $\mathbb{E}[N] < \infty$ gives a positive mean gain: $\mathbb{E}[S] = \mathbb{E}[N] \cdot 0 = 0$. The rule "stop when you are ahead" fails because the time until you are ahead has an infinite mean.

Here is a non-example. Let $X_1, X_2, \dots$ be independent fair bits with $\mathbb{P}(X_i = 1) = \mathbb{P}(X_i = 0) = \frac12$, and let $N = 2$ if $X_2 = 1$ and $N = 1$ otherwise. This $N$ looks ahead: to decide whether to stop after the first bit, it reads the second. Then $S = X_1 + X_2$ in both cases, so $\mathbb{E}[S] = 1$. But $\mathbb{E}[N] \, \mu = \frac32 \cdot \frac12 = \frac34$. The identity fails.

::: pitfall pit:ce-wald-independence (Check how N depends on the terms)
Wald's identity needs $N$ independent of the terms, or a stopping time, and $\mathbb{E}[N] < \infty$. Do not use $\mathbb{E}[S] = \mathbb{E}[N] \mu$ for a count that looks at future terms, as in the non-example. And the formula for the variance needs the independence of $N$ from the terms: for a stopping time it can fail (@exr:ce-random-sum-variance).
:::

::: check chk:ce-random-sums
1. A bus carries $N$ passengers, with $\mathbb{E}[N] = 30$ and $\operatorname{Var}(N) = 25$, and each pays 2 euros. Find the mean and the variance of the takings. What if each passenger pays 2 or 3 euros with the probabilities $\frac12$ each, independently of the rest?
2. Toss a fair coin until the first head, and let $S$ be the number of tails. Use Wald's identity with $X_i$ the indicator of a tail on toss $i$.
3. Let $N$ be the toss before the first head. Why is $N$ no stopping time?
:::
