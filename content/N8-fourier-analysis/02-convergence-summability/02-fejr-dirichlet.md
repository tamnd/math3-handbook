---
title: The Dirichlet kernel
---

The partial sum $S_N f$ is a convolution, and its kernel decides everything about convergence.

::: definition def:fejr-dirichlet-kernel (Dirichlet kernel)
For $N \ge 0$ the **Dirichlet kernel** is the trigonometric polynomial
$$ D_N(t) = \sum_{n=-N}^{N} e^{int} = 1 + 2 \sum_{k=1}^{N} \cos kt . $$
:::

It is the kernel of @eq:baire-dirichlet-kernel in N3, and Chapter 1 wrote $S_N f = D_N * f$.

::: proposition prop:fejr-dirichlet-formula (The partial sums as a convolution)
Let $f$ be integrable on the circle and $N \ge 0$.

1. $S_N f = D_N * f$, that is $S_N f(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - t) D_N(t) \, dt$ for every $\theta$.
2. $D_N(t) = \dfrac{\sin \big( (N + \frac12) t \big)}{\sin \frac{t}{2}}$ for $t \notin 2\pi\mathbb{Z}$, and $D_N(2\pi k) = 2N + 1$.
3. $D_N$ is real and even, and $\frac{1}{2\pi} \int_{-\pi}^{\pi} D_N(t) \, dt = 1$.
:::

::: proof
Part 1. Put the integral for $\hat f(n)$ into the finite sum:
$$ S_N f(\theta) = \sum_{n=-N}^{N} \frac{1}{2\pi} \int_{-\pi}^{\pi} f(s) e^{in(\theta - s)} \, ds = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(s) D_N(\theta - s) \, ds . $$
Then put $t = \theta - s$ and use the period $2\pi$.

Part 2. For $t \notin 2\pi\mathbb{Z}$ the geometric sum gives
$$ D_N(t) = e^{-iNt} \, \frac{e^{i(2N+1)t} - 1}{e^{it} - 1} = \frac{e^{i(N + \frac12)t} - e^{-i(N + \frac12)t}}{e^{it/2} - e^{-it/2}} = \frac{\sin \big( (N + \frac12) t \big)}{\sin \frac{t}{2}} , $$
At $t = 2\pi k$ all $2N + 1$ terms are $1$.

Part 3. The terms for $\pm n$ add up to $2 \cos nt$, whose mean is $0$.
:::

@fig:fejr-dirichlet shows $D_5$ and $D_{10}$. The peak at $0$ has the height $2N + 1$, between the zeros $\pm \frac{2\pi}{2N + 1}$. Outside it the kernel oscillates between the envelopes $\pm 1 / \sin \frac{t}{2}$, and these side waves do not shrink as $N$ grows.

::: figure fig:fejr-dirichlet {fig=n8-fejr-dirichlet width=0.95}
The Dirichlet kernels $D_5$ and $D_{10}$ on $[-\pi, \pi]$, with the peaks $11$ and $21$ at $0$ and the envelope $\pm 1/\sin \frac{t}{2}$ (dashed). Both have mean $1$, and both take negative values.
:::

The next algorithm evaluates $D_N$, the Fejér kernel $F_N$ of Section 2.5 and the Poisson kernel $P_r$ of Section 2.6 by their closed forms.

::: algorithm alg:fejr-kernels (Three kernels by their closed forms)
1. given $N$ or $r$ and a point $t$
2. if $|\sin \frac{t}{2}| < 10^{-12}$, return $D_N(0) = 2N + 1$ and $F_N(0) = N + 1$
3. otherwise return $D_N(t) = \sin \big( (N + \frac12) t \big) / \sin \frac{t}{2}$ and $F_N(t) = \sin^2 \big( \frac{(N+1) t}{2} \big) / \big( (N + 1) \sin^2 \frac{t}{2} \big)$
4. for $0 \le r < 1$ return $P_r(t) = (1 - r^2) / (1 - 2r \cos t + r^2)$
:::

```go file=examples/N8/kernels/kernels.go region=kernels
func Dirichlet(n int, t float64) float64 {
    s := math.Sin(t / 2)
    if math.Abs(s) < 1e-12 {
        return float64(2*n + 1)
    }
    return math.Sin((float64(n)+0.5)*t) / s
}

func Fejer(n int, t float64) float64 {
    s := math.Sin(t / 2)
    if math.Abs(s) < 1e-12 {
        return float64(n + 1)
    }
    u := math.Sin(float64(n+1) * t / 2)
    return u * u / (float64(n+1) * s * s)
}

func Poisson(r, t float64) float64 {
    return (1 - r*r) / (1 - 2*r*math.Cos(t) + r*r)
}
```

The tests check $D_N(0) = 2N + 1$ and $F_N(0) = N + 1$, the closed forms against the sums of cosines, and the means $1$.

## The Lebesgue constants

The Lebesgue constant of order $N$ is the mean of $|D_N|$,
$$ L_N = \lVert D_N \rVert_1 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |D_N(t)| \, dt . $$
By part 1, $|S_N f(\theta)| \le L_N \lVert f \rVert_\infty$, and N3 showed that $f \mapsto S_N f(0)$ has the norm $L_N$ on $C(\mathbb{T})$ (@prop:baire-lebesgue-constants).

::: example ex:fejr-lebesgue-bounds (The size of $L_N$)
For $N \ge 1$,
$$ \frac{4}{\pi^2} \log(N + 1) \le L_N \le 1 + \log \big( \pi (N + \tfrac12) \big) . $$ {#eq:fejr-lebesgue-bounds}
The left inequality is @eq:baire-lebesgue-constants. For the right one, $D_N$ is even and $\sin \frac{t}{2} \ge \frac{t}{\pi}$ on $[0, \pi]$, by concavity. So
$$ L_N = \frac{1}{\pi} \int_0^\pi \frac{|\sin (N + \frac12) t|}{\sin \frac{t}{2}} \, dt \le \int_0^\pi \frac{|\sin (N + \frac12) t|}{t} \, dt . $$
Let $a = 1/(N + \frac12)$. On $[0, a]$ the integrand is at most $N + \frac12$, so this piece is at most $1$. On $[a, \pi]$ it is at most $\frac1t$, with the integral $\log(\pi / a)$.
:::

@alg:omap-lebesgue of N7, repeated in the package, gives $L_{10} = 2.2234$ and $L_{100} = 3.1388$. The difference $L_N - \frac{4}{\pi^2} \log N$ is close to $1.27$ at $N = 100$ and $N = 1000$, so $\frac{4}{\pi^2}$ is the right constant (@fig:fejr-lebesgue).

::: figure fig:fejr-lebesgue {fig=n8-fejr-lebesgue width=0.95}
The Lebesgue constants $L_N$ for $N = 1, \dots, 100$ (dots) against $\frac{4}{\pi^2} \log N$ and $\frac{4}{\pi^2} \log N + 1.27$ (curves). At $N = 10$, $L_{10} = 2.2234$, and at $N = 100$, $L_{100} = 3.1388$.
:::

## Why the Dirichlet kernel fails

Since $L_N \to \infty$, the uniform boundedness principle gives a continuous function whose partial sums are unbounded at $0$. This is the proof of @cor:baire-fourier-divergence.

Section 2.4 shows that three properties force convergence: mean $1$, a common bound for the means of $|K_N|$, and mass that leaves each set $\delta \le |t| \le \pi$. The Dirichlet kernel has the first only. When $S_N f(\theta)$ converges, the waves of $D_N$ cancel against a function that varies little, as Section 2.3 shows.

::: check chk:fejr-dirichlet
1. Write $D_1(t) = 1 + 2 \cos t$ and find its zeros in $[-\pi, \pi]$. Check them against the zeros $\frac{2\pi j}{2N + 1}$ of the closed form.
2. Let $f(\theta) = e^{ik\theta}$. Compute $D_N * f$ from the definition of convolution, and check that it is $f$ for $|k| \le N$ and $0$ for $|k| > N$.
3. Why is $L_N \ge 1$ for every $N$?
:::
