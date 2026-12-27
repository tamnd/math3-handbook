---
title: A crack
---

A large elastic plate has a thin crack on the interval $[-1, 1]$ of the $x$-axis. A pressure $p$ inside the crack pushes its two faces apart. How wide does the crack open, and how large is the stress in the material in front of its tips?

Let $\delta(x)$ be the width of the opening at $x$. It is 0 at the tips. The theory of elasticity says that the opening makes a normal stress on the $x$-axis, and we take this formula as a fact:
$$ \sigma(x) = \frac{\kappa}{\pi} \operatorname{PV} \int_{-1}^1 \frac{\delta'(t)}{t - x} \, dt , $$ {#eq:siec-stress}
where $\kappa > 0$ is a constant of the material, and tension is positive. On the faces of the crack the stress is $-p$. In terms of $\delta$ this is an equation for the derivative $\delta'$. Integration by parts would move the derivative to the kernel. It gives $\int \frac{\delta(t)}{(t - x)^2} \, dt$, and this integral diverges, also as a principal value. But the divergent part has a simple form, and we can take it away.

## The finite part

::: definition def:siec-finite-part (Finite part integral) {lean="none: Mathlib has no finite part integrals"}
Let $\varphi$ be integrable on $(-1, 1)$, and let it have near the point $x \in (-1, 1)$ a derivative that satisfies a Hölder condition. The **finite part integral** is
$$ \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt = \lim_{\varepsilon \to 0} \bigg( \int_{|t - x| > \varepsilon} \frac{\varphi(t)}{(t - x)^2} \, dt - \frac{2\varphi(x)}{\varepsilon} \bigg) , $$ {#eq:siec-finite-part}
where the integral is over the $t \in (-1, 1)$ with $|t - x| > \varepsilon$.
:::

The limit exists. For $\varphi = 1$ the integral over $|t - x| > \varepsilon$ is $\frac2\varepsilon - \frac{1}{1 + x} - \frac{1}{1 - x}$, and we take away $\frac2\varepsilon$. For $\varphi(t) = t - x$ it is a principal value. In general $\varphi(t) = \varphi(x) + \varphi'(x)(t - x) + O(|t - x|^{1 + \alpha})$, and the last term leaves an integrable function. The idea goes back to Jacques Hadamard, who used such integrals for the wave equation [@hadamard1923]. A **hypersingular integral equation** is an equation in which a finite part integral of the unknown function appears.

::: pitfall pit:siec-finite-part (A positive function with a negative integral)
For $\varphi = 1$ and $x = 0$
$$ \operatorname{FP} \int_{-1}^1 \frac{dt}{t^2} = -2 . $$ {#eq:siec-minus-two}
The function is positive, and the finite part is negative. We have taken away an infinite positive term. So a finite part integral does not keep inequalities, and one cannot estimate it by the integral of the modulus. The formula with the antiderivative, $-\frac1t \big|_{-1}^1 = -2$, is wrong for the usual integral and right for the finite part.
:::

Let $\mathcal{D}$ be the set of continuous functions $\varphi$ on $[-1, 1]$ with $\varphi(-1) = \varphi(1) = 0$ that have a locally Hölder continuous derivative on $(-1, 1)$ with $\varphi' \in \mathcal{L}$. The function $\sqrt{1 - t^2}$ is in $\mathcal{D}$, since its derivative $-\frac{t}{\sqrt{1 - t^2}}$ is in $\mathcal{L}$.

::: proposition prop:siec-hypersingular (The finite part operator) {lean="none: Mathlib has no finite part integrals"}
1. For $\varphi \in \mathcal{D}$ and $-1 < x < 1$
$$ \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt = \operatorname{PV} \int_{-1}^1 \frac{\varphi'(t)}{t - x} \, dt = \frac{d}{dx} \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt . $$ {#eq:siec-finite-part-derivative}
2. For $n \ge 0$ and $-1 < x < 1$
$$ \frac1\pi \operatorname{FP} \int_{-1}^1 \frac{\sqrt{1 - t^2} \, U_n(t)}{(t - x)^2} \, dt = -(n + 1) \, U_n(x) . $$ {#eq:siec-hypersingular}
3. Let $f$ satisfy a Hölder condition on $[-1, 1]$, with the expansion $f = \sum_{n \ge 0} f_n U_n$ in $\mathcal{L}$. Then the equation
$$ \frac1\pi \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt = f(x) \qquad (-1 < x < 1) $$ {#eq:siec-hypersingular-equation}
has exactly one solution in $\mathcal{D}$, namely
$$ \varphi(x) = -\sqrt{1 - x^2} \sum_{n=0}^\infty \frac{f_n}{n + 1} \, U_n(x) , $$ {#eq:siec-hypersingular-solution}
where the right side converges uniformly.
:::

::: proof
*Part 1.* The function $\varphi'$ is integrable, and $\varphi$ is 0 at the ends. So we can integrate by parts over the two parts of $|t - x| > \varepsilon$. The boundary terms at $x \pm \varepsilon$ remain:
$$ \int_{|t - x| > \varepsilon} \frac{\varphi(t)}{(t - x)^2} \, dt = \frac{\varphi(x + \varepsilon) + \varphi(x - \varepsilon)}{\varepsilon} + \int_{|t - x| > \varepsilon} \frac{\varphi'(t)}{t - x} \, dt . $$
We subtract $\frac{2\varphi(x)}{\varepsilon}$. The quotient $\frac{\varphi(x + \varepsilon) + \varphi(x - \varepsilon) - 2\varphi(x)}{\varepsilon}$ tends to $\varphi'(x) - \varphi'(x) = 0$. This is the first equation.

For the second equation we use Chebyshev polynomials. With $t = \cos\theta$ and $n \ge 0$ we have $\sqrt{1 - t^2} \, U_n(t) = \sin(n + 1)\theta$. The derivative with respect to $t$ is
$$ \frac{d}{dt} \Big( \sqrt{1 - t^2} \, U_n(t) \Big) = -\frac{(n + 1) \cos(n + 1)\theta}{\sin\theta} = -(n + 1) \, \frac{T_{n+1}(t)}{\sqrt{1 - t^2}} . $$ {#eq:siec-root-derivative}
Let $g = \varphi'$. Since $\int_{-1}^1 g \, dt = \varphi(1) - \varphi(-1) = 0$, its expansion in $\mathcal{L}$ is $g = \frac{1}{\sqrt{1 - t^2}} \sum_{n \ge 1} a_n T_n$. Let $g_N$ be the partial sums and $\varphi_N(x) = \int_{-1}^x g_N \, dt$. By @eq:siec-root-derivative $\varphi_N = -\sqrt{1 - t^2} \sum_{n=1}^N \frac{a_n}{n} U_{n-1}$, and so $T\varphi_N = \sum_{n=1}^N \frac{a_n}{n} T_n$ by @prop:siec-chebyshev. From $T_n' = nU_{n-1}$ we get $(T\varphi_N)' = \sum_{n=1}^N a_n U_{n-1} = Tg_N$. Hence
$$ (T\varphi_N)(x) - (T\varphi_N)(y) = \int_y^x (Tg_N)(v) \, dv . $$
Let $N \to \infty$. By the inequality of Cauchy and Schwarz
$$ |\varphi - \varphi_N| \le \int_{-1}^1 |g - g_N| \, dt \le \sqrt\pi \, \lVert g - g_N \rVert_{\mathcal{L}} \to 0 . $$ {#eq:siec-partial-sums}
So $T\varphi_N \to T\varphi$ and $Tg_N \to Tg$ in $\mathcal{L}$, and the formula holds for $\varphi$ and $g$ and almost all $x$ and $y$. Both functions are locally Hölder continuous, so $T\varphi$ and $Tg$ are principal values and continuous (@lem:siec-principal-value). Then the formula holds for all $x$ and $y$, and we can differentiate it.

*Part 2.* The function @eq:siec-root-derivative is in $\mathcal{L}$. So part 1 and @prop:siec-chebyshev give @eq:siec-hypersingular.

*Part 3.* By part 1 a function $\varphi \in \mathcal{D}$ is a solution if and only if $g = \varphi'$ satisfies $Tg = f$. Also $\int_{-1}^1 g \, dt = \varphi(1) - \varphi(-1) = 0$. By @thm:siec-finite-hilbert there is exactly one $g \in \mathcal{L}$ with both properties, namely $g = \frac{1}{\sqrt{1 - t^2}} \sum_n f_n T_{n+1}$, and it is locally Hölder continuous. Then $\varphi(x) = \int_{-1}^x g \, dt$ is in $\mathcal{D}$, and it is the only solution. By @eq:siec-root-derivative the partial sums of @eq:siec-hypersingular-solution are the functions $\varphi_N$ of part 1, and they converge uniformly by @eq:siec-partial-sums.
:::

In contrast to the logarithm there is no exceptional length here, and in contrast to $T$ there is no free constant. The condition $\varphi(\pm 1) = 0$ has removed it. On another interval the kernel $\frac{1}{(t - x)^2}$ only gets a factor.

## Three operators

The three kernels of the last sections belong together (@fig:siec-map). This part uses Section 7.6. A reader who skipped it can go on to the next part, which does not use $L$. Write $N\varphi$ for the left side of @eq:siec-hypersingular-equation. For functions in $\mathcal{D}$ we have
$$ \frac{d}{dx} L = T , \qquad \frac{d}{dx} T = N , \qquad T = L \, \frac{d}{dx} , \qquad N = T \, \frac{d}{dx} . $$ {#eq:siec-three}
The first equation is part 2 of @prop:siec-log-chebyshev, and the second and the fourth are part 1 above. For the third one integrate $\frac{\varphi(t)}{t - x}$ by parts, with the antiderivative $\log|t - x|$.

| Operator | Kernel | Maps | to | Null space |
|---|---|---|---|---|
| $L$ | $-\frac1\pi \log \vert x - t \vert$ | $\frac{T_n}{\sqrt{1 - t^2}}$, $n \ge 1$ | $\frac1n T_n$ | $\{0\}$, but for the length 4 a line |
| $T$ | $\frac{1}{\pi(t - x)}$ | $\frac{T_n}{\sqrt{1 - t^2}}$ | $U_{n-1}$ | a line |
| $N$ | $\frac{1}{\pi(t - x)^2}$ | $\sqrt{1 - t^2} \, U_n$ | $-(n + 1)U_n$ | $\{0\}$ |

The operator $L$ makes functions smoother by one derivative, $T$ keeps the order, and $N$ costs one derivative, as a differential operator of the first order does. This is why the equation with $L$ is of the first kind with a compact operator. For the equation with $N$ the condition $\varphi(\pm 1) = 0$ belongs to the problem.

::: figure fig:siec-map {fig=n24-siec-map width=0.72}
The operators $L$, $T$ and $N$. The derivative $\frac{d}{dx}$ joins them on the side of the values and on the side of the densities. The factors show what happens to the $n$-th Chebyshev polynomial.
:::

## The opening and the stress

::: example ex:siec-crack (Constant pressure)
The stress on the faces is $-p$. By @eq:siec-stress and @eq:siec-finite-part-derivative the opening $\delta$ solves $\kappa N\delta = -p$. For a constant $p$ we use $U_0 = 1$ and $N\sqrt{1 - x^2} = -1$:
$$ \delta(x) = \frac p\kappa \sqrt{1 - x^2} . $$ {#eq:siec-opening-shape}
The crack opens to an ellipse (@fig:siec-crack). For $x > 1$ the formula @eq:siec-stress has no singularity. By @eq:plem-root the integral $\frac1\pi \int_{-1}^1 \frac{\sqrt{1 - t^2}}{t - x} \, dt$ is $\sqrt{x^2 - 1} - x$ there. Its derivative is $\frac1\pi \int \frac{\sqrt{1 - t^2}}{(t - x)^2} \, dt$. So
$$ \sigma(x) = p \, \Big( \frac{x}{\sqrt{x^2 - 1}} - 1 \Big) , \qquad \sigma(1 + d) = \frac{p}{\sqrt{2d}} + O(1) \quad (d \to 0+) . $$ {#eq:siec-stress-ahead}
:::

::: figure fig:siec-crack {fig=n24-siec-crack width=0.95}
Left: the two faces of the crack for a constant pressure. The opening is drawn much too large. Right: the stress $\frac{\sigma(x)}{p}$ on the axis in front of the tip, and the first term $\frac{1}{\sqrt{2(x - 1)}}$.
:::

At the tip the stress in the model is infinite, however small the pressure is. So one cannot ask if the largest stress is more than the strength of the material. Engineers use the factor in front of $\frac{1}{\sqrt{2\pi d}}$, the *stress intensity factor*. Here it is $p\sqrt\pi$. For a crack from $-h$ to $h$ the scaling $\delta(x) = h \, \delta_1(\frac xh)$ gives the stress $\sigma_1(\frac xh)$, with $\delta_1$ and $\sigma_1$ from the example. Near the tip this is $p\sqrt{\frac{h}{2d}}$. A long crack is more dangerous than a short one under the same pressure.

The first term is a good approximation only close to the tip:

| $x$ | 1.01 | 1.1 | 1.5 | 2 |
|---|---|---|---|---|
| $\sigma(x)/p$ | 6.1240 | 1.4004 | 0.3416 | 0.1547 |
| $1/\sqrt{2(x - 1)}$ | 7.0711 | 2.2361 | 1.0000 | 0.7071 |

::: algorithm alg:siec-crack (A hypersingular equation by Chebyshev polynomials)
Input: the right side `f` and the number of coefficients `n`. The function `Sines` is the one of @alg:siec-airfoil. Output: the coefficients $c_k$ of the solution $\varphi = \sqrt{1 - x^2} \sum_k c_k U_k$ of $N\varphi = f$. This is the function `Crack` of the package `examples/N24/singular`.

```go file=examples/N24/singular/singular.go region=crack
c := Sines(f, n)
for k := range c {
    c[k] /= -float64(k + 1)
}
return c
```
:::

For the pressure $p(x) = e^x$ and $\kappa = 1$ the program is called with $f = -e^x$. It gives the openings 0.7480, 1.0865 and 1.2088 at $x = -0.5$, 0 and 0.5. The crack is wider on the side of the larger pressure. With 1, 2, 4 and 6 coefficients the value at 0.5 is 0.866025, 1.202194, 1.209323 and 1.208795.

::: check chk:siec-hypersingular
1. Compute $N \big( x\sqrt{1 - x^2} \big)$.
2. Is $\varphi(t) = 1 - |t|$ in $\mathcal{D}$? What goes wrong at $x = 0$?
3. The pressure in the crack is $p(x) = p_0 + p_1 x$. Find $\delta$. For which $p_1$ is $\delta \ge 0$ everywhere, so that the faces do not touch?
:::
