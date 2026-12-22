---
title: The theorem of Beck and Fiala
---

The bounds so far depend on the number of points. Some systems are sparse: each point lies in only a few sets, although the sets may be large. The degree of a point is the number of sets that contain it. Beck and Fiala found a bound that depends only on the largest degree $t$. The proof moves a vector with real entries in $[-1, 1]^n$ to a corner of the cube, and it uses linear algebra in place of probability.

::: theorem thm:dsc-beck-fiala (Beck and Fiala) {lean="none: iterative rounding with linear algebra; the proof is long"}
Let $t \ge 1$, and let $\mathcal{S} = (S_1, \dots, S_m)$ be a set system on $[n]$ in which each point lies in at most $t$ sets. Then $\operatorname{disc}(\mathcal{S}) \le 2t - 1$.
:::

::: proof
A floating coloring is a vector $x \in [-1, 1]^n$, with $x(S) = \sum_{j \in S} x_j$. A point $j$ is floating if $\lvert x_j \rvert < 1$, and fixed if $x_j = \pm 1$. A set is active if it has more than $t$ floating points. We start at $x = 0$ and keep this rule: every active set has $x(S) = 0$. At the start the rule holds, since $x = 0$.

Suppose that some point floats. Let $F$ be the set of floating points, $p = \lvert F \rvert \ge 1$, and let $a$ be the number of active sets. Count the pairs of a floating point and an active set that contains it. Each active set gives more than $t$ pairs, and each floating point at most $t$. So $a (t + 1) \le t p$, and $a < p$. Consider the homogeneous system in the unknowns $z_j$, $j \in F$, with one equation $\sum_{j \in S \cap F} z_j = 0$ for each active set $S$. It has $a$ equations and $p > a$ unknowns, so it has a solution $z \ne 0$ (@cor:more-unknowns). Let $z_j = 0$ for $j \notin F$.

Move $x$ to $x + \tau z$, with the largest $\tau > 0$ that keeps all entries in $[-1, 1]$. The fixed points do not move, and at least one floating point becomes fixed. Each set that is active before the move keeps its sum, since $z(S) = 0$; so the rule holds after the move. A set can stop being active, but it never becomes active again, since points never float again. Each move fixes at least one point, so after at most $n$ moves all points are fixed, and $x$ is a coloring $\chi$.

Take a set $S$, and look at the first moment at which $S$ is not active. This is the start, or the end of the move after which $S$ has at most $t$ floating points. At that moment $x(S) = 0$: at the start because $x = 0$, and otherwise because $S$ was active during the move. From then on only the at most $t$ floating points of $S$ change. Each goes from a value in $(-1, 1)$ to $\pm 1$, so it changes by less than 2. Thus $\lvert \chi(S) \rvert < 2t$. Since $\chi(S)$ is an integer, $\lvert \chi(S) \rvert \le 2t - 1$.
:::

@fig:dsc-beck-fiala shows the moves on a system of 12 points. In the first moves many sets are active, and the curves move together, because the solution $z$ must balance many sums.

::: figure fig:dsc-beck-fiala {fig=d4-dsc-beck-fiala width=1}
The floating coloring of @thm:dsc-beck-fiala on 12 points and 8 sets, with each point in exactly $t = 5$ sets (seed 1). Each curve is one coordinate $x_j$ against the move number $k$. Each move changes the coordinates linearly until one more point reaches $+1$ or $-1$. After 11 moves every point is fixed, and the discrepancy is 6, below $2t - 1 = 9$.
:::

## The floating coloring as a program

::: algorithm alg:dsc-beck-fiala (Floating coloring)
1. let $x = 0$ in $\mathbb{R}^n$, and let $t$ be the largest degree
2. while some point floats: let $F$ be the floating points, and find $z \ne 0$ on $F$ with $\sum_{j \in S \cap F} z_j = 0$ for each set $S$ with more than $t$ floating points
3. let $x \leftarrow x + \tau z$ with the largest $\tau > 0$ that keeps $x$ in $[-1, 1]^n$, and mark the points with $x_j = \pm 1$ as fixed
4. return $x$
:::

The function `BeckFiala` in `examples/D4/discrepancy` finds $z$ by Gaussian elimination with partial pivoting. A point counts as fixed when $\lvert x_j \rvert$ is within $10^{-9}$ of 1, and then its value is set to $\pm 1$ exactly.

```go file=examples/D4/discrepancy/discrepancy.go region=beckfiala
var rows [][]float64
for _, set := range s.Sets {
    row := make([]float64, len(fl))
    k := 0
    for _, j := range set {
        if !fixed[j] {
            row[pos[j]] = 1
            k++
        }
    }
    if k > t {
        rows = append(rows, row)
    }
}
y := kernel(rows, len(fl))
step, hit := math.Inf(1), -1
for k, j := range fl {
    if y[k] > 1e-12 && (1-x[j])/y[k] < step {
        step, hit = (1-x[j])/y[k], j
    } else if y[k] < -1e-12 && (-1-x[j])/y[k] < step {
        step, hit = (-1-x[j])/y[k], j
    }
}
for k, j := range fl {
    x[j] += step * y[k]
}
```

The test draws 100 random systems of 30 sets on 30 points, each pair an incidence with probability $0.1$. For each system it checks that the result is a coloring with discrepancy at most $2t - 1$.

## Sparse and dense systems

The theorem is best for sparse systems: for $t = 3$ the bound is 5 for every $n$. For a dense system it is weak. In a random system of $n$ sets on $n$ points with $p = 1/2$, the degree $t$ is about $n/2$, and the bound $2t - 1$ is about $n$, worse than a random coloring.

::: remark rem:dsc-beck-fiala-conjecture (The conjecture of Beck and Fiala)
Beck and Fiala conjectured that $\operatorname{disc}(\mathcal{S}) \le C \sqrt{t}$ for every system with largest degree $t$, with an absolute constant $C$. This is open. Banaszczyk proved a bound of order $\sqrt{t \log n}$ for systems on $n$ points [@banaszczyk1998]. The best known bound in terms of $t$ only is still of order $t$.
:::

::: check chk:dsc-beck-fiala
1. In the proof, why is $a < p$ when $t = 1$? What does the theorem say for $t = 1$, and why is this clear without the proof?
2. A set with at most $t$ points is never active. Which bound does the proof give for its sum, and which better bound follows from its size?
3. For a system with $t = 4$, which values of $\lvert \chi(S) \rvert$ can the proof give for a set $S$ with exactly 3 points?
:::
