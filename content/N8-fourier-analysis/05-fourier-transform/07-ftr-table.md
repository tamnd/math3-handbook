---
title: A table of transforms
---

Section 5.1 computed four transforms directly. The inversion theorem now checks them, turns one row into another, and adds new rows on the line and in $\mathbb{R}^n$.

## The four examples inverted

The Gaussian is its own transform, so @thm:ftr-inversion only confirms that $(e^{-\pi \xi^2})^\vee = e^{-\pi x^2}$. The function $e^{-|x|}$ is continuous, and its transform $\frac{2}{1 + 4\pi^2 \xi^2}$ is integrable. Part 2 of @thm:ftr-inversion gives, for every $x$,
$$ e^{-|x|} = \int_{-\infty}^{\infty} \frac{2}{1 + 4\pi^2 \xi^2} \, e^{2\pi i x \xi} \, d\xi . $$ {#eq:ftr-exp-inverted}
Put $\xi = \frac{t}{2\pi}$ and $x = -2\pi s$. The result is $\int \frac{1}{\pi(1 + t^2)} e^{-2\pi i s t} \, dt = e^{-2\pi |s|}$, the Cauchy row of @ex:ftr-four. Section 5.1 took that row from the residue theorem (@ex:res-cauchy-fourier); here it follows from the row of $e^{-|x|}$ with no contour. In general, if $f$ and $\hat f$ are integrable, then the transform of $\hat f$ is $f(-x)$ almost everywhere, so every row of the table gives a second row.

The box $\chi = \mathbf{1}_{[-1/2, 1/2]}$ is different. Its transform $\frac{\sin \pi \xi}{\pi \xi}$ is not integrable, and it cannot be: by part 2 of @thm:ftr-inversion, $\chi$ would then agree almost everywhere with a continuous function. The inversion integral still converges as an improper integral. We give $\chi$ the value $\frac12$ at $\pm \frac12$.

::: proposition prop:ftr-dirichlet-integral (Inversion for the box) {lean="none: an improper integral of the sinc function against a wave; Mathlib has no such limit"}
For every real $x$,
$$ \lim_{R \to \infty} \int_{-R}^{R} \frac{\sin \pi \xi}{\pi \xi} \, e^{2\pi i x \xi} \, d\xi = \begin{cases} 1 , & |x| < \frac12 , \\ \frac12 , & |x| = \frac12 , \\ 0 , & |x| > \frac12 . \end{cases} $$
:::

::: proof
The imaginary part of the integrand is odd in $\xi$, so its integral over $[-R, R]$ is $0$. In the real part, $\sin \pi \xi \cos 2\pi x \xi = \frac12 \big( \sin \pi(1 + 2x)\xi + \sin \pi(1 - 2x)\xi \big)$. For real $a \ne 0$ the substitution $u = \pi |a| \xi$ gives
$$ \int_{-R}^{R} \frac{\sin \pi a \xi}{\pi \xi} \, d\xi = \frac{2}{\pi} \operatorname{sgn}(a) \int_0^{\pi |a| R} \frac{\sin u}{u} \, du \longrightarrow \operatorname{sgn}(a) $$
by @prop:res-dirichlet-integral, and the integral is $0$ for $a = 0$. So the limit is $\frac12 \big( \operatorname{sgn}(1 + 2x) + \operatorname{sgn}(1 - 2x) \big)$, which takes the three values stated.
:::

So the box is recovered at every point, with the mean of the two one-sided limits at each jump. This is the line's version of the test of Dirichlet and Jordan (@thm:fejr-jordan). The Dirichlet integral converges only conditionally. Its proof in N5 needed Jordan's lemma (@thm:res-jordan-lemma) to remove the factor $R$ from the bound on the large half circle. With $R = 100$ the trapezoid rule of @alg:ftr-inverse returns $0.9980$, $0.4995$ and $0.00068$ at $x = 0$, $\frac12$ and $1$. Near the jumps the truncated integrals overshoot, as in the Gibbs phenomenon of @thm:fejr-gibbs.

## The triangle

Let $\Lambda(x) = \max(1 - |x|, 0)$. The integral $(\chi * \chi)(x)$ is the length of $[-\frac12, \frac12] \cap [x - \frac12, x + \frac12]$, which is $\Lambda(x)$. By @thm:ftr-convolution,
$$ \hat \Lambda(\xi) = \Big( \frac{\sin \pi \xi}{\pi \xi} \Big)^2 . $$
This transform is integrable, since it is at most $\min(1, \frac{1}{\pi^2 \xi^2})$, and $\Lambda$ is continuous. Part 2 of @thm:ftr-inversion at $x = 0$ gives
$$ \int_{-\infty}^{\infty} \Big( \frac{\sin \pi \xi}{\pi \xi} \Big)^2 d\xi = \Lambda(0) = 1 . $$ {#eq:ftr-sinc-square}
@alg:ftr-inverse over $[-1000, 1000]$ returns $1 - 1.0 \cdot 10^{-4}$. The missing tails are close to $\frac{1}{1000 \pi^2} = 1.0 \cdot 10^{-4}$, since $\sin^2$ has mean $\frac12$. Chapter 6 reads @eq:ftr-sinc-square as $\lVert \hat \chi \rVert_2^2 = \lVert \chi \rVert_2^2$.

## The table

The algorithm below runs the quadrature of @alg:ftr-quadrature on each pair and records the largest error.

::: algorithm alg:ftr-table (Checking a table of transforms)
1. input: pairs $(f, \hat f)$, each with a half-width $A$ and a step count $M$
2. for each pair and each $\xi = 0, 0.25, \dots, 2.25$, compute $T(\xi)$ by @alg:ftr-quadrature
3. return, for each pair, the largest value of $|T(\xi) - \hat f(\xi)|$
:::

```go file=examples/N8/ftrans/ftrans.go region=table
errs := make([]float64, len(Pairs))
for i, p := range Pairs {
    for k := 0; k < 10; k++ {
        xi := 0.25 * float64(k)
        e := cmplx.Abs(Transform(p.F, xi, p.A, p.M) - complex(p.Hat(xi), 0))
        errs[i] = math.Max(errs[i], e)
    }
}
return errs
```

| $f(x)$ | $\hat f(\xi)$ | $A$ | $M$ | largest error |
|:--|:--|--:|--:|--:|
| $\chi(x)$ | $\frac{\sin \pi \xi}{\pi \xi}$ | $1$ | $2000$ | $1.7 \cdot 10^{-6}$ |
| $e^{-\lvert x \rvert}$ | $\frac{2}{1 + 4\pi^2 \xi^2}$ | $40$ | $80000$ | $1.7 \cdot 10^{-7}$ |
| $e^{-\pi x^2}$ | $e^{-\pi \xi^2}$ | $40$ | $80000$ | below $10^{-14}$ |
| $\frac{1}{\pi(1 + x^2)}$ | $e^{-2\pi \lvert \xi \rvert}$ | $10^4$ | $2 \cdot 10^6$ | $6.4 \cdot 10^{-5}$ |
| $\Lambda(x)$ | $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$ | $1$ | $2000$ | $3.3 \cdot 10^{-7}$ |

The step is $h = 0.001$ in four rows and $0.01$ for the Cauchy row. The corners and jumps of $\chi$, $e^{-|x|}$ and $\Lambda$ give errors of order $h^2$. The Cauchy error is the cut tail $\frac{2}{\pi A} = 6.4 \cdot 10^{-5}$ at $\xi = 0$. The Gaussian is smooth and decays fast, and the error is at the level of rounding; Chapter 7 explains why. The Fourier integrals of N5 Chapter 6, the Gaussian, the Cauchy pair and the Dirichlet integral, are now rows of one table.

## Two transforms in $\mathbb{R}^n$

::: example ex:ftr-exp-rn (The function $e^{-|x|}$ on $\mathbb{R}^n$)
The Cauchy row with $2\pi \xi = \beta \ge 0$ gives $e^{-\beta} = \int \frac{e^{-i\beta t}}{\pi(1 + t^2)} \, dt$. Write $\frac{1}{1 + t^2} = \int_0^\infty e^{-u(1 + t^2)} \, du$. By @thm:fub-fubini and the Gaussian transform $\int e^{-ut^2} e^{-i\beta t} \, dt = \sqrt{\pi / u} \, e^{-\beta^2/(4u)}$,
$$ e^{-\beta} = \frac{1}{\sqrt \pi} \int_0^\infty \frac{e^{-u}}{\sqrt u} \, e^{-\beta^2/(4u)} \, du . $$ {#eq:ftr-subordination}
With $\beta = |x|$, this writes $e^{-|x|}$ on $\mathbb{R}^n$ as a positive mixture of Gaussians. By part 2 of @thm:ftr-gaussian with $\delta = \frac{1}{4\pi u}$, the transform of $e^{-|x|^2/(4u)}$ is $(4\pi u)^{n/2} e^{-4\pi^2 u |\xi|^2}$. Tonelli's theorem (@thm:fub-tonelli) shows that the double integral converges absolutely. So Fubini's theorem (@thm:fub-fubini) moves the transform inside the $u$ integral, and the Gamma integral gives
$$ \widehat{e^{-|x|}}(\xi) = \frac{2^n \pi^{(n-1)/2} \, \Gamma\big(\frac{n+1}{2}\big)}{(1 + 4\pi^2 |\xi|^2)^{(n+1)/2}} . $$ {#eq:ftr-exp-rn}
For $n = 1$ this is $\frac{2}{1 + 4\pi^2 \xi^2}$. At $\xi = 0$ it is $2$, $2\pi$ and $8\pi$ for $n = 1, 2, 3$, the integrals of $e^{-|x|}$; for $n = 3$ the integral is $4\pi \int_0^\infty r^2 e^{-r} \, dr = 8\pi$.
:::

The second transform is that of the unit ball $B$. It needs the Bessel functions $J_\nu(z) = \sum_{k \ge 0} \frac{(-1)^k (z/2)^{2k + \nu}}{k! \, \Gamma(k + \nu + 1)}$ for $\nu > -1$ and $z > 0$. The indicator of $B$ is radial, so its transform is radial (@prop:ftr-radial). For $\xi \ne 0$,
$$ \widehat{\mathbf{1}_B}(\xi) = |\xi|^{-n/2} J_{n/2}(2\pi |\xi|) . $$ {#eq:ftr-ball}
We state this without proof. Stein and Weiss derive it from the transform of a general radial function [@steinweiss1971, Chapter IV], and the facts on $J_\nu$ used here are in [@watson1922] and [@olver2026, Chapter 10].

Two checks are easy. For $n = 1$, $J_{1/2}(z) = \sqrt{2/(\pi z)} \sin z$, and @eq:ftr-ball gives $\frac{\sin 2\pi \xi}{\pi \xi}$, the transform of $\mathbf{1}_{[-1, 1]}$ by part 3 of @prop:ftr-rules. As $\xi \to 0$ the first term of the series gives $\frac{\pi^{n/2}}{\Gamma(n/2 + 1)}$, the volume of $B$.

For the disc ($n = 2$) the transform at $(\rho, 0)$ is $\int_{-1}^{1} 2\sqrt{1 - x^2} \cos(2\pi \rho x) \, dx$, by integrating first along the chords $x_1 = x$. Poisson's integral for $J_1$ [@olver2026, Section 10.9] turns this into $\frac{J_1(2\pi\rho)}{\rho}$, and the Go package checks the agreement at $25$ points. @fig:ftr-ball shows this transform. Its first zero is at $\rho = \frac{j_{1,1}}{2\pi} = 0.6098$, with $j_{1,1} = 3.8317060$ the first positive zero of $J_1$. Its least value is $-0.4156$, near $\rho = 0.817$.

The large-argument form $J_\nu(z) \approx \sqrt{2/(\pi z)} \cos(z - \frac{\nu\pi}{2} - \frac{\pi}{4})$ [@olver2026, Section 10.17] gives the envelope $\frac{1}{\pi} |\xi|^{-(n+1)/2}$. The transform of the ball is not integrable in any dimension, as part 2 of @thm:ftr-inversion requires of a discontinuous function.

::: figure fig:ftr-ball {fig=n8-ftr-ball width=0.95}
(a) The transform $\frac{J_1(2\pi\rho)}{\rho}$ of the unit disc (solid), with the value $\pi$ at $0$, zeros at $0.6098$ and $1.1166$, and the envelope $\pm \frac{1}{\pi} \rho^{-3/2}$ (dashed). (b) The transforms @eq:ftr-exp-rn of $e^{-|x|}$ divided by their values at $0$, $(1 + 4\pi^2 \rho^2)^{-(n+1)/2}$, for $n = 1$ (solid), $2$ (dashed) and $3$ (dotted).
:::

::: check chk:ftr-table
1. Use the Cauchy row and part 3 of @prop:ftr-rules to find the transform of $\frac{1}{a^2 + x^2}$ for $a > 0$.
2. Compute $\int_{-\infty}^{\infty} \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2 \cos \pi \xi \, d\xi$ from the triangle.
3. Find the volume of the unit ball of $\mathbb{R}^3$ from @eq:ftr-ball and the series of $J_{3/2}$.
:::
