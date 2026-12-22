---
title: Poisson point processes
---

The opening suggests two properties: a Poisson count in each region, and independent counts in disjoint regions. We take them as the definition. The law $\operatorname{Poisson}(0)$ is the point mass at $0$, and $\operatorname{Poisson}(\infty)$ is the point mass at $\infty$.

::: definition def:ppp-poisson (Poisson point process)
Let $\Lambda$ be a σ-finite measure on the Borel sets of a Polish space $S$. A point process $N$ on $S$ is a **Poisson point process** with the intensity $\Lambda$ if

1. $N(A) \sim \operatorname{Poisson}(\Lambda(A))$ for each $A \in \mathcal{B}(S)$;
2. $N(A_1), \ldots, N(A_k)$ are independent for all disjoint $A_1, \ldots, A_k \in \mathcal{B}(S)$.
:::

The mean of $\operatorname{Poisson}(m)$ is $m$, so $\Lambda$ is the intensity measure of $N$. On $\mathbb{R}^d$ the process with $\Lambda = \lambda \cdot \text{Lebesgue measure}$ is the homogeneous Poisson process of rate $\lambda$.

::: lemma lem:ppp-poisson-sum (Sums of independent Poisson variables)
Let $Z_1, Z_2, \ldots$ be independent with $Z_j \sim \operatorname{Poisson}(m_j)$, $m_j \in [0, \infty]$. Then $\sum_j Z_j \sim \operatorname{Poisson}\big(\sum_j m_j\big)$.
:::

::: proof
If some $m_j = \infty$, both sides are infinite. So let all $m_j$ be finite, and put $T_n = Z_1 + \cdots + Z_n$ and $M_n = m_1 + \cdots + m_n$. By @prop:chf-sum and @prop:chf-table, $T_n$ has the characteristic function $\prod_{j \le n} \exp(m_j(e^{it} - 1)) = \exp(M_n(e^{it} - 1))$. This is the one of $\operatorname{Poisson}(M_n)$, so $T_n \sim \operatorname{Poisson}(M_n)$ by @thm:chf-uniqueness. The events $\{T_n \le k\}$ decrease to $\{\sum_j Z_j \le k\}$, so
$$ \mathbb{P}\Big(\sum_j Z_j \le k\Big) = \lim_{n \to \infty} \sum_{i=0}^{k} e^{-M_n} \frac{M_n^i}{i!} . $$
Let $M = \lim M_n$. If $M < \infty$, the limit is the sum with $M$ in place of $M_n$. If $M = \infty$, it is $0$ for each $k$, so $\sum_j Z_j = \infty$ almost surely.
:::

## Existence and uniqueness

::: theorem thm:ppp-existence (Existence of Poisson point processes)
Let $\Lambda$ be a σ-finite measure on the Borel sets of a nonempty Polish space $S$.

1. There is a Poisson point process with the intensity $\Lambda$.
2. All Poisson point processes with the intensity $\Lambda$ have the same law.
3. If $\Lambda(\{x\}) = 0$ for each $x \in S$, then almost surely no two points of the process coincide.
:::

::: proof
*Step 1: one piece of finite mass.* Let $B$ be a Borel set with $0 < \Lambda(B) < \infty$, and let $\mu = \Lambda(\cdot \cap B) / \Lambda(B)$. Let $\kappa \sim \operatorname{Poisson}(\Lambda(B))$, and let $X_1, X_2, \ldots$ have the law $\mu$, all independent. They exist by part 1 of @cor:kext-existence. Let $N_B(A)$ count the $i \le \kappa$ with $X_i \in A$. Let $A_1, \ldots, A_k$ be disjoint with the union $B$, and let $n = n_1 + \cdots + n_k$. By @eq:ppp-multinomial,
$$ \mathbb{P}(N_B(A_1) = n_1, \ldots, N_B(A_k) = n_k) = e^{-\Lambda(B)} \frac{\Lambda(B)^n}{n!} \cdot \frac{n!}{n_1! \cdots n_k!} \prod_{j=1}^{k} \Big(\frac{\Lambda(A_j)}{\Lambda(B)}\Big)^{n_j} = \prod_{j=1}^{k} e^{-\Lambda(A_j)} \frac{\Lambda(A_j)^{n_j}}{n_j!} . $$ {#eq:ppp-split}
The factors $\Lambda(B)^n$ and $n!$ cancel, and $\Lambda(B) = \sum_j \Lambda(A_j)$. So the counts $N_B(A_j)$ are independent with the laws $\operatorname{Poisson}(\Lambda(A_j))$. A list of disjoint sets that do not fill $B$ becomes one that does when we add the rest of $B$. Hence $N_B$ is a Poisson point process with the intensity $\Lambda(\cdot \cap B)$.

*Step 2: all pieces together.* Since $\Lambda$ is σ-finite, $S$ is the union of disjoint Borel sets $B_1, B_2, \ldots$ of finite mass. For each $j$ with $\Lambda(B_j) > 0$ make $N_{B_j}$ as in Step 1, with all the variables for all $j$ independent. This is again @cor:kext-existence, for a countable index set. If $\Lambda(B_j) = 0$, let $N_{B_j} = 0$. Put $N = \sum_j N_{B_j}$. Its points are the points of all the pieces. The pairs of a piece $j$ and a number $i$ up to the count of the piece are countable, so we can list the points in one sequence. Also $N(B_1 \cup \cdots \cup B_n) < \infty$ almost surely. So $N$ is a point process.

By @lem:ppp-poisson-sum, $N(A) = \sum_j N_{B_j}(A)$ has the law $\operatorname{Poisson}(\sum_j \Lambda(A \cap B_j)) = \operatorname{Poisson}(\Lambda(A))$. For disjoint $A_1, \ldots, A_k$, all the variables $N_{B_j}(A_i)$ are independent: over $j$ by construction, and over $i$ by Step 1. So the sums over $j$, for $i = 1, \ldots, k$, are independent by @thm:indep-grouping. This proves part 1.

*Step 3: uniqueness.* The definition gives the joint law of the counts of disjoint sets. So part 2 follows from @prop:ppp-law.

*Step 4: distinct points.* Let $\Lambda(C) < \infty$ and $\varepsilon > 0$. For each $x$, the balls $D(x, r)$ satisfy $\Lambda(C \cap D(x, r)) \to \Lambda(C \cap \{x\}) = 0$ as $r \to 0$. So each $x$ has a ball of mass less than $\varepsilon$ in $C$. The space is separable, so countably many of these balls cover $S$. Cut them into disjoint Borel sets $D_1, D_2, \ldots$, and let $m_j = \Lambda(C \cap D_j) < \varepsilon$. If two points of $N$ in $C$ coincide, some $C \cap D_j$ holds at least two points. For $Z \sim \operatorname{Poisson}(m)$, $\mathbb{P}(Z \ge 2) = 1 - e^{-m}(1 + m) \le 1 - (1 - m)(1 + m) = m^2$. Hence the probability of a coincidence in $C$ is at most
$$ \sum_j m_j^2 \le \varepsilon \sum_j m_j = \varepsilon \, \Lambda(C) . $$
Let $\varepsilon \to 0$, and then let $C$ run through $B_1 \cup \cdots \cup B_n$ for $n = 1, 2, \ldots$.
:::

The proof is also an algorithm. For a piece of finite mass, draw the number of points from the Poisson law and then the points from the normalized intensity.

::: algorithm alg:ppp-sample (Sampling a Poisson point process of finite mass)
```go file=examples/P4/pointproc/pointproc.go region=sample
// PoissonNumber draws from the Poisson law of mean m. It inverts the
// distribution function for means up to 500 and adds independent draws for
// larger means, by superposition.
func PoissonNumber(rng *rand.Rand, m float64) int {
    n := 0
    for ; m > 500; m -= 500 {
        n += PoissonNumber(rng, 500)
    }
    u := rng.Float64()
    k, p := 0, math.Exp(-m)
    for cdf := p; u > cdf && p > 0; cdf += p {
        k++
        p *= m / float64(k)
    }
    return n + k
}

// Sample returns the points of a Poisson point process with an intensity
// measure of finite total mass m: a Poisson number of independent points,
// each drawn from the normalized intensity.
func Sample[P any](rng *rand.Rand, m float64, draw func(*rand.Rand) P) []P {
    pts := make([]P, PoissonNumber(rng, m))
    for i := range pts {
        pts[i] = draw(rng)
    }
    return pts
}

```
:::

::: figure fig:ppp-plane {fig=p4-ppp-plane width=1.0 panels=2}
One simulated Poisson process on the unit square with the rate $50$, from numpy seed $5$. (a) The points. (b) The counts in the $25$ cells of a grid, which are independent with the law $\operatorname{Poisson}(2)$.
:::

::: example ex:ppp-nearest (The nearest hit)
Model the hits on London as a homogeneous Poisson process in the plane with the rate $\lambda = 537/144 = 3.729$ for each square kilometre. Fix a house, and let $R$ be the distance from it to the nearest hit. The event $R > r$ says that a disc of area $\pi r^2$ holds no point, so
$$ \mathbb{P}(R > r) = e^{-\lambda \pi r^2} . $$
For $r = 0.5$ km this is $e^{-2.929} = 0.0535$. The mean distance is $\int_0^\infty e^{-\lambda \pi r^2} \, dr = 1/(2 \sqrt{\lambda}) = 0.259$ km. No list of squares is needed here, since the model gives the count in every region.
:::

## Given the number of points

::: proposition prop:ppp-conditional (The points given their number)
Let $N$ be a Poisson point process with the intensity $\Lambda$, let $0 < \Lambda(B) < \infty$ and $n \ge 1$. Given $N(B) = n$, the restriction $A \mapsto N(A \cap B)$ has the law of the process of $n$ independent points with the law $\Lambda(\cdot \cap B) / \Lambda(B)$.
:::

::: proof
Let $A_1, \ldots, A_k$ be disjoint sets with the union $B$, and let $n_1 + \cdots + n_k = n$. The counts are independent and Poisson, and $\{N(A_j) = n_j \text{ for all } j\} \subseteq \{N(B) = n\}$. So
$$ \mathbb{P}(N(A_1) = n_1, \ldots, N(A_k) = n_k \mid N(B) = n) = \frac{\prod_j e^{-\Lambda(A_j)} \Lambda(A_j)^{n_j} / n_j!}{e^{-\Lambda(B)} \Lambda(B)^n / n!} = \frac{n!}{n_1! \cdots n_k!} \prod_{j=1}^{k} \Big(\frac{\Lambda(A_j)}{\Lambda(B)}\Big)^{n_j} . $$
These are the probabilities @eq:ppp-multinomial for $\mu = \Lambda(\cdot \cap B)/\Lambda(B)$. Any disjoint sets become such a list when we intersect them with $B$ and add the rest of $B$. So the claim follows from @prop:ppp-law, used under the probability $\mathbb{P}(\cdot \mid N(B) = n)$.
:::

So the only thing that a Poisson process adds to independent points is the random total. On $S = [0, \infty)$ with $B = [0, t]$ and $\Lambda = \lambda \, dx$, this is @prop:mkv-order-statistics.

::: example ex:ppp-line (The Poisson process on the line)
Let $N$ be a homogeneous Poisson process of rate $\lambda$ on $[0, \infty)$, and let $N_t = N([0, t])$. The path $t \mapsto N_t$ is increasing, continuous from the right and finite, with $N_0 = 0$ almost surely. Its jumps have size $1$ almost surely, by part 3 of @thm:ppp-existence. The increments $N_t - N_s = N((s, t])$ are independent for disjoint intervals, with the laws $\operatorname{Poisson}(\lambda(t - s))$. So $(N_t)$ is a Poisson process in the sense of @def:mkv-poisson-process, after a change on a null set.

Conversely, let $(N_t)$ be a Poisson process of rate $\lambda$ as in P3, and let $T_1 < T_2 < \cdots$ be its jump times. Since $\{T_n \le t\} = \{N_t \ge n\}$, the law of $(N_t)$ fixes the law of $(T_n)$, and hence the law of the point process with the points $T_n$. The laws of $(N_t)$ are the same as in the first part. So the jump times form a homogeneous Poisson process, and $\#\{n : T_n \in A\} \sim \operatorname{Poisson}(\lambda \cdot \text{length of } A)$ for each Borel set $A$, and not only for intervals.
:::

## The Laplace functional

The next formula turns statements about Poisson processes into short computations.

::: proposition prop:ppp-laplace (Laplace functional of a Poisson process)
A point process $N$ is a Poisson point process with the σ-finite intensity $\Lambda$ if and only if, for each measurable $f \colon S \to [0, \infty]$,
$$ \mathbb{E}\Big[\exp\Big(-\int f \, dN\Big)\Big] = \exp\Big(-\int (1 - e^{-f}) \, d\Lambda\Big) . $$ {#eq:ppp-laplace}
:::

::: proof
For $Z \sim \operatorname{Poisson}(m)$ and $a > 0$, $\mathbb{E}[e^{-aZ}] = \sum_k e^{-m} (m e^{-a})^k / k! = \exp(-m(1 - e^{-a}))$. This holds for $m = \infty$ too, with both sides $0$. Let $N$ be Poisson, and let $f = \sum_j a_j \mathbf{1}_{A_j}$ be simple with disjoint $A_j$ and $a_j \in (0, \infty)$. The counts $N(A_j)$ are independent, so
$$ \mathbb{E}\Big[\exp\Big(-\sum_j a_j N(A_j)\Big)\Big] = \prod_j \exp(-\Lambda(A_j)(1 - e^{-a_j})) = \exp\Big(-\int (1 - e^{-f}) \, d\Lambda\Big) . $$
For a general $f$ take simple $f_n \uparrow f$. Then $\int f_n \, dN \uparrow \int f \, dN$ and $\int (1 - e^{-f_n}) \, d\Lambda \uparrow \int (1 - e^{-f}) \, d\Lambda$ by monotone convergence. The left sides converge by dominated convergence, since the integrands are at most $1$. This proves @eq:ppp-laplace.

Conversely, let $N$ satisfy @eq:ppp-laplace. A Poisson point process with the intensity $\Lambda$ exists and has the same Laplace functional. So $N$ has its law, by @prop:ppp-law.
:::

::: check chk:ppp-poisson
1. Let $N$ be a homogeneous Poisson process of rate $2$ on $\mathbb{R}^2$. Find the probability that the unit disc is empty and the square $[2, 3]^2$ holds exactly one point.
2. Given that the unit square holds three points of this process, what is the probability that all three lie in $[0, \frac12] \times [0, 1]$?
3. Let $\Lambda = 3 \delta_0$ on $\mathbb{R}$. Describe the Poisson point process with the intensity $\Lambda$. Which part of @thm:ppp-existence fails?
:::
