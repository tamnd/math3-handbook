---
title: Paths on finer grids
---

The finite-dimensional laws of Brownian motion are simple: $B_0 = 0$, and the increments over disjoint intervals are independent with the laws $N(0, t - s)$ (@prop:brown-increments). So a path on a grid takes one normal variable for each step.

::: algorithm alg:bmc-random-walk (A Brownian path on a grid) {lean="none: this library has only the covariances, not the joint law"}
The value at $k/n$ is the sum of $k$ independent steps with the law $N(0, 1/n)$. The result has exactly the joint law of $(B_0, B_{1/n}, \ldots, B_1)$.

```go file=examples/P4/brownian/brownian.go region=walk
// WalkPath returns a Brownian path at the times k/n for k = 0, ..., n. The
// steps are independent with the law N(0, 1/n).
func WalkPath(rng *rand.Rand, n int) []float64 {
    b := make([]float64, n+1)
    for k := 1; k <= n; k++ {
        b[k] = b[k-1] + rng.NormFloat64()/math.Sqrt(float64(n))
    }
    return b
}
```
:::

This program makes no error at the grid times, but it says nothing about the times between them. So we ask: does a process with the finite-dimensional laws of Brownian motion have continuous paths?

@fig:bmc-opening gives some hope. The largest step between neighbours is $0.723$ on the grid with $16$ steps, $0.153$ with $256$ steps and $0.0179$ with $65\,536$ steps. One step over the time $2^{-n}$ has the standard deviation $2^{-n/2}$, and the largest of $2^n$ steps is larger by a factor of the order $\sqrt n$. Both effects together still tend to $0$.

Two facts stand against a quick answer. First, the path has uncountably many times, and a grid sees finitely many of them. Section 1.6 showed that an event of the product σ-algebra on $\mathbb{R}^{[0, \infty)}$ is decided by the values at countably many times (@thm:kext-countable-coordinates). So the set of the continuous paths is not an event there, and the process of Chapter 1 does not even let us ask for its probability (@prop:kext-continuous-not-measurable).

Second, the finite-dimensional laws do not decide the question. If $U$ is uniform on $[0, 1]$ and independent of a Brownian motion $B$, then $B_t + \mathbf{1}_{\{t = U\}}$ has the same finite-dimensional laws as $B$, and its paths have a jump. So we can hope for no more than this: some process on the same probability space has continuous paths and is equal to the given one at each fixed time with probability $1$.

P3 gave one answer with Lévy's midpoints (@thm:brown-levy-construction). That construction uses the special form of the Gaussian laws. In this chapter we look for a condition on the increments that works for any process. @fig:bmc-map shows the way.

::: figure fig:bmc-map {fig=p4-bmc-map width=1.0}
The plan of the chapter. The Kolmogorov-Chentsov theorem is the centre. Brownian motion comes from it in Section 10.4, and from Wiener's series in Section 10.6 without it.
:::

::: check chk:bmc-opening
1. What is the standard deviation of a step over the time $2^{-16}$? Compare it with the largest of the $65\,536$ steps in the text.
2. A path is computed at the times $k/n$ and joined by straight lines. Is the joined path a Brownian motion? Look at its increments inside one step.
3. Why does the event $\{B_q = 0 \text{ for all rational } q \in [0, 1]\}$ belong to the product σ-algebra, and the event $\{B_t = 0 \text{ for all } t \in [0, 1]\}$ not?
:::
