---
title: Coordinate descent
---

C4 solved the lasso by the proximal gradient method (@alg:prox-ista), and it minimized quadratics one coordinate at a time (@alg:gdes-coordinate). For the lasso, the minimum along one coordinate has a closed form, soft thresholding. Cycling over the coordinates is the standard way to fit the lasso [@friedman2010].

## One coordinate

::: proposition prop:rgl-coordinate-update (The coordinate update)
Fix all the coefficients except $b_j$, and let $r_j = y - \sum_{k \ne j} x_k b_k$ be the residual without the term of $b_j$. As a function of $b_j$, the objective @eq:rgl-lasso has the unique minimizer
$$ b_j = \frac{S_\lambda\big( x_j^{\mathsf T} r_j / n \big)}{\lVert x_j \rVert^2 / n} . $$ {#eq:rgl-cd-update}
For standardized columns the denominator is 1.
:::

::: proof
Let $a = \lVert x_j \rVert^2 / n > 0$ and $c = x_j^{\mathsf T} r_j / n$. Since $y - Xb = r_j - x_j b_j$, the objective as a function of $s = b_j$ is
$$ \frac{1}{2n} \lVert r_j - x_j s \rVert^2 + \lambda \lvert s \rvert + C = a \Big( \frac12 \big( s - \tfrac{c}{a} \big)^2 + \frac{\lambda}{a} \lvert s \rvert \Big) + C' , $$
where $C$ and $C'$ do not depend on $s$. By @prop:prox-soft-thresholding the bracket has the unique minimizer $S_{\lambda/a}(c/a)$. From @eq:prox-soft, $S_{\lambda/a}(c/a) = S_\lambda(c)/a$ for $a > 0$.
:::

::: lean prop:rgl-coordinate-update
:::

The update needs $x_j^{\mathsf T} r_j$. Keep the full residual $r = y - Xb$ up to date. Then $x_j^{\mathsf T} r_j = x_j^{\mathsf T} r + \lVert x_j \rVert^2 b_j$, and a change of $b_j$ by $\delta$ changes $r$ by $-\delta x_j$. Each update costs $O(n)$ operations, and a sweep over all coordinates costs $O(np)$, as one gradient step does.

::: algorithm alg:rgl-lasso-cd (Coordinate descent for the lasso)
Input: the $n \times p$ matrix $X$, the response $y$, the weight $\lambda > 0$, a start $b$ and a tolerance $\varepsilon$.
1. $r \leftarrow y - Xb$ and $a_j \leftarrow \lVert x_j \rVert^2 / n$ for each $j$
2. repeat until a sweep ends with $m \le \varepsilon$:
3. | $m \leftarrow 0$
4. | for $j = 1, \dots, p$:
5. | | $z \leftarrow x_j^{\mathsf T} r / n + a_j b_j$ and $\delta \leftarrow S_\lambda(z)/a_j - b_j$
6. | | $r \leftarrow r - \delta x_j$, $b_j \leftarrow b_j + \delta$ and $m \leftarrow \max(m, \lvert \delta \rvert)$
7. return $b$
:::

The method `CD` of `examples/C5/shrink/cd.go` runs the algorithm. Its inner step is this:

```go file=examples/C5/shrink/cd.go region=lasso-cd
old := b[j]
z := dot(x, r)/n + q.Sq[j]*old // x_j^T r_j / n, with r_j the residual without the term of b_j
b[j] = Soft(z, lam) / q.Sq[j]  // the minimum of the objective along the coordinate j
if d := b[j] - old; d != 0 {
    for i := range r {
        r[i] -= x[i] * d // keep r = y - X b
    }
}
```

Each update can only lower $F$. The method converges because the nonsmooth part $\lambda \lVert b \rVert_1$ is a sum of functions of one coordinate each. P. Tseng proved that for a convex function of the form smooth plus such a sum, every limit point of cyclic coordinate descent is a minimizer [@tseng2001]. If $X$ has rank $p$, the minimizer is unique and the iterates converge to it. For a penalty that couples the coordinates, such as $\lvert b_1 - b_2 \rvert$, coordinate descent can stop at a point that is not a minimizer.

## Speed on the wines

@fig:rgl-coordinate compares the methods on the wines. The gap is $F(b_k) - F^*$ after $k$ sweeps, from $b_0 = 0$. The proximal gradient method uses the step $1/L$, where $L = 3.09$ is the largest eigenvalue of $X^{\mathsf T} X / n$. The smallest eigenvalue is 0.060.

::: figure fig:rgl-coordinate {fig=c5-rgl-coordinate width=0.85}
The gap $F(b_k) - F^*$ of the lasso on the training wines after $k$ sweeps from $b_0 = 0$, on a logarithmic scale. Coordinate descent with $\lambda = 0.03$ (solid) and $\lambda = 0.003$ (dashed), and the proximal gradient method with $\lambda = 0.003$ and the step $1/L$ (dotted).
:::

With $\lambda = 0.03$ coordinate descent has a gap below $10^{-11}$ after 14 sweeps. With $\lambda = 0.003$ it is slower: more coefficients are nonzero, among them the correlated pair of fixed acidity and density, and an exact step in one of them undoes part of the step in the other. The gap is $1.2 \cdot 10^{-9}$ after 30 sweeps and below $10^{-11}$ after 37. The proximal gradient method at the same cost per step still has a gap above $10^{-4}$ after 40 steps.

## Warm starts

We rarely want one weight. The path is a list of weights from $\lambda_{\max}$, the least weight with the solution 0 (@sec:rgl-path), down to $\lambda_{\max}/1000$, with 100 weights equally spaced on a logarithmic scale. Each solve starts from the solution of the weight before, as in @alg:prox-lasso-path. Nearby weights have nearby solutions, so each solve needs few sweeps. The method `Path` of `cd.go` does this with the tolerance $10^{-12}$, and at each of the 100 weights its result satisfies @eq:rgl-kkt to within $10^{-8}$.

::: check chk:rgl-coordinate
1. With standardized columns, $b = 0$ and $\lambda = 0.1$, what is the first update of a column with $x_j^{\mathsf T} y / n = 0.3$?
2. Why does the update add $a_j b_j$ to $x_j^{\mathsf T} r / n$?
3. Why does a warm start help more for a fine grid of weights than for a coarse one?
:::
