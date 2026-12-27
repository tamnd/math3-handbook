---
title: "A cube as an integral"
---

The variable $B_1^3$ depends on the whole path of $B$ only through its end. Is it a stochastic integral? Look at its best guess at time $s \le 1$, the martingale $M_s = \mathbb{E}[B_1^3 \mid \mathcal{F}_s]$. Write $B_1 = B_s + W$ with $W = B_1 - B_s$. Then $W$ is independent of $\mathcal{F}_s$ with the law $N(0, 1 - s)$, so $\mathbb{E}[W \mid \mathcal{F}_s] = 0$, $\mathbb{E}[W^2 \mid \mathcal{F}_s] = 1 - s$ and $\mathbb{E}[W^3 \mid \mathcal{F}_s] = 0$. Expanding the cube,
$$ M_s = \mathbb{E}[(B_s + W)^3 \mid \mathcal{F}_s] = B_s^3 + 3 (1 - s) B_s . $$ {#eq:mrep-cube-martingale}

So $M_s = f(s, B_s)$ with $f(s, x) = x^3 + 3 (1 - s) x$. This $f$ solves the backward heat equation @eq:itof-backward-heat: $\partial_s f = -3x$ and $\frac12 \partial_{xx} f = 3x$. Itô's formula with time (@cor:itof-time) leaves only the term with $dB$, and $f(0, 0) = 0$ and $f(1, x) = x^3$, so
$$ B_1^3 = \int_0^1 3 (B_s^2 + 1 - s) \, dB_s . $$ {#eq:mrep-cube}
The integrand $H_s = \partial_x f(s, B_s)$ is the slope of the best guess in the current position. The isometry @eq:itoi-isometry checks it: since $\mathbb{E} B_s^4 = 3 s^2$, $\mathbb{E} H_s^2 = 9 (2 s^2 + 1)$, and $\int_0^1 9 (2 s^2 + 1) \, ds = 15 = \mathbb{E} B_1^6$. The square is simpler: Itô's formula gives $B_1^2 = 1 + \int_0^1 2 B_s \, dB_s$. In both cases the constant is the mean, because $\int_0^1 H \, dB$ with $H \in L^2(B^1)$ has mean $0$.

::: example ex:mrep-cube (The cube along one path)
Take a path of $B$ on $[0, 1]$ with $1000$ steps from the generator of `examples/P6/representation` with the seed $2028$. It ends at $B_1 = 1.1448$, so $B_1^3 = 1.5002$. The left sums of $3 (B_{t_k}^2 + 1 - t_k)(B_{t_{k+1}} - B_{t_k})$ end at $1.5335$. The integrand starts at $3$, moves between $0.7174$ and $5.3052$, and ends at $3 B_1^2 = 3.9314$ (@fig:mrep-cube). It is large where the path is far from $0$. The gap $0.033$ is the error of the left sums, whose standard deviation on a grid of mesh $h$ is about $3 \sqrt h = 0.095$.
:::

::: figure fig:mrep-cube {fig=p6-mrep-cube width=0.95 panels=2}
(a) The path of @ex:mrep-cube, with $1000$ steps. (b) The integrand $3 (B_s^2 + 1 - s)$ along it, with a dotted line at its start $3$; it ends at $3 B_1^2 = 3.9314$.
:::

::: algorithm alg:mrep-leftsums (Left sums of an integrand)
The function `LeftSums` reads a path $b$ on the grid $t_k = k/n$ of $[0, 1]$ and an integrand $h(s, x)$, and returns the running sums of $h(t_k, b_k)(b_{k+1} - b_k)$, the elementary integrals of Chapter 2.

```go file=examples/P6/representation/representation.go region=leftsums
for k := 0; k < n; k++ {
    out[k+1] = out[k] + h(float64(k)*dt, b[k])*(b[k+1]-b[k])
}
```
:::

The method worked because $\mathbb{E}[B_1^3 \mid \mathcal{F}_s]$ was a smooth function of $(s, B_s)$. For the maximum $\max_{s \le 1} B_s$ the best guess depends on the past maximum too, not only on $(s, B_s)$. Is every square-integrable functional of the path a constant plus an integral against $B$? Section 8.2 proves that it is, and Section 8.6 shows that a coin tossed independently of $B$ is not such an integral.

::: check chk:mrep-opening
1. What are the constant and the integrand for $F = B_1$, and for $F = 5 + 2 B_{1/2}$?
2. Why is the constant $c$ in $F = c + \int_0^1 H \, dB$ always $\mathbb{E} F$ when $H \in L^2(B^1)$?
:::
