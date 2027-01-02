---
title: Counting matchings
---

Chapter 10 counted matchings with a product of ratios, where each ratio compared the matchings of two graphs that differ in one edge. The samplers for those graphs were assumed. Now we have a sampler, but for the monomer-dimer model on one fixed graph $G$. So we change the activity instead of the graph. As before, $G$ has $n$ vertices and $m \ge 1$ edges, and $Z(\lambda) = \sum_k m_k \lambda^k$.

The partition function at $\lambda = 0$ is $Z(0) = m_0 = 1$, as only the empty matching counts. At the target activity $\lambda^*$ it is the number we want; for $\lambda^* = 1$ it is $|\mathcal{M}(G)|$. We walk from $0$ to $\lambda^*$ in steps so small that each ratio of partition functions is at least $1/e$. We write $\lambda_0, \lambda_1, \dots$ for the activities of these steps. These $\lambda_i$ are activities, not the eigenvalues of @sec:canp-dirichlet.

::: proposition prop:canp-activity-steps (A sequence of activities) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with Polynomial.eval for the partition function"}
Let $\lambda^* \ge 1/m$. Put $\lambda_0 = 0$, $\lambda_1 = 1/m$, and $\lambda_i = \min\{\lambda^*, \lambda_{i-1} (1 + 2/n)\}$ for $i \ge 2$, and let $r$ be the least index with $\lambda_r = \lambda^*$. Then
$$
\frac{Z(\lambda_{i-1})}{Z(\lambda_i)} \ge \frac1e \quad (1 \le i \le r) , \qquad
    r = 1 + \Big\lceil \frac{\ln(m \lambda^*)}{\ln(1 + 2/n)} \Big\rceil \le 2 + \frac{n + 2}{2} \ln(m \lambda^*) .
$$
:::

::: proof
For $i = 1$: a matching with $k$ edges is a set of $k$ edges, so $m_k \le \binom{m}{k}$, and
$$
Z(1/m) = \sum_k m_k m^{-k} \le \sum_k \binom{m}{k} m^{-k} = \Big(1 + \frac1m\Big)^m \le e .
$$
So $Z(\lambda_0) / Z(\lambda_1) = 1 / Z(1/m) \ge 1/e$. For $i \ge 2$ we have $\lambda_i \le \lambda_{i-1} (1 + 2/n)$, and $m_k = 0$ for $k > n/2$. So
$$
Z(\lambda_i) = \sum_{k \le n/2} m_k \lambda_i^k \le \Big(1 + \frac2n\Big)^{n/2} \sum_k m_k \lambda_{i-1}^k \le e \, Z(\lambda_{i-1}) ,
$$
since $1 + x \le e^x$. For the number of steps: $\lambda_i = \min\{\lambda^*, m^{-1} (1 + 2/n)^{i-1}\}$ for $i \ge 1$, and this equals $\lambda^*$ first when $(i - 1) \ln(1 + 2/n) \ge \ln(m \lambda^*)$. This gives the formula for $r$. For the bound, $\lceil y \rceil \le y + 1$, and $\ln(1 + x) \ge x/(1 + x)$ for $x > -1$, so $\ln(1 + 2/n) \ge 2/(n + 2)$.
:::

```go file=examples/D15/matchings/count.go region=activities
// Activities returns the activities of Proposition canp-activity-steps for
// a graph with n vertices and m >= 1 edges and a target lstar > 0:
// lambda_0 = 0, lambda_1 = min(1/m, lstar), and then lambda_i =
// lambda_{i-1} (1 + 2/n), where the last one is cut down to lstar.
func Activities(n, m int, lstar *big.Rat) []*big.Rat {
    l := []*big.Rat{new(big.Rat), big.NewRat(1, int64(m))}
    if l[1].Cmp(lstar) >= 0 {
        l[1].Set(lstar)
        return l
    }
    f := big.NewRat(int64(n+2), int64(n))
    for {
        next := new(big.Rat).Mul(l[len(l)-1], f)
        if next.Cmp(lstar) >= 0 {
            return append(l, new(big.Rat).Set(lstar))
        }
        l = append(l, next)
    }
}
```

Each ratio has an unbiased estimator from the law at the larger activity. If $M$ has the law $\pi_{\lambda_i}$ and $X = (\lambda_{i-1} / \lambda_i)^{|M|}$, then
$$
\mathbb{E} X = \sum_k \frac{m_k \lambda_i^k}{Z(\lambda_i)} \Big(\frac{\lambda_{i-1}}{\lambda_i}\Big)^k = \frac{Z(\lambda_{i-1})}{Z(\lambda_i)} .
$$ {#eq:canp-ratio-estimator}
For $i = 1$ this reads $X = 1$ if $M = \emptyset$ and $X = 0$ else, with the convention $0^0 = 1$. In all cases $0 \le X \le 1$.

::: example ex:canp-p6 (The path with six vertices)
The path $P_6$ has $n = 6$ vertices, $m = 5$ edges, and $m_0, m_1, m_2, m_3 = 1, 5, 6, 1$, so $|\mathcal{M}(P_6)| = 13$. For $\lambda^* = 1$ the proposition gives the factor $1 + 2/n = \frac43$ and the activities
$$
0, \ \tfrac15, \ \tfrac{4}{15}, \ \tfrac{16}{45}, \ \tfrac{64}{135}, \ \tfrac{256}{405}, \ \tfrac{1024}{1215}, \ 1 ,
$$
so $r = 7$, against the bound $2 + 4 \ln 5 \approx 8.44$. The first ratio is $1 / Z(\frac15) = \frac{125}{281} \approx 0.4448$, and the other six are $0.8089$, $0.7760$, $0.7422$, $0.7085$, $0.6760$ and $0.7750$, all above $1/e \approx 0.3679$. Their product is $1/13$. The program computes these numbers with exact fractions.
:::

Now the samples. For each $i$ we draw $s$ matchings, each by a new run of the Jerrum-Sinclair chain with the activity $\lambda_i$, started at $\emptyset$. We run it for $T_i$ steps, where $T_i$ is the bound of @thm:canp-monomer-dimer for $t_{\mathrm{mix}}(\theta)$, with a small $\theta$ fixed below. We call the steps above one *round*. So the law $\nu_i$ of each sample has $d_{TV}(\nu_i, \pi_{\lambda_i}) \le \theta$, and the runs are independent.

::: theorem thm:canp-count-matchings (Counting matchings) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from thm:canp-monomer-dimer and the product estimator of Chapter 10"}
Let $G$ have $n$ vertices and $m \ge 1$ edges, let $\lambda^* \ge 1/m$, $0 < \varepsilon \le 1$ and $0 < \delta < 1$. Take the activities of @prop:canp-activity-steps, and put
$$
\theta = \frac{\varepsilon}{24 r} , \qquad s = \Big\lceil \frac{2304 \, r}{\varepsilon^2} \Big\rceil .
$$
In one round, let $\bar X_i$ be the mean of the values $(\lambda_{i-1}/\lambda_i)^{|M|}$ over the $s$ samples with the activity $\lambda_i$, and let $W = 1/(\bar X_1 \cdots \bar X_r)$. Make $2k + 1 \ge 8 \ln(1/\delta)$ independent rounds, and output the median of their values $W$. Then the output lies within the factor $1 \pm \varepsilon$ of $Z(\lambda^*)$ with probability at least $1 - \delta$. For $\lambda^* = 1$ and $m \ge 2$, the algorithm makes
$$
O\Big( n^3 m \big(m + n \ln m + \ln(1/\varepsilon)\big) (\ln m)^2
    \, \varepsilon^{-2} \max\{1, \ln(1/\delta)\} \Big)
$$
steps of the chain in all. It is a Monte Carlo algorithm.
:::

The plan of the proof is as follows. The chain is not exact, so each factor has a small bias. We bound the product of the biases by $1 \pm \varepsilon/8$. Each factor has a mean at least $\frac14$, so the product estimator of Chapter 10 applies with $c = 4$ and the error $\varepsilon/6$. The two errors together give $1 \pm \varepsilon/2$ for the product, and $1 \pm \varepsilon$ for its inverse. The median trick then lowers the failure probability to $\delta$.

::: proof
Let $\mu_i = Z(\lambda_{i-1}) / Z(\lambda_i)$, which is the mean of $X$ under $\pi_{\lambda_i}$ by @eq:canp-ratio-estimator, and let $\mu_i'$ be the mean of one value $f(M) = (\lambda_{i-1}/\lambda_i)^{|M|}$ when $M$ has the law $\nu_i$. Then $0 \le f \le 1$. Let $C$ be the set of the matchings $M$ with $\nu_i(M) > \pi_{\lambda_i}(M)$, and let $C^c$ be its complement. The difference $\mu_i' - \mu_i = \sum_M f(M) \big(\nu_i(M) - \pi_{\lambda_i}(M)\big)$ is at most $\nu_i(C) - \pi_{\lambda_i}(C)$ and at least $\nu_i(C^c) - \pi_{\lambda_i}(C^c)$. Both have absolute value at most $d_{TV}(\nu_i, \pi_{\lambda_i})$ (@def:total-variation), so $|\mu_i' - \mu_i| \le \theta$. This is the argument of @lem:cntg-biased-ratios, with a function in place of an indicator. By @prop:canp-activity-steps, $\mu_i \ge 1/e$. So
$$
\Big|\frac{\mu_i'}{\mu_i} - 1\Big| \le e \theta = \frac{e \, \varepsilon}{24 r} \le \frac{\varepsilon}{8 r} ,
    \qquad \mu_i' \ge \frac1e - \frac{1}{24} > \frac14 ,
$$
where we used $\theta \le \frac{1}{24}$. The product of the biases $b = \prod_i \mu_i'/\mu_i$ satisfies
$$
1 - \frac{\varepsilon}{8} \le \Big(1 - \frac{\varepsilon}{8 r}\Big)^r \le b \le \Big(1 + \frac{\varepsilon}{8 r}\Big)^r \le e^{\varepsilon/8} ,
$$
by Bernoulli's inequality on the left and $1 + x \le e^x$ on the right. Also $\prod_i \mu_i = Z(0)/Z(\lambda^*) = 1/Z(\lambda^*)$.

In one round the factors $\bar X_1, \dots, \bar X_r$ are independent, since each sample comes from a new run. Each value $x$ lies in $[0, 1]$, so $x^2 \le x$, and
$$
\operatorname{Var} \bar X_i \le \frac{\mu_i'}{s} = \frac{\mu_i'^2}{s \, \mu_i'} \le \frac{4 \, \mu_i'^2}{s} .
$$
So @thm:cntg-product-estimator applies with $c = 4$, with $r$ factors, with the means $\mu_i'$ and with the error $\varepsilon/6$, since $s \ge 16 \cdot 4 \cdot r \cdot 36 / \varepsilon^2$. With probability at least $\frac78$, the product $Y = \bar X_1 \cdots \bar X_r$ lies within the factor $1 \pm \varepsilon/6$ of $\prod_i \mu_i' = b / Z(\lambda^*)$. In this case
$$
1 - \frac{\varepsilon}{2} \le \Big(1 - \frac{\varepsilon}{6}\Big)\Big(1 - \frac{\varepsilon}{8}\Big) \le Y Z(\lambda^*) \le \Big(1 + \frac{\varepsilon}{6}\Big) e^{\varepsilon/8} \le 1 + \frac{\varepsilon}{2} .
$$
The left inequality holds since $\frac16 + \frac18 < \frac12$. For the right one, $g(\varepsilon) = (1 + \varepsilon/6) e^{\varepsilon/8}$ is convex with $g(0) = 1$ and $g(1) < 1.33$, so $g(\varepsilon) \le 1 + 0.33 \, \varepsilon$ on $[0, 1]$. As in Chapter 10, $1/(1 + \varepsilon/2) \ge 1 - \varepsilon$ and $1/(1 - \varepsilon/2) \le 1 + \varepsilon$ for $0 < \varepsilon \le 1$. So $W = 1/Y$ lies within the factor $1 \pm \varepsilon$ of $Z(\lambda^*)$ with probability at least $\frac78 \ge \frac34$. The median trick (@prop:bins-median-trick) with $\theta' = Z(\lambda^*)$ and the error $\varepsilon Z(\lambda^*)$ gives the first claim.

For the count of steps let $\lambda^* = 1$. Then $\bar\lambda = 1$ and $|\ln \lambda_i| \le \ln m$ for all $i \ge 1$. So the run for one sample takes
$$
T_i \le 2 n m \Big( \ln \frac{24 r}{\varepsilon} + m \ln 2 + \frac{n}{2} \ln m \Big) + 1
$$
steps. With $r = O(n \ln m)$ by @prop:canp-activity-steps, this is $O(n m (m + n \ln m + \ln(1/\varepsilon)))$, since $\ln r = O(n \ln m)$. A round takes $r s = O(n^2 (\ln m)^2 \varepsilon^{-2})$ samples, and there are $2k + 1 = O(\max\{1, \ln(1/\delta)\})$ rounds. The product of these bounds is the claim. The algorithm stops after this fixed number of steps, and its output is wrong with probability at most $\delta$. So it is a Monte Carlo algorithm.
:::

So the matchings of any graph can be counted by a fully polynomial randomized approximation scheme (@def:cntg-fpras). The same holds for $Z(\lambda^*)$ for every $\lambda^*$ up to a polynomial in $n$, since the factor $\bar\lambda^2$ then stays polynomial. The bound of the theorem is large. Better schedules of activities and better estimates of the mixing time give much smaller bounds; the notes name some.

::: pitfall pit:canp-warm-start (One long run is not the same)
The proof uses independent samples, one run of the chain each. If we took all $s$ samples from one long run, one after the other, then they would be dependent, and the bound on $\operatorname{Var} \bar X_i$ would fail. Such samples are used in practice, but then the variance needs a separate bound, for example from the spectral gap.
:::

::: check chk:canp-count

1. For $P_6$, check that $m \lambda^* = 5$ and that the formula of @prop:canp-activity-steps gives $r = 7$.
2. Why does the sample with $\lambda_1 = 1/m$ say $X = 1$ exactly when the sampled matching is empty?
:::
