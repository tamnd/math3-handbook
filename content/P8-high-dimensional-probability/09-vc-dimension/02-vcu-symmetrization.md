---
title: Symmetrization
---

The error $P_N f - Pf$ contains the unknown law $P$. The first step replaces $P$ by a second sample, and the comparison of the two samples by random signs.

Let $\varepsilon_1, \ldots, \varepsilon_N$ be independent random signs, independent of the sample. A **symmetrization inequality** bounds the error by the signed sums $\sum_i \varepsilon_i f(X_i)$.

::: definition def:vcu-rademacher (Rademacher complexity) {lean="none: Mathlib has no Rademacher complexity"}
For a nonempty bounded set $T \subset \mathbb{R}^N$ let
$$ r(T) = \mathbb{E} \sup_{t \in T} \frac1N \sum_{i=1}^N \varepsilon_i t_i . $$ {#eq:vcu-average}
The **Rademacher complexity** of the class $\mathcal{F}$ for samples of $N$ points with the law $P$ is $R_N(\mathcal{F}) = \mathbb{E} \, r(\mathcal{F}(X))$, where $\mathcal{F}(X)$ is the random set of the vectors $(f(X_1), \ldots, f(X_N))$ with $f \in \mathcal{F}$.
:::

So $R_N(\mathcal{F})$ is the mean of $\sup_f \frac1N \sum_i \varepsilon_i f(X_i)$. It is large when some $f \in \mathcal{F}$ can follow the pattern of the signs. It is never negative, because one fixed $f$ gives the mean $0$.

::: theorem thm:vcu-symmetrization (Symmetrization) {lean="none: Mathlib has no symmetrization inequality for a class of functions"}
Let $\mathcal{F}$ be a class that follows the rule for suprema. Then
$$ \mathbb{E} \sup_{f \in \mathcal{F}} (P_N f - Pf) \le 2 R_N(\mathcal{F}) , \qquad \mathbb{E} \sup_{f \in \mathcal{F}} \lvert P_N f - Pf \rvert \le 2 \, \mathbb{E} \sup_{f \in \mathcal{F}} \Big\lvert \frac1N \sum_{i=1}^N \varepsilon_i f(X_i) \Big\rvert . $$ {#eq:vcu-symmetrization}
In the other direction, for the centred functions,
$$ \frac12 \, \mathbb{E} \sup_{f \in \mathcal{F}} \Big\lvert \frac1N \sum_{i=1}^N \varepsilon_i \big( f(X_i) - Pf \big) \Big\rvert \le \mathbb{E} \sup_{f \in \mathcal{F}} \lvert P_N f - Pf \rvert . $$ {#eq:vcu-desymmetrization}
:::

When two samples have the same law, nobody can tell which point of a pair came from the first one. The proof exchanges them (@fig:vcu-symmetrization).

::: figure fig:vcu-symmetrization {fig=p8-vcu-symmetrization width=0.9 panels=2}
Eight pairs $(X_i, X_i')$. (a) The first sample (full dots) is in the upper row, and the second one (open dots) in the lower row. (b) The same points after an exchange in the pairs with the sign $\varepsilon_i = -1$. The signs are below the pairs, and a coloured line joins the points of an exchanged pair. The two pictures have the same law.
:::

::: proof
*Upper bounds.* Let $X_1', \ldots, X_N'$ be a second sample with the law $P$, independent of the $X_i$ and the $\varepsilon_i$, with the empirical measure $P_N'$. Let $\mathbb{E}'$ be the mean over the second sample only. Then $Pf = \mathbb{E}' P_N' f$, so $P_N f - Pf = \mathbb{E}'(P_N f - P_N' f) \le \mathbb{E}' \sup_g (P_N g - P_N' g)$. The supremum over $f$ and the mean over the first sample give
$$ \mathbb{E} \sup_f (P_N f - Pf) \le \mathbb{E} \sup_f \frac1N \sum_{i=1}^N \big( f(X_i) - f(X_i') \big) . $$
An exchange of $X_i$ and $X_i'$ does not change the joint law of the $2N$ points, and it changes the sign of the term $i$. So for each fixed choice of signs the right side is equal to the mean of $\sup_f \frac1N \sum_i \varepsilon_i ( f(X_i) - f(X_i') )$. Now take the mean over the signs. The supremum of a sum is at most the sum of the suprema, so we get at most
$$ \mathbb{E} \sup_f \frac1N \sum_{i=1}^N \varepsilon_i f(X_i) + \mathbb{E} \sup_f \frac1N \sum_{i=1}^N (-\varepsilon_i) f(X_i') = 2 R_N(\mathcal{F}) , $$
because $-\varepsilon_i$ is a random sign too. The same steps with absolute values prove the second bound.

*Lower bound.* Put $g = f - Pf$, so that $\mathbb{E} \, g(X_i) = 0$. Fix a set $I$ of indices. The mean of $\sum_{i \le N} g(X_i)$ over the points $X_i$ with $i \notin I$ is $\sum_{i \in I} g(X_i)$. As in the first part, $\mathbb{E} \sup_f \lvert \sum_{i \in I} g(X_i) \rvert \le \mathbb{E} \sup_f \lvert \sum_{i \le N} g(X_i) \rvert$. For fixed signs, use this for $I = \{i : \varepsilon_i = 1\}$ and for its complement, add the two bounds and divide by $N$. Then take the mean over the signs.
:::

The lower bound needs the centred functions. For the class of the one function $f = 1$ the error $P_N f - Pf$ is $0$, but $\mathbb{E} \lvert \frac1N \sum_i \varepsilon_i \rvert > 0$.

::: example ex:vcu-walk (Half-lines)
Let $P$ be a law on $\mathbb{R}$ with a density, and let $\mathcal{F}$ hold the indicators of the half-lines $(-\infty, t]$. With probability $1$ the points are different. In increasing order their signs are the steps of a fair random walk $W_0 = 0, W_1, \ldots, W_N$, and a half-line that holds $k$ points gives the sum $W_k$. So
$$ R_N(\mathcal{F}) = \frac1N \, \mathbb{E} \max_{0 \le k \le N} W_k . $$
For $N = 100$ this is $0.0750$, and @eq:vcu-symmetrization gives $\mathbb{E} \sup_t ( F_N(t) - F(t) ) \le 0.150$. By Doob's $L^2$ inequality (@thm:mart-doob-lp) $\mathbb{E} \max_k W_k \le 2 \sqrt N$ for every $N$, also with $\lvert W_k \rvert$ in place of $W_k$. So the mean of $D_N$ is at most $4/\sqrt N$, in line with @fig:vcu-opening.
:::

The mean of the largest error describes nearly every sample, since one point changes the error by at most $\frac1N$.

::: proposition prop:vcu-tail (The error is near its mean) {lean="none: Mathlib has an inequality of Azuma and Hoeffding, but no bounded differences inequality"}
Let $\mathcal{F}$ follow the rule for suprema, with $0 \le f \le 1$ for $f \in \mathcal{F}$. Let $Z$ be $\sup_f \lvert P_N f - Pf \rvert$ or $\sup_f (P_N f - Pf)$. Then for $t > 0$
$$ \mathbb{P}(Z \ge \mathbb{E}Z + t) \le e^{-Nt^2/2} , \qquad \mathbb{P}(Z \le \mathbb{E}Z - t) \le e^{-Nt^2/2} . $$ {#eq:vcu-tail}
:::

The proof is @exr:vcu-tail, with the inequality of Azuma and Hoeffding (@prop:mart-azuma). By @thm:lsi-bounded-differences the exponent $-2Nt^2$ is also correct, as in @eq:vcu-one-set for one set.

::: check chk:vcu-symmetrization
1. Find $R_N(\mathcal{F})$ for the class of the two functions $f = 1$ and $f = -1$ and $N = 2$.
2. Why is $R_N(\mathcal{F} \cup \{0\})$ at most $\mathbb{E} \sup_{f \in \mathcal{F}} \lvert \frac1N \sum_i \varepsilon_i f(X_i) \rvert$?
3. Let $\mathcal{F}$ hold the indicators of all finite subsets of $[0, 1]$, and let $P$ be the uniform law. Find the mean of $\sup_f \frac1N \sum_i \varepsilon_i f(X_i)$.
:::
