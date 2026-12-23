---
title: Measures, ellipsoids and signs
---

This section has the older form of the main theorem, one set for which both sides can be computed, and two theorems on processes that are not Gaussian. For these two we give the statements and the simple parts of the proofs.

## One measure in place of many sets

An admissible sequence is a long list of sets. One probability measure on $T$ can hold the same information. A point $t$ with a neighborhood of large measure is cheap, and a point in an empty region is expensive.

::: example ex:gnc-measure (One measure for the first example)
Take the points $t_1, \ldots, t_n$ of @ex:gnc-first-points. Give $t_k$ with $k < n$ the mass $\mu(\{t_k\}) = \frac{3}{\pi^2 k^2}$ and the rest to $t_n$. As $\sum_k k^{-2} = \pi^2/6$, the point $t_n$ has at least the mass $\frac12$. Look at $t_k$. The ball $B(t_k, \varepsilon)$ always holds $t_k$, and for $\varepsilon > \sqrt2 \, a_k$ it holds also $t_n$. For $\varepsilon > \sqrt2$ it is the whole set. Since $\log \frac{\pi^2 k^2}{3} \le 2(1 + \log k)$,
$$ \int_0^\infty \sqrt{\log \frac{1}{\mu(B(t_k, \varepsilon))}} \, d\varepsilon \le \sqrt2 \, a_k \sqrt{2(1 + \log k)} + \sqrt2 \sqrt{\log 2} = 2 + \sqrt{2 \log 2} < 3.2 $$
for all $k$ and $n$. The entropy integral of the same points tends to $\infty$.
:::

::: proposition prop:gnc-measure (Form with a measure) {lean="none: it is equivalent to the definition that the text ties"}
There are universal constants $c, C > 0$ with
$$ c \, \gamma_2(T, d) \le \inf_\mu \, \sup_{t \in T} \int_0^\infty \sqrt{\log \frac{1}{\mu(B(t, \varepsilon))}} \, d\varepsilon \le C \, \gamma_2(T, d) , $$ {#eq:gnc-measure}
where the infimum is over all probability measures $\mu$ on $T$ that are concentrated on a countable set.
:::

A measure for which the supremum in @eq:gnc-measure is finite is called a **majorizing measure**. For the right inequality spread the mass $2^{-n-1}$ evenly over $T_n$. For the left one collect points around which the measure is not too small (@exr:gnc-measure). If $\mu$ gives the same mass to all balls of the same radius, then the integral is almost the entropy integral.

## Ellipsoids

::: proposition prop:gnc-ellipsoid ($\gamma_2$ of an ellipsoid) {lean="none: the lower bound rests on thm:gnc-upper"}
Let $a_1 \ge a_2 \ge \cdots \ge a_n > 0$ and $\mathcal{E} = \{ x \in \mathbb{R}^n : \sum_i x_i^2/a_i^2 \le 1 \}$. With universal constants $c, C > 0$
$$ c \, \Big( \sum_{i=1}^n a_i^2 \Big)^{1/2} \le \gamma_2(\mathcal{E}, \lvert \cdot \rvert) \le C \, \Big( \sum_{i=1}^n a_i^2 \Big)^{1/2} . $$ {#eq:gnc-ellipsoid}
:::

::: proof
By the inequality of Cauchy and Schwarz $\sup_{x \in \mathcal{E}} \langle g, x \rangle = \big( \sum_i a_i^2 g_i^2 \big)^{1/2}$. The mean of this length is at most $(\sum_i a_i^2)^{1/2}$. It is at least the length of the vector of the means $a_i \mathbb{E} \lvert g_i \rvert$, which is $\sqrt{2/\pi} \, (\sum_i a_i^2)^{1/2}$. Now use @thm:gnc-majorizing.
:::

The right inequality also has a direct proof without Gaussian variables (@exr:gnc-ellipsoid). It puts the axes into blocks $2^k \le i < 2^{k+1}$ and uses in each block a net whose radius depends on the point. Let $a_i = 1/\sqrt i$. Then $\gamma_2$ has the order $\sqrt{\log n}$, and by @exr:chn-ellipsoid the entropy integral is at least of the order $\log n$ (@fig:gnc-ellipsoid).

::: figure fig:gnc-ellipsoid {fig=p8-gnc-ellipsoid width=0.8}
The ellipsoids with the half-axes $1/\sqrt i$, $i \le n$, for $n$ from $10$ to $10^6$. Solid with points: the width $w(\mathcal{E})$ from a sample. Dashed: $(\sum_i a_i^2)^{1/2}$. Dotted: $0.147 \log n$, the lower bound for the entropy integral from Chapter 10. Each curve is divided by its value at $n = 10$, so only the growth can be compared.
:::

## Sums of random signs

Let $T \subseteq \ell^2$ and let $\varepsilon_1, \varepsilon_2, \ldots$ be independent random signs. The process $\sum_i \varepsilon_i t_i$, $t \in T$, is called a **Bernoulli process**. We write
$$ b(T) = \mathbb{E} \sup_{t \in T} \sum_i \varepsilon_i t_i , \qquad w(T) = \mathbb{E} \sup_{t \in T} \sum_i g_i t_i , $$
with the supremum of the means over finite subsets, as always. There are two simple upper bounds. The first is $b(T) \le \sup_{t \in T} \sum_i \lvert t_i \rvert$, because each sign is at most $1$. The second is
$$ b(T) \le \sqrt{\pi/2} \; w(T) . $$ {#eq:gnc-bernoulli-easy}
For the second one write $g_i = \varepsilon_i \lvert g_i \rvert$ and take the mean over $\lvert g_i \rvert$ inside the supremum. For the unit ball of $\ell^1$ in $\mathbb{R}^n$ the first bound gives $b(T) \le 1$, and this is exact, but $w(T)$ grows like $\sqrt{2 \log n}$. Talagrand asked whether a mixture of the two simple bounds is always enough. Bednorz and Latała proved it.

::: theorem thm:gnc-bernoulli (Bednorz and Latała) {lean="none: the proof is not in this volume"}
There is a universal constant $C$ with the following property. Let $T \subseteq \ell^2$ be nonempty with $b(T) < \infty$. Then there are sets $T_1, T_2 \subseteq \ell^2$ with $T \subseteq T_1 + T_2$ and
$$ \sup_{t \in T_1} \sum_i \lvert t_i \rvert \le C \, b(T) , \qquad w(T_2) \le C \, b(T) . $$ {#eq:gnc-bernoulli}
:::

The proof is in [@bednorzlatala2014, Theorem 1.1], and we do not give it. Together with the simple bounds it determines $b(T)$ up to a constant factor for each set $T$: for each decomposition $T \subseteq T_1 + T_2$ we have $b(T) \le \sup_{T_1} \sum_i \lvert t_i \rvert + \sqrt{\pi/2} \, w(T_2)$. @exr:gnc-bernoulli has the simple half and reduces the other half to finite sets.

## Random subsets

Let $X$ be a finite set and $0 < p < 1$. The random set $X_p \subseteq X$ holds each point of $X$ with the probability $p$, independently of the others. For weights $\lambda = (\lambda_i)_{i \in X}$ with $\lambda_i \ge 0$ the sums $\sum_{i \in X_p} \lambda_i$ form a **selector process**, with one variable for each $\lambda$ in a family $\Lambda$. Let
$$ M = \mathbb{E} \sup_{\lambda \in \Lambda} \sum_{i \in X_p} \lambda_i . $$
Which reason can make the supremum much larger than $M$? One reason is easy to state. We say that a family $\mathcal{F}$ of subsets of $X$ is $p$-*small* if there is a family $\mathcal{G}$ of subsets such that each member of $\mathcal{F}$ contains a member of $\mathcal{G}$, and
$$ \sum_{S \in \mathcal{G}} p^{\lvert S \rvert} \le \frac12 . $$ {#eq:gnc-small}
Then the union bound over $\mathcal{G}$ gives $\mathbb{P}(X_p \in \mathcal{F}) \le \frac12$. So the family has a small probability, and $\mathcal{G}$ is a short proof of this.

::: example ex:gnc-selector (All weights equal)
Let $\Lambda$ have the one element $\lambda_i = 1$, let $\lvert X \rvert = N$ and $L \ge 2e$. Then $M = pN$. The sets with at least $LpN$ points contain a set with $k = \lceil LpN \rceil \ge 1$ points. Let $\mathcal{G}$ be the family of all sets with $k$ points. By $\binom Nk \le (eN/k)^k$
$$ \sum_{S \in \mathcal{G}} p^{\lvert S \rvert} = \binom Nk p^k \le \Big( \frac{e N p}{k} \Big)^k \le \Big( \frac eL \Big)^k \le \frac12 . $$
So the family of these sets is $p$-small.
:::

::: theorem thm:gnc-selector (Park and Pham) {lean="none: the proof is not in this volume"}
There is a universal constant $L > 0$ with the following property. For each finite set $X$, each $0 < p < 1$ and each family $\Lambda$ of weights $\lambda_i \ge 0$, the family
$$ \Big\{ S \subseteq X : \; \sup_{\lambda \in \Lambda} \sum_{i \in S} \lambda_i \ge L \, \mathbb{E} \sup_{\lambda \in \Lambda} \sum_{i \in X_p} \lambda_i \Big\} $$ {#eq:gnc-selector}
is $p$-small.
:::

The proof is in [@parkpham2024b, Theorem 1.2]. By Markov's inequality the probability of @eq:gnc-selector is at most $1/L$. The theorem says more: the union bound over a suitable family $\mathcal{G}$ is a proof of a bound of this kind. This is the same message as in @thm:gnc-majorizing. If the supremum is under control, then a union bound that is organized well can show it.

::: check chk:gnc-measures
1. Compute the integral in @eq:gnc-measure for $N$ points with equal distances $a$ and the uniform measure.
2. Find $\gamma_2$ up to a constant for the ellipsoid with the half-axes $a_i = 1/i$, $i \le n$. Does it depend on $n$?
3. Find $T_1$ and $T_2$ in @thm:gnc-bernoulli for the unit ball of $\ell^1$ and for the unit ball of $\ell^2$ in $\mathbb{R}^n$.
:::
