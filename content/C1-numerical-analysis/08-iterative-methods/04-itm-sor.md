---
title: Successive over-relaxation
---

At each point Gauss-Seidel moves $x_i$ towards the value that makes equation $i$ hold. Because the error is smooth, the neighbours are wrong by about the same amount as the point itself, and the move falls short. The remedy, found by Frankel and by Young around 1950 [@frankel1950; @young1954], is to go further than Gauss-Seidel says.

## The method

::: definition def:itm-sor (Successive over-relaxation)
Let $A$ have a nonzero diagonal and let $\omega$ be a real number. The method of **successive over-relaxation** (SOR) with the [relaxation parameter]{.idx} $\omega$ computes, for $i = 1, \dots, n$ in turn,
$$ (x_{k + 1})_i = (x_k)_i + \omega \bigl( \tilde{x}_i - (x_k)_i \bigr) , \qquad \tilde{x}_i = \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j < i} a_{ij} (x_{k + 1})_j - \sum_{j > i} a_{ij} (x_k)_j \Bigr) . $$ {#eq:itm-sor}
:::

::: lean def:itm-sor
:::

Here $\tilde{x}_i$ is the Gauss-Seidel value, and SOR moves the fraction $\omega$ of the way to it. For $\omega = 1$ it is Gauss-Seidel, for $\omega > 1$ it overshoots, and for $\omega < 1$ it is called under-relaxation. Multiply @eq:itm-sor by $a_{ii}$ and collect the new values on the left:
$$ (D - \omega L) x_{k + 1} = \bigl( (1 - \omega) D + \omega U \bigr) x_k + \omega b . $$
So SOR is the splitting with $M = \frac{1}{\omega} D - L$, and its iteration matrix is
$$ G_\omega = (D - \omega L)^{-1} \bigl( (1 - \omega) D + \omega U \bigr) . $$ {#eq:itm-sor-matrix}
The code is one line longer than Gauss-Seidel. In the row by row order, the neighbours below and to the left already hold new values when a point is updated:

```go file=examples/C1/iterative/iterative.go region=sor
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        k := i*m + j
        s := h2 * b[k]
        if i > 0 {
            s += x[k-m] // already new
        }
        if i < m-1 {
            s += x[k+m] // still old
        }
        if j > 0 {
            s += x[k-1] // already new
        }
        if j < m-1 {
            s += x[k+1] // still old
        }
        x[k] += omega * (s/4 - x[k]) // omega = 1 is Gauss-Seidel
    }
}
```

A step costs about $8n$ flops, as against $6n$ for Gauss-Seidel. Example: on the model problem with $m = 16$, Gauss-Seidel needs 533 steps to reduce the residual by $10^{8}$, and SOR with $\omega = 1.69$ needs 64.

Non-example: SOR with $\omega = 2$ is not a convergent method for any symmetric positive definite matrix, and $\omega \le 0$ is not either. The next result shows why.

## Which parameters can work

::: proposition prop:itm-kahan-bound (Kahan's bound) {lean="none: the proof needs the determinant of the SOR matrix as the product of its eigenvalues with multiplicity, and it is long"}
For every $A$ with a nonzero diagonal and every $\omega$, $\rho(G_\omega) \ge \lvert \omega - 1 \rvert$. So SOR can converge for every start only if $0 < \omega < 2$.
:::

::: proof
The matrices $D - \omega L$ and $(1 - \omega) D + \omega U$ are triangular, with the diagonals $D$ and $(1 - \omega) D$. So
$$ \det G_\omega = \frac{\det\bigl( (1 - \omega) D \bigr)}{\det D} = (1 - \omega)^{n} . $$
The determinant is the product of the $n$ eigenvalues, so at least one of them has $\lvert \lambda \rvert \ge \lvert 1 - \omega \rvert$. If $\omega \le 0$ or $\omega \ge 2$, then $\rho(G_\omega) \ge 1$, and @thm:itm-splitting-converges gives a start for which SOR does not converge.
:::

For symmetric positive definite matrices, the condition is also enough. The proof is the one of @prop:itm-gauss-seidel-spd with one more parameter.

::: theorem thm:itm-ostrowski-reich (Ostrowski-Reich theorem) {lean="none: the proof needs the energy norm of a positive definite matrix and the spectral radius of a matrix, and it is long"}
If $A$ is real symmetric positive definite and $0 < \omega < 2$, then $\rho(G_\omega) < 1$, and SOR converges for every start.
:::

::: proof
As before $U = L^{\mathsf T}$. Let $G_\omega v = \lambda v$ with $v \ne 0$, put $\delta = v^{*} D v > 0$ and $\alpha = v^{*} L v = a + \mathrm{i} c$, so that $v^{*} L^{\mathsf T} v = \bar{\alpha}$ and $v^{*} A v = \delta - 2a > 0$. Multiply $\bigl( (1 - \omega) D + \omega L^{\mathsf T} \bigr) v = \lambda (D - \omega L) v$ by $v^{*}$:
$$ (1 - \omega) \delta + \omega \bar{\alpha} = \lambda (\delta - \omega \alpha) . $$
Call the left side $p$ and the factor on the right $q$. Both have the imaginary part $-\omega c$, so
$$ \lvert q \rvert^{2} - \lvert p \rvert^{2} = (\delta - \omega a)^{2} - \bigl( (1 - \omega) \delta + \omega a \bigr)^{2} . $$
This is a difference of two squares. Its factors are $\delta - \omega a - (1 - \omega)\delta - \omega a = \omega(\delta - 2a)$ and $\delta - \omega a + (1 - \omega)\delta + \omega a = (2 - \omega)\delta$. So
$$ \lvert q \rvert^{2} - \lvert p \rvert^{2} = \omega (2 - \omega) \, \delta \, (\delta - 2a) > 0 . $$
In particular $q \ne 0$, so $\lambda = p/q$ and $\lvert \lambda \rvert < 1$.
:::

The theorem is due to Reich for $\omega = 1$ and to Ostrowski for all $\omega$ in $(0, 2)$ [@reich1949; @ostrowski1954].

## The best parameter

For the model problem, the level argument of @prop:itm-model-rates gives an exact relation between the eigenvalues of SOR and of Jacobi.

::: proposition prop:itm-optimal-omega (Young's relation and the optimal parameter) {lean="none: the proof needs all the eigenvalues of the model problem and Young's relation for consistently ordered matrices, and it is long"}
Consider the model problem in the row by row order, and let $0 < \omega < 2$, $\omega \ne 1$.

1. A number $\lambda \ne 0$ is an eigenvalue of $G_\omega$ exactly when $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} \mu^{2}$ for an eigenvalue $\mu$ of $G_J$.
2. With $\bar{\mu} = \rho(G_J) = \cos \pi h$, the spectral radius $\rho(G_\omega)$ is least at
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sqrt{1 - \bar{\mu}^{2}}} = \frac{2}{1 + \sin \pi h} , \qquad \rho(G_{\omega_{\mathrm{opt}}}) = \omega_{\mathrm{opt}} - 1 = \frac{1 - \sin \pi h}{1 + \sin \pi h} . $$ {#eq:itm-omega-opt}
:::

::: proof
1. With $B_L = D^{-1} L$ and $B_U = D^{-1} U$, we have $\lambda (D - \omega L) - (1 - \omega) D - \omega U = D \bigl( (\lambda + \omega - 1) I - \omega (\lambda B_L + B_U) \bigr)$. Choose $t$ with $t^{2} = \lambda$. In the proof of @prop:itm-model-rates we saw that $\lambda B_L + B_U$ is similar to $t\, G_J$. So $\lambda$ is an eigenvalue of $G_\omega$ exactly when $\lambda + \omega - 1 = \omega t \mu$ for an eigenvalue $\mu$ of $G_J$. Since $\pm\mu$ are both eigenvalues, this is the same as $(\lambda + \omega - 1)^{2} = \omega^{2} \lambda \mu^{2}$.

2. Fix an eigenvalue $\mu \in [0, \bar{\mu}]$, and write the relation of item 1 as a quadratic equation for $t = \sqrt{\lambda}$:
$$ t^{2} - \omega \mu t + (\omega - 1) = 0 . $$
Its discriminant $\omega^{2} \mu^{2} - 4(\omega - 1)$ vanishes at $\omega_\mu = 2 / (1 + \sqrt{1 - \mu^{2}})$. For $\omega \ge \omega_\mu$ the two roots are complex conjugate, with the product $\omega - 1$, so $\lvert \lambda \rvert = \lvert t \rvert^{2} = \omega - 1$. For $\omega < \omega_\mu$ the roots are real, and the larger one is $t = \frac{1}{2} \bigl( \omega\mu + \sqrt{\omega^{2}\mu^{2} - 4(\omega - 1)} \bigr)$. This root grows with $\mu$, so $\rho(G_\omega)$ is given by $\mu = \bar{\mu}$, and $\omega_{\bar{\mu}}$ is the largest of the $\omega_\mu$. On $[\omega_{\bar{\mu}}, 2)$ every eigenvalue has $\lvert \lambda \rvert \le \omega - 1$, with equality for $\mu = \bar{\mu}$, so $\rho(G_\omega) = \omega - 1$ increases there. On $(0, \omega_{\bar{\mu}})$ the root $t^{2}$ decreases as $\omega$ grows, which is a calculus exercise [@young1954, Section 4]. So the least value is at $\omega_{\bar{\mu}}$, which is @eq:itm-omega-opt with $\sqrt{1 - \cos^{2} \pi h} = \sin \pi h$.
:::

The relation holds for every consistently ordered matrix whose Jacobi eigenvalues are real, and Young proved it in this generality in his thesis of 1950 [@young1954]. @fig:itm-sor-omega shows $\rho(G_\omega)$ for $h = 1/16$. The curve has a sharp corner at $\omega_{\mathrm{opt}} \approx 1.67$.

::: figure fig:itm-sor-omega {fig=c1-itm-sor-omega width=0.8}
The spectral radius of SOR against $\omega$ for the model problem with $h = 1/16$. The curve is Young's formula from @prop:itm-optimal-omega, and the dots are the largest eigenvalues of $G_\omega$ computed with numpy for $m = 15$. At $\omega = 1$ (Gauss-Seidel) the radius is $\cos^{2}(\pi/16) \approx 0.96$; at $\omega_{\mathrm{opt}} \approx 1.67$ (dashed) it is about $0.67$.
:::

Since the curve is steep on the left, it is better to guess $\omega$ a little too large than a little too small. For $h = 1/16$, $\omega = 1.6$ gives $\rho \approx 0.83$, while $\omega = 1.75$ gives $0.75$.

For small $h$, $\sin \pi h \approx \pi h$, and
$$ \rho(G_{\omega_{\mathrm{opt}}}) \approx 1 - 2\pi h . $$
The gap $1 - \rho$ is of order $h$ for SOR and of order $h^{2}$ for Gauss-Seidel. @fig:itm-spectral-radius shows the three gaps on log scales. For $h = 1/1{,}000$ one step of optimal SOR is worth about $2/(\pi h) \approx 640$ Gauss-Seidel steps.

::: figure fig:itm-spectral-radius {fig=c1-itm-spectral-radius width=0.8}
The gap $1 - \rho$ against $h$ on log scales for Jacobi ($1 - \cos \pi h$), Gauss-Seidel ($1 - \cos^{2} \pi h$) and SOR with $\omega_{\mathrm{opt}}$ ($1 - \rho \approx 2\pi h$). The points are computed eigenvalues for $m = 3$, 7 and 15. The slopes are 2, 2 and 1, so the steps grow like $h^{-2}$ for the first two methods and like $h^{-1}$ for SOR.
:::

Halving $h$ now doubles the number of steps: for $m = 16, 32, 64, 128$ the Go code takes 64, 124, 248 and 501 SOR steps. The total work is of order $n h^{-1} = n^{3/2}$, with no extra storage. Outside the model problem one must estimate $\omega_{\mathrm{opt}}$.

::: pitfall pit:itm-sor-count
The count 64 for $m = 16$ is larger than @eq:itm-steps predicts: $\rho = 0.69$ suggests about 50 steps for eight digits. At $\omega_{\mathrm{opt}}$ the two roots of the quadratic coincide, $G_\omega$ is not diagonalizable, and the error behaves like $k \rho^{k}$ rather than $\rho^{k}$. The spectral radius is the right guide for the long run, but the first steps can be slower (@pit:itm-transient).
:::

::: check chk:itm-sor
1. What is $\det G_\omega$ for $\omega = 1.5$ and $n = 4$? What does this say about $\rho(G_\omega)$?
2. Compute $\omega_{\mathrm{opt}}$ and $\rho$ for $h = 1/100$. About how many steps give eight digits?
3. Why is SOR with $\omega_{\mathrm{opt}}$ still not enough for a grid with $m = 10^{4}$?
:::
