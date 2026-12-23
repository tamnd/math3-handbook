---
title: Computing the parts
---

Let $X$ be finite, and let $T : X \to X$ keep a probability measure $\mu$. By Poincaré's theorem (@thm:prc-poincare) each point $x$ of positive weight comes back to itself. So it lies on a cycle. Since $\mu(\{Tx\}) \ge \mu(\{x\})$, all points of the cycle have the same weight. So the ergodic parts are the uniform measures on the cycles, and a program finds them in one pass.

::: algorithm alg:edc-components (Ergodic parts of a finite system)
*Input:* a map $T$ of $\{0, \dots, n - 1\}$ and weights $w$ that $T$ keeps. *Output:* the part of each point of positive weight, and the sizes of the parts.

1. No point has a part. Go through the points $x = 0, 1, \dots, n - 1$, and do Step 2 for each $x$ with $w(x) > 0$ that has no part yet.
2. Open a new part. Follow $x, Tx, T^2x, \dots$ and put each point in this part, until the next point has a part. This next point is $x$.
:::

```go file=examples/N16/decomposition/decomposition.go region=components
// Components returns the ergodic parts of the map t of {0, ..., n-1} that
// keeps the weights w. part[x] is the number of the part of x, or -1 if
// w[x] = 0, and size[p] is the number of points of the part p.
func Components(t []int, w []float64) (part, size []int) {
    part = make([]int, len(t))
    for x := range part {
        part[x] = -1
    }
    for x := range t {
        if w[x] == 0 || part[x] >= 0 {
            continue
        }
        p := len(size)
        size = append(size, 0)
        for y := x; part[y] < 0; y = t[y] {
            part[y] = p
            size[p]++
        }
    }
    return part, size
}
```

::: example ex:edc-cat-five (The cat map on 25 points)
Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ act on the pairs modulo $5$. The characteristic polynomial $t^2 - 3t + 1$ is $(t + 1)^2$ modulo $5$. So $A = -(I + M)$ with $M^2 = 0$, and $A^n = (-1)^n (I + nM)$. The equation $Mv = 0$ holds for the five multiples of $v = (1, 2)$. There $A = -1$, so we get the fixed point $0$ and two cycles of length $2$. For the other $20$ points $A^n v = v$ needs an even $n$ that $5$ divides. They form two cycles of length $10$ (@fig:edc-components). So $\mu$ is the mean of five ergodic parts with the weights $\frac1{25}, \frac2{25}, \frac2{25}, \frac{10}{25}, \frac{10}{25}$.
:::

::: figure fig:edc-components {fig=n16-edc-components width=0.55}
The cat map on the $5 \times 5$ grid. Points with the same mark lie on one cycle. The lengths are $1, 2, 2, 10, 10$.
:::

For a measure on the square we can estimate. Let $\mathcal{Y}$ be the σ-algebra of the first coordinate. Cut the square into narrow vertical strips. The histogram of the points in the strip of $x$ is an estimate of $\mu_x$. It has two errors. If a strip has $n$ points, then the share of the points in a cell of probability $p$ has the standard deviation $\sqrt{p(1 - p) / n}$. Also the strip mixes the measures $\mu_{x'}$ of all its lines.

@fig:edc-histogram shows this for $10^5$ points of the density $x + y$ of @ex:edc-density, with ten strips and ten cells. For this density the law on a strip is exactly the conditional measure of its middle line, so we see only the first error. For the map of @sec:edc-opening the exact measure is uniform on each circle. With $10^5$ uniform points and ten strips the share of the lower half in each strip differs from $\frac12$ by less than $0.02$.

::: figure fig:edc-histogram {fig=n16-edc-histogram width=0.95 panels=2}
Conditional measures from $10^5$ points of the density $x + y$, in the first strip (left) and the last strip (right) of ten. The bars are the histograms, and the lines are the exact densities of $\mu_x$ on the middle line of the strip.
:::

::: check chk:edc-computing
1. What does the algorithm return for the map $0 \mapsto 1$, $1 \mapsto 0$, $2 \mapsto 0$ with the weights $\frac12, \frac12, 0$?
2. In a strip with $10^4$ points, what is the standard deviation of the share of a cell of probability $\frac1{10}$?
3. Why does the histogram not work for $\mathcal{Y} = \mathcal{I}$ of an unknown map, if we know only points of $\mu$?
:::
