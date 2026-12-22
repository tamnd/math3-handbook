---
title: The strong law of large numbers
---

The weak law says that for each fixed large $n$, the mean $\overline{X}_n$ is close to $\mu$ with a high probability. It does not say that one run of the experiment settles. In principle a run could leave the band $\mu \pm \varepsilon$ again and again, at rarer and rarer times, as the typewriter of @ex:lln-typewriter does. The strong law rules this out: with the probability 1, the sequence $\overline{X}_1, \overline{X}_2, \ldots$ converges to $\mu$. This is the statement that matches @fig:lln-running-mean, where each run settles.

## The theorem

::: theorem thm:strong-law (The strong law of large numbers)
Let $X_1, X_2, \ldots$ be i.i.d. random variables with $\mathbb{E}[|X_1|] < \infty$ and the mean $\mu$. Then $\overline{X}_n \to \mu$ almost surely.
:::

::: lean thm:strong-law
:::

Kolmogorov proved this theorem in 1930. The general proof needs the tools of N6, and it is given there. Here we prove it under a stronger condition, a bounded fourth moment. The proof is short, and it covers bounded variables, such as indicators of events, and also normal, exponential and Poisson variables.

::: theorem thm:strong-law-fourth-moment (The strong law with a fourth moment)
Let $X_1, X_2, \ldots$ be independent random variables with the same mean $\mu$, and suppose that $\mathbb{E}[(X_i - \mu)^4] \le K$ for all $i$, for a constant $K$. Then $\overline{X}_n \to \mu$ almost surely.
:::

::: proof
Let $Y_i = X_i - \mu$, so $\mathbb{E}[Y_i] = 0$ and $\mathbb{E}[Y_i^4] \le K$, and let $T_n = Y_1 + \cdots + Y_n = S_n - n\mu$. By @prop:exp-lower-moments, $Y_i$ has finite moments of the orders 1, 2 and 3. We compute $\mathbb{E}[T_n^4]$. Expanding the fourth power gives
$$ \mathbb{E}[T_n^4] = \sum_{i, j, k, l = 1}^{n} \mathbb{E}[Y_i Y_j Y_k Y_l] . $$
Look at one term. If one index, say $i$, differs from the three others, then $Y_i$ is independent of the product of the other three, and the term is $\mathbb{E}[Y_i] \, \mathbb{E}[Y_j Y_k Y_l] = 0$ (@thm:expectation-product-independent). So only two kinds of terms remain. In the first kind all four indices are equal: there are $n$ such terms, and each is $\mathbb{E}[Y_i^4] \le K$. In the second kind the indices form two pairs with different values, such as $i = k \ne j = l$. There are 3 ways to split the four places into two pairs, and $n(n-1)$ ways to choose the two values in order, so there are $3n(n-1)$ such terms. Each is $\mathbb{E}[Y_i^2] \, \mathbb{E}[Y_j^2]$ with $i \ne j$. By Jensen's inequality (@thm:jensen) $\mathbb{E}[Y_i^2]^2 \le \mathbb{E}[Y_i^4] \le K$, so $\mathbb{E}[Y_i^2] \le \sqrt K$, and the term is at most $K$. Hence
$$ \mathbb{E}[T_n^4] \le nK + 3n(n-1)K \le 3n^2 K . $$
Now fix $\varepsilon > 0$. By Markov's inequality (@thm:markov-inequality) applied to $T_n^4$,
$$ \mathbb{P}\big(|\overline{X}_n - \mu| > \varepsilon\big) = \mathbb{P}\big(T_n^4 > n^4 \varepsilon^4\big) \le \frac{3n^2 K}{n^4 \varepsilon^4} = \frac{3K}{\varepsilon^4 n^2} . $$
The series $\sum_n \frac{1}{n^2}$ converges, so $\sum_n \mathbb{P}(|\overline{X}_n - \mu| > \varepsilon) < \infty$ for each $\varepsilon > 0$. By @lem:lln-fast-convergence, $\overline{X}_n \to \mu$ almost surely.
:::

::: lean thm:strong-law-fourth-moment
:::

Chebyshev's inequality would give the bound $\frac{\sigma^2}{n\varepsilon^2}$, and $\sum \frac1n$ diverges. The fourth moment buys the factor $\frac1n$ that makes the series converge. @fig:lln-borel-cantelli shows the mechanism for one run: the times $n$ at which the mean is outside the band $\mu \pm \varepsilon$ are finitely many.

::: figure fig:lln-borel-cantelli {fig=p1-borel-cantelli-strong width=1}
One run of a fair coin, $n$ from 1 to 10000 on a log scale. (a) The fraction of heads, with the band $\frac12 \pm 0.02$. The accent ticks under the axis mark the times $n$ at which the fraction is outside the band. There are 931 of them, and the last one comes at $n = N = 1511$. (b) Two bounds for the probability that the fraction is outside the band at time $n$, on a log scale. Chebyshev's bound $\frac{625}{n}$ (grey) has an infinite sum. The bound $\frac{3K}{\varepsilon^4 n^2}$ of the proof, with $K = \frac{1}{16}$ (accent), has a finite sum. It is below 1 from $n = 1083$ on, and below the first bound after $n = 1875$, where the two bounds are equal.
:::

## Frequencies

The strong law gives a precise form to the frequency meaning of probability. Repeat an experiment independently, and let $A_i$ be the event that a given result occurs in trial $i$, with $\mathbb{P}(A_i) = p$ for each $i$. The indicators $\mathbf{1}_{A_i}$ are independent, they lie in $[0, 1]$, and so $\mathbb{E}[(\mathbf{1}_{A_i} - p)^4] \le 1$.

::: corollary cor:lln-frequency (Frequencies converge to probabilities)
Let $A_1, A_2, \ldots$ be independent events with the same probability $p$, and let $N_n$ be the number of $i \le n$ with $A_i$. Then $\frac{N_n}{n} \to p$ almost surely.
:::

::: proof
Apply @thm:strong-law-fourth-moment to the indicators $X_i = \mathbf{1}_{A_i}$, with $\mu = p$ and $K = 1$.
:::

::: lean cor:lln-frequency
:::

In Chapter 1 we took the axioms of probability as rules for numbers that behave like frequencies. The corollary closes the circle: in the model built on these axioms, frequencies converge to probabilities. It does not prove that the real world obeys the model. It shows that the model is consistent with the experience it was built to describe.

The same argument applies to a function of each trial. Let $g$ be bounded, and let $X_1, X_2, \ldots$ be i.i.d. Then $\frac1n \sum_{i \le n} g(X_i) \to \mathbb{E}[g(X_1)]$ almost surely. Taking $g = \mathbf{1}_{(-\infty, x]}$ shows that the empirical distribution function of Chapter 3 converges to the distribution function at each point $x$.

::: example ex:lln-bits (Digits of a random number)
Let $U$ be uniform on $[0, 1)$, and write $U = 0.B_1 B_2 B_3 \ldots$ in base 2. The bits $B_1, B_2, \ldots$ are independent, and each is 1 with the probability $\frac12$: this is the model of coin tossing of Chapter 2 (@thm:cp-coin-tossing). By @cor:lln-frequency, the fraction of ones among the first $n$ bits tends to $\frac12$ for each $U$ outside an event with the probability 0. So almost every number in $[0, 1)$ has as many ones as zeros in base 2, in the limit. Yet $\frac13 = 0.010101\ldots$ has this property, and $\frac14 = 0.01000\ldots$ does not. Borel used this argument in 1909, in all bases at once, to show that almost every number is normal (@exr:lln-borel-normal).
:::

::: pitfall pit:lln-almost-surely (Almost surely is not surely)
"Almost surely" means "outside an event with the probability 0", and such an event need not be empty. The run "all tails" is a possible outcome of the model, and on it the fraction of heads is 0. The strong law says that the set of all such bad runs has the probability 0. Also, the strong law gives no rate: it does not say how large $n$ must be. For rates and error bars, use the bounds of @sec:lln-weak-law and @sec:lln-exponential-bounds.
:::

::: check chk:lln-strong-law
1. Let $X_i$ be i.i.d. and uniform on $[0, 1]$. Find a constant $K$ for @thm:strong-law-fourth-moment.
2. In the proof, why are the terms $\mathbb{E}[Y_1^3 Y_2]$ and $\mathbb{E}[Y_1^2 Y_2 Y_3]$ equal to 0?
3. Let $X_i$ be i.i.d. exponential with the mean 1. What is the almost sure limit of $\frac1n \sum_{i \le n} X_i^2$?
:::
