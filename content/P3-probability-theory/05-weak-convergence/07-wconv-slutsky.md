---
title: Slutsky's lemma and distances between laws
---

In statistics we often divide a normalized sum by an estimate of its scale. The sum tends in law to a normal variable, and the estimate tends in probability to a constant. **Slutsky's lemma** says that the quotient then tends in law as if the estimate were the constant. The second half of the section measures how far apart two laws are, with a distance that tends to $0$ exactly under weak convergence.

## The t statistic

::: example ex:wconv-t-statistic (Dividing by the sample standard deviation)
Let $X_1, \ldots, X_n$ be i.i.d. standard normal, with the sample mean $\bar X_n$ and the sample variance $s_n^2 = \frac{1}{n-1} \sum_{i=1}^n (X_i - \bar X_n)^2$. The t statistic is
$$ T_n = \frac{\sqrt{n} \, \bar X_n}{s_n} . $$ {#eq:wconv-t}
The numerator is exactly standard normal, and $s_n \to 1$. The Go program draws $10^5$ values of $T_n$ with the seed $7$ and counts the fraction with $|T_n| > 1.96$:

| $n$ | $5$ | $30$ | $200$ | limit |
| --- | --- | --- | --- | --- |
| $\mathbb{P}(\lvert T_n \rvert > 1.96)$ | $0.1220$ | $0.0598$ | $0.0522$ | $0.0500$ |

For small $n$ the estimate $s_n$ is sometimes much smaller than $1$, and $T_n$ has heavier tails than $Z$. As $n$ grows, the fraction comes down to $\mathbb{P}(|Z| > 1.96) = 0.05$. @fig:wconv-slutsky shows the histograms.
:::

::: figure fig:wconv-slutsky {fig=p3-wconv-slutsky width=1.0 panels=3}
Histograms of $20000$ values of the t statistic @eq:wconv-t of $n$ standard normal values (seed $3$), against the standard normal density (dashed). (a) $n = 5$. (b) $n = 30$. (c) $n = 200$. The captions give the fraction with $\lvert T_n \rvert > 1.96$.
:::

## Slutsky's lemma

::: theorem thm:wconv-slutsky (Slutsky's lemma)
Let $X_n$ and $Y_n$ be random variables on one probability space for each $n$. Let $X_n \Rightarrow X$, and let $Y_n \to c$ in probability for a constant $c$. Then $(X_n, Y_n) \Rightarrow (X, c)$ in $\mathbb{R}^2$. In particular
$$ X_n + Y_n \Rightarrow X + c, \qquad X_n Y_n \Rightarrow c X, \qquad X_n / Y_n \Rightarrow X / c \ \text{ if } c \ne 0 . $$ {#eq:wconv-slutsky}
:::

::: proof
We use form (2) of @thm:wconv-portmanteau on $\mathbb{R}^2$ with the Euclidean metric. Let $f$ be bounded by $M$ and Lipschitz with the constant $C$. Then
$$ \big| \mathbb{E}[f(X_n, Y_n)] - \mathbb{E}[f(X_n, c)] \big| \le \mathbb{E}\big[\min(2M, C |Y_n - c|)\big] \le C \varepsilon + 2M \, \mathbb{P}(|Y_n - c| > \varepsilon) $$
for each $\varepsilon > 0$. The last term tends to $0$. The function $x \mapsto f(x, c)$ is bounded and continuous on $\mathbb{R}$, so $\mathbb{E}[f(X_n, c)] \to \mathbb{E}[f(X, c)]$. Together, $\limsup_n |\mathbb{E}[f(X_n, Y_n)] - \mathbb{E}[f(X, c)]| \le C \varepsilon$ for each $\varepsilon > 0$, so the limit is $0$.

The three limits @eq:wconv-slutsky follow from @thm:wconv-mapping, as in @ex:wconv-quotient. For the quotient, the line $\{y = 0\}$ has the mass $0$ under the law of $(X, c)$ when $c \ne 0$.
:::

::: lean thm:wconv-slutsky
:::

The lemma needs a constant limit. If $Y_n \Rightarrow Y$ for a random $Y$, the pair need not converge, as @pit:wconv-marginals shows.

::: example ex:wconv-t-general (The t statistic for any law with a variance)
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $\mu$ and the variance $\sigma^2 \in (0, \infty)$, with no other condition on the law. Then $\sqrt{n}(\bar X_n - \mu)/\sigma \Rightarrow Z$ by @thm:clt. The sample variance is
$$ s_n^2 = \frac{n}{n-1} \Big( \frac{1}{n} \sum_{i=1}^n X_i^2 - \bar X_n^2 \Big) , $$
and by the strong law (@prop:slaw-iid-truncation) the two averages tend almost surely to $\sigma^2 + \mu^2$ and $\mu$. So $s_n \to \sigma$ almost surely, and in probability. By @thm:wconv-slutsky with $Y_n = s_n / \sigma$,
$$ \frac{\sqrt{n} \, (\bar X_n - \mu)}{s_n} \Rightarrow Z . $$
This is why the interval $\bar X_n \pm 1.96 \, s_n / \sqrt{n}$ covers $\mu$ with a probability that tends to $0.95$ for each law with a finite variance.
:::

## The Lévy distance

The Kolmogorov distance $\sup_x |F_n(x) - F(x)|$ of two distribution functions is the natural first choice, and @prop:berry-esseen bounds it in the central limit theorem. But it does not fit weak convergence. Let $F_n$ be the distribution function of $\delta_{1/n}$ and $F$ that of $\delta_0$. Then $\delta_{1/n} \Rightarrow \delta_0$, but $F_n(0) = 0$ and $F(0) = 1$, so the Kolmogorov distance is $1$ for each $n$. A small shift of an atom is a small change of the law, and the distance must see it as small.

::: definition def:wconv-levy-distance (Lévy distance)
The *Lévy distance* of two distribution functions $F$ and $G$ on $\mathbb{R}$ is
$$ L(F, G) = \inf \big\{ \varepsilon > 0 : F(x - \varepsilon) - \varepsilon \le G(x) \le F(x + \varepsilon) + \varepsilon \text{ for all } x \in \mathbb{R} \big\} . $$ {#eq:wconv-levy}
:::

::: lean def:wconv-levy-distance
:::

The condition says that the graph of $G$, with the vertical jumps filled in, lies in a band around the graph of $F$. The band is $\varepsilon$ wide in the direction of $x$ and $\varepsilon$ high in the direction of $y$. So $L(F, G)$ is the side of the largest square that fits between the two graphs along a diagonal of the slope $-1$, as in @fig:wconv-levy-distance. The condition only gets weaker as $\varepsilon$ grows, and it holds for $\varepsilon = 1$, so $0 \le L(F, G) \le 1$. It is symmetric in $F$ and $G$: the right inequality for all $x$ is the left inequality with $F$ and $G$ exchanged, at the point $x + \varepsilon$.

For $\delta_0$ and $\delta_a$ with $0 < a \le 1$, the Lévy distance is $a$, so $L(F_n, F) = 1/n$ above.

::: figure fig:wconv-levy-distance {fig=p3-wconv-levy-distance width=1.0 panels=2}
The Lévy distance as a square between two graphs. (a) The normal distribution function and its shift by $1$, with a square of side $L = 0.2808$ between them. (b) The distribution function of the standardized binomial count with $n = 10$ and $p = 0.3$ inside the band $\Phi(x - L) - L$, $\Phi(x + L) + L$ (dashed), with $L = 0.1070$.
:::

The two distances are easy to compute when $G$ is a lattice law and $F$ is continuous. Between two atoms $G$ is constant, so it is enough to check each atom and the points immediately to its left.

::: algorithm alg:wconv-kolmogorov-distance (The Kolmogorov distance of a lattice law) {lean="none: checked by the Go tests"}
Walk through the atoms in order. At each atom compare $F$ with $G$ immediately to the left of the jump and at the jump.

```go file=examples/P3/weakconv/weakconv.go region=kolmogorov
d, cum := 0.0, 0.0
for i, x := range l.X {
    f := F(x)
    d = max(d, math.Abs(f-cum)) // just before the jump: G(x-) = cum
    cum += l.P[i]
    d = max(d, math.Abs(f-cum)) // at the jump: G(x) = cum
}
return d
```
:::

::: algorithm alg:wconv-levy-distance (The Lévy distance by bisection) {lean="none: checked by the Go tests"}
The condition of @eq:wconv-levy fails at $\varepsilon = 0$ for different laws and holds at $\varepsilon = 1$, and it only gets weaker as $\varepsilon$ grows. So bisection on $\varepsilon$ finds $L$, and $60$ rounds give it to the precision of the floating point numbers. The check runs over the atoms of $G$ and the points immediately to their left.

```go file=examples/P3/weakconv/weakconv.go region=levy
lo, hi := 0.0, 1.0 // the condition fails at lo and holds at hi
for range 60 {
    mid := (lo + hi) / 2
    if LevyHolds(F, G, xs, mid) {
        hi = mid
    } else {
        lo = mid
    }
}
return hi
```
:::

::: example ex:wconv-distances (Two distances for the binomial count)
For the standardized binomial count with the parameter $p$ against the normal law, the Go program gives the Kolmogorov distance $K_n$ and the Lévy distance $L_n$:

| $n$ | $10$ | $100$ | $1000$ | $10^4$ |
| --- | --- | --- | --- | --- |
| $K_n$, $p = 0.5$ | $0.12305$ | $0.03979$ | $0.01261$ | $0.00399$ |
| $L_n$, $p = 0.5$ | $0.08799$ | $0.02845$ | $0.00902$ | $0.00285$ |
| $K_n$, $p = 0.3$ | $0.14961$ | $0.04912$ | $0.01559$ | $0.00493$ |
| $L_n$, $p = 0.3$ | $0.10700$ | $0.03512$ | $0.01115$ | $0.00353$ |

Both fall like $1/\sqrt{n}$. For $p = 0.5$, $\sqrt{n} \, K_n \to 0.3989 = 1/\sqrt{2\pi}$: the largest error is half of the central jump, which has the height about $0.7979/\sqrt{n}$. The Berry-Esseen bound of @prop:berry-esseen is $0.4748/\sqrt{n}$ for $p = 0.5$, since then $\rho = \sigma^3$, and $0.601/\sqrt{n}$ for $p = 0.3$. The true values $0.3989/\sqrt{n}$ and $0.4933/\sqrt{n}$ are not far below. The Lévy distance is smaller by a factor of about $0.71$, since its band also allows a shift in $x$, and a steep jump of $G$ fits in a narrow band.

For two normal laws $N(0, 1)$ and $N(a, 1)$ the Lévy distance is $0.1420$ for $a = 0.5$ and $0.2808$ for $a = 1$. The Kolmogorov distances are $0.1974$ and $0.3829$.
:::

## A metric for weak convergence

::: definition def:wconv-levy-prokhorov (Lévy-Prokhorov distance)
Let $(S, d)$ be a metric space. For a set $A \subseteq S$ and $\varepsilon > 0$, let $A^\varepsilon = \{x : d(x, A) < \varepsilon\}$. The **Lévy-Prokhorov metric**, or Lévy-Prokhorov distance, of two laws $\mu$ and $\nu$ on $S$ is
$$ \pi(\mu, \nu) = \inf \big\{ \varepsilon > 0 : \mu(A) \le \nu(A^\varepsilon) + \varepsilon \text{ and } \nu(A) \le \mu(A^\varepsilon) + \varepsilon \text{ for all Borel } A \big\} . $$ {#eq:wconv-prokhorov-metric}
:::

::: lean def:wconv-levy-prokhorov
:::

On $\mathbb{R}$, take for $A$ the half lines $(-\infty, x]$. Then the condition becomes the condition of @eq:wconv-levy, up to the closed or open end. So $L(F, G) \le \pi(\mu, \nu)$ for the laws $\mu$ and $\nu$ of $F$ and $G$.

::: proposition prop:wconv-metric (Metrics for weak convergence)
1. The Lévy distance is a metric on the distribution functions on $\mathbb{R}$, and $\mu_n \Rightarrow \mu$ if and only if $L(F_n, F) \to 0$.
2. On a separable metric space $S$, the Lévy-Prokhorov distance is a metric on the laws, and $\mu_n \Rightarrow \mu$ if and only if $\pi(\mu_n, \mu) \to 0$.
3. If $S$ is Polish, then so is the space of laws on $S$ with the metric $\pi$.
:::

::: proof
We prove that $L(F_n, F) \to 0$ implies $\mu_n \Rightarrow \mu$. Let $x$ be a continuity point of $F$ and let $\varepsilon > 0$. For all large $n$, $L(F_n, F) < \varepsilon$, so $F(x - \varepsilon) - \varepsilon \le F_n(x) \le F(x + \varepsilon) + \varepsilon$. Hence
$$ F(x - \varepsilon) - \varepsilon \le \liminf_n F_n(x) \le \limsup_n F_n(x) \le F(x + \varepsilon) + \varepsilon . $$
Let $\varepsilon \to 0$. Since $F$ is continuous at $x$, $F_n(x) \to F(x)$, and $\mu_n \Rightarrow \mu$ by @prop:wconv-cdf. The converse and the metric axioms for $L$ are @exr:wconv-levy-metric. For parts 2 and 3 see Section 6 of the second edition of Billingsley's book [@billingsley1999].
:::

::: lean prop:wconv-metric
:::

The metric $\pi$ turns weak convergence into convergence in a metric space. Then the compact sets of laws are the closed tight sets, by @thm:wconv-prokhorov, and the tools of metric spaces apply. Mathlib defines this metric on a copy of the space of laws, and proves that on a separable space its topology is the topology of weak convergence.

## The t statistic and the delta method in statistics {#sec:wconv-link-p2 link=P2}

In P2, the result of @thm:wconv-slutsky is [[slutsky-theorem|Slutsky's theorem]], and it is used to justify most large-sample tests and intervals. For normal samples, the statistic @eq:wconv-t has the [[t-distribution|t distribution]] with $n - 1$ degrees of freedom. Its exact tail $\mathbb{P}(|T_n| > 1.96)$ is $0.1216$, $0.0597$ and $0.0514$ for $n = 5$, $30$ and $200$, close to the simulated values of @ex:wconv-t-statistic. Since the $X_i$ are standard normal, the scaled square $(n-1) s_n^2$ of the denominator has the [[chi-squared-distribution|chi-squared distribution]] with $n - 1$ degrees of freedom.

The [[delta-method|delta method]] combines Slutsky's lemma with a Taylor expansion. If $\sqrt{n}(\hat\theta_n - \theta) \Rightarrow N(0, \sigma^2)$ and $g$ is differentiable at $\theta$, then $\sqrt{n}(g(\hat\theta_n) - g(\theta)) \Rightarrow N(0, g'(\theta)^2 \sigma^2)$. The estimator $\hat\theta_n$ is a [[consistent-estimator|consistent estimator]] of $\theta$ here, and the remainder of the expansion tends to $0$ in probability. @exr:wconv-delta-method asks for the proof.

::: check chk:wconv-slutsky
1. Let $X_n \Rightarrow Z$ standard normal and $Y_n = 1 + 1/n$. What is the limit in law of $X_n Y_n + Y_n$?
2. Compute the Kolmogorov and the Lévy distance of $\delta_0$ and $\delta_{0.3}$.
3. Why does $Y_n \to c$ in law already imply $Y_n \to c$ in probability, so that Slutsky's lemma can also be stated with $Y_n \Rightarrow c$?
:::
