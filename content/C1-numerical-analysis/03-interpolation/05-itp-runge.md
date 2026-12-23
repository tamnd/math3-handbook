---
title: The Runge phenomenon and Chebyshev points
---

The Go example interpolates Runge's function $f(x) = 1/(1 + 25 x^2)$ on $[-1, 1]$ with degree $n = 10, 20, 40$. It prints $n$, the largest error on equally spaced nodes, the largest error on Chebyshev points, and two numbers $\Lambda_n$ that this section defines, one for each set of nodes:

```text
10  1.916e+00  1.322e-01  2.990e+01  2.4210
20  5.982e+01  1.774e-02  1.099e+04  2.8678
40  1.046e+05  3.399e-04  4.692e+09  3.3105
```

On equally spaced nodes the error grows without limit, although $f$ is analytic on the whole real line. This divergence near the ends of the interval is the **Runge phenomenon** [@runge1901]. The error formula @eq:itp-error shows part of the cause: the derivatives of $f$ grow like $(n + 1)! \, 5^{n + 1}$, and $\lvert \ell \rvert$ is large in the end gaps. The other part is that equispaced interpolation amplifies every error in its data, including the error of the best approximation and the rounding errors.

## The Lebesgue constant

::: definition def:itp-lebesgue-constant (Lebesgue function and Lebesgue constant)
Let $x_0, \dots, x_n$ be distinct points of $[a, b]$ with the Lagrange basis $\ell_0, \dots, \ell_n$. The **Lebesgue function** of the points is $\lambda_n(x) = \sum_{j = 0}^{n} \lvert \ell_j(x) \rvert$, and the **Lebesgue constant** is $\Lambda_n = \max_{x \in [a, b]} \lambda_n(x)$.
:::

::: lean def:itp-lebesgue-constant
:::

Let $I_n f$ be the interpolant of $f$ at the points. If every value $f_j$ is changed by at most $\varepsilon$, then $I_n f$ changes by $\sum_j \delta_j \ell_j$, which is at most $\Lambda_n \varepsilon$ in size, and some choice of signs reaches this. So $\Lambda_n$ is the norm of the linear map $I_n$ on $C[a, b]$ with the uniform norm: it is the condition number of interpolation. Since $\sum_j \ell_j = 1$, always $\Lambda_n \ge 1$. For the two points $a, b$ the functions $\ell_0, \ell_1$ are positive on $[a, b]$, so $\Lambda_1 = 1$.

::: theorem thm:itp-lebesgue (Lebesgue's inequality)
Let $p^*$ be a best approximation of $f \in C[a, b]$ in $\mathcal{P}_n$ in the uniform norm. Then
$$ \lVert f - I_n f \rVert_\infty \le (1 + \Lambda_n) \, \lVert f - p^* \rVert_\infty . $$ {#eq:itp-lebesgue}
:::

::: proof
The map $I_n$ reproduces $\mathcal{P}_n$, so $I_n p^* = p^*$. Then $f - I_n f = (f - p^*) - I_n (f - p^*)$, and $\lVert I_n g \rVert_\infty \le \Lambda_n \lVert g \rVert_\infty$ for every $g$.
:::

::: lean thm:itp-lebesgue
:::

By the Weierstrass theorem (@thm:weierstrass-approximation), $\lVert f - p^* \rVert_\infty \to 0$. So interpolation is nearly as good as the best approximation when $\Lambda_n$ is small. @fig:itp-lebesgue compares the Lebesgue functions of two sets of 10 points.

::: figure fig:itp-lebesgue {fig=c1-itp-lebesgue width=0.9}
The Lebesgue functions of 10 points on $[-1, 1]$. Black: equally spaced points, with $\Lambda_9 = 17.85$ reached in the end gaps. Accent: Chebyshev points, with $\Lambda_9 = 2.36$ and arches of nearly equal height. Both functions equal $1$ at their own nodes.
:::

As $n$ grows, the two constants behave in different ways [@trefethen2019, Chapter 15]. For equally spaced points
$$ \Lambda_n \sim \frac{2^{n + 1}}{e \, n \log n} , $$
and for the Chebyshev points of the next subsection
$$ \Lambda_n = \frac{2}{\pi} \log n + 0.9625 + O(n^{-1}), \qquad \Lambda_n \le \frac{2}{\pi} \log(n + 1) + 1 . $$
@fig:itp-lebesgue-growth shows both. No set of points does much better than Chebyshev points: for any $n + 1$ points, $\Lambda_n \ge \frac{2}{\pi} \log(n + 1) + 0.52$. So $\Lambda_n \to \infty$ for every choice of nodes, and for every fixed family of nodes there is a continuous $f$ whose interpolants do not converge. This does not contradict the Weierstrass theorem: good polynomials exist, but interpolation in fixed nodes need not find them.

::: figure fig:itp-lebesgue-growth {fig=c1-itp-lebesgue-growth width=0.9}
The Lebesgue constant $\Lambda_n$ against $n$, on a scale of powers of ten. Black dots: equally spaced points, about $4 \cdot 10^{12}$ at $n = 50$. Accent dots: Chebyshev points, below $3.5$. The dashed curves are the two asymptotic formulas.
:::

## Chebyshev points

::: definition def:itp-chebyshev-points (Chebyshev points)
The **Chebyshev points** of degree $n$ are $x_j = \cos(j \pi/n)$, $j = 0, \dots, n$, on $[-1, 1]$. On $[a, b]$ they are $\frac{a + b}{2} + \frac{b - a}{2} \cos(j \pi/n)$.
:::

::: lean def:itp-chebyshev-points
:::

They are the projections onto the axis of $n + 1$ equally spaced points on the upper half of the unit circle, as @fig:itp-chebyshev-points shows. They are also the points where the Chebyshev polynomial $T_n(\cos \theta) = \cos n \theta$ takes its extreme values $\pm 1$. Near the ends the gaps are about $\pi^2/(2 n^2)$; in the middle they are about $\pi/n$.

::: figure fig:itp-chebyshev-points {fig=c1-itp-chebyshev-points width=0.7}
The Chebyshev points for $n = 10$. Eleven points divide the upper half circle into arcs of $\pi/10$; their projections (accent) crowd toward $\pm 1$.
:::

::: proposition prop:itp-weights-chebyshev (Node polynomial and weights of Chebyshev points) {lean="none: the statement uses the barycentric weights of the Chebyshev points, which this library has not stated yet"}
For the Chebyshev points of degree $n \ge 1$ and $x = \cos \theta$,
$$ \ell(x) = -2^{1 - n} \sin \theta \, \sin n \theta , $$
so $\lvert \ell(x) \rvert \le 2^{1 - n}$ on $[-1, 1]$. The barycentric weights are proportional to $(-1)^{j} \delta_j$, with $\delta_0 = \delta_n = \frac{1}{2}$ and $\delta_j = 1$ otherwise.
:::

::: proof
The function $U(\cos \theta) = \sin n \theta/\sin \theta$ is a polynomial in $\cos \theta$ of degree $n - 1$ with leading coefficient $2^{n - 1}$, by induction from $\sin (k + 1) \theta + \sin (k - 1) \theta = 2 \cos \theta \sin k \theta$. Its zeros are $x_1, \dots, x_{n - 1}$. So $\ell(x) = 2^{1 - n} (x^2 - 1) \, U(x)$, and $x^2 - 1 = -\sin^2 \theta$ gives the formula. Next, $dx/d\theta = -\sin \theta$ gives
$$ \ell'(x) = 2^{1 - n} \, \frac{\cos \theta \, \sin n \theta + n \sin \theta \cos n \theta}{\sin \theta} . $$
At $\theta_j = j \pi/n$ with $0 < j < n$ we have $\sin n \theta_j = 0$ and $\cos n \theta_j = (-1)^{j}$, so $\ell'(x_j) = 2^{1 - n} n (-1)^{j}$. As $\theta \to 0$ the fraction tends to $2n$, and as $\theta \to \pi$ it tends to $2n (-1)^{n}$. Since $w_j = 1/\ell'(x_j)$, all weights are $2^{n - 1}/n$ times $(-1)^{j} \delta_j$.
:::

The common factor cancels in the second barycentric formula @eq:itp-bary, so the weights $(-1)^{j} \delta_j$ cost nothing to compute and never overflow. The bound $2^{1 - n}$ is the height of the highest Chebyshev arch in @fig:itp-node-polynomial. The program makes the points from 1 down to $-1$; `ChebyshevWeights` returns $(-1)^{j} \delta_j$.

```go file=examples/C1/interp/interp.go region=chebyshev-points
x := make([]float64, n+1)
for j := 0; j <= n; j++ {
    x[j] = math.Cos(float64(j) * math.Pi / float64(n))
}
return x
```

The weights also give a proof that $\Lambda_n$ grows only like $\log n$.

::: proposition prop:itp-chebyshev-log (A logarithmic bound) {lean="none: the proof needs a bound of a sum of cotangents by a logarithm, and it is long"}
For the Chebyshev points of degree $n \ge 1$, $\Lambda_n \le 2 \log n + 2 + 2\pi$.
:::

::: proof
Let $x = \cos \theta$ with $0 \le \theta \le \pi$. By @eq:itp-lj-from-ell and the proposition above, $\lvert \ell_j(x) \rvert = \delta_j \lvert \sin \theta \sin n \theta \rvert / (n \lvert \cos \theta - \cos \theta_j \rvert)$. Write $\cos \theta - \cos \theta_j = -2 \sin \frac{\theta + \theta_j}{2} \sin \frac{\theta - \theta_j}{2}$. Since $\sin$ is concave on $[0, \pi]$, $\sin \frac{\theta + \theta_j}{2} \ge \frac{1}{2} \sin \theta$. With $\lvert \sin (t/2) \rvert \ge \lvert t \rvert/\pi$ for $\lvert t \rvert \le \pi$, this gives
$$ \lvert \ell_j(x) \rvert \le \frac{\pi \lvert \sin n \theta \rvert}{n \lvert \theta - \theta_j \rvert} . $$
Also $\lvert \sin n \theta \rvert = \lvert \sin n (\theta - \theta_j) \rvert \le n \lvert \theta - \theta_j \rvert$. Put $s = n \theta/\pi$; then $\lvert \ell_j(x) \rvert \le \min(\pi, 1/\lvert s - j \rvert)$. The two indices $j$ next to $s$ give at most $2\pi$. On each side the other indices have $\lvert s - j \rvert \ge 1, 2, \dots$, so they give at most $2 (1 + \frac{1}{2} + \dots + \frac{1}{n}) \le 2 (1 + \log n)$.
:::

The program finds $\Lambda_n$ by sampling $\lambda_n$ in every gap and refining the largest sample by golden section search.

```go file=examples/C1/interp/interp.go region=lebesgue
w := Weights(x)
f := func(t float64) float64 { return LebesgueFunction(x, w, t) }
for i := 0; i+1 < len(x); i++ {
    h := (x[i+1] - x[i]) / float64(m)
    best := 1
    for k := 1; k < m; k++ {
        if f(x[i]+float64(k)*h) > f(x[i]+float64(best)*h) {
            best = k
        }
    }
    a, b := x[i]+float64(best-1)*h, x[i]+float64(best+1)*h
    g := (math.Sqrt(5) - 1) / 2
    for b-a > 1e-13*(1+math.Abs(a)) { // golden section on [a, b]
        c, d := b-g*(b-a), a+g*(b-a)
        if f(c) > f(d) {
            b = d
        } else {
            a = c
        }
    }
    if v := f((a + b) / 2); v > lam {
        lam, at = v, (a+b)/2
    }
}
return lam, at
```

## Convergence on Chebyshev points

On Chebyshev points the Runge phenomenon disappears. If $f$ is analytic in a neighbourhood of $[-1, 1]$, the error falls like $\rho^{-n}$, where $\rho > 1$ depends on the distance to the nearest singularity; Chapter 4 proves this. For Runge's function the poles at $\pm i/5$ give $\rho = \frac{1}{5} + \sqrt{1 + 1/25} \approx 1.22$. For a function with less smoothness, @eq:itp-lebesgue and the rate of the best approximation still give convergence: for $f(x) = \lvert x \rvert$ the error is about $0.6/n$. @fig:itp-convergence shows the three cases.

::: figure fig:itp-convergence {fig=c1-itp-convergence width=0.9}
The largest error of interpolation of degree $n$ on $[-1, 1]$, on a scale of powers of ten. Black dots: Runge's function on equispaced points, above $10^{8}$ at $n = 60$. Accent dots: Runge's function on Chebyshev points, falling with the slope of the dashed line $\rho^{-n}$ to the rounding level near $10^{-15}$. Hollow dots: $\lvert x \rvert$ on Chebyshev points, about $0.6/n$.
:::

A non-example: more points need not help, even on Chebyshev points. Since $\Lambda_n \to \infty$ for every family of nodes, there is a continuous $f$ whose interpolants on Chebyshev points do not converge. Such an $f$ cannot be Lipschitz continuous, by @eq:itp-lebesgue, @prop:itp-chebyshev-log and the bound $\lVert f - p^* \rVert_\infty = O(1/n)$ for Lipschitz $f$ (Jackson's theorem). For the functions of practice, the barycentric formula on Chebyshev points is stable for $n$ in the thousands [@higham2004], and it is the standard way to interpolate on an interval.

::: pitfall pit:itp-equispaced-data
Data on an equally spaced grid is common. Do not fit one polynomial of high degree through it: $\Lambda_n$ grows like $2^{n}$, so even the rounding errors of the data are amplified by $10^{9}$ at $n = 40$. Use a spline (@sec:itp-splines) or a polynomial of low degree on each piece instead.
:::

::: check chk:itp-runge
1. Show that $\Lambda_n \ge 1$ for every set of points.
2. Give the Chebyshev points of degree 2 and their barycentric weights, and write the interpolant of $f$ at them.
3. By @eq:itp-lebesgue, how much worse than the best approximation of degree 40 can interpolation on 41 Chebyshev points be?
:::
