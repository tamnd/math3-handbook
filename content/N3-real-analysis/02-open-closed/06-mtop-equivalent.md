---
title: Equivalent metrics
---

The open sets and the convergent sequences of a space depend on its metric only through the balls, and different metrics can give the same open sets. On the plane, $d_1$, $d_2$ and $d_\infty$ give different balls, but each ball of one metric contains a ball of each other metric with the same center (@fig:mtop-equivalent-balls).

::: definition def:mtop-equivalent-metrics (Equivalent metrics)
Two metrics $d$ and $d'$ on one set $X$ are **equivalent metrics** when they give the same open sets.
:::

::: lean def:mtop-equivalent-metrics
:::

::: proposition prop:mtop-equivalent-same-open (Tests for equivalent metrics)
For two metrics $d$ and $d'$ on $X$, these are equivalent:

1. $d$ and $d'$ are equivalent;
2. for each $x \in X$ and $r > 0$ there is an $s > 0$ with $B_{d'}(x, s) \subseteq B_d(x, r)$, and the same with $d$ and $d'$ exchanged;
3. $d$ and $d'$ give the same convergent sequences with the same limits.

In particular, if there are constants $a, b > 0$ with $a\, d \le d' \le b\, d$, as in @eq:ms-comparable, then $d$ and $d'$ are equivalent.
:::

::: proof
From 1 to 2: the ball $B_d(x, r)$ is open for $d$ (@prop:mtop-ball-open), so it is open for $d'$, and it contains a ball $B_{d'}(x, s)$. The other half is the same.

From 2 to 1: let $U$ be open for $d$, and let $x \in U$. Some ball $B_d(x, r)$ lies in $U$, and by 2 some ball $B_{d'}(x, s)$ lies in $B_d(x, r)$. So $U$ is open for $d'$, and the converse is the same.

From 2 to 3: let $d'(x_n, x) \to 0$ and $r > 0$. Choose $s$ as in 2. For large $n$ the point $x_n$ lies in $B_{d'}(x, s)$, so in $B_d(x, r)$, and thus $d(x_n, x) \to 0$.

From 3 to 2: suppose that 2 fails for some $x$ and $r$, say that no ball $B_{d'}(x, s)$ lies in $B_d(x, r)$. For each $n$ choose $x_n \in B_{d'}(x, 1/n)$ with $d(x_n, x) \ge r$. Then $x_n \to x$ for $d'$ and not for $d$, which contradicts 3.

For the last claim, $B_{d'}(x, a r) \subseteq B_d(x, r)$ and $B_d(x, r/b) \subseteq B_{d'}(x, r)$, so 2 holds.
:::

::: lean prop:mtop-equivalent-same-open
:::

::: figure fig:mtop-equivalent-balls {fig=n3-mtop-equivalent-balls width=0.5}
The balls of radius 1 about the origin for $d_1$ (a diamond), $d_2$ (a disc) and $d_\infty$ (a square), with the diamond inside the disc and the disc inside the square. A square of half side $\tfrac12$ fits inside the diamond, so each ball of one metric contains a ball of each other metric.
:::

::: example ex:mtop-equivalent-examples (Equivalent metrics)
1. On $\mathbb{R}^n$ the metrics $d_1$, $d_2$ and $d_\infty$ are equivalent, since $d_\infty \le d_2 \le d_1 \le n\, d_\infty$. So "open set of $\mathbb{R}^n$" has one meaning for all three.
2. For each metric $d$, the metrics $d' = \min(d, 1)$ and $d'' = d/(1 + d)$ of @exr:ms-truncated-metric are equivalent to $d$. For $d'$, the balls of radius $r \le 1$ are those of $d$, and part 2 of the proposition needs only small radii. For $d''$, the ball of radius $r < 1$ is the $d$ ball of radius $r/(1 - r)$. On $\mathbb{R}$ these metrics are bounded and $d$ is not, so no inequality $d \le b\, d'$ holds. Equivalent metrics need not be comparable.
3. On $\mathbb{R}$ the usual metric and the discrete metric are not equivalent: the set $\{0\}$ is open for the discrete metric and not for the usual metric. The sequence $1/n$ converges to 0 for the usual metric and has no limit for the discrete metric.
4. On $C[0, 1]$ the metrics $d_1$ and $d_\infty$ are not equivalent. The functions $x^n$ converge to $0$ for $d_1$ and not for $d_\infty$ (@eq:ms-l1-uniform). The set $F$ of @ex:mtop-closed-depends is closed for one and not for the other.
:::

Equivalent metrics share the open sets, the closed sets, the closures, the dense sets and the convergent sequences, since each of these is defined from the open sets. They need not share the bounded sets, as part 2 of the example shows. Chapter 3 shows that they need not share the Cauchy sequences either. A property that depends only on the open sets is a topological property, and G1 makes the open sets the starting point. The comparable metrics of @eq:ms-comparable share more: the bounded sets and the Cauchy sequences.

## Testing a metric with a computer

A computer cannot prove that a function is a metric, but it can search for points where a rule fails. The test below tries the three rules on all pairs and triples of a finite list of points. It allows a small error $\tau$, since the computer rounds real numbers.

::: algorithm alg:mtop-axiom-check (Test of the rules of a metric)
1. given a function $d$, points $p_1, \dots, p_N$ and a tolerance $\tau \ge 0$
2. for each $i$ and $j$
3. | if $d(p_i, p_j) < -\tau$, or $d(p_i, p_j)$ is more than $\tau$ for $p_i = p_j$ or at most $\tau$ for $p_i \ne p_j$, report positivity
4. | if $|d(p_i, p_j) - d(p_j, p_i)| > \tau$, report symmetry
5. | for each $k$, if $d(p_i, p_k) > d(p_i, p_j) + d(p_j, p_k) + \tau$, report the triangle rule
6. report that no rule fails at these points
:::

The test costs about $N^3$ evaluations of $d$. The Go function follows the algorithm, for points of any type `P`:

```go file=examples/N3/metrics/metrics.go region=check
for _, x := range pts {
    for _, y := range pts {
        dxy := d(x, y)
        if dxy < -tol || (same(x, y) && dxy > tol) || (!same(x, y) && dxy <= tol) {
            return &Violation[P]{"positivity", x, y, zero}
        }
        if math.Abs(dxy-d(y, x)) > tol {
            return &Violation[P]{"symmetry", x, y, zero}
        }
        for _, z := range pts {
            if d(x, z) > dxy+d(y, z)+tol {
                return &Violation[P]{"triangle", x, y, z}
            }
        }
    }
}
return nil
```

On the points $0, 1, 2$ of $\mathbb{R}$ the test rejects $(x - y)^2$, since $(0 - 2)^2 = 4 > 1 + 1$, and it rejects $|x - 2y|$ for symmetry. The same package has a function `Ratios` that returns the least and the largest value of $d'/d$ over the pairs of points. For $d_1$ against $d_\infty$ on $\mathbb{R}^4$ the values stay in $[1, 4]$, as @eq:ms-comparable predicts. For $d/(1 + d)$ against $d$ the least value tends to 0 for far points, so these two equivalent metrics are not comparable. The later packages of the volume use the test in their own tests.

::: check chk:mtop-equivalent
1. Find $s$ with $B_{d_\infty}(x, s) \subseteq B_{d_1}(x, r)$ in $\mathbb{R}^3$.
2. Is the 2-adic metric on $\mathbb{Q}$ equivalent to the usual metric? Use the sequence $2^n$.
3. Show that the metrics $|x - y|$ and $|x^3 - y^3|$ on $\mathbb{R}$ are equivalent and not comparable.
:::
