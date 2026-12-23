---
title: Computing
---

For a finite class of subsets of $\{1, \ldots, n\}$ the growth function and the VC dimension are finite counts. A set is stored as a number with $n$ bits, and the intersection of two sets is one machine operation.

::: algorithm alg:vcu-dimension (Growth function and VC dimension of a finite class)
1. given a nonempty class $\mathcal{A}$ of subsets of $\{1, \ldots, n\}$
2. set $\Pi(k) = 0$ for $k = 0, \ldots, n$, and $d = 0$, $s = 0$
3. for each subset $F$ of $\{1, \ldots, n\}$
4. | let $k = \lvert F \rvert$, and count the different sets $A \cap F$ with $A \in \mathcal{A}$; let $t$ be this number
5. | if $t > \Pi(k)$, set $\Pi(k) = t$
6. | if $t = 2^k$, add $1$ to $s$, and set $d = k$ if $k > d$
7. return $\Pi$, $d$ and the number $s$ of the shattered sets
:::

Step 4 runs $2^n$ times over the class, so the cost is of the order $2^n \lvert \mathcal{A} \rvert$. For the dimension it is enough to look at sets $F$ with $2^{\lvert F \rvert} \le \lvert \mathcal{A} \rvert$, since a smaller class cannot shatter $F$. For ten points of the plane in general position and the $92$ subsets that half-planes cut out, the program finds $d = 3$, $\Pi(4) = 14$ and $s = 176$. Here every set with at most three points is shattered, so $s$ is the full sum in @eq:vcu-sauer. @lem:vcu-pajor asks only for $s \ge 92$.

## The largest error

A supremum over infinitely many sets has to become a maximum over finitely many. For half-lines and the uniform law on $[0, 1]$ the function $F_N(t) - t$ jumps up at the sample points and falls between them. So its largest value is at a sample point, and its infimum is a limit from the left at a sample point (or $0$).

```go file=examples/P8/vc/vc.go region=halfline
// HalfLineError returns the supremum over t of |F_n(t) - t|, where F_n(t) is
// the share of the points xs of [0, 1] in (-infinity, t]. It sorts xs.
func HalfLineError(xs []float64) float64 {
    slices.Sort(xs)
    n, worst := float64(len(xs)), 0.0
    for i, x := range xs {
        worst = max(worst, float64(i+1)/n-x, x-float64(i)/n)
    }
    return worst
}
```

For half-planes and the standard Gaussian law on $\mathbb{R}^2$ the probability of $\{x : \langle u, x \rangle > t\}$, with $\lvert u \rvert = 1$, depends only on $t$. Take all half-planes that cut out one fixed subset of the sample, and look for the largest or the smallest $t$. For a fixed $u$ the best line goes through a sample point $p$, so $t = \langle u, p \rangle$. Now turn the line around $p$. At the best direction $u$ is parallel to $p$, or the line meets a second sample point. So it is enough to look at lines through two sample points and at the lines through one point $p$ at a right angle to $p$. The function `HalfPlaneError` does this with a cost of the order $N^2 \log N$. @exr:vcu-table asks for a table.

## Rademacher averages from a sample

The number $r(\mathcal{F}(X))$ of @def:vcu-rademacher contains only the sample and the signs. So a program can estimate it: draw signs, compute the supremum, and take the mean over many draws. One sign changes the supremum by at most $\frac2N$ if $\lvert f \rvert \le 1$, so already one draw is near the mean for large $N$, by @prop:mart-azuma. For $100$ points with the standard Gaussian law on the plane and all half-planes, the mean over $1{,}000$ draws of signs is $0.130$. The bound from @eq:vcu-one-sided with $c(100) = 9{,}902$ is $0.429$.

This gives a bound for the error that a user can compute from the data. It is due to Vladimir Koltchinskii [@koltchinskii2001] and to Peter Bartlett and Shahar Mendelson [@bartlettmendelson2002].

::: proposition prop:vcu-data (A bound from the data) {lean="none: Mathlib has no Rademacher complexity"}
Let $\mathcal{F}$ follow the rule for suprema, with $0 \le f \le 1$ for $f \in \mathcal{F}$, and let $0 < \delta < 1$. Then with a probability of at least $1 - \delta$
$$ \sup_{f \in \mathcal{F}} (P_N f - Pf) \le 2 \, r(\mathcal{F}(X)) + 3 \sqrt{\frac{2 \log(2/\delta)}{N}} . $$ {#eq:vcu-data}
:::

::: proof
Put $t = \sqrt{2 \log(2/\delta)/N}$, so that $e^{-Nt^2/2} = \frac\delta2$. By @prop:vcu-tail and @thm:vcu-symmetrization the left side is less than $2R_N(\mathcal{F}) + t$, except with a probability of at most $\frac\delta2$. A change of one point $X_i$ changes $r(\mathcal{F}(X))$ by at most $\frac1N$. So @prop:mart-azuma gives $r(\mathcal{F}(X)) > R_N(\mathcal{F}) - t$, except with a probability of at most $\frac\delta2$. Outside of both events the left side is at most $2r(\mathcal{F}(X)) + 3t$.
:::

The bound needs no VC dimension, and it adapts to the law $P$. If the points $X_i$ take few values, then $r(\mathcal{F}(X))$ is small, although $\Pi(N)$ is large.

::: check chk:vcu-computing
1. What does @alg:vcu-dimension return for the class of all subsets of $\{1, 2, 3\}$?
2. Compute the result of `HalfLineError` for the points $0.2$, $0.5$ and $0.9$.
3. How large is the last term of @eq:vcu-data for $N = 10{,}000$ and $\delta = 0.05$?
:::
