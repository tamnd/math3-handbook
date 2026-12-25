---
title: Computing
---

## The transform on a grid

A program knows $f$ at finitely many points. The simplest method multiplies the discrete Fourier transform by $-i \operatorname{sgn}$.

::: algorithm alg:hht-fft (Hilbert transform by the discrete Fourier transform)
Input: a period $L$, an even number $n$, and the values $f_j = f(-\frac L2 + j \frac Ln)$ for $0 \le j < n$.

1. Compute the discrete Fourier transform $c_k$ of the values.
2. Put $c_0 = c_{n/2} = 0$. Multiply $c_k$ by $-i$ for $0 < k < \frac n2$ and by $i$ for $\frac n2 < k < n$.
3. The inverse transform gives approximations of $Hf(-\frac L2 + j \frac Ln)$.
:::

```go file=examples/N13/hilbert/hilbert.go region=fft
FFT(c, false)
c[0], c[n/2] = 0, 0
for k := 1; k < n/2; k++ {
    c[k] *= -1i
    c[n-k] *= 1i
}
FFT(c, true)
```

The program computes the periodic conjugate function of the samples. Its kernel on a period $L$ is $\frac1L \cot \frac{\pi y}{L}$ in the place of $\frac{1}{\pi y}$ (@exr:hht-cotangent). There are two errors. The distance $\frac Ln$ of the points gives an error that decreases fast for a smooth $f$. The period gives an error that a finer grid does not remove. Since $\cot z = \frac1z - \frac z3 + \cdots$,
$$ \frac1L \cot \frac{\pi y}{L} - \frac{1}{\pi y} \approx - \frac{\pi y}{3 L^2} , \qquad \text{error} \approx - \frac{\pi}{3 L^2} \int (x - y) f(y) \, dy $$ {#eq:hht-period-error}
if $f$ is concentrated near $0$ and $|x|$ is much smaller than $L$. Near $\pm \frac L2$ the periodic function must pass from the tail $\frac{1}{\pi x} \int f$ to its negative. So there the error is about $\frac{2}{\pi L} \int f$. It decreases only like $\frac1L$, because $Hf$ decays only like $\frac1x$.

::: example ex:hht-fft (The error for one function)
For $f(x) = \frac{1}{1 + x^2}$ we compare with $\frac{x}{1 + x^2}$. The distance of the points is $\frac{L}{n} = 0.0244$ in all rows.

| $L$ | $n$ | largest error for $\lvert x \rvert \le 10$ | $\frac{\pi^2}{3 L^2} \cdot 10$ | largest error on the grid | $\frac2L$ |
|---|---|---|---|---|---|
| $100$ | $4096$ | $0.00327$ | $0.00329$ | $0.020$ | $0.020$ |
| $200$ | $8192$ | $0.00082$ | $0.00082$ | $0.010$ | $0.010$ |
| $400$ | $16384$ | $0.00020$ | $0.00021$ | $0.005$ | $0.005$ |

The estimates explain both columns of errors.
:::

## Level sets

The proof of @thm:hht-stein-weiss shows where the set $\{ |H 1_E| > \alpha \}$ is, for a finite union $E$ of intervals. The function $H 1_E = \frac1\pi \log |R|$ is monotone between two neighbouring end points, because $R$ is monotone there and has no zero. At each $a_i$ it tends to $-\infty$ and at each $b_i$ to $\infty$. So there is one interval of the set around each end point, and bisection finds its ends.

::: algorithm alg:hht-level-set (Level set for a union of intervals)
Input: $a_1 < b_1 < a_2 < \dots < b_n$ and $\alpha > 0$. Let $D = |E| \coth \frac{\pi \alpha}{2}$.

1. Let $p_1 < \dots < p_{2n}$ be the end points, $p_0 = a_1 - D$ and $p_{2n+1} = b_n + D$.
2. For each $j$ let $\lambda = -\alpha$ if $p_j$ is some $a_i$, and $\lambda = \alpha$ if $p_j$ is some $b_i$.
3. Find by bisection the roots of $H 1_E = \lambda$ in $(p_{j-1}, p_j)$ and in $(p_j, p_{j+1})$. They are the ends of the interval around $p_j$.
:::

```go file=examples/N13/hilbert/hilbert.go region=levelset
pts := []float64{}
for _, i := range e {
    pts = append(pts, i.A, i.B)
}
far := e.Length() / math.Tanh(math.Pi*alpha/2)
set := make(Union, len(pts))
for j, p := range pts {
    level := alpha // at a right end point
    if j%2 == 0 {
        level = -alpha // at a left end point
    }
    left, right := pts[0]-far, pts[len(pts)-1]+far
    if j > 0 {
        left = pts[j-1]
    }
    if j < len(pts)-1 {
        right = pts[j+1]
    }
    set[j] = Interval{e.root(p, left, level), e.root(p, right, level)}
}
```

The outer bounds are correct: for $x \ge b_n + D$ each difference $x - b_i$ is at least $D$. By the inequality $1 + t \le e^t$ we have $R(x) \le \exp \big( \sum \frac{b_i - a_i}{x - b_i} \big) \le \exp \big( \tanh \frac{\pi \alpha}{2} \big) \le e^{\pi \alpha / 2} < e^{\pi \alpha}$. On the left the mirror image gives the same.

::: example ex:hht-level-set (Three intervals)
For $E = [0, 0.25] \cup [0.5, 0.75] \cup [2, 2.5]$, of measure $1$, and $\alpha = \frac12$ the program finds the intervals
$$ \begin{aligned} &(-0.1387, 0.0734), \ (0.2306, 0.2709), \ (0.4636, 0.5322), \\ &(0.7028, 0.8167), \ (1.9126, 2.0666), \ (2.3945, 2.6749) . \end{aligned} $$
Their total length is $0.86907$, as for one interval. For twenty random unions of up to seven intervals and $\alpha = 0.1, 0.5, 1, 2$ the measure agrees with @eq:hht-stein-weiss up to $10^{-9}$. The parts inside and outside $E$ agree with @ex:hht-law.
:::

::: check chk:hht-computing
1. The function $f$ has the integral $0$ and is concentrated near $0$. How does the error at the edge of the period change?
2. In @alg:hht-level-set the bisection stops when the interval has the length of the rounding error. Which end points of $E$ are dangerous for large $\alpha$?
:::
