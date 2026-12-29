---
title: "Time above zero"
---

Let $B$ be a Brownian motion from $0$ and let
$$ A_t = \int_0^t \mathbf{1}\{B_s > 0\} \, ds $$ {#eq:fkac-time-above}
be the time that it spends above $0$ up to $t$. By symmetry $A_1$ has the mean $\frac12$, and a guess from the law of large numbers would put most of its mass near $\frac12$. The truth is the other way round: $A_1$ has the arcsine law, with the density and the distribution function
$$ \begin{gathered} \frac{1}{\pi \sqrt{a (1 - a)}} , \\ \mathbb{P}(A_1 \le a) = \frac{2}{\pi} \arcsin \sqrt a , \qquad 0 \le a \le 1 . \end{gathered} $$ {#eq:fkac-arcsine}
So $\mathbb{P}(A_1 \le 0.1) = 0.2048$: one path in five spends at most a tenth of its time above $0$. The middle tenth is rare: $\mathbb{P}(0.45 \le A_1 \le 0.55) = 0.0638$ (@fig:fkac-arcsine).

P4 proved the arcsine law with random walks and Donsker's theorem (@prop:dnsk-arcsine).

::: example ex:fkac-arcsine-fraction (The fraction by simulation)
`ArcsineFraction` of `examples/P6/feynmankac` draws $10000$ paths on $[0, 1]$, each with $2^{14}$ normal steps, with the seed $121$, and counts for each path the grid points $k/n$ at which it is above $0$. The fraction of paths with at most a tenth of the points above $0$ is $0.2083$, with the standard error $0.0041$, against $0.2048$.
:::

::: algorithm alg:fkac-time-above (The time above zero on a grid)
`TimeAbove` returns the fraction of the points $k/n$, $k = 1, \ldots, n$, at which the path is above $0$.

```go file=examples/P6/feynmankac/feynmankac.go region=above
x, count := 0.0, 0
for k := 0; k < n; k++ {
    x += sd * src.Normal()
    if x > 0 {
        count++
    }
}
```
:::

Kac found @eq:fkac-arcsine in 1949 by another road [@kac1949]. He showed that the mean $u(t, x) = \mathbb{E} \, e^{-\lambda A_t}$ for the path from $x$ solves
$$ \begin{gathered} \partial_t u = \tfrac12 \partial_{xx} u - \lambda \mathbf{1}\{x > 0\} \, u , \\ u(0, x) = 1 . \end{gathered} $$
A transform in $t$ turns this into an ordinary differential equation with exponential solutions on each half line, and its solution at $x = 0$ gives the law of $A_1$.

How does an equation know about the paths? A diffusion has a generator, a differential operator that tells how $f(X_t)$ moves in a short time, and means over the paths solve equations built from it. The formula of Feynman and Kac (Section 12.4) is the case with a potential, and Section 12.5 carries out Kac's computation.

::: check chk:fkac-opening
1. Show with the symmetry $B \mapsto -B$ that $A_1$ and $1 - A_1$ have the same law, and deduce $\mathbb{E} A_1 = \frac12$.
2. Use @eq:fkac-arcsine to compute $\mathbb{P}(A_1 \ge 0.9)$ and $\mathbb{P}(A_1 \le 0.5)$.
:::
