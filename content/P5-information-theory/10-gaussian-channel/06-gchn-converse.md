---
title: The converse
---

The balls of the last section suggest that more than $2^{nC}$ words do not fit. The proof compares two laws for the output word. One is the true law when a word $x^n$ is sent. The other one is the law $Q$ of $n$ independent variables with the law $\mathcal{N}(0, P + N)$, and it knows nothing about the message. It plays the role of the product law of $q^*$ in @sec:cnvs-strong-converse.

## Densities of n variables

Let $Y_1, \ldots, Y_n$ be independent, and let $Y_i$ have the density $w_i$. Then the word $Y^n$ has the joint density $w(y^n) = \prod_i w_i(y_i)$ in the sense of @def:joint-density. For a box both sides are the same product of $n$ integrals of one variable. We use only three facts about such products.

1. *Means of sums.* A sum $S = \sum_i s_i(Y_i)$ of functions of single letters has the mean $\sum_i \mathbb{E} \, s_i(Y_i)$. The terms are independent, so the variances add up as well. Each term is an integral of one variable.
2. *Comparison on a set.* Let $g(y^n) = \prod_i g_i(y_i)$ be the density of another product law $Q$. If $w \le c \, g$ on a set $A$, then $\mathbb{P}(Y^n \in A) \le c \, Q(A)$.
3. *Change of the law.* Let all $w_i$ and $g_i$ be positive, and let $T$ be a function with finitely many values. Then the mean of $T(Y^n) \, \frac{g(Y^n)}{w(Y^n)}$ is the mean of $T$ under $Q$.

Facts 2 and 3 come from $\int_A w \le c \int_A g$ and $T \cdot \frac gw \cdot w = T g$. No integral over $\mathbb{R}^n$ is computed here. We only need that it is monotone and that it is 1 for a density.

## The strong converse

Let $x$ be one letter and $Y = x + Z$. Compare the density of $Y$ with the density $\varphi_{P+N}$:
$$ s(x; Y) = \log \frac{\varphi_N(Y - x)}{\varphi_{P+N}(Y)} = C - \frac{\log e}2 \Big( \frac{Z^2}N - \frac{(x + Z)^2}{P + N} \Big) . $$ {#eq:gchn-log-ratio}
Its mean is the divergence @eq:gchn-normal-divergence with $s = N$ and $t = P + N$, so
$$ \mathbb{E} \, s(x; Y) = C + \frac{\log e}2 \cdot \frac{x^2 - P}{P + N} . $$ {#eq:gchn-mean-ratio}
A letter with more power than $P$ gives more than $C$, and a letter with less power gives less. But the sum over a word with the power constraint is at most $nC$.

For the variance we collect the random terms in @eq:gchn-log-ratio. They are $\frac{\log e}{P + N} \big( xZ - \frac P{2N} Z^2 \big)$. Now $\operatorname{Var} Z = N$. The variable $Z^2$ has the variance $3N^2 - N^2 = 2N^2$ and is not correlated with $Z$, since $\mathbb{E} Z^3 = 0$ and $\mathbb{E} Z^4 = 3N^2$ (@ex:gf-mgf-moments). So
$$ \operatorname{Var} s(x; Y) = \frac{(\log e)^2}{(P + N)^2} \Big( x^2 N + \frac{P^2}2 \Big) . $$ {#eq:gchn-var-ratio}

::: theorem thm:gchn-strong-converse (Strong converse for the Gaussian channel) {lean="none: not in Mathlib"}
Let $C = \frac12 \log(1 + \frac PN)$ and
$$ V = \frac{(\log e)^2}4 \cdot \frac{4PN + 2P^2}{(P + N)^2} . $$ {#eq:gchn-dispersion}
Each $(n, M)$ code with the power constraint $P$ and the rate $R = \frac1n \log M$ has for each $\delta > 0$ an average chance of success of at most
$$ 2^{-n (R - C - \delta)} + \frac V{n \delta^2} . $$ {#eq:gchn-strong}
So for a fixed rate $R > C$ the average error of all these codes tends to 1 for $n \to \infty$.
:::

::: proof
Let $x^n$ be the word of the message $m$ and $S = \sum_i s(x_i; Y_i)$. By @eq:gchn-mean-ratio and the power constraint
$$ \mathbb{E} S = nC + \frac{\log e}2 \cdot \frac{\sum_i x_i^2 - nP}{P + N} \le nC . $$
By @eq:gchn-var-ratio the variance of $S$ is at most $\frac{(\log e)^2}{(P + N)^2} \big( nPN + \frac{nP^2}2 \big) = nV$. Let $B$ be the set of the outputs with $S > n(C + \delta)$. Chebyshev's inequality (@thm:chebyshev-inequality) gives $\mathbb{P}(Y^n \in B) \le \frac V{n \delta^2}$.

Outside of $B$ the density of $Y^n$ is at most $2^{n(C + \delta)}$ times the density of $Q$. By fact 2 the chance of success for $m$ is at most $\frac V{n \delta^2} + 2^{n(C + \delta)} Q(D_m)$. The sets $D_m$ are disjoint, so the numbers $Q(D_m)$ have a sum of at most 1. The mean over the $M = 2^{nR}$ messages is at most @eq:gchn-strong. For $R > C$ take $\delta = \frac12 (R - C)$, and the bound goes to 0.
:::

The theorem holds for each word below the limit, not only for words with the full power. The number $V$ can also be written as $\frac{(\log e)^2}2 \big( 1 - \frac{N^2}{(P + N)^2} \big)$. So it is always less than $\frac12 (\log e)^2 = 1.041$. With @thm:gchn-coding we now have both halves.

::: corollary cor:gchn-capacity (The border) {lean="none: not in Mathlib"}
The number $\frac12 \log(1 + \frac PN)$ is the supremum of the achievable rates of the Gaussian channel with the noise power $N$ and the power constraint $P$.
:::

::: example ex:gchn-strong-numbers (Above the border)
Let $P = N = 1$, so $C = 0.5$ and $V = 0.781$. We take the best $\delta$ for each $n$. The numbers are bounds for the average success and are rounded up.

| $n$ | $R = 0.6$ | $R = 0.75$ |
| --- | --- | --- |
| 100 | no bound | 0.2263 |
| 1000 | 0.0960 | 0.0141 |
| 10000 | 0.0081 | 0.0013 |
| 100000 | 0.0008 | 0.0002 |

For the telephone line one second has $n = 6200$ uses, and $V = 1.041$.
:::

## A bound with any product law

The next bound is weaker for large $n$, but it is more flexible. The law $Q$ may be any product of densities, the words need no power constraint, and the noise may change from place to place. We use it in the next section, and Chapter 12 uses it for two receivers.

::: lemma lem:gchn-product-bound (Comparison with a product law) {lean="none: not in Mathlib"}
Let $M \ge 2$, and let the message $m$ be uniform on $\{1, \ldots, M\}$. Let $Y_i = x_i(m) + Z_i$ for $i = 1, \ldots, n$, where $Z_1, \ldots, Z_n$ are independent of each other and of $m$, and $Z_i$ has the law $\mathcal{N}(0, N_i)$ with $N_i > 0$. Let a decoder have the average error $e$. Let $Q_1, \ldots, Q_n$ be positive piecewise continuous densities such that $\mathbb{E} \, |\log Q_i(Y_i)|$ is finite for each $i$ and each message. Then
$$ (1 - e) \log M - 1 \le \frac1M \sum_{m=1}^M \sum_{i=1}^n D\big( \mathcal{N}(x_i(m), N_i) \,\Vert\, Q_i \big) . $$ {#eq:gchn-product-bound}
:::

For normal densities $Q_i$ the condition holds, since $\log Q_i$ is a polynomial of degree 2. In one Gaussian channel all $N_i$ are equal to $N$.

::: proof
For the message $m$ let $S = \sum_i \log \frac{\varphi_{N_i}(Y_i - x_i(m))}{Q_i(Y_i)}$. Its mean for a fixed $m$ is finite, and it is the inner sum in @eq:gchn-product-bound. So the mean $\mathbb{E} S$ over the noise and over $m$ is the right side.

*A variable for the decoder.* Let $T = \frac M2$ if the decoder is right, and $T = \frac12$ if it is wrong. Let $Q$ be the product law of the densities $Q_i$. If the output has the law $Q$ and does not depend on $m$, then the decoder is right with the chance $\frac1M \sum_m Q(D_m) \le \frac1M$. So the mean of $T$ is then at most
$$ \frac12 + \Big( \frac M2 - \frac12 \Big) \frac1M \le 1 . $$

*Change of the law.* For a fixed $m$ fact 3 says that the true mean of $T \cdot 2^{-S}$ is the mean of $T$ under $Q$. We take the mean over $m$ and get $\mathbb{E} \, T \, 2^{-S} \le 1$.

*The logarithm.* For $t > 0$ we have $\ln t \le t - 1$. With $t = T \, 2^{-S}$ this gives $\mathbb{E} \log T - \mathbb{E} S \le 0$. And
$$ \mathbb{E} \log T = (1 - e)(\log M - 1) + e \cdot (-1) = (1 - e) \log M - 1 . $$
So $(1 - e) \log M - 1 \le \mathbb{E} S$.
:::

## A limit for the mean power

A radio station may ask for less: the power is limited only in the mean over all messages,
$$ \frac1M \sum_{m=1}^M \sum_{i=1}^n x_i(m)^2 \le nP . $$ {#eq:gchn-mean-power}
Some words may then be loud, if others are quiet. Does this change the border? Use @lem:gchn-product-bound with $N_i = N$ and $Q_i = \mathcal{N}(0, P + N)$. By @eq:gchn-mean-ratio the right side is $nC + \frac{\log e}2 \cdot \frac{a - nP}{P + N}$, where $a$ is the left side of @eq:gchn-mean-power. So $(1 - e) \log M - 1 \le nC$, that is
$$ e \ge 1 - \frac CR - \frac1{nR} . $$ {#eq:gchn-weak}
This is the weak converse of Chapter 8 (@thm:cnvs-weak-converse), and no rate above $C$ is achievable.

The strong converse fails. Suppose that an average error of $\varepsilon$ is allowed, with $0 < \varepsilon < 1$. Yury Polyanskiy shows in his thesis that the best rate then tends to $\frac12 \log \big( 1 + \frac P{(1 - \varepsilon) N} \big)$ [@polyanskiy2010b]. This is more than $C$. Here is the reason. Some messages get the word 0 and are given up, and the others share their power. @exr:gchn-mean-power asks you to build such a code.

::: check chk:gchn-converse
1. A code for $P = N = 1$ has $n = 10000$ and the rate 0.7. Bound its success with $\delta = 0.1$.
2. Compute $V$ for $P = N$ and its limit for $\frac PN \to 0$.
3. In @lem:gchn-product-bound let all words be 0 and $Q_i = \mathcal{N}(0, N)$. What does the bound say?
4. Where does the proof of @thm:gchn-strong-converse use that *each* word satisfies the power constraint?
:::
