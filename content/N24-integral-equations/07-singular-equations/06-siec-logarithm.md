---
title: The logarithmic kernel
---

A thin metal strip lies on the interval $[-1, 1]$ of the plane and carries electric charges. How do the charges arrange themselves if the strip has the potential $f$? The potential of a unit charge at $t$ is a multiple of $-\log|x - t|$ (Chapter 5). So we have to solve
$$ (L\varphi)(x) = -\frac1\pi \int_{-1}^1 \log|x - t| \, \varphi(t) \, dt = f(x) \qquad (-1 < x < 1) . $$ {#eq:siec-symm}
This is an equation of the first kind with a weak singularity, and $L$ is a compact operator. An equation of this form on an interval or on a closed curve is **Symm's equation**. G. T. Symm used it in 1963 to solve potential problems on a computer [@symm1963]. On an interval it is also named after Torsten Carleman, who solved it by a formula in 1922 [@carleman1922].

The equation is close to the last section, since the derivative of $-\log|x - t|$ with respect to $x$ is $\frac{1}{t - x}$.

## Chebyshev polynomials again

On the circle the logarithm has a simple Fourier series. For $0 < r < 1$ the real part of $-\log(1 - z) = \sum \frac{z^n}{n}$ at $z = re^{iu}$ is $-\log|1 - re^{iu}| = \sum_{n \ge 1} \frac{r^n}{n} \cos nu$. Let $r \to 1$. The left side converges in $L^2(-\pi, \pi)$ by dominated convergence, because $|1 - e^{iu}| \le |1 - re^{iu}| + (1 - r) \le 2|1 - re^{iu}|$. So
$$ -\log \Big| 2 \sin \frac u2 \Big| = -\log|1 - e^{iu}| = \sum_{n=1}^\infty \frac{\cos nu}{n} \quad \text{in } L^2(-\pi, \pi) . $$ {#eq:siec-log-series}
For the logarithmic operator $S_0$ of @eq:layr-single on the unit circle this means
$$ S_0 e^{ins} = \frac{1}{2|n|} \, e^{ins} \quad (n \ne 0) , \qquad S_0 1 = 0 , $$ {#eq:siec-log-circle}
as in @ex:layr-single-circle. In this section $S_0$ is always the operator of Chapter 5.

::: proposition prop:siec-log-chebyshev (The logarithm and Chebyshev polynomials) {lean="none: an integral with a logarithm that Mathlib does not have"}
1. For $-1 \le x \le 1$
$$ -\frac1\pi \int_{-1}^1 \log|x - t| \, \frac{T_n(t)}{\sqrt{1 - t^2}} \, dt = \begin{cases} \log 2 & \text{if } n = 0 , \\ \dfrac{T_n(x)}{n} & \text{if } n \ge 1 . \end{cases} $$ {#eq:siec-log-chebyshev}
2. $L$ is a bounded operator from $\mathcal{L}$ to $C[-1, 1]$. For $\varphi \in \mathcal{L}$ and $x, y \in (-1, 1)$
$$ (L\varphi)(x) - (L\varphi)(y) = \int_y^x (T\varphi)(v) \, dv . $$ {#eq:siec-log-derivative}
So $(L\varphi)' = T\varphi$ at each point if $\varphi$ is also locally Hölder continuous.
:::

::: proof
*Part 1.* Let $x = \cos\theta_0$ and $t = \cos\theta$. Then
$$ |\cos\theta_0 - \cos\theta| = \frac12 \, \Big| 2 \sin \frac{\theta - \theta_0}{2} \Big| \, \Big| 2 \sin \frac{\theta + \theta_0}{2} \Big| . $$
With the even function $h$ of @eq:siec-even this gives
$$ (L\varphi)(\cos\theta_0) = \frac{\log 2}{\pi} \int_0^\pi h(\theta) \, d\theta - \frac1\pi \int_{-\pi}^\pi \log \Big| 2 \sin \frac{\theta - \theta_0}{2} \Big| \, h(\theta) \, d\theta . $$ {#eq:siec-log-to-circle}
The last term is $2(S_0h)(\theta_0)$ on the unit circle. For $\varphi = \frac{T_n}{\sqrt{1 - t^2}}$ we have $h(\theta) = \cos n\theta$. If $n = 0$, the first term is $\log 2$ and the second one is 0. If $n \ge 1$, the first term is 0 and the second one is $\frac1n \cos n\theta_0$.

*Part 2.* By @eq:siec-log-to-circle and the inequality of Cauchy and Schwarz $|L\varphi| \le M \lVert \varphi \rVert_{\mathcal{L}}$, since the logarithm is square-integrable and has the same norm for all $\theta_0$. For a finite sum $\varphi = \frac{1}{\sqrt{1 - t^2}} \sum a_n T_n$ part 1 shows that $L\varphi$ is a polynomial with the derivative $\sum_{n \ge 1} \frac{a_n}{n} T_n' = \sum_{n \ge 1} a_n U_{n-1} = T\varphi$. Here $T_n' = nU_{n-1}$ follows from $T_n(\cos\theta) = \cos n\theta$. So @eq:siec-log-derivative holds for finite sums. These are dense in $\mathcal{L}$, and both sides are continuous in $\varphi$, because $\int |T\varphi| \le \sqrt\pi \, \lVert T\varphi \rVert_{\mathcal{L}}$. If $\varphi$ is locally Hölder continuous, then $T\varphi$ is continuous by @lem:siec-principal-value, and we can differentiate.
:::

So the density $\frac{1}{\pi\sqrt{1 - t^2}}$ with the total charge 1 has a constant potential on the strip. It is the equilibrium density of the interval. The charges crowd at the ends (@fig:siec-log).

::: figure fig:siec-log {fig=n24-siec-log width=0.95}
Left: the density $\frac{1}{\sqrt{1 - t^2}}$. Right: its logarithmic potential $L\varphi$ on the line. It has the constant value $\log 2$ on the interval, and it falls outside. @exr:siec-log-outside asks for the formula outside.
:::

## The exceptional length

On an interval of another length a number appears that is not a matter of scale only. Let $J = [c - h, c + h]$ have the length $\ell = 2h$. We look for densities $\varphi$ on $J$ with
$$ \int_J |\varphi(t)|^2 \sqrt{h^2 - (t - c)^2} \, dt < \infty . $$ {#eq:siec-interval-class}

::: theorem thm:siec-symm (Symm's equation on an interval) {lean="none: rests on prop:siec-log-chebyshev"}
Let $f$ be a function on $J$ of the form
$$ f(x) = \sum_{n=0}^\infty f_n \, T_n \Big( \frac{x - c}{h} \Big) , \qquad \sum_{n=1}^\infty n^2 |f_n|^2 < \infty . $$ {#eq:siec-symm-data}
Consider the equation
$$ -\frac1\pi \int_J \log|x - t| \, \varphi(t) \, dt = f(x) \qquad (x \in J) $$ {#eq:siec-symm-interval}
for functions $\varphi$ with @eq:siec-interval-class.

1. If $\ell \ne 4$, there is exactly one solution,
$$ \varphi(t) = \frac{1}{\sqrt{h^2 - (t - c)^2}} \bigg( \frac{f_0}{\log(4/\ell)} + \sum_{n=1}^\infty n f_n \, T_n \Big( \frac{t - c}{h} \Big) \bigg) . $$ {#eq:siec-symm-solution}
2. If $\ell = 4$, there is a solution if and only if $f_0 = 0$, that is,
$$ \int_J \frac{f(t)}{\sqrt{4 - (t - c)^2}} \, dt = 0 . $$ {#eq:siec-symm-condition}
The solutions are then $\varphi(t) = \dfrac{1}{\sqrt{4 - (t - c)^2}} \Big( C + \sum_{n \ge 1} n f_n \, T_n \big( \frac{t - c}{2} \big) \Big)$ with an arbitrary $C$.
3. If $f$ is not of the form @eq:siec-symm-data, there is no solution with @eq:siec-interval-class.
:::

::: proof
Put $x = c + hu$, $t = c + hv$ and $\chi(v) = h \, \varphi(c + hv)$. Then @eq:siec-interval-class says that $\chi \in \mathcal{L}$, and the left side of @eq:siec-symm-interval is
$$ -\frac1\pi \int_{-1}^1 \big( \log h + \log|u - v| \big) \chi(v) \, dv = -\frac{\log h}{\pi} \int_{-1}^1 \chi \, dv + (L\chi)(u) . $$
Let $\chi = \frac{1}{\sqrt{1 - v^2}} \sum a_n T_n$. By @eq:siec-mean and @prop:siec-log-chebyshev the left side is
$$ a_0 \log \frac2h + \sum_{n=1}^\infty \frac{a_n}{n} \, T_n(u) , $$ {#eq:siec-symm-diagonal}
where the sum converges uniformly, since $L$ is bounded from $\mathcal{L}$ to $C[-1, 1]$. With $u = \cos\theta$ this is a Fourier series, so the function determines the coefficients. Hence $\varphi$ is a solution if and only if $f$ has an expansion with $f_0 = a_0 \log \frac2h$ and $f_n = \frac{a_n}{n}$ for $n \ge 1$. We have $\sum |a_n|^2 < \infty$ exactly when $\sum n^2|f_n|^2 < \infty$, and $\log\frac2h = \log\frac4\ell$ is 0 only for $\ell = 4$. This gives all three parts. The condition $f_0 = 0$ is @eq:siec-symm-condition by the formula $f_0 = \frac1\pi \int_0^\pi f(c + h\cos\theta) \, d\theta$.
:::

Why 4? The density $\frac{1}{\pi\sqrt{h^2 - (t - c)^2}}$ has the total charge 1. By @eq:siec-symm-diagonal with $a_0 = \frac1\pi$ its potential on $J$ in the sense of Chapter 5, with the factor $\frac{1}{2\pi}$, is $\frac{1}{2\pi} \log\frac2h$. This is a constant. Chapter 5 defines the capacity only for closed curves. We define the capacity of an interval in the same way, by @eq:layr-capacity. Then
$$ c(J) = \frac h2 = \frac\ell4 . $$ {#eq:siec-interval-capacity}
So the exceptional interval is the one with the capacity 1, as for closed curves in @thm:layr-equilibrium. @exr:siec-capacity finds the same number from ellipses.

::: example ex:siec-symm (Three intervals)
*The interval $[-1, 1]$ with $f = 1$.* Here $\ell = 2$ and $f_0 = 1$, so $\varphi(t) = \dfrac{1}{\log 2 \, \sqrt{1 - t^2}}$. The total charge is $\frac{\pi}{\log 2} = 4.5324$.

*The interval $[-2, 2]$ with $f = 1$.* Here $\ell = 4$ and $f_0 = 1 \ne 0$. There is no solution. The charge that solves the equation on a shorter interval, $\frac{\pi}{\log(4/\ell)}$, grows without a bound as $\ell \to 4$.

*The interval $[-2, 2]$ with $f(x) = x$.* Now $f = 2T_1(\frac x2)$, so $f_0 = 0$ and $f_1 = 2$. The solutions are $\varphi(t) = \dfrac{t + C}{\sqrt{4 - t^2}}$.
:::

::: algorithm alg:siec-symm (Symm's equation by Chebyshev polynomials)
Input: the function `f`, the half length `h` of the interval $[-h, h]$, and the number of coefficients `n`. The function `Cosines` computes the coefficients of $f(hu)$ from the values at the zeros of $T_n$. With $\theta_j = \frac{\pi(2j - 1)}{2n}$ they are $\frac2n \sum_{j=1}^n f(h\cos\theta_j) \cos k\theta_j$ for $k \ge 1$, and half of this for $k = 0$. Output: the coefficients $d_k$ with $\varphi(t) = \frac{1}{\sqrt{h^2 - t^2}} \sum_k d_k T_k(\frac th)$. This is the function `Symm` of the package `examples/N24/singular`.

```go file=examples/N24/singular/singular.go region=symm
d := Density(Cosines(func(u float64) float64 { return f(h * u) }, n))
for k := 1; k < n; k++ {
    d[k] *= float64(k)
}
d[0] /= math.Log(2 / h)
return d
```
:::

The program gives these values for the total charge $\int_J \varphi \, dt$ with $f = 1$:

| length $\ell$ | 1 | 2 | 3.9 | 3.99 | 4.01 | 4.1 | 8 |
|---|---|---|---|---|---|---|---|
| charge | 2.2662 | 4.5324 | 124.0863 | 1255.0656 | -1258.2072 | -127.2280 | -4.5324 |

For $\ell > 4$ the charge is negative, although the potential on the strip is positive. In the plane the potential is not 0 at infinity, and its sign depends on the unit of length.

::: pitfall pit:siec-units (Meters or feet)
The exceptional length is 4 in the unit in which we measure. A strip with a length of 4 m gives no trouble in feet. So the failure is a property of the logarithm $\log|x - t|$, whose argument should not have a unit. In a program we choose the unit so that the interval or the curve is much smaller than the exceptional one. Another way is to solve for $\varphi$ and a constant $\omega$ with $L\varphi = f + \omega$ and $\int \varphi \, dt = 0$. For the interval this gives $a_0 = 0$ and $\omega = -f_0$, for each length.
:::

## Closed curves

On a closed curve $\Gamma$ we use the operator $S_0$ of @eq:layr-single. Chapter 5 found the null space in $C(\Gamma)$. Now we can also say for which $f$ there is a solution. Let $H^1(\Gamma)$ be the space of functions $f$ on $\Gamma$ with
$$ f(\gamma(s)) = \sum_{n \in \mathbb{Z}} \hat f_n e^{ins} , \qquad \lVert f \rVert_{H^1}^2 = \sum_{n \in \mathbb{Z}} (1 + n^2) \, |\hat f_n|^2 < \infty . $$ {#eq:siec-sobolev}
It is a Hilbert space, since $f \mapsto \big( \sqrt{1 + n^2} \, \hat f_n \big)$ maps it onto $\ell^2(\mathbb{Z})$. It contains each $f$ for which $f \circ \gamma$ has a continuous derivative, and for these $\lVert f \rVert_{H^1}^2 = \frac{1}{2\pi} \big( \lVert f \circ \gamma \rVert^2 + \lVert (f \circ \gamma)' \rVert^2 \big)$ with the norm of $L^2(-\pi, \pi)$ (@prop:fser-derivative).

::: theorem thm:siec-symm-curve (Symm's equation on a closed curve) {lean="none: rests on layer potentials and on the operator S, which are not in Mathlib"}
Let $\Gamma$ be a closed curve of class $C^2$ with the capacity $c(\Gamma)$ and the equilibrium density $\psi_0$. The operator $S_0 \colon L^2(\Gamma) \to H^1(\Gamma)$ is bounded, and it is a Fredholm operator with the index 0.

1. If $c(\Gamma) \ne 1$, then $S_0$ is one to one and onto, and its inverse is bounded.
2. If $c(\Gamma) = 1$, then the null space of $S_0$ is spanned by $\psi_0$, and the range consists of all $f \in H^1(\Gamma)$ with $\int_\Gamma f\psi_0 \, ds = 0$.

So $S_0$ maps $L^2(\Gamma)$ onto $H^1(\Gamma)$ exactly when $c(\Gamma) \ne 1$.
:::

::: proof
The plan has three steps. First we compare $\Gamma$ with the unit circle, where $S_0$ is diagonal, and get the index. Then we find the null space for densities with the total charge 0. Last we treat the total charge with $\psi_0$.

*Step 1. The index is 0.* For $\psi \in L^2(\Gamma)$ let $g(\sigma) = \psi(\gamma(\sigma)) \, |\gamma'(\sigma)|$. The map $\psi \mapsto g$ is bounded with a bounded inverse from $L^2(\Gamma)$ to $L^2(-\pi, \pi)$. With
$$ q(s, \sigma) = \frac{\gamma(s) - \gamma(\sigma)}{2 \sin\frac{s - \sigma}{2}} $$ {#eq:siec-quotient}
we have $(S_0\psi)(\gamma(s)) = (\Lambda g)(s) + (Rg)(s)$, where
$$ (\Lambda g)(s) = -\frac{1}{2\pi} \int_{-\pi}^\pi \log \Big| 2 \sin\frac{s - \sigma}{2} \Big| \, g(\sigma) \, d\sigma , \qquad (Rg)(s) = -\frac{1}{2\pi} \int_{-\pi}^\pi \log|q(s, \sigma)| \, g(\sigma) \, d\sigma . $$
By @eq:siec-log-circle $\Lambda e^{ins} = \frac{1}{2|n|} e^{ins}$ for $n \ne 0$, and $\Lambda 1 = 0$. So $\Lambda$ is bounded from $L^2(-\pi, \pi)$ to $H^1$. Its null space consists of the constants, and its range is the set of all $f \in H^1$ with $\hat f_0 = 0$. Both the null space and the quotient have the dimension 1, and the index of $\Lambda$ is 0.

We show that $R$ is compact from $L^2(-\pi, \pi)$ to $H^1$. The function $|q|$ is continuous on $\mathbb{R}^2$ with $|q(s, s)| = |\gamma'(s)|$. It has the period $2\pi$ in both variables, and it is never 0. So $\log|q|$ is continuous. For $s \ne \sigma$ its derivative is
$$ \partial_s \log|q(s, \sigma)| = \operatorname{Re} \Big( \frac{\gamma'(s)}{\gamma(s) - \gamma(\sigma)} - \frac12 \cot\frac{s - \sigma}{2} \Big) = \operatorname{Re} w(\sigma, s) $$ {#eq:siec-log-quotient}
with the function $w$ of @eq:plem-difference-kernel, where the variables are exchanged. By @prop:plem-hilbert-kernel $w$ is continuous everywhere. So $\log|q|$ has a continuous derivative in $s$, also at $s = \sigma$, and
$$ (Rg)'(s) = -\frac{1}{2\pi} \int_{-\pi}^\pi \operatorname{Re} w(\sigma, s) \, g(\sigma) \, d\sigma . $$
The operators $g \mapsto Rg$ and $g \mapsto (Rg)'$ have continuous kernels, so both are compact on $L^2(-\pi, \pi)$. From a bounded sequence we can choose a part $g_j$ for which $Rg_j$ and $(Rg_j)'$ converge in $L^2(-\pi, \pi)$. By the formula for the norm after @eq:siec-sobolev, $Rg_j$ is a Cauchy sequence in $H^1$, and it converges there. So $R$ is compact. By @thm:fred-index-stable the operator $\Lambda + R$ is a Fredholm operator with the index 0, and so is $S_0$.

*Step 2. The total charge 0.* Let $\psi \in L^2(\Gamma)$ with $S_0\psi = 0$ on $\Gamma$ and $\int_\Gamma \psi \, ds = 0$. We show that $\psi = 0$. The potential $u = S_0\psi$ is continuous in the plane. Indeed, by the inequality of Cauchy and Schwarz the part of the integral over $|x - y| < \varepsilon$ tends to 0 uniformly in $x$. It is harmonic off $\Gamma$, and $u(x) \to 0$ as $|x| \to \infty$, because the total charge is 0. Since $u = 0$ on $\Gamma$, the maximum principle for the real and the imaginary part gives $u = 0$ inside and outside.

Now we write points as complex numbers. For $z \notin \Gamma$ we have $\big( \partial_x - i\partial_y \big) \log|z - \tau| = \frac{1}{z - \tau}$. With $|d\tau| = \overline{\theta(\tau)} \, d\tau$ for the unit tangent vector $\theta$, this gives
$$ 0 = (\partial_x - i\partial_y) u(z) = \frac{1}{2\pi} \int_\Gamma \frac{\psi(\tau)}{\tau - z} \, |d\tau| = i \cdot \frac{1}{2\pi i} \int_\Gamma \frac{\overline{\theta(\tau)} \, \psi(\tau)}{\tau - z} \, d\tau . $$
So the Cauchy integral of the density $\bar\theta\psi$ is 0 inside and outside. By part 3 of @thm:plem-l2 $S(\bar\theta\psi) = \bar\theta\psi$ and $S(\bar\theta\psi) = -\bar\theta\psi$. Hence $\psi = 0$.

*Step 3. The two cases.* The kernel of $S_0$ is real and symmetric, so $\int_\Gamma (S_0\psi) \chi \, ds = \int_\Gamma \psi \, (S_0\chi) \, ds$. For $\chi = \psi_0$ we have $S_0\psi_0 = V$ on $\Gamma$ (@thm:layr-equilibrium), so
$$ \int_\Gamma (S_0\psi) \, \psi_0 \, ds = V \int_\Gamma \psi \, ds . $$ {#eq:siec-charge}
By @eq:layr-capacity $V = 0$ exactly when $c(\Gamma) = 1$.

Let $V \ne 0$. If $S_0\psi = 0$, then $\int_\Gamma \psi \, ds = 0$ by @eq:siec-charge, and $\psi = 0$ by Step 2. So the null space is $\{0\}$. Since the index is 0, $S_0$ is onto. Its inverse is bounded by @thm:omap-bounded-inverse.

Let $V = 0$. Then $S_0\psi_0 = 0$. If $S_0\psi = 0$, then the density $\psi - \big( \int_\Gamma \psi \, ds \big) \psi_0$ has the total charge 0 and the potential 0 on $\Gamma$. By Step 2 it is 0. So the null space is spanned by $\psi_0$, and the range has the codimension 1. By @eq:siec-charge the range is contained in the subspace $\int_\Gamma f\psi_0 \, ds = 0$ of $H^1(\Gamma)$. This is not the whole space, because it does not contain $f = 1$. So it is the range.
:::

The theorem says in which sense this equation of the first kind is well posed. As an operator from $L^2(\Gamma)$ to $L^2(\Gamma)$ the operator $S_0$ is compact, and its inverse is not bounded. As an operator to $H^1(\Gamma)$ it has a bounded inverse. So the solution $\psi$ is as good as the derivative of $f$. Errors in $f$ do harm only if their derivative is large. Section 12.6 solves the equation with a program.

::: check chk:siec-logarithm
1. Solve $L\varphi = T_3$ on $[-1, 1]$.
2. For which $f$ of the form $f(x) = px + q$ does the equation on $[0, 4]$ have a solution?
3. The factors $\frac1n$ in @eq:siec-log-chebyshev look like eigenvalues. Why are the functions $T_n$ not eigenfunctions of $L$?
:::
