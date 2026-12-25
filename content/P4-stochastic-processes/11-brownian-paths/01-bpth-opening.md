---
title: How rough is a path
---

Let $B$ be a Brownian motion as in @def:brown-brownian. For $0 < h \le 1$ look at the largest increment over a time $h$ in the unit interval,
$$ M(h) = \max_{0 \le t \le 1 - h} \lvert B_{t+h} - B_t \rvert . $$
One fixed increment has the law $N(0, h)$, so its size is $\sqrt h$. The maximum runs over many increments and is larger. @alg:bpth-modulus finds it on the grid of a simulated path.

::: algorithm alg:bpth-modulus (The largest increments of a path)
```go file=examples/P4/bmpaths/bmpaths.go region=modulus
// Largest takes a path on a grid and returns the largest |B(t+h) - B(t)| over
// the grid times t, where h is w steps of the grid.
func Largest(b []float64, w int) float64 {
    top := 0.0
    for k := w; k < len(b); k++ {
        top = max(top, math.Abs(b[k]-b[k-w]))
    }
    return top
}

// LargestIncrements takes a path at the times k/2^n. It returns the largest
// increments for h = 2^-j with j = 0, ..., n.
func LargestIncrements(b []float64) []float64 {
    var out []float64
    for w := len(b) - 1; w >= 1; w /= 2 {
        out = append(out, Largest(b, w))
    }
    return out
}

// Levy returns sqrt(2 h log(1/h)).
func Levy(h float64) float64 { return math.Sqrt(2 * h * math.Log(1/h)) }
```
:::

::: lean alg:bpth-modulus
:::

The table shows one simulated path with $2^{20}$ steps, from the Go seed $1$. The maximum is over the grid times $t$ only.

| $h$ | $M(h)$ | $M(h) / \sqrt h$ | $\sqrt{2 \log(1/h)}$ | quotient of the last two |
| --- | --- | --- | --- | --- |
| $2^{-4}$ | $0.97398$ | $3.896$ | $2.355$ | $1.654$ |
| $2^{-8}$ | $0.21252$ | $3.400$ | $3.330$ | $1.021$ |
| $2^{-12}$ | $0.06699$ | $4.287$ | $4.079$ | $1.051$ |
| $2^{-16}$ | $0.01945$ | $4.978$ | $4.710$ | $1.057$ |
| $2^{-20}$ | $0.00480$ | $4.915$ | $5.266$ | $0.933$ |

The third column does not settle: the largest increment is not of the size $\sqrt h$. The fourth column is a guess. There are $1/h$ disjoint increments, and the largest of $n$ independent $N(0, 1)$ variables is near $\sqrt{2 \log n}$. From $h = 2^{-8}$ on, the last column stays near $1$. In the last row the maximum runs over the $2^{20}$ disjoint steps only, so it misses the increments that start between two grid times.

The chapter asks three questions.

1. *Small scales.* Is $M(h) / \sqrt{2 h \log(1/h)}$ close to $1$ for all small $h$, for almost every path? @sec:bpth-modulus answers yes.
2. *Large times.* $B_t$ has the size $\sqrt t$ at one fixed time $t$. How large does it get along the way? @sec:bpth-lil finds the bound $\sqrt{2 t \log \log t}$, and time inversion turns it into the size of the path near a fixed time.
3. *Shape.* Where does the path rise, turn and vanish? The later sections treat intervals of monotonicity, local maxima, points of increase and zeros.

Each answer holds almost surely: the paths without the property lie in an event of probability $0$. At one fixed time $t$ a single probability decides. For all times at once we need one null event that does not depend on $t$, and there are uncountably many times. Most of the work in this chapter goes into this step, and @fig:bpth-map shows how the results depend on each other.

::: figure fig:bpth-map {fig=p4-bpth-map width=1.0}
The plan of the chapter. The 0-1 law of Section 11.2 gives the results on zeros and maxima. The two exact bounds of Sections 11.3 and 11.4 use Gaussian tails and the Borel-Cantelli lemmas.
:::

From @sec:bpth-modulus on, we assume that $B_0 = 0$ and that the path is continuous for every $\omega$. If this fails on a null event, replace the path there by the constant $0$. This changes no statement about almost every path.

::: check chk:bpth-opening
1. Which law does $M(h) / \sqrt h$ have for $h = 1$?
2. Use the scaling $c^{-1/2} B_{ct}$ to express the largest increment over a time $h$ in $[0, T]$ through $M(h/T)$.
3. Why is the maximum over all $t$ at least as large as the one over grid times?
:::
