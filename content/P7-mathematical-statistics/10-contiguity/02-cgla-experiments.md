---
title: Experiments and contiguity
---

When does a small chance under one law stay small under another law, if both laws change with the sample size?

## Likelihood ratios

::: definition def:cgla-experiment (Experiment)
A **statistical experiment** is a family $(P_h : h \in H)$ of laws on one measurable space $(\mathcal{X}, \mathcal{A})$. The set $H$ is the parameter set.
:::

This is the same object as a statistical model. The new word stands for a new question: how well can the data tell the parameters apart? Two experiments with different sample spaces can be equal in this respect. For example, $n$ values from $N(\theta, 1)$ say as much about $\theta$ as their mean, which is one value from $N(\theta, \frac1n)$. What counts is the family of likelihood ratios.

Let $P$ and $Q$ be two laws with the densities $p$ and $q$ for a σ-finite measure $\mu$. One can always take $\mu = P + Q$. The *likelihood ratio* is
$$ \frac{dQ}{dP} = \frac qp \qquad \text{where } p > 0 . $$
The set $\{p = 0\}$ has the $P$-chance $0$. We use $dQ/dP$ only under $P$, so its values there do not matter. Under $P$ it is a random variable with finite values, and for each measurable $f \ge 0$
$$ E_Q f = E_P \Big[ f \, \frac{dQ}{dP} \Big] + E_Q \big[ f \, \mathbf{1} \{ p = 0 \} \big] . $$ {#eq:cgla-split}
The first term is the part of $Q$ that has a density with respect to $P$. The second one lives where $P$ has no mass. With $f = 1$ we get
$$ E_P \frac{dQ}{dP} = 1 - Q(p = 0) \le 1 . $$ {#eq:cgla-mean-ratio}

## Contiguity

For each $n$ let $P_n$ and $Q_n$ be laws on a measurable space that may change with $n$. For example they are the laws of a sample of size $n$ under two parameters.

::: definition def:cgla-contiguous (Contiguous laws)
The sequence $Q_n$ is **contiguous** to the sequence $P_n$ if for all measurable sets $A_n$
$$ P_n(A_n) \to 0 \quad \text{implies} \quad Q_n(A_n) \to 0 . $$
If also $P_n$ is contiguous to $Q_n$, the sequences are *mutually contiguous*.
:::

For two fixed laws this says that $P(A) = 0$ implies $Q(A) = 0$. So contiguity is the form of absolute continuity that belongs to limits. As there, one can say it with two small numbers.

::: lemma lem:cgla-epsilon (Small chances) {lean="none: not in Mathlib"}
$Q_n$ is contiguous to $P_n$ if and only if for every $\varepsilon > 0$ there are $\delta > 0$ and $n_0$ such that $P_n(A) < \delta$ implies $Q_n(A) < \varepsilon$, for all $n \ge n_0$ and all measurable $A$.
:::

::: proof
The second condition implies the first one. Now let the second one fail for some $\varepsilon$. Then for $j = 1, 2, \ldots$ there are $n_1 < n_2 < \cdots$ and sets $A_{n_j}$ with $P_{n_j}(A_{n_j}) < \frac1j$ and $Q_{n_j}(A_{n_j}) \ge \varepsilon$. Let $A_n = \emptyset$ for the other $n$. Then $P_n(A_n) \to 0$, but $Q_n(A_n)$ does not go to $0$.
:::

::: example ex:cgla-normal-shift (A normal shift of the order $1/\sqrt n$)
Let $P_n$ and $Q_n$ be the laws of $n$ independent values from $N(0, 1)$ and from $N(h/\sqrt n, 1)$. With $Z_n = \sqrt n \, \bar X$ the likelihood ratio is
$$ \frac{dQ_n}{dP_n} = \exp \big( h Z_n - \tfrac12 h^2 \big) . $$ {#eq:cgla-normal-ratio}
Under $P_n$ we have $Z_n \sim N(0, 1)$, so the law of this ratio does not depend on $n$. Call it the law of $V$. For every number $M$ and every set $A_n$
$$ Q_n(A_n) = E_{P_n} \Big[ \mathbf{1}_{A_n} \frac{dQ_n}{dP_n} \Big] \le M \, P_n(A_n) + E \big[ V \, \mathbf{1} \{ V > M \} \big] . $$
Let $P_n(A_n) \to 0$, and then $M \to \infty$. Since $E V = 1$ is finite, $Q_n(A_n) \to 0$. So $Q_n$ is contiguous to $P_n$. By symmetry $P_n$ is also contiguous to $Q_n$.
:::

::: example ex:cgla-not-contiguous (Two ways to fail)
1. Let $P_n = N(0, 1)$ and $Q_n = N(1, \frac1n)$. For each $n$ both laws have positive densities, so they have the same null sets. But let $A_n$ be the interval of the radius $n^{-1/4}$ around $1$. Then $P_n(A_n) \to 0$ and $Q_n(A_n) \to 1$. So $Q_n$ is not contiguous to $P_n$. The complements of $A_n$ show that $P_n$ is not contiguous to $Q_n$.
2. Let $P_n$ and $Q_n$ be the laws of $n$ independent values that are uniform on $(0, 1)$ and on $(0, 1 + \frac hn)$ with $h > 0$. Let $A_n$ be the event $\max_i X_i > 1$. Then $P_n(A_n) = 0$ and
$$ Q_n(A_n) = 1 - \big( 1 + \tfrac hn \big)^{-n} \to 1 - e^{-h} > 0 . $$
So $Q_n$ is not contiguous to $P_n$. The other direction is true: where $P_n$ has a positive density, its ratio to the density of $Q_n$ is $(1 + \frac hn)^n \le e^h$, so $P_n(A) \le e^h Q_n(A)$ for every $A$.
:::

::: figure fig:cgla-contiguity {fig=p7-cgla-contiguity width=0.98 panels=3}
Densities of $P_n$ (solid) and $Q_n$ (dashed) in three pairs. (a) The law of $\sqrt n \, \bar X$ in @ex:cgla-normal-shift for $h = 1$: the picture is the same for every $n$, and the sequences are mutually contiguous. (b) The first pair of @ex:cgla-not-contiguous for $n = 25$: $Q_n$ goes into a set with a small $P_n$-chance. (c) The second pair for $h = 1$ in the scale $n (\max_i X_i - 1)$, for $n = 25$: the tinted part of $Q_n$ lies where $P_n$ has no mass.
:::

## Samples whose laws are near

Let $P_n$ and $Q_n$ now be laws of *one* observation, and let $P_n^n$ and $Q_n^n$ be the laws of $n$ independent observations. When can a test separate them? @prop:umpt-error-sum measures this by the total variation distance: the best sum of the two errors is $1 - d_{TV}$. For products the affinity is easier (@def:umpt-hellinger).

::: proposition prop:cgla-products (Samples from near laws) {lean="none: Mathlib has no Hellinger distance"}
Let $H_n = H(P_n, Q_n)$ be the Hellinger distance, and let $d_n = d_{TV}(P_n^n, Q_n^n)$.

1. $d_n \to 0$ if and only if $n H_n^2 \to 0$, and $d_n \to 1$ if and only if $n H_n^2 \to \infty$.
2. The numbers $d_n$ stay away from $0$ and from $1$ if and only if $n H_n^2$ stays between two positive numbers, for all large $n$.
3. If $Q_n^n$ is contiguous to $P_n^n$, then the numbers $n H_n^2$ are bounded.
:::

::: proof
*Part 1.* The affinity of $P_n$ and $Q_n$ is $\rho_n = 1 - \frac12 H_n^2$, and that of the samples is $\rho_n^n$. By @prop:umpt-affinity-bounds
$$ 1 - \rho_n^n \le d_n \le \sqrt{1 - \rho_n^{2n}} . $$ {#eq:cgla-product-bounds}
So $d_n \to 0$ if and only if $\rho_n^n \to 1$, and $d_n \to 1$ if and only if $\rho_n^n \to 0$. From $1 - u \le e^{-u}$ we get $\rho_n^n \le \exp(-\frac12 n H_n^2)$. If $H_n^2 \le 1$, then $1 - u \ge e^{-2u}$ for $u = \frac12 H_n^2 \le \frac12$ gives $\rho_n^n \ge \exp(-n H_n^2)$. If $H_n^2 > 1$, then $n H_n^2 > n$ and $\rho_n^n \le 2^{-n}$. Together these bounds give part 1.

*Part 2.* Part 1 holds along every subsequence. The numbers $d_n$ come near $0$ or $1$ along a subsequence if and only if $n H_n^2$ goes to $0$ or to $\infty$ along a subsequence.

*Part 3.* Let $n H_n^2$ be unbounded. By part 1 there is a subsequence with $d_n \to 1$. So there are sets $A_n$ with $Q_n^n(A_n) - P_n^n(A_n) \to 1$ along it, that is, $P_n^n(A_n) \to 0$ and $Q_n^n(A_n) \to 1$. With empty sets for the other $n$ this contradicts contiguity.
:::

The distance of the parameters enters through $H$. If $H(P_\theta, P_{\theta_0})$ lies between two positive multiples of $\lvert \theta - \theta_0 \rvert$ near $\theta_0$, then samples begin to separate the parameters at $\lvert \theta_n - \theta_0 \rvert \approx 1/\sqrt n$. This is the case for smooth models (@sec:cgla-dqm). For $N(0, 1)$ and $N(h/\sqrt n, 1)$ the affinity is $e^{-h^2/(8n)}$, so $n H_n^2 \to \frac{h^2}{4}$. For the uniform law on $(0, \theta)$ the order is another one. The affinity of the parameters $1$ and $1 + t$, $t > 0$, is $(1 + t)^{-1/2}$. So $H^2 \approx t$, and samples separate the parameters already at the distance $\frac1n$.

Part 3 has no converse. In the second pair of @ex:cgla-not-contiguous $n H_n^2 \to h$ is bounded, but $Q_n^n$ is not contiguous to $P_n^n$. So we need a finer tool than one distance. It is the limit law of the likelihood ratio.

::: check chk:cgla-experiments
1. Let $P_n = N(0, 1)$ and $Q_n = N(0, 2)$ for all $n$. Are the sequences mutually contiguous? Are the sequences of the samples $P_n^n$ and $Q_n^n$?
2. Compute $E_P \frac{dQ}{dP}$ and $E_Q \frac{dP}{dQ}$ for the uniform laws $P$ on $(0, 1)$ and $Q$ on $(0, 2)$.
3. Let $Q_n$ be contiguous to $P_n$, and $R_n$ contiguous to $Q_n$. Is $R_n$ contiguous to $P_n$?
:::
