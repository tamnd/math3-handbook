---
title: Path-following for linear programs
---

For a linear program the barrier method has a sharper form. Take the standard form @eq:lpsx-standard and its dual @eq:lpsx-dual, with the dual slack $s = c - A^{\mathsf T} y$. Let $A$ have rank $m$. The barrier of $x \ge 0$ is $-\sum_j \log x_j$, and we write the parameter as $\mu = 1/t$, so that the centering problem is "minimize $\langle c, x \rangle - \mu \sum_j \log x_j$ subject to $Ax = b$". Its optimality conditions treat $x$, $y$ and $s$ alike.

::: proposition prop:ipm-relaxed-kkt (The central path of a linear program) {lean="none: the proof needs Lagrange multipliers for linear constraints with a long argument on the range of the transpose"}
Let $\mu > 0$ and $x > 0$ with $Ax = b$. Then $x$ minimizes $\langle c, x \rangle - \mu \sum_j \log x_j$ on $\{ Ax = b \}$ if and only if there are $y$ and $s$ with
$$ A^{\mathsf T} y + s = c , \qquad x_j s_j = \mu \quad (j = 1, \dots, n) . $$ {#eq:ipm-relaxed-kkt}
Then $s > 0$, and the gap @eq:lpsx-gap of the pair is $\langle c, x \rangle - \langle b, y \rangle = \langle x, s \rangle = n \mu$.
:::

::: proof
The function $F(x) = \langle c, x \rangle - \mu \sum_j \log x_j$ is convex, and its gradient is $c - \mu X^{-1} e$, with $X = \operatorname{diag}(x)$ and $e = (1, \dots, 1)$. The point $x$ minimizes $F$ on the affine set exactly when this gradient is orthogonal to the null space of $A$, that is when it lies in the range of $A^{\mathsf T}$. So $c - \mu X^{-1} e = A^{\mathsf T} y$ for some $y$. Put $s = \mu X^{-1} e$: then $A^{\mathsf T} y + s = c$ and $x_j s_j = \mu$, and conversely. The gap is $\langle c, x \rangle - \langle Ax, y \rangle = \langle x, c - A^{\mathsf T} y \rangle = \langle x, s \rangle$.
:::

So the central path is a curve of triples $(x(\mu), y(\mu), s(\mu))$, and the conditions @eq:ipm-relaxed-kkt are the KKT conditions of the linear program with complementary slackness $x_j s_j = 0$ relaxed to $x_j s_j = \mu$. For every point with $x, s > 0$ the number
$$ \mu = \frac{\langle x, s \rangle}{n} $$
is the duality measure. On the central path it is the parameter, and at a feasible point it is the gap divided by $n$. A **path-following method** keeps its iterates near the path and drives $\mu$ to $0$. It measures "near" as follows.

::: definition def:ipm-neighbourhood (The neighbourhood of the central path)
For $\theta \in (0, 1)$ the neighbourhood $\mathcal{N}_2(\theta)$ is the set of triples $(x, y, s)$ with $Ax = b$, $A^{\mathsf T} y + s = c$, $x > 0$, $s > 0$ and
$$ \lVert XSe - \mu e \rVert \le \theta \mu , $$
where $\mu = \langle x, s \rangle / n$ and $S = \operatorname{diag}(s)$.
:::

::: lean def:ipm-neighbourhood
:::

In $\mathcal{N}_2(\theta)$ each product $x_j s_j$ lies between $(1 - \theta) \mu$ and $(1 + \theta) \mu$. The wide neighbourhood asks only $x_j s_j \ge \gamma \mu$ for a small $\gamma$, and it allows much longer steps [@wright1997, Chapter 5].

## The Newton step

The equations of @eq:ipm-relaxed-kkt with the target $\sigma \mu$ in place of $\mu$, for a centering parameter $\sigma \in [0, 1]$, are $n + m + n$ equations in $(x, y, s)$. All of them are linear except $XSe = \sigma \mu e$. One Newton step from $(x, y, s)$ solves
$$ \begin{bmatrix} A & 0 & 0 \\ 0 & A^{\mathsf T} & I \\ S & 0 & X \end{bmatrix} \begin{bmatrix} \Delta x \\ \Delta y \\ \Delta s \end{bmatrix} = \begin{bmatrix} r_p \\ r_d \\ r_c \end{bmatrix} , $$ {#eq:ipm-newton-system}
with the residuals $r_p = b - Ax$, $r_d = c - A^{\mathsf T} y - s$ and $r_c = \sigma \mu e - XSe$. At a feasible point $r_p = 0$ and $r_d = 0$. The choice $\sigma = 1$ aims at the point of the path with the same $\mu$, and $\sigma = 0$ aims at the solution. The short-step method takes a $\sigma$ close to $1$ and the full step.

::: algorithm alg:ipm-short-step (Short-step path-following) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: a point $(x, y, s) \in \mathcal{N}_2(0.4)$ and a tolerance $\varepsilon > 0$.
1. set $\sigma = 1 - 0.4/\sqrt n$
2. while $\mu = \langle x, s \rangle / n \ge \varepsilon$:
3. | solve @eq:ipm-newton-system with $r_p = 0$, $r_d = 0$ and $r_c = \sigma \mu e - XSe$
4. | set $(x, y, s) = (x + \Delta x, y + \Delta y, s + \Delta s)$
:::

In `ShortStep` of `examples/C4/interior/` the loop body is

```go file=examples/C4/interior/primaldual.go region=short-step
rc := make([]float64, len(x)) // σμe − XSe
for j := range rc {
    rc[j] = sigma*mu - x[j]*s[j]
}
dx, dy, ds := Newton(lp.A, Factor(lp.A, x, s), x, s, zp, zd, rc) // rp = 0, rd = 0
x, y, s = step(x, 1, dx), step(y, 1, dy), step(s, 1, ds)
```

The function `Newton` solves @eq:ipm-newton-system by the normal equations of the Link section at the end of this chapter.

## The analysis

The step changes the products $x_j s_j$ by a linear part, which the system fixes, and by the second-order part $\Delta x_j \Delta s_j$. The analysis bounds the second-order part.

::: proposition prop:ipm-newton-stays-near (The second-order term) {lean="none: the norm bounds on the Newton step need a long chain of estimates that Mathlib does not have"}
Let $(x, y, s) \in \mathcal{N}_2(\theta)$, and let $(\Delta x, \Delta y, \Delta s)$ solve @eq:ipm-newton-system with $r_p = 0$, $r_d = 0$ and $r_c = \sigma \mu e - XSe$. Then $\langle \Delta x, \Delta s \rangle = 0$ and
$$ \lVert \Delta X \Delta S e \rVert \le \frac{\theta^2 + n (1 - \sigma)^2}{2^{3/2} (1 - \theta)} \, \mu . $$
:::

The plan of the proof has three steps, and @exr:ipm-newton-stays-near-proof asks for the details.

1. $A \Delta x = 0$ and $\Delta s = -A^{\mathsf T} \Delta y$ give $\langle \Delta x, \Delta s \rangle = 0$.
2. For vectors $u$ and $v$ with $\langle u, v \rangle \ge 0$, the bound $u_j v_j \le \frac14 (u_j + v_j)^2$ gives $\lVert UVe \rVert \le 2^{-3/2} \lVert u + v \rVert^2$, with $U = \operatorname{diag}(u)$ and $V = \operatorname{diag}(v)$. With $D = XS^{-1}$, apply it to $u = D^{-1/2} \Delta x$ and $v = D^{1/2} \Delta s$, for which $u + v = (XS)^{-1/2} r_c$ by the third row.
3. Since $\sum_j x_j s_j = n \mu$, the vectors $XSe - \mu e$ and $e$ are orthogonal, and $\lVert r_c \rVert^2 = \lVert XSe - \mu e \rVert^2 + n (1 - \sigma)^2 \mu^2 \le (\theta^2 + n(1 - \sigma)^2) \mu^2$. Divide by $\min_j x_j s_j \ge (1 - \theta) \mu$.

::: theorem thm:ipm-short-step (The short-step method) {lean="none: Mathlib has no convergence results for interior point methods"}
Let @alg:ipm-short-step start at $(x_0, y_0, s_0) \in \mathcal{N}_2(0.4)$ with the duality measure $\mu_0$. Then every iterate lies in $\mathcal{N}_2(0.4)$, the duality measure of the iterate $k$ is $\mu_k = \sigma^k \mu_0$, and $\mu_k < \varepsilon$ for every
$$ k \ge 2.5 \sqrt n \, \log \frac{\mu_0}{\varepsilon} . $$
:::

The plan of the proof has three steps, and @exr:ipm-short-step-proof asks for the details.

1. The third row of @eq:ipm-newton-system gives $(x_j + \Delta x_j)(s_j + \Delta s_j) = \sigma \mu + \Delta x_j \Delta s_j$. Summing over $j$ with $\langle \Delta x, \Delta s \rangle = 0$ gives $\mu_+ = \sigma \mu$, and so $X_+ S_+ e - \mu_+ e = \Delta X \Delta S e$.
2. With $\theta = 0.4$ and $n(1 - \sigma)^2 = 0.16$, @prop:ipm-newton-stays-near bounds $\lVert \Delta X \Delta S e \rVert$ by $0.1886 \mu$, which is at most $\theta \sigma \mu = \theta \mu_+$, since $\sigma \ge 0.6$. The same bound along the segment from $(x, s)$ to $(x_+, s_+)$ keeps all products positive, so $x_+ > 0$ and $s_+ > 0$.
3. $\sigma^k \le e^{-0.4 k / \sqrt n}$, and this is at most $\varepsilon / \mu_0$ for the stated $k$.

The bound grows like $\sqrt n$, and each step costs one linear system. @fig:ipm-short-step shows a run on a problem with $n = 2$, in the plane of the products $x_j s_j$.

::: figure fig:ipm-short-step {fig=c4-ipm-short-step width=0.75}
The short-step method on "minimize $x_1 + 2 x_2$ subject to $x_1 + x_2 = 1$, $x \ge 0$", from $x = (\frac12, \frac12)$, $y = -1$, $s = (2, 3)$. Each point is the pair of products $(x_1 s_1, x_2 s_2)$, on logarithmic axes. The dashed diagonal is the central path, and the tinted band is $\mathcal{N}_2(0.4)$. The method takes $22$ steps to $\mu < 10^{-3}$, and after the first step the points lie close to the diagonal.
:::

The guarantee is slow in practice. With $\sigma = 1 - 0.4/\sqrt n$ each step reduces $\mu$ by a small factor. Take the diet problem of Chapter 5 in standard form, with $n = 5$. The method starts at the point of the central path with $\mu = 1$ and takes $94$ steps to $\mu < 10^{-8}$, against the bound $103$ of the theorem (`TestShortStep`). @fig:ipm-gap compares this run with the method of the next section, which takes $6$ steps.

::: figure fig:ipm-gap {fig=c4-ipm-gap width=0.8}
The duality measure $\mu_k$ against the step $k$ on the diet problem, on a logarithmic scale. The first line is the short-step method from the central point with $\mu = 1$, a straight line of slope $\log \sigma$ with $\sigma = 0.821$. The marked points are Mehrotra's method of @sec:ipm-primal-dual from $x = s = e$, $y = 0$, which reaches $\mu \approx 4.9 \cdot 10^{-11}$ in $6$ steps.
:::

::: check chk:ipm-path-following
For the problem of @fig:ipm-short-step, check that the start lies in $\mathcal{N}_2(0.4)$, and compute $\sigma$ and the duality measure after $10$ steps. Then write the equations @eq:ipm-relaxed-kkt for this problem with the unknowns $x_1$, $x_2$ and $y$.
:::
