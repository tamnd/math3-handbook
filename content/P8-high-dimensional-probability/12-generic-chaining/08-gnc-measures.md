---
title: Measures, ellipsoids and signs
---

The last two theorems of this section are stated without proof. They are on processes that are not Gaussian.

## One measure in place of many sets

One probability measure on $T$ can hold the information of a whole admissible sequence. A point $t$ with a neighborhood of large measure is cheap, and a point in an empty region is expensive.

::: proposition prop:gnc-measure (Form with a measure) {lean="none: it is equivalent to the definition that the text ties"}
There are universal constants $c, C > 0$ with
$$ c \, \gamma_2(T, d) \le \inf_\mu \, \sup_{t \in T} \int_0^\infty \sqrt{\log \frac{1}{\mu(B(t, \varepsilon))}} \, d\varepsilon \le C \, \gamma_2(T, d) , $$ {#eq:gnc-measure}
where the infimum is over all probability measures $\mu$ on $T$ that are concentrated on a countable set.
:::

A measure for which the supremum in @eq:gnc-measure is finite is called a **majorizing measure**. For the points $t_1, \ldots, t_n$ of Section 12.1 give $t_k$ with $k < n$ the mass $\frac{3}{\pi^2 k^2}$ and the rest to $t_n$. Then the supremum is less than $3.2$ for every $n$. For the right inequality spread the mass $2^{-n-1}$ evenly over $T_n$. For the left one collect points around which the measure is not too small (@exr:gnc-measure).

## Ellipsoids

::: proposition prop:gnc-ellipsoid ($\gamma_2$ of an ellipsoid) {lean="none: the lower bound rests on thm:gnc-upper"}
Let $a_1 \ge a_2 \ge \cdots \ge a_n > 0$ and $\mathcal{E} = \{ x \in \mathbb{R}^n : \sum_i x_i^2/a_i^2 \le 1 \}$. With universal constants $c, C > 0$
$$ c \, \Big( \sum_{i=1}^n a_i^2 \Big)^{1/2} \le \gamma_2(\mathcal{E}, \lvert \cdot \rvert) \le C \, \Big( \sum_{i=1}^n a_i^2 \Big)^{1/2} . $$ {#eq:gnc-ellipsoid}
:::

::: proof
By the inequality of Cauchy and Schwarz $\sup_{x \in \mathcal{E}} \langle g, x \rangle = \big( \sum_i a_i^2 g_i^2 \big)^{1/2}$. The mean of this length is at most $(\sum_i a_i^2)^{1/2}$. It is at least the length of the vector of the means $a_i \mathbb{E} \lvert g_i \rvert$, which is $\sqrt{2/\pi} \, (\sum_i a_i^2)^{1/2}$. Now use @thm:gnc-majorizing.
:::

The right inequality also has a direct proof without Gaussian variables (@exr:gnc-ellipsoid). Let $a_i = 1/\sqrt i$. Then $\gamma_2$ has the order $\sqrt{\log n}$, and by @exr:chn-ellipsoid the entropy integral is at least of the order $\log n$ (@fig:gnc-ellipsoid).

::: figure fig:gnc-ellipsoid {fig=p8-gnc-ellipsoid width=0.8}
The ellipsoids with the half-axes $1/\sqrt i$, $i \le n$, for $n$ from $10$ to $10^6$. Solid with points: the width $w(\mathcal{E})$ from a sample. Dashed: $(\sum_i a_i^2)^{1/2}$. Dotted: $0.147 \log n$, the lower bound for the entropy integral from Chapter 10. Each curve is divided by its value at $n = 10$, so only the growth can be compared.
:::

## Sums of random signs

Let $T \subseteq \ell^2$ and let $\varepsilon_1, \varepsilon_2, \ldots$ be independent random signs. The process $\sum_i \varepsilon_i t_i$, $t \in T$, is called a **Bernoulli process**. We write
$$ b(T) = \mathbb{E} \sup_{t \in T} \sum_i \varepsilon_i t_i , \qquad w(T) = \mathbb{E} \sup_{t \in T} \sum_i g_i t_i , $$
with the supremum of the means over finite subsets, as always. There are two simple upper bounds. The first is $b(T) \le \sup_{t \in T} \sum_i \lvert t_i \rvert$, because each sign is at most $1$. The second is
$$ b(T) \le \sqrt{\pi/2} \; w(T) . $$ {#eq:gnc-bernoulli-easy}
For the second one write $g_i = \varepsilon_i \lvert g_i \rvert$ and take the mean over $\lvert g_i \rvert$ inside the supremum. For the unit ball of $\ell^1$ in $\mathbb{R}^n$ the first bound is exact, $b(T) = 1$, but $w(T)$ grows like $\sqrt{2 \log n}$. Is a mixture of the two simple bounds always enough?

::: theorem thm:gnc-bernoulli (Bednorz and Latała) {lean="none: the proof is not in this volume"}
There is a universal constant $C$ with the following property. Let $T \subseteq \ell^2$ be nonempty with $b(T) < \infty$. Then there are sets $T_1, T_2 \subseteq \ell^2$ with $T \subseteq T_1 + T_2$ and
$$ \sup_{t \in T_1} \sum_i \lvert t_i \rvert \le C \, b(T) , \qquad w(T_2) \le C \, b(T) . $$ {#eq:gnc-bernoulli}
:::

The proof is in [@bednorzlatala2014, Theorem 1.1]. Together with the simple bounds the theorem determines $b(T)$ up to a constant factor for each set $T$. @exr:gnc-bernoulli has the simple half and reduces the other half to finite sets.

## Random subsets

Let $X$ be a finite set and $0 < p < 1$. The random set $X_p \subseteq X$ holds each point of $X$ with the probability $p$, independently of the others. For weights $\lambda = (\lambda_i)_{i \in X}$ with $\lambda_i \ge 0$ the sums $\sum_{i \in X_p} \lambda_i$ form a **selector process**, with one variable for each $\lambda$ in a family $\Lambda$. Let
$$ M = \mathbb{E} \sup_{\lambda \in \Lambda} \sum_{i \in X_p} \lambda_i . $$
When can the supremum be much larger than $M$? We say that a family $\mathcal{F}$ of subsets of $X$ is $p$-*small* if there is a family $\mathcal{G}$ of subsets such that each member of $\mathcal{F}$ contains a member of $\mathcal{G}$, and
$$ \sum_{S \in \mathcal{G}} p^{\lvert S \rvert} \le \frac12 . $$ {#eq:gnc-small}
Then the union bound over $\mathcal{G}$ gives $\mathbb{P}(X_p \in \mathcal{F}) \le \frac12$. For example, let $\lvert X \rvert = N$, $L \ge 2e$ and $k = \lceil LpN \rceil \ge 1$. The family of the sets with at least $k$ points is $p$-small: take for $\mathcal{G}$ all sets with $k$ points, and use $\binom Nk p^k \le (eNp/k)^k \le (e/L)^k \le \frac12$.

::: theorem thm:gnc-selector (Park and Pham) {lean="none: the proof is not in this volume"}
There is a universal constant $L > 0$ with the following property. For each finite set $X$, each $0 < p < 1$ and each family $\Lambda$ of weights $\lambda_i \ge 0$, the family
$$ \Big\{ S \subseteq X : \; \sup_{\lambda \in \Lambda} \sum_{i \in S} \lambda_i \ge L \, \mathbb{E} \sup_{\lambda \in \Lambda} \sum_{i \in X_p} \lambda_i \Big\} $$ {#eq:gnc-selector}
is $p$-small.
:::

The proof is in [@parkpham2024b, Theorem 1.2]. By Markov's inequality the probability of @eq:gnc-selector is at most $1/L$. The theorem says more: a union bound shows that it is small.

::: check chk:gnc-measures
1. Compute the integral in @eq:gnc-measure for $N$ points with equal distances $a$ and the uniform measure.
2. Find $T_1$ and $T_2$ in @thm:gnc-bernoulli for the unit ball of $\ell^1$ and for the unit ball of $\ell^2$ in $\mathbb{R}^n$.
:::
