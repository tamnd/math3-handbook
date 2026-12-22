---
title: The giant component
---

At $p = c/n$ with $c > 1$ one component holds a fixed fraction of the vertices, and all others stay small. Explore the component of a vertex $v$: its neighbors are about Poisson with mean $c$, and each of them has about Poisson($c$) new neighbors. While few vertices are found, this is a [[branching-process|branching process]]. It dies out with its [[extinction-probability|extinction probability]] $q$, and then the component is small. Otherwise it grows until it meets the rest of the graph.

## The fraction beta(c)

::: lemma lem:gnp-beta (The equation of the giant) {lean="none: branching processes are not in Mathlib"}
Let $c > 1$. The equation $1 - \beta = e^{-c\beta}$ has exactly one root $\beta = \beta(c)$ in $(0, 1)$. The number $q = 1 - \beta$ is the extinction probability of the branching process with Poisson offspring of mean $c$, and $c q < 1$.
:::

::: proof
Let $f(x) = 1 - x - e^{-cx}$. Then $f(0) = 0$, $f'(0) = c - 1 > 0$, $f(1) = -e^{-c} < 0$, and $f'' < 0$, so $f$ is concave. A concave function with $f(0) = 0$ that rises at 0 and is negative at 1 has exactly one zero in $(0, 1)$. The offspring law has the generating function $G(s) = e^{c(s - 1)}$. By @thm:extinction-probability the extinction probability is the least root of $s = G(s)$ in $[0, 1]$, and it is less than 1 since the mean $c$ exceeds 1. With $s = 1 - x$ the equation $s = G(s)$ becomes $f(x) = 0$, whose roots in $[0, 1)$ are $0$ and $\beta$. So $q = 1 - \beta$. Finally $f'(\beta) < 0$ by concavity, and $f'(\beta) = -1 + c e^{-c\beta} = -1 + cq$, so $cq < 1$.
:::


::: algorithm alg:gnp-giant-fraction (The giant fraction by fixed point iteration)
1. if $c \le 1$, return 0
2. start at $\beta_0 = 1$ and put $\beta_{j + 1} = 1 - e^{-c \beta_j}$
3. stop when two steps differ by less than $10^{-13}$, and return the last value
:::

```go file=examples/D4/gnp/gnp.go region=giant
b := 1.0
for {
    next := 1 - math.Exp(-c*b)
    if b-next < 1e-13 {
        return next
    }
    b = next
}
```

The map $h(x) = 1 - e^{-cx}$ is increasing, and $h(x) < x$ for $x > \beta$, since $f < 0$ there. So the sequence decreases to $\beta$, and since $h'(\beta) = cq < 1$ the error shrinks by about the factor $cq$ at each step. The program gives $\beta(1.5) = 0.5828$, $\beta(2) = 0.7968$ and $\beta(3) = 0.9405$.

## The exploration process

The component of a vertex $v$ can be found one vertex at a time. Every vertex is explored, active or neutral. At the start $v$ is active and all others are neutral.

1. Take an active vertex $u$, for example the one that became active first.
2. Reveal the pairs from $u$ to the neutral vertices. The neutral ends of the edges among them become active.
3. Make $u$ explored. Stop when no vertex is active.

Each step explores one vertex. Let $\xi_t$ be the number of vertices that become active at step $t$, and $A_t$ the number of active vertices after $t$ steps. Then
$$ A_0 = 1 , \qquad A_t = A_{t - 1} - 1 + \xi_t . $$ {#eq:gnp-walk}
The process stops at the first $t$ with $A_t = 0$, and this $t$ is $\lvert C(v) \rvert$, the number of vertices of the component of $v$. The pairs revealed at step $t$ were never revealed before, so given the past, $\xi_t$ has the binomial law with the current number of neutral vertices as trials and the probability $p$. Up to step $t$ the process has found $1 + \xi_1 + \dots + \xi_t$ vertices, so at step $t$ there are $n - 1 - (\xi_1 + \dots + \xi_{t-1})$ neutral vertices.

So $A_t$ is a random walk with steps $\xi_t - 1$, whose number of trials slowly falls. While few vertices are found it is close to the walk of a branching process with offspring law $\operatorname{Bin}(n, c/n)$. For $c > 1$ the walk has drift $c - 1$ at the start, and it either dies soon or climbs. It comes back to 0 only when the neutral vertices run low, after about $\beta n$ steps, as in @fig:gnp-exploration.

::: figure fig:gnp-exploration {fig=d4-gnp-exploration width=1}
(a) The exploration of a small graph after four steps: explored vertices filled, active vertices hollow, neutral vertices small. The revealed edges are solid. (b) The walk $A_t$ for $G(400, 2/400)$ with the seed 2026, restarted at a new vertex each time it hits 0. Short excursions are small components. Vertex 0 is isolated, and the next excursion has 296 steps, the size of the giant, against $\beta(2) \cdot 400 \approx 319$.
:::

## The theorem

We need the two tails of a binomial count. Both follow from Chernoff's bound.

::: lemma lem:gnp-lower-tail (The tails of a binomial law) {lean="none: Chernoff bounds for the binomial law are not in Mathlib in this form"}
Let $X$ have the binomial law with $N$ trials and the probability $r$, let $\mu = N r$ and $0 < \delta < 1$. Then
$$ \mathbb{P}\big( X \le (1 - \delta) \mu \big) \le e^{-\delta^2 \mu / 2} , \qquad \mathbb{P}(X \ge 2\mu) \le (e/4)^{\mu} . $$
:::

::: proof
Apply @thm:chernoff-bound to $-X$ and the number $-(1 - \delta)\mu$. For $s \ge 0$,
$$ \mathbb{P}\big( X \le (1 - \delta)\mu \big) \le e^{s(1 - \delta)\mu} \, \mathbb{E}[e^{-sX}] = e^{s(1 - \delta)\mu} (1 - r + r e^{-s})^N \le e^{s(1 - \delta)\mu} e^{\mu(e^{-s} - 1)} , $$
by $1 + x \le e^x$. Choose $e^{-s} = 1 - \delta$. The exponent becomes $-\mu \big( \delta + (1 - \delta) \ln(1 - \delta) \big)$. The function $g(\delta) = \delta + (1 - \delta)\ln(1 - \delta)$ has $g(0) = 0$ and $g'(\delta) = -\ln(1 - \delta) \ge \delta$, so $g(\delta) \ge \delta^2 / 2$. For the upper tail, @thm:chernoff-bound with $s = \ln 2$ and the same bound on $\mathbb{E}[e^{sX}]$ gives $\mathbb{P}(X \ge 2\mu) \le e^{-2\mu \ln 2} e^{\mu(2 - 1)} = (e/4)^\mu$.
:::

::: theorem thm:gnp-giant (The giant component) {lean="none: the giant component theorem is a long proof"}
Let $c > 1$, $p = c/n$, and let $\beta = \beta(c)$ be the root of $1 - \beta = e^{-c\beta}$ in $(0, 1)$. There is a constant $K = K(c)$ such that for every $\varepsilon > 0$, whp $G(n, p)$ has one component with between $(\beta - \varepsilon) n$ and $(\beta + \varepsilon) n$ vertices, and every other component has at most $K \ln n$ vertices.
:::

That one component is the **giant component**. The proof has three steps. Put $\delta = (c - 1)/(4c)$, $K = 16/(\delta^2 c)$, $k_- = K \ln n$ and $k_+ = n^{2/3}$.

Step 1 says that an exploration that survives for $k_-$ steps keeps growing up to $k_+$. We state it for an exploration that must also avoid a set $D$ of at most $3c k_+$ vertices. Such a run treats the vertices of $D$ as neither neutral nor active, and it stops when an edge to $D$ appears.

::: lemma lem:gnp-exploration (Explorations that survive keep growing) {lean="none: the exploration process is not modeled"}
Let $D$ be a random set of at most $3c k_+$ vertices such that, given $D$, the pairs with no end in $D$ are still independent edges with probability $p$, and let $v \notin D$. Run the exploration from $v$ in $G(n, p)$, avoiding $D$. For $n$ large and each $t$ with $k_- \le t \le k_+$, the probability that the run lasts $t$ steps and has fewer than $(c - 1)t/2$ active vertices after them is at most $n^{-4}$.
:::

::: proof
On this event $\xi_1 + \dots + \xi_t = A_t - 1 + t < (c + 1)t/2$, so fewer than $c k_+$ vertices are found. So at each step the number of neutral vertices is at least $n' = n - \lceil 5c k_+ \rceil$. At step $i$ let $\eta_i$ count the edges from the explored vertex to the first $n'$ neutral vertices in a fixed order, with fresh independent coins in place of missing vertices. The $\eta_i$ use disjoint sets of pairs, so they are independent with the law $\operatorname{Bin}(n', p)$, and on the event $\xi_i \ge \eta_i$ for $i \le t$. So the probability is at most $\mathbb{P}(X < (c + 1)t/2)$, where $X = \eta_1 + \dots + \eta_t$ is binomial with mean $\mu = t n' c / n = ct(1 - o(1))$. Since $(1 - \delta) c = (3c + 1)/4 > (c + 1)/2$, for large $n$ we have $(c + 1)t/2 \le (1 - \delta)\mu$, and @lem:gnp-lower-tail gives the bound $e^{-\delta^2 \mu / 2} \le e^{-\delta^2 c t / 4} \le n^{-\delta^2 c K / 4} = n^{-4}$.
:::

::: proof
Proof of @thm:gnp-giant.

Step 1, no middle sizes. Apply @lem:gnp-exploration with $D$ empty to all $n$ vertices and all $t$ with $k_- \le t \le k_+$. With probability at least $1 - n^{-2}$, every exploration that lasts $t$ steps in this range has at least $(c - 1)t/2 > 0$ active vertices after them. A component with $s$ vertices, $k_- \le s \le k_+$, would give an exploration with $A_s = 0$. So whp every component has fewer than $k_-$ or more than $k_+$ vertices, and every exploration that lasts $k_+$ steps has at least $(c - 1)k_+/2$ active vertices at that time.

Step 2, the small part. Let $S$ be the number of vertices $v$ with $\lvert C(v) \rvert < k_-$. We show $\mathbb{P}(\lvert C(v) \rvert < k_-) \to q = 1 - \beta$. While fewer than $k_-$ vertices are found, each $\xi_t$ lies between laws $\operatorname{Bin}(n - k_-, p)$ and $\operatorname{Bin}(n, p)$, coupled as in the proof of @lem:gnp-exploration. So $\lvert C(v) \rvert$ lies between the total sizes $T'$ and $T''$ of branching processes with these offspring laws, as long as they stay below $k_-$:
$$ \mathbb{P}(T'' < k_-) \le \mathbb{P}(\lvert C(v) \rvert < k_-) \le \mathbb{P}(T' < k_-) \le \mathbb{P}(T' < \infty) . $$
The right side is the extinction probability of $\operatorname{Bin}(n - k_-, c/n)$, which tends to $q$. Indeed the generating functions $(1 - c(1 - s)/n)^{n - k_-}$ tend to $e^{-c(1 - s)}$ uniformly on $[0, 1]$, and the root $q$ of the limit is simple, since the slope $cq$ there is less than 1. In the same way $\mathbb{P}(T'' < \infty) \to q$. Finally, $T'' = t$ needs $t$ independent $\operatorname{Bin}(n, p)$ variables with sum $t - 1$. By @lem:gnp-lower-tail with $1 - \delta' = 1/c$, this has probability at most $e^{-\delta'^2 c t/2}$, so $\mathbb{P}(k_- \le T'' < \infty) \to 0$. Hence $\mathbb{E} S = (q + o(1)) n$.

For the variance, write $\mathbb{E}[S^2]$ as the sum over pairs $(v, w)$ of $\mathbb{P}(\lvert C(v) \rvert < k_-, \lvert C(w) \rvert < k_-)$. The pairs with $w \in C(v)$ give at most $n k_-$. If $C(v)$ is a set $J$ of $j < k_-$ vertices with $w \notin J$, then only pairs that meet $J$ have been revealed, and the graph on $[n] \setminus J$ is $G(n - j, p)$. The bounds above hold for it with $\operatorname{Bin}(n - 2k_-, p)$ in place of $\operatorname{Bin}(n - k_-, p)$, whose extinction probability also tends to $q$, so $\mathbb{P}(\lvert C(w) \rvert < k_- \mid C(v) = J) = q + o(1)$ uniformly in $J$. So $\mathbb{E}[S^2] \le n k_- + (q + o(1))^2 n^2$, and $\operatorname{Var} S = o(n^2)$. By Chebyshev's inequality, $S = (q + o(1)) n$ whp.

Step 3, one giant. Let $v, w$ be two vertices. Run the exploration from $v$ for $k_+$ steps, and let $D_v$ be the found vertices and $A_v$ the active ones. The run reveals only pairs with an explored end, which lies in $D_v$. The number of found vertices other than $v$ is at most a binomial count with $n k_+$ trials and mean $c k_+$. By @lem:gnp-lower-tail $\lvert D_v \rvert \le 3c k_+$ except on an event of probability at most $(e/4)^{c k_+}$. Then run the exploration from $w$ for $k_+$ steps, avoiding $D_v$. Suppose $C(v)$ and $C(w)$ both have more than $k_+$ vertices and are different. Then the second run never meets $D_v$, and both runs last $k_+$ steps. By step 1 and @lem:gnp-exploration, except on an event of probability at most $2n^{-4} + (e/4)^{c k_+}$, each ends with at least $(c - 1)k_+/2$ active vertices. The pairs between $A_v$ and $A_w$ have not been revealed, since neither end is explored. None of them is an edge, which has probability at most
$$ (1 - p)^{(c - 1)^2 k_+^2 / 4} \le \exp\Big( -\frac{c (c - 1)^2}{4} \, n^{1/3} \Big) . $$
A union over the $n^2$ pairs $(v, w)$ shows that whp all vertices in components with more than $k_+$ vertices lie in one component.

Together, whp the vertices outside components with fewer than $k_-$ vertices form one component with $n - S = (\beta + o(1)) n$ vertices, and every other component has fewer than $k_- = K \ln n$ vertices.
:::

@fig:gnp-giant compares @thm:gnp-giant with samples.

::: figure fig:gnp-giant {fig=d4-gnp-giant width=1}
The fraction of the vertices in the largest component of $G(n, c/n)$ against $c$, for $n = 1000$ and $n = 10\,000$, from one sample at each $c$ with the seed 2026, and the curve $\beta(c)$ in ink. Below $c = 1$ the fraction is near 0, and above it the samples follow $\beta(c)$, closer for the larger $n$.
:::

Another proof of step 3 uses sprinkling: take $G(n, p)$ as the union of $G(n, p_1)$ and an independent $G(n, p_2)$ with $p_2$ small. The few extra edges of $G(n, p_2)$ join any two large components of $G(n, p_1)$. @exr:gnp-sprinkling works this out.

::: remark rem:gnp-critical (Near c = 1)
At $c = 1$ neither theorem applies. There the largest component has order $n^{2/3}$ vertices. Erdős and Rényi called the change at $c = 1$ the double jump, since the largest component grows from order $\ln n$ through $n^{2/3}$ to order $n$ [@erdosrenyi1960]. D18 Random Graphs treats the window $p = (1 + \lambda n^{-1/3})/n$.
:::

::: check chk:gnp-giant
1. Run three steps of @alg:gnp-giant-fraction for $c = 2$ from $\beta_0 = 1$.
2. Why does @lem:gnp-beta need $c > 1$? What are the roots of $1 - \beta = e^{-c\beta}$ in $[0, 1]$ for $c = 1/2$?
3. In $G(10^6, 3/10^6)$, about how many vertices lie outside the giant component, and how many of them are isolated?
:::
