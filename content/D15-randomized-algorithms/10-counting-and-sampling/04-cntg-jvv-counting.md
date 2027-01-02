---
title: Counting from sampling
---

A Markov chain run for a fixed number of steps gives samples whose law is close to uniform, but not equal to it. The share of the samples in a subset then estimates a slightly wrong number. This section shows that the error is small when the tolerance of the sampler is small compared with $1/\ell$, and it gives all the constants.

::: lemma lem:cntg-biased-ratios (Biased ratios) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the laws as PMF"}
Let $A$ be a finite set, let $B \subseteq A$ with $\rho = |B|/|A|$, and let $u$ be the uniform law on $A$. Let $\nu$ be a law on $A \cup \{\bot\}$ with $d_{TV}(\nu, u) \le \eta$. Then $|\nu(B) - \rho| \le \eta$. If moreover $\rho \ge \frac12$, then
$$
(1 - 2\eta) \, \rho \le \nu(B) \le (1 + 2\eta) \, \rho .
$$
In particular, for $\eta = \varepsilon/(6\ell)$ the share $\nu(B)$ lies between $(1 - \frac{\varepsilon}{3\ell})\rho$ and $(1 + \frac{\varepsilon}{3\ell})\rho$.
:::

::: proof
We have $u(B) = \rho$. The total variation distance is the largest value of $|\nu(C) - u(C)|$ over the subsets $C$ of $A \cup \{\bot\}$ (@def:total-variation). With $C = B$ this gives $|\nu(B) - \rho| \le \eta$. If $\rho \ge \frac12$, then $\eta \le 2\eta\rho$, so $\rho - 2\eta\rho \le \nu(B) \le \rho + 2\eta\rho$. The last sentence is the case $2\eta = \varepsilon/(3\ell)$.
:::

The hypothesis $\rho \ge \frac12$ matters. An additive error $\eta$ is a relative error $\eta/\rho$, and for a small share $\rho$ it can be larger than the share itself.

::: theorem thm:cntg-jvv-counting (Counting from sampling) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Let $\ell \ge 1$ and let $A_0 \subseteq A_1 \subseteq \dots \subseteq A_\ell$ be finite nonempty sets with
$$
\rho_i = \frac{|A_{i-1}|}{|A_i|} \ge \frac12 \qquad (1 \le i \le \ell).
$$
Let $0 < \varepsilon \le 1$, $\eta = \varepsilon/(6\ell)$ and $s = \lceil 1152 \ell/\varepsilon^2 \rceil$. For each $i$, draw $s$ samples from a sampler for $A_i$ whose output has a law within $\eta$ of the uniform law on $A_i$, with independent random bits for all $\ell s$ calls. Let $X_i$ be the share of the samples for $A_i$ that lie in $A_{i-1}$, and let $Y = X_1 \cdots X_\ell$. Then with probability at least $\frac78$ both
$$
(1 - \varepsilon)|A_0| \le |A_\ell| \, Y \le (1 + \varepsilon)|A_0|
    \quad \text{and} \quad
    (1 - \varepsilon)|A_\ell| \le \frac{|A_0|}{Y}
    \le (1 + \varepsilon)|A_\ell|
$$
hold. The median of $2k + 1 \ge 8 \ln(1/\delta)$ independent runs of either estimate is an $(\varepsilon, \delta)$ estimate.
:::

The first form counts the small end $A_0$ when the size of the large end is known, as for colourings in @sec:cntg-colourings. The second form counts the large end, as for matchings, where $A_0 = \mathcal{M}(G_0)$ has one element.

::: proof
The proof has three steps. First, @lem:cntg-biased-ratios puts each mean $\mu_i$ within the factor $1 \pm \varepsilon/(3\ell)$ of $\rho_i$. Second, @thm:cntg-product-estimator with the accuracy $\varepsilon/6$ puts $Y$ within the factor $1 \pm \varepsilon/6$ of $\prod \mu_i$ with probability at least $\frac78$. Third, the two windows multiply to a window for $Y/P$, where $P = |A_0|/|A_\ell|$, and this window gives both estimates.

Let $\nu_i$ be the law of one sample for $A_i$ and $\mu_i = \nu_i(A_{i-1})$. We have $\eta \le \frac16$, since $\varepsilon \le 1$ and $\ell \ge 1$. By @lem:cntg-biased-ratios,
$$
\Big(1 - \frac{\varepsilon}{3\ell}\Big) \rho_i \le \mu_i
    \le \Big(1 + \frac{\varepsilon}{3\ell}\Big) \rho_i ,
$$
and $\mu_i \ge \rho_i - \eta \ge \frac12 - \frac16 = \frac13$. The samples are independent, so $s X_i$ has the binomial law with the parameters $s$ and $\mu_i$, and the $X_i$ are independent. Then $\mathbb{E} X_i = \mu_i$ and
$$
\operatorname{Var} X_i = \frac{\mu_i (1 - \mu_i)}{s}
    = \frac{\mu_i^2}{s} \Big(\frac{1}{\mu_i} - 1\Big)
    \le \frac{2 \mu_i^2}{s} .
$$
Apply @thm:cntg-product-estimator with $c = 2$ and the accuracy $\varepsilon/6$. It needs $s \ge 16 \cdot 2 \cdot \ell/(\varepsilon/6)^2 = 1152 \ell/\varepsilon^2$, which holds. So with probability at least $\frac78$,
$$
\Big(1 - \frac{\varepsilon}{6}\Big) \prod_{i=1}^{\ell} \mu_i \le Y
    \le \Big(1 + \frac{\varepsilon}{6}\Big) \prod_{i=1}^{\ell} \mu_i .
$$ {#eq:cntg-good-event}

Let $P = \rho_1 \cdots \rho_\ell = |A_0|/|A_\ell|$, by telescoping. We compare $\prod \mu_i$ with $P$. Bernoulli's inequality $(1 - t)^\ell \ge 1 - \ell t$ for $0 \le t \le 1$ gives $(1 - \frac{\varepsilon}{3\ell})^\ell \ge 1 - \frac{\varepsilon}{3}$. The inequality $1 + t \le e^t$ gives $(1 + \frac{\varepsilon}{3\ell})^\ell \le e^{\varepsilon/3}$. So
$$
1 - \frac{\varepsilon}{3} \le \frac{1}{P} \prod_{i=1}^{\ell} \mu_i
    \le e^{\varepsilon/3} .
$$
On the event @eq:cntg-good-event the lower bound for $Y/P$ is
$$
\Big(1 - \frac{\varepsilon}{6}\Big)\Big(1 - \frac{\varepsilon}{3}\Big)
    = 1 - \frac{\varepsilon}{2} + \frac{\varepsilon^2}{18}
    \ge 1 - \frac{\varepsilon}{2} .
$$
For the upper bound we use $e^t \le 1 + t + t^2$ for $0 \le t \le 1$, from the proof of @thm:cntg-product-estimator, with $t = \varepsilon/3$:
$$
\Big(1 + \frac{\varepsilon}{6}\Big) e^{\varepsilon/3}
    \le \Big(1 + \frac{\varepsilon}{6}\Big)
    \Big(1 + \frac{\varepsilon}{3} + \frac{\varepsilon^2}{9}\Big)
    = 1 + \frac{\varepsilon}{2} + \frac{\varepsilon^2}{6}
    + \frac{\varepsilon^3}{54} .
$$
As $\varepsilon \le 1$, the right side is at most $1 + \varepsilon(\frac12 + \frac16 + \frac{1}{54}) = 1 + \frac{37}{54}\varepsilon$. So on the event @eq:cntg-good-event
$$
1 - \frac{\varepsilon}{2} \le \frac{Y}{P}
    \le 1 + \frac{37}{54} \, \varepsilon .
$$ {#eq:cntg-ratio-window}

The first claim follows, since $|A_\ell| \, Y = |A_0| \cdot Y/P$. For the second, $|A_0|/Y = |A_\ell| \cdot P/Y$, and by @eq:cntg-ratio-window $Y > 0$ and
$$
\frac{1}{1 + \frac{37}{54}\varepsilon} \le \frac{P}{Y}
    \le \frac{1}{1 - \varepsilon/2} .
$$
The left side is at least $1 - \frac{37}{54}\varepsilon \ge 1 - \varepsilon$. The right side is at most $1 + \varepsilon$, since $(1 + \varepsilon)(1 - \varepsilon/2) = 1 + \varepsilon(1 - \varepsilon)/2 \ge 1$. Last, each run fails with probability at most $\frac18 \le \frac14$, so the median trick (@prop:bins-median-trick, with $\theta$ the true count and the error $\varepsilon$ times it) gives the claim on the median.
:::

The cost is $\ell s = \lceil 1152 \ell/\varepsilon^2 \rceil \ell$ calls of the sampler with the tolerance $\varepsilon/(6\ell)$, and as many tests of membership, for one run. If the sets come from an instance $x$ with $\ell$ bounded by a polynomial in $|x|$, and the sampler is fully polynomial, then the time of one call is polynomial in $|x|$ and $\ln(6\ell/\varepsilon)$. So the whole method is a fully polynomial randomized approximation scheme.

::: example ex:cntg-matchings-scheme (A sampler for matchings gives a scheme)
For a graph $G$ with $m \ge 1$ edges, take $A_i = \mathcal{M}(G_i)$ for $0 \le i \le m$. These sets are nested, and $\rho_i \ge \frac12$ by @prop:cntg-matching-ratios. A matching of $G_i$ lies in $A_{i-1}$ if it does not contain $e_i$, which is easy to test. And $|A_0| = 1$. So a fully polynomial almost uniform sampler for matchings gives a fully polynomial randomized approximation scheme for $|\mathcal{M}(G)|$, with the estimate $1/Y$. For $P_8$ and $\varepsilon = \frac12$ the theorem asks for the tolerance $\frac{1}{84}$ and $s = 1152 \cdot 7 \cdot 4 = 32256$ samples for each ratio. Jerrum proves the same reduction with the same tolerance $\varepsilon/(6m)$ and only $\lceil 74 m/\varepsilon^2 \rceil$ samples for each ratio, by a finer count of the errors [@jerrum2003, Proposition 3.4]. Chapter 11 gives a Markov chain on the matchings that mixes in polynomial time, and so a sampler of this kind.
:::

Jerrum, Valiant and Vazirani proved that for self-reducible problems, an approximation scheme and an [[almost-uniform-sampler|almost uniform sampler]], both fully polynomial, exist together or not at all [@jerrumvaliantvazirani1986; @jerrum2003, Section 3.2]. The theorem above is one half, in the form of a chain of nested sets, which covers matchings, independent sets (@exr:cntg-independent-sets) and colourings. The other half is @thm:cntg-jvv-sampling. For a node of a tree with $k$ children, the child with the largest count has a share of at least $1/k$, and @exr:cntg-bias-constants gives the constants for shares of at least $1/k$.

::: pitfall pit:cntg-fixed-tolerance (A fixed tolerance is not enough)
The tolerance of the sampler must shrink like $1/\ell$. With a fixed tolerance $\eta$, @lem:cntg-biased-ratios allows each $\mu_i$ to be as small as $(1 - 2\eta)\rho_i$, and a sampler can reach this bound when $\rho_i = \frac12$: it moves the mass $\eta$ from $A_{i-1}$ to $\bot$. If all $\rho_i$ equal $\frac12$, the product of the means is then $(1 - 2\eta)^\ell P$. For $\eta = 0.01$ and $\ell = 1000$ this is about $1.7 \cdot 10^{-9}$ times $P$, and no number of samples repairs it.
:::

::: check chk:cntg-jvv-counting

1. Give the tolerance and the number $s$ of samples for each ratio that @thm:cntg-jvv-counting asks for when $\ell = 10$ and $\varepsilon = \frac12$.
2. In the proof, where is the bound $\mu_i \ge \frac13$ used?
:::
