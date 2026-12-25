---
title: Smooth partitions of unity
---

G1 built partitions of unity from continuous functions, first for finite covers of a normal space (@thm:ury-partition) and then for paracompact spaces (@thm:metz-partition). On a smooth manifold we want the functions to be smooth, so that they can multiply smooth objects and keep them smooth. This section proves that smooth partitions of unity exist on every smooth manifold, for every open cover.

## The definition

Let $(U_\alpha)_{\alpha \in A}$ be an open cover of a smooth manifold $M$. The index set $A$ may be infinite, and uncountable. A family of subsets of $M$ is locally finite when each point of $M$ has a neighbourhood that meets only finitely many members of the family (@def:metz-locally-finite).

::: definition def:pou-partition (Smooth partition of unity)
Let $(U_\alpha)_{\alpha \in A}$ be an open cover of a smooth manifold $M$. A **smooth partition of unity** subordinate to $(U_\alpha)$ is a family $(\psi_\alpha)_{\alpha \in A}$ of smooth functions $\psi_\alpha \colon M \to [0, 1]$ such that:

1. $\operatorname{supp} \psi_\alpha \subseteq U_\alpha$ for each $\alpha$;
2. the family of supports $(\operatorname{supp} \psi_\alpha)$ is locally finite;
3. $\sum_{\alpha \in A} \psi_\alpha(p) = 1$ for each $p \in M$.
:::

::: lean def:pou-partition
:::

By condition 2, each point $p$ has a neighbourhood $W$ on which all but finitely many $\psi_\alpha$ vanish. So the sum in condition 3 is a finite sum on $W$, and it raises no question of convergence. More generally, for any smooth functions $f_\alpha$ on $U_\alpha$, the sum $\sum_\alpha \psi_\alpha f_\alpha$, where each term is set to $0$ outside $U_\alpha$, is a finite sum of smooth functions on $W$. So it is smooth on $M$. This is how partitions of unity glue.

Condition 1 asks for the support, which is closed, to lie inside $U_\alpha$. The weaker condition that $\psi_\alpha = 0$ outside $U_\alpha$ would not do. The function $\psi_\alpha f_\alpha$ must be smooth near the edge of $U_\alpha$, and there $f_\alpha$ may blow up.

## A compact exhaustion

The proof of existence needs a way to cut $M$ into countably many compact pieces. This is where the conditions of @def:smf-smooth-manifold, Hausdorff and second countable, enter.

::: lemma lem:pou-compact-exhaustion (Compact exhaustion)
Each topological manifold $M$ has compact sets $K_1, K_2, \dots$ with $K_j \subseteq \operatorname{int} K_{j+1}$ for each $j$ and $\bigcup_j K_j = M$.
:::

::: proof
Each point $p$ has a chart $(U, \varphi)$, and a ball $B$ with $\bar{B} \subseteq \varphi(U)$ about $\varphi(p)$. The set $\varphi^{-1}(\bar{B})$ is compact, and it is closed since $M$ is Hausdorff. So the open sets with a compact closure form a basis of the topology. Each open set of a countable basis is a union of such sets. So we may pick countably many open sets $V_1, V_2, \dots$ with compact closures that cover $M$, by second countability (each member of the countable basis that lies in some such set is one of the $V_i$).

Let $K_1 = \bar{V}_1$. Suppose that $K_j$ is built. It is compact and covered by the $V_i$, so $K_j \subseteq V_1 \cup \dots \cup V_m$ for some $m$, and we may take $m \ge j + 1$. Let $K_{j+1} = \bar{V}_1 \cup \dots \cup \bar{V}_m$. It is compact, its interior contains $V_1 \cup \dots \cup V_m \supseteq K_j$, and it contains $V_{j+1}$. So the union of the $K_j$ contains every $V_i$, and it is $M$.
:::

::: lean lem:pou-compact-exhaustion
:::

On $\mathbb{R}^n$ the closed balls $K_j = \bar{B}_j$ are a compact exhaustion. On a compact manifold we can take $K_j = M$ for all $j$. The long line of G1 (@prop:metz-long-line) has no compact exhaustion, since each compact set of it lies in a countable initial piece.

## Existence

::: theorem thm:pou-partition-exists (Existence of smooth partitions of unity)
Let $M$ be a smooth manifold and $(U_\alpha)_{\alpha \in A}$ an open cover of $M$. Then there is a smooth partition of unity $(\psi_\alpha)_{\alpha \in A}$ subordinate to $(U_\alpha)$.
:::

::: proof
Take a compact exhaustion $(K_j)$ by @lem:pou-compact-exhaustion, and set $K_0 = K_{-1} = \varnothing$. For $j \ge 0$, let
$$ A_j = K_{j+1} \setminus \operatorname{int} K_j , \qquad W_j = \operatorname{int} K_{j+2} \setminus K_{j-1} . $$
The ring $A_j$ is compact, as a closed subset of $K_{j+1}$, and it lies in the open set $W_j$. The rings cover $M$: for $p \in M$ take the least $j$ with $p \in K_{j+1}$; then $p \notin K_j$, so $p \in A_j$.

Fix $j$. For each $p \in A_j$ choose an index $\alpha(p)$ with $p \in U_{\alpha(p)}$. By @lem:tgt-bump there is a smooth $\beta_p \colon M \to [0, 1]$ that is $1$ on an open neighbourhood $V_p$ of $p$, with support in a compact subset of $U_{\alpha(p)} \cap W_j$. The sets $V_p$ cover the compact set $A_j$, so finitely many of them do. Collect the corresponding functions over all $j$, and number them $\beta_1, \beta_2, \dots$, with the index $\alpha(k)$ of the function $\beta_k$.

The supports of the $\beta_k$ are locally finite. A point $p$ lies in the open set $\operatorname{int} K_{i+1}$ for some $i$. A function of stage $j$ has its support in $W_j \subseteq M \setminus K_{j-1}$, which misses $\operatorname{int} K_{i+1}$ when $j - 1 \ge i + 1$. So only the stages $j \le i + 1$ meet this neighbourhood of $p$, with finitely many functions each.

So $\beta = \sum_k \beta_k$ is a smooth function on $M$. It is positive everywhere: each $p$ lies in some ring $A_j$, so in some $V_q$, where $\beta_q = 1$. Let
$$ \psi_\alpha = \frac{1}{\beta} \sum_{k \, : \, \alpha(k) = \alpha} \beta_k , $$
which is $0$ when no $k$ has $\alpha(k) = \alpha$. Each $\psi_\alpha$ is smooth, with values in $[0, 1]$, and $\sum_\alpha \psi_\alpha = \beta/\beta = 1$. The union of a locally finite family of closed sets is closed, so the support of $\psi_\alpha$ lies in the union of the supports of the $\beta_k$ with $\alpha(k) = \alpha$, and this union lies in $U_\alpha$. Finally, a neighbourhood of $p$ that meets only finitely many supports of the $\beta_k$ meets only finitely many supports of the $\psi_\alpha$.
:::

::: lean thm:pou-partition-exists
:::

The last step regroups a countable family indexed by $k$ into a family indexed by the cover. The supports of the $\beta_k$ are compact, but the supports of the $\psi_\alpha$ need not be. For a finite cover of a compact manifold the proof gives finitely many functions.

The theorem also shows that a smooth manifold is paracompact: given an open cover, the open sets $\{ \psi_\alpha > 0 \}$ form a locally finite open refinement. This is the statement of Chapter 1 that a manifold with a countable basis is paracompact, and @thm:metz-partition then gives continuous partitions of unity. The proof above does not use @thm:metz-partition, since it needs smooth functions and builds them directly.

## Partitions of unity on the circle and the sphere

On $S^1$ we write points by their angle $\theta$, and $d(\theta, c) \in [0, \pi]$ for the angle between the points with the angles $\theta$ and $c$. Let $c_k = 2\pi (k - 1)/3$ for $k = 1, 2, 3$, and let $U_k$ be the open arc of the points with $d(\theta, c_k) < 1.4$. Since $1.4 > \pi/3$, the three arcs cover the circle, as in @fig:pou-opening. The computation of the partition of unity in the figure follows the proof above, with one bump for each arc.

::: algorithm alg:pou-partition (A partition of unity on the circle)
Input: the centres $c_1, c_2, c_3$ of three arcs, radii $0 < r < R < w$ with $r > \pi/3$ and $w < \pi$, and a number $m$ of test points.

1. For $k = 1, 2, 3$ let $\beta_k(\theta) = h\big( (R^2 - d(\theta, c_k)^2)/(R^2 - r^2) \big)$, with the step $h$ of @eq:pou-step.
2. Let $\beta = \beta_1 + \beta_2 + \beta_3$ and $\psi_k = \beta_k/\beta$.
3. At the angles $\theta_i = 2\pi i/m$, $i = 0, \dots, m - 1$, compute the error $\max_i \lvert \psi_1 + \psi_2 + \psi_3 - 1 \rvert$, and check that $\psi_k(\theta_i) = 0$ whenever $d(\theta_i, c_k) \ge R$.

Output: the three functions $\psi_k$, the largest error of the sum, and the result of the check of the supports.
:::

The function $\beta_k$ is smooth: $d(\theta, c_k)^2 = (\theta - c_k)^2$ is smooth near the angles where $d < R$, for a suitable choice of $\theta$. And $\beta_k = 0$ near the angles where $d \ge R$, including the point opposite $c_k$, where $d$ is not smooth. Also $\beta_k = 1$ where $d(\theta, c_k) \le r$, and these three closed arcs cover the circle since $r > \pi/3$. So $\beta \ge 1$, and step 2 never divides by $0$. The support of $\psi_k$ is the closed arc $d(\theta, c_k) \le R$, inside $U_k$ when $R < 1.4$. The package `examples/G4/whitney` runs the algorithm with $r = 1.1$, $R = 1.3$ and $w = 1.4$.

```go file=examples/G4/whitney/partition.go region=partition
// Flat is the function g(t) = exp(-1/t) for t > 0 and 0 for t <= 0, smooth with all derivatives 0 at 0.
func Flat(t float64) float64 {
    if t <= 0 {
        return 0
    }
    return math.Exp(-1 / t)
}

// Step is the smooth step h(t) = g(t)/(g(t) + g(1 - t)): 0 for t <= 0, 1 for t >= 1, increasing in between.
func Step(t float64) float64 {
    a, b := Flat(t), Flat(1-t)
    return a / (a + b)
}

// AngleDist returns the angle in [0, pi] between the points of the circle with the angles s and t.
func AngleDist(s, t float64) float64 {
    d := math.Mod(math.Abs(s-t), 2*math.Pi)
    if d > math.Pi {
        d = 2*math.Pi - d
    }
    return d
}

// Arcs is a cover of the circle by open arcs of half-width W about the angles C, with bumps that are 1 within the
// angle R1 of their centre and 0 beyond the angle R2, where R1 < R2 < W.
type Arcs struct {
    C         []float64
    R1, R2, W float64
}

// Bump returns the bump beta_k(t) = h((R2^2 - d^2)/(R2^2 - R1^2)) of the arc k, with d the angle to its centre.
func (a Arcs) Bump(k int, t float64) float64 {
    d := AngleDist(t, a.C[k])
    return Step((a.R2*a.R2 - d*d) / (a.R2*a.R2 - a.R1*a.R1))
}

// Partition returns the values psi_k(t) = beta_k(t) / sum_j beta_j(t) of the partition of unity at the angle t.
func (a Arcs) Partition(t float64) []float64 {
    psi := make([]float64, len(a.C))
    sum := 0.0
    for k := range a.C {
        psi[k] = a.Bump(k, t)
        sum += psi[k]
    }
    for k := range psi {
        psi[k] /= sum
    }
    return psi
}

// Check evaluates the partition at m equally spaced angles. It returns the largest error |sum_k psi_k - 1| and
// whether each psi_k vanishes at the test angles at least R2 away from its centre, so outside its arc.
func (a Arcs) Check(m int) (maxErr float64, supportsOK bool) {
    supportsOK = true
    for i := 0; i < m; i++ {
        t := 2 * math.Pi * float64(i) / float64(m)
        psi := a.Partition(t)
        sum := 0.0
        for k, p := range psi {
            sum += p
            if AngleDist(t, a.C[k]) >= a.R2 && p != 0 {
                supportsOK = false
            }
        }
        maxErr = math.Max(maxErr, math.Abs(sum-1))
    }
    return maxErr, supportsOK
}

// ThreeArcs is the cover of the chapter: centres 0, 2pi/3, 4pi/3, with R1 = 1.1, R2 = 1.3 and W = 1.4.
func ThreeArcs() Arcs {
    return Arcs{C: []float64{0, 2 * math.Pi / 3, 4 * math.Pi / 3}, R1: 1.1, R2: 1.3, W: 1.4}
}
```

On $S^1$ the error of the sum is a rounding error of the floating point numbers, about $10^{-16}$: the identity $\sum \psi_k = 1$ holds exactly in the algebra of step 2.

On $S^2$, the two stereographic charts $\varphi_N$ and $\varphi_S$ of Chapter 1 have the domains $U_N = S^2 \setminus \{ N \}$ and $U_S = S^2 \setminus \{ S \}$. Let
$$ \psi_S(x, y, z) = h(2z + 1) , \qquad \psi_N(x, y, z) = h(-2z) . $$ {#eq:pou-sphere-partition}
By @lem:pou-step, $\psi_S + \psi_N = h(2z + 1) + h\big( 1 - (2z + 1) \big) = 1$. The function $\psi_S$ is $0$ where $z \le -1/2$, so its support lies in $U_S$. The function $\psi_N$ is $0$ where $z \ge 0$, so its support lies in $U_N$. So $(\psi_N, \psi_S)$ is a smooth partition of unity subordinate to $(U_N, U_S)$. @fig:pou-sphere-partition shades the two functions.

::: figure fig:pou-sphere-partition {fig=g4-pou-sphere-partition width=1.0}
The partition of unity @eq:pou-sphere-partition on $S^2$. (a) The function $\psi_S(x, y, z) = h(2z + 1)$, in full colour where it is $1$ and pale where it is $0$; it vanishes on the cap $z \le -1/2$ about the south pole $S$. (b) The function $\psi_N = 1 - \psi_S$, which vanishes on the upper hemisphere. Each support misses one pole, so it lies in the domain of a stereographic chart.
:::

A function $f$ on $S^2$ is now the sum of $\psi_N f$ and $\psi_S f$. The first lives in the chart $\varphi_N$, which sees its whole support, and the second in the chart $\varphi_S$. Many proofs on manifolds start with this split: prove a statement for functions with support in one chart, and add.

::: check chk:pou-partitions
1. On $\mathbb{R}$ with the cover $U_1 = (-\infty, 1)$ and $U_2 = (-1, \infty)$, write down a smooth partition of unity subordinate to it with the step $h$.
2. Give a compact exhaustion of the open disc $\{ \lVert \mathbf{x} \rVert < 1 \}$ in $\mathbb{R}^2$.
3. Why can there be no smooth partition of unity on $S^1$ subordinate to the cover by one arc $S^1 \setminus \{ (1, 0) \}$ and the set $\{ (1, 0) \}$?
:::
