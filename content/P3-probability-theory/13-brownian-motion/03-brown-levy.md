---
title: Lévy's construction
---

Start with one normal variable $Z$ and put $B(0) = 0$ and $B(1) = Z$. Join the two points by a line. Now put a point at $t = \frac12$: the mean of the two ends plus a normal correction. Then do the same at $\frac14$ and $\frac34$, and so on, with corrections that shrink by the factor $\sqrt{2}$ at each level. @fig:brown-levy runs six levels from numpy seed $3$.

::: figure fig:brown-levy {fig=p3-brown-levy width=1.0 panels=6 cols=3}
Lévy's construction from numpy seed $3$. Panel $n$ draws the polygon of level $n$ in colour, over the polygon of level $n - 1$ in dashed grey from panel $1$ on. Each level keeps the old points and adds a point at each midpoint: the mean of its two neighbours plus an independent normal correction of variance $2^{-(n+1)}$.
:::

The rule at the midpoint comes from a covariance computation. If $B$ is a Brownian motion, then
$$ \operatorname{Cov}\big(B_{1/2} - \tfrac12 B_1, B_1\big) = \tfrac12 - \tfrac12 = 0 , \qquad \operatorname{Var}\big(B_{1/2} - \tfrac12 B_1\big) = \tfrac12 - \tfrac12 + \tfrac14 = \tfrac14 . $$
So $B_{1/2} = \frac12 B_1 + Y$ with $Y \sim N(0, \frac14)$ independent of $B_1$. Lévy turned this around: draw $B_1$, then $Y$, and so on at every midpoint [@levy1948].

## Schauder functions

Let $D_n = \{k 2^{-n} : 0 \le k \le 2^n\}$ be the dyadic points of level $n$ in $[0, 1]$.

::: definition def:brown-schauder (Schauder functions)
The **Schauder functions** on $[0, 1]$ are $s_0(t) = t$ and, for $n \ge 1$ and odd $k$ with $1 \le k < 2^n$, the tents $s_{n,k}$. The tent $s_{n,k}$ is $0$ outside $\big[(k-1) 2^{-n}, (k+1) 2^{-n}\big]$, is linear on each half of that interval, and has the value $2^{-(n+1)/2}$ at its centre $k 2^{-n}$.
:::

::: lean def:brown-schauder
:::

@fig:brown-schauder draws the first three levels. The tents of level $n$ have disjoint interiors, and each has its peak at a point of $D_n \setminus D_{n-1}$.

::: figure fig:brown-schauder {fig=p3-brown-schauder width=1.0 panels=3}
The Schauder functions of the first levels. (a) $s_0(t) = t$ and the tent $s_{1,1}$ of height $2^{-1}$. (b) The tents $s_{2,1}$ and $s_{2,3}$ of height $2^{-3/2}$. (c) The four tents of level $3$, of height $2^{-2}$.
:::

Let $Z_0$ and $Z_{n,k}$ be independent $N(0, 1)$ variables, and put
$$ F_0(t) = Z_0 \, s_0(t) , \qquad F_n(t) = \sum_{k \text{ odd}} Z_{n,k} \, s_{n,k}(t) \quad (n \ge 1) . $$ {#eq:brown-levy-series}
The partial sum $P_N = F_0 + \cdots + F_N$ is the polygon of level $N$ in @fig:brown-levy. Indeed $F_n$ vanishes on $D_{n-1}$ and is linear between the points of $D_n$. At $d = k 2^{-n}$ with $k$ odd it adds $2^{-(n+1)/2} Z_{n,k}$ to the mean of the two neighbours. Each $P_N$ is a sum of independent Gaussian terms, so $\operatorname{Cov}\big(P_N(s), P_N(t)\big) = \sum_e e(s) \, e(t)$ over the Schauder functions $e$ up to level $N$. The program of @fig:brown-schauder checks that this sum up to level $14$ is within $10^{-3}$ of $\min(s, t)$ at two pairs of times.

::: algorithm alg:brown-levy (Lévy's construction on a dyadic grid) {lean="none: checked by the Go tests"}
```go file=examples/P3/brownian/brownian.go region=levy
// LevyPath runs Lévy's construction on [0, 1] up to the given level. The
// result holds B(k 2^-level) for k = 0, ..., 2^level. Level 0 sets B(0) = 0
// and B(1) = Z. Passing from level n to n + 1 puts at each new midpoint the
// mean of the two neighbours plus an independent N(0, 2^-(n+2)) correction.
func LevyPath(rng *rand.Rand, level int) []float64 {
    m := 1 << level
    b := make([]float64, m+1)
    b[m] = rng.NormFloat64()
    for n, gap := 0, m; n < level; n, gap = n+1, gap/2 {
        sd := math.Sqrt(math.Ldexp(1, -(n + 2)))
        for l := 0; l < m; l += gap {
            mid := l + gap/2
            b[mid] = (b[l]+b[l+gap])/2 + sd*rng.NormFloat64()
        }
    }
    return b
}

```
:::

The algorithm needs $2^L$ normal draws and $O(2^L)$ steps for the grid of level $L$. Each new level refines the path that the last level drew, and the old values stay.

## Convergence of the series

::: proposition prop:brown-gaussian-tail (Gaussian tail bound)
Let $Z \sim N(0, 1)$ and $\varphi(x) = e^{-x^2/2} / \sqrt{2\pi}$. For $x > 0$,
$$ \mathbb{P}(Z \ge x) \le \frac{\varphi(x)}{x} . $$
:::

::: proof
For $u \ge x$ we have $u/x \ge 1$, so $\mathbb{P}(Z \ge x) = \int_x^\infty \varphi(u) \, du \le \int_x^\infty \frac{u}{x} \varphi(u) \, du = \frac{\varphi(x)}{x}$.
:::

::: lean prop:brown-gaussian-tail
:::

::: theorem thm:brown-levy-construction (Lévy's construction)
Almost surely, the series $\sum_{n \ge 0} F_n(t)$ of @eq:brown-levy-series converges uniformly on $[0, 1]$. Its sum $B(t)$ is a Brownian motion on $[0, 1]$: $B$ is a Gaussian process with the mean $0$ and the covariance $\min(s, t)$ on $[0, 1]$, and every path is continuous.
:::

::: proof
Step 1: the dyadic values. We show by induction on $n$ that the increments of $P_n$ over the $2^n$ intervals of level $n$ are independent with the law $N(0, 2^{-n})$. For $n = 0$ the one increment is $Z_0$. Let $n \ge 1$, let $d = k 2^{-n}$ with $k$ odd, and let $d_\pm = d \pm 2^{-n}$. Put $X = \frac12\big(P_n(d_+) - P_n(d_-)\big)$, half of an increment of level $n - 1$, and $Y = 2^{-(n+1)/2} Z_{n,k}$. Then $X$ and $Y$ are independent and both have the law $N(0, 2^{-(n+1)})$. The two new increments are
$$ P_n(d) - P_n(d_-) = X + Y , \qquad P_n(d_+) - P_n(d) = X - Y . $$
All the increments of level $n$ are linear in the independent normal variables of the levels up to $n$, so they form a Gaussian vector. Each has the variance $2 \cdot 2^{-(n+1)} = 2^{-n}$. The two increments from one $d$ have the covariance $\operatorname{Var} X - \operatorname{Var} Y = 0$, and increments from different $d$ use independent pairs $(X, Y)$. By @prop:lind-uncorrelated-independent they are independent. Since $F_m = 0$ on $D_n$ for $m > n$, the values on $D_n$ never change again. So by @prop:brown-increments, the limit $B$ on the dyadic points has the finite-dimensional laws of a Brownian motion.

Step 2: uniform convergence. The tents of level $n$ have disjoint interiors, so $\sup_t \lvert F_n(t) \rvert = 2^{-(n+1)/2} M_n$ with $M_n = \max_k \lvert Z_{n,k} \rvert$, a maximum of $2^{n-1}$ variables. By @prop:brown-gaussian-tail with $x = 2\sqrt{n}$,
$$ \mathbb{P}\big(M_n > 2\sqrt{n}\big) \le 2^{n-1} \cdot 2 \, \frac{\varphi(2\sqrt{n})}{2\sqrt{n}} = \frac{(2 e^{-2})^n}{2\sqrt{2\pi n}} . $$
Since $2e^{-2} < 1$ these numbers have a finite sum. By the first lemma of Borel and Cantelli (P1, @thm:borel-cantelli-first), almost surely $M_n \le 2\sqrt{n}$ for all large $n$. Then $\sup_t \lvert F_n(t) \rvert \le 2\sqrt{n} \, 2^{-(n+1)/2}$ for large $n$, and these bounds have a finite sum. By the M-test of Weierstrass (N3, @prop:nsp-m-test) the series converges uniformly, and the sum of continuous functions is continuous. On the null set where this fails, put $B = 0$.

Step 3: all times. Let $0 \le t_1 < \cdots < t_m \le 1$, and choose dyadic points $t_i^{(j)} \to t_i$ as $j \to \infty$. By step 1 the vector $V_j = \big(B(t_i^{(j)})\big)_i$ has the characteristic function $\exp\big(-\frac12 \sum_{i,l} u_i u_l \min(t_i^{(j)}, t_l^{(j)})\big)$. By continuity of the paths, $V_j \to V = \big(B(t_i)\big)_i$ almost surely. So $e^{i \langle u, V_j \rangle} \to e^{i \langle u, V \rangle}$, and these variables are bounded by $1$. Dominated convergence (N6, @thm:mct-dominated) gives $\mathbb{E} e^{i \langle u, V \rangle} = \exp\big(-\frac12 \sum_{i,l} u_i u_l \min(t_i, t_l)\big)$. So $V \sim N(0, \Sigma)$ with $\Sigma_{il} = \min(t_i, t_l)$.
:::

::: lean thm:brown-levy-construction
:::

To get all of $[0, \infty)$, take independent copies $B^{(0)}, B^{(1)}, \ldots$ on $[0, 1]$, and for $t = k + r$ with $k$ an integer and $0 \le r < 1$ put
$$ B_t = B^{(0)}(1) + \cdots + B^{(k-1)}(1) + B^{(k)}(r) . $$
The path is continuous, since at each integer $k$ the copy $B^{(k)}$ starts at $0$. The increments over the pieces of any partition are sums of increments of independent copies, so by @prop:brown-increments $B$ is a Brownian motion. So Brownian motion exists.

## Wiener measure

Let $C = C[0, \infty)$ be the set of continuous functions $w : [0, \infty) \to \mathbb{R}$, and let $\mathcal{C}$ be the σ-algebra generated by the coordinates $w \mapsto w(t)$.

::: definition def:brown-wiener-measure (Wiener measure)
The **Wiener measure** is the probability $\mathbb{W}$ on $(C, \mathcal{C})$ under which the coordinate process $X_t(w) = w(t)$ is a Brownian motion.
:::

::: lean def:brown-wiener-measure
:::

It exists: a Brownian motion $B$ with every path continuous defines a map $\omega \mapsto B(\omega)$ into $C$. The map is measurable, since each coordinate $B_t$ is a random variable. Its image law is a Wiener measure. It is unique: the cylinder sets $\{w : (w(t_1), \ldots, w(t_m)) \in A\}$ with Borel sets $A$ form a π-system that generates $\mathcal{C}$. Two Wiener measures agree on the cylinders, so they agree on $\mathcal{C}$ by N6, @thm:salg-uniqueness. The σ-algebra $\mathcal{C}$ is the Borel σ-algebra of the metric of uniform convergence on compact sets [@billingsley1999]. As with the canonical chain of Chapter 12, we may take $\Omega = C$ and $B_t(w) = w(t)$. Wiener built this measure in 1923, before measure theory had a probability language [@wiener1923].

::: check chk:brown-levy
1. Write $P_1(t)$ at $t = \frac12$ and at $t = \frac14$ in terms of $Z_0$ and $Z_{1,1}$.
2. Find $\operatorname{Var} P_1(\frac14)$ and compare it with $\frac14$. Which level gives the missing variance?
3. Why does step 2 of the proof need a bound on the maximum $M_n$ and not only a bound on each $Z_{n,k}$?
:::
