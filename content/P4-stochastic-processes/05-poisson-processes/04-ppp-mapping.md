---
title: Restriction, superposition, mapping and thinning
---

P3 merged two Poisson processes on the line and split one by coins of a fixed bias. Both operations work on every Polish space, and a third one moves the points by a map.

::: proposition prop:ppp-restriction (Restriction and superposition)
1. Let $N$ be a Poisson point process with the intensity $\Lambda$, and let $B_1, B_2, \ldots$ be disjoint Borel sets. The restrictions $N(\cdot \cap B_1), N(\cdot \cap B_2), \ldots$ are independent Poisson point processes with the intensities $\Lambda(\cdot \cap B_j)$.
2. Let $N_1, N_2, \ldots$ be independent Poisson point processes on $S$ with the intensities $\Lambda_1, \Lambda_2, \ldots$, and let $\Lambda = \sum_j \Lambda_j$ be σ-finite. Then $\sum_j N_j$ is a Poisson point process with the intensity $\Lambda$.
:::

::: proof
1. Each restriction satisfies @def:ppp-poisson. For the independence it is enough to take finitely many restrictions and finitely many counts of each, since these counts give π-systems that generate the σ-algebras (@thm:indep-pi-system). The sets used inside $B_j$ cut $B_j$ into finitely many disjoint pieces. The counts of the pieces, for all $j$ together, are independent. So the groups of counts for the different $j$ are independent by @thm:indep-grouping.

2. Let $N = \sum_j N_j$. By @lem:ppp-poisson-sum, $N(A) \sim \operatorname{Poisson}(\Lambda(A))$. For disjoint $A_1, \ldots, A_k$ all the variables $N_j(A_i)$ are independent, so the sums over $j$ are independent. If $S_n$ increases to $S$ with $\Lambda(S_n) < \infty$, then $N(S_n) < \infty$ almost surely, and as in Step 2 of @thm:ppp-existence the points of all $N_j$ form one list. So $N$ is a point process.
:::

Part 2 extends @prop:mkv-superposition to countably many processes on any Polish space.

## Mapping

Let $f \colon S \to S'$ be a measurable map to another Polish space. Move each point $X_i$ to $f(X_i)$. The count of the new points in $A$ is the count of the old points in $f^{-1}(A)$.

::: theorem thm:ppp-mapping (Mapping theorem)
Let $N$ be a Poisson point process on $S$ with the points $X_i$ and the intensity $\Lambda$, and let $f \colon S \to S'$ be Borel measurable. Suppose that the image measure $\Lambda' = \Lambda \circ f^{-1}$ is σ-finite. Then the points $f(X_i)$ form a Poisson point process on $S'$ with the intensity $\Lambda'$. If $\Lambda'(\{y\}) = 0$ for each $y \in S'$, then almost surely the points $f(X_i)$ are distinct.
:::

::: proof
The count is $N'(A) = \sum_{i \le \kappa} \mathbf{1}_A(f(X_i)) = N(f^{-1}(A))$, with the law $\operatorname{Poisson}(\Lambda(f^{-1}(A))) = \operatorname{Poisson}(\Lambda'(A))$. If $A_1, \ldots, A_k$ are disjoint, so are $f^{-1}(A_1), \ldots, f^{-1}(A_k)$, and the counts are independent. Since $\Lambda'$ is σ-finite, there are $S_n' \uparrow S'$ with $\Lambda'(S_n') < \infty$, so $N'(S_n') < \infty$ almost surely. This proves the first claim, and the second is part 3 of @thm:ppp-existence.
:::

This is the **mapping theorem**. Both conditions matter. The projection $(x, y) \mapsto x$ sends the homogeneous process on the plane to a set with infinitely many points in each interval, and $\Lambda'$ is infinite on each interval. If $f$ is constant on a set of positive mass, $\Lambda'$ has an atom, and several points can land at one place. The counts with multiplicity are still Poisson. The set of the places, with each place counted once, is then not a Poisson process, because its count at the atom is at most $1$.

::: example ex:ppp-distances (Distances from the origin)
Let $N$ be homogeneous of rate $\lambda$ on $\mathbb{R}^2$, and let $f(x) = \lvert x \rvert$. Then $\Lambda'([0, r])$ is $\lambda$ times the area of a disc, so
$$ \Lambda'([0, r]) = \lambda \pi r^2 = \int_0^r 2 \pi \lambda s \, ds . $$
The distances form a Poisson process on $[0, \infty)$ whose density $2 \pi \lambda r$ grows with $r$ (@fig:ppp-mapping). Map once more by $r \mapsto \lambda \pi r^2$. The new intensity gives $[0, t]$ the mass $t$, so it is Lebesgue measure. So the areas $\lambda \pi R_1^2 < \lambda \pi R_2^2 < \cdots$ for the ordered distances $R_k$ are the arrival times of a Poisson process of rate $1$. In particular $\lambda \pi R_1^2 \sim \operatorname{Exp}(1)$, as in @ex:ppp-nearest, and $\lambda \pi R_k^2$ has the law $\operatorname{Gamma}(k, 1)$.
:::

::: figure fig:ppp-mapping {fig=p4-ppp-mapping width=1.0 panels=2}
The map $x \mapsto \lvert x \rvert$ on one simulated process of rate $40$ in the unit disc, from numpy seed $2$. (a) The points, with circles of the radii $0.25$, $0.5$, $0.75$ and $1$. (b) The distances as ticks, with the counts in the four rings as bars and their means $40 \pi (r_2^2 - r_1^2)$ as dots.
:::

## Thinning

Keep each point with a probability that depends on its place. A telescope, for example, sees a star with a probability that falls towards the edge of the field.

::: proposition prop:ppp-thinning (Thinning by place)
Let $N$ be a Poisson point process with the points $X_i$ and the intensity $\Lambda$, and let $p \colon S \to [0, 1]$ be measurable. Given the points, toss independent coins, and keep $X_i$ with the probability $p(X_i)$. The kept points and the other points form two independent Poisson point processes, with the intensities
$$ \Lambda_1(A) = \int_A p \, d\Lambda , \qquad \Lambda_0(A) = \int_A (1 - p) \, d\Lambda . $$
:::

::: proof
Let $\varepsilon_i \in \{0, 1\}$ be the coin of $X_i$. Consider the point process $\hat{N}$ on $S \times \{0, 1\}$ with the points $(X_i, \varepsilon_i)$, and let $g \colon S \times \{0, 1\} \to [0, \infty)$ be measurable. Given the points $X_1, \ldots, X_\kappa$, the coins are independent, so
$$ \mathbb{E}\Big[\exp\Big(-\int g \, d\hat{N}\Big) \Bigm| \kappa, X_1, X_2, \ldots\Big] = \prod_{i=1}^{\kappa} \big(p(X_i) e^{-g(X_i, 1)} + (1 - p(X_i)) e^{-g(X_i, 0)}\big) = \exp\Big(-\int F \, dN\Big) , $$
with $e^{-F(x)} = p(x) e^{-g(x, 1)} + (1 - p(x)) e^{-g(x, 0)}$. If $\kappa = \infty$, this is the limit of the finite products, by dominated convergence. Take expectations and use @eq:ppp-laplace:
$$ L_{\hat{N}}(g) = \exp\Big(-\int (1 - e^{-F}) \, d\Lambda\Big) = \exp\Big(-\int (1 - e^{-g(x, 1)}) \, p(x) \, \Lambda(dx) - \int (1 - e^{-g(x, 0)}) (1 - p(x)) \, \Lambda(dx)\Big) . $$
A function $g$ with values in $[0, \infty]$ is the limit of $\min(g, n)$, and both sides converge. The right side is @eq:ppp-laplace for the measure on $S \times \{0, 1\}$ that is $\Lambda_1$ on $S \times \{1\}$ and $\Lambda_0$ on $S \times \{0\}$. So $\hat{N}$ is a Poisson point process with this intensity, by @prop:ppp-laplace. The two parts of $S \times \{0, 1\}$ are disjoint, and part 1 of @prop:ppp-restriction gives the claim.
:::

For a constant $p$ on the line, this is @thm:mkv-thinning. The independence is a surprise when we think of a fixed number of points: if more are kept, fewer are thrown away. A Poisson total removes this effect.

Thinning also gives a sampler for a rate that is not constant. If $\lambda(x) \le c$ on $[a, b]$, sample a process of rate $c$ and keep $x$ with the probability $\lambda(x)/c$.

::: algorithm alg:ppp-thin (Thinning, and sampling with a varying rate)
```go file=examples/P4/pointproc/pointproc.go region=thin
// Thin splits a list of points by independent coins: the point x goes to
// kept with the probability p(x), and to rest otherwise.
func Thin[P any](rng *rand.Rand, pts []P, p func(P) float64) (kept, rest []P) {
    for _, x := range pts {
        if rng.Float64() < p(x) {
            kept = append(kept, x)
        } else {
            rest = append(rest, x)
        }
    }
    return kept, rest
}

// SampleRate returns the points in [a, b] of a Poisson process with the rate
// function rate, which must be at most top: thin a process of rate top.
func SampleRate(rng *rand.Rand, a, b, top float64, rate func(float64) float64) []float64 {
    all := Sample(rng, top*(b-a), func(r *rand.Rand) float64 {
        return a + (b-a)*r.Float64()
    })
    t, _ := Thin(rng, all, func(x float64) float64 { return rate(x) / top })
    slices.Sort(t)
    return t
}

```
:::

The Go test thins the process of rate $50$ on the unit square with $p(x, y) = x$, in $10^5$ runs with seed $2$. Both intensities have the total mass $50 \int_0^1 x \, dx = 25$. The kept points have the mean count $25.004$ and the variance $24.93$, the others $25.011$ and $24.85$. The covariance of the two counts is $-0.110$. In a run of this size its standard error is $25 / \sqrt{10^5} \approx 0.08$. @fig:ppp-thinning shows one run.

::: figure fig:ppp-thinning {fig=p4-ppp-thinning width=1.0 panels=2}
Thinning a simulated Poisson process of rate $200$ on the unit square with $p(x, y) = x$, from numpy seed $3$. (a) The kept points as filled dots and the others as open circles. (b) The number of kept points in ten vertical strips, with the means $20x$ at the middle $x$ of each strip.
:::

::: check chk:ppp-mapping
1. Stars form a homogeneous Poisson process of rate $\lambda$ in $\mathbb{R}^3$. Find the density of the intensity of their distances from the origin.
2. Let $N$ be homogeneous of rate $1$ on $[0, \infty)$, and keep the point $x$ with the probability $e^{-x}$. What is the law of the total number of kept points?
3. The points of a homogeneous process on $\mathbb{R}$ are rounded down to integers. Is the result a Poisson point process on $\mathbb{R}$? Are its points distinct?
:::
