---
title: Time averages
---

In @fig:erg-opening each curve is a running mean of one function along one orbit. Throughout the chapter $X$ is a compact metric space, $f \colon X \to X$ is continuous, and $C(X)$ is the space of continuous real functions on $X$ with the norm $\|\varphi\| = \max_X |\varphi|$.

::: definition def:erg-birkhoff-average (Birkhoff average)
Let $\varphi \in C(X)$, $x \in X$ and $n \ge 1$. The **Birkhoff average** of $\varphi$ along the orbit of $x$ is
$$ A_n \varphi(x) = \frac1n \sum_{k=0}^{n-1} \varphi\bigl(f^k(x)\bigr) . $$ {#eq:erg-average}
When the limit $\varphi^*(x) = \lim_{n \to \infty} A_n \varphi(x)$ exists, it is the [time average]{.idx} of $\varphi$ at $x$.
:::

Each $A_n$ is linear in $\varphi$, $|A_n \varphi(x)| \le \|\varphi\|$, and $A_n 1 = 1$. Two facts follow from the sum at once:
$$ A_n(\varphi \circ f)(x) - A_n \varphi(x) = \frac{\varphi(f^n x) - \varphi(x)}{n} , \qquad \bigl| A_n(\varphi \circ f) - A_n \varphi \bigr| \le \frac{2 \|\varphi\|}{n} . $$ {#eq:erg-shift}
So a time average does not change along an orbit: $\varphi^*(f x) = \varphi^*(x)$ whenever one side exists.

On the circle $\mathbb{S} = \mathbb{R}/\mathbb{Z}$ the functions $e_k(x) = e^{2\pi i k x}$, $k \in \mathbb{Z}$, make the averages of the rotation $R_\alpha(x) = x + \alpha$ explicit. We allow complex $\varphi$ here, with the same definition. For $k \ne 0$ and $\alpha$ irrational, $e_k(x + j\alpha) = e_k(x) \, \omega^j$ with $\omega = e^{2\pi i k \alpha} \ne 1$, and the geometric sum gives
$$ A_n e_k(x) = \frac{e_k(x)}{n} \, \frac{\omega^n - 1}{\omega - 1} , \qquad \bigl| A_n e_k(x) \bigr| \le \frac{2}{n \, |\omega - 1|} = \frac{1}{n \, |\sin \pi k \alpha|} . $$ {#eq:erg-rotation-sum}
For $\varphi(x) = \cos 2\pi x$, the real part of $e_1$, and the golden $\alpha = \frac{\sqrt5 - 1}{2}$ the bound is $1.0729/n$. The computed averages from $x = 0$ are $0.0112$ at $n = 10$, $-2.98 \times 10^{-5}$ at $n = 10^3$ and $1.50 \times 10^{-8}$ at $n = 10^6$. Every start gives the limit $0 = \int_0^1 \cos 2\pi x \, dx$, the space average.

The doubling map $D(x) = 2x \bmod 1$ behaves otherwise. At the fixed point $0$ every average of $\cos 2\pi x$ is $1$. On the $2$-cycle $\{\frac13, \frac23\}$ it is $-\frac12$ for every $n$. A point whose binary digits are long blocks of zeros, alternating with longer blocks of $01$, has averages that swing between values near $1$ and near $-\frac12$ for ever (@exr:erg-doubling-many). The orbit of $\sqrt2 - 1$, computed exactly, gives $0.0103$ at $n = 10^4$, and its average seems to drift to $0$.

A map with attracting fixed points gives a third picture. Let $S(x) = x^2(3 - 2x)$ on $[0, 1]$. Its fixed points are $0$, $\frac12$ and $1$, with $S'(0) = S'(1) = 0$ and $S'(\frac12) = \frac32$. Orbits from $[0, \frac12)$ tend to $0$, those from $(\frac12, 1]$ tend to $1$ (@fig:erg-two-integrals). For $\varphi(x) = x$ the average from $0.45$ is $0.21283$ at $n = 10$ and $0.021283$ at $n = 100$. The sum of the orbit converges, so the average falls like $2.128/n$. From $0.55$ the average is $0.97872$ at $n = 100$ and tends to $1$. The time average exists everywhere and depends on the side of $\frac12$.

::: figure fig:erg-two-integrals {fig=n10-erg-two-integrals panels=2 width=1.0}
(a)~The map $S(x) = x^2(3 - 2x)$ with cobwebs from $0.45$ and $0.55$. (b)~The averages of $\varphi(x) = x$ along the two orbits for $n \le 100$; they are $0.021283$ and $0.97872$ at $n = 100$.
:::

The logistic map $L(x) = 4x(1 - x)$ is chaotic, yet its averages settle. From $x = 0.3$ the averages of $\cos 2\pi x$ are $0.2408$, $0.2868$, $0.3010$ and $0.30413$ at $n = 10$, $10^3$, $10^4$ and $10^6$, and the averages of $x$ reach $0.50008$ at $n = 10^6$. @fig:erg-histogram explains both numbers. The fraction of the first $10^6$ points in each of $40$ bins follows the density
$$ \rho(x) = \frac{1}{\pi \sqrt{x(1 - x)}} , \qquad 0 < x < 1 , $$ {#eq:erg-logistic-density}
within $1.4$ per cent on every bin. So the average of $\varphi$ should be $\int_0^1 \varphi \rho \, dx$. For $\varphi(x) = x$ this is $\frac12$ by symmetry. For $\cos 2\pi x$ the substitution $x = \sin^2(\pi y/2)$ gives $\int_0^1 \cos(\pi(1 - \cos \pi y)) \, dy = -J_0(\pi) = 0.30424$, with $J_0$ the Bessel function. @sec:erg-invariant-integrals proves the role of $\rho$.

::: figure fig:erg-histogram {fig=n10-erg-histogram panels=1 width=1.0}
The histogram of the first $10^6$ points of the orbit of $0.3$ under $L$, in $40$ bins and scaled to area $1$, under the density $1/(\pi \sqrt{x(1-x)})$. Each bar is within $1.4$ per cent of the mean of the density over its bin.
:::

::: pitfall pit:erg-float-orbit
A floating point orbit of $L$ is not the orbit of $0.3$. Errors double at each step, so after about $50$ steps the computed points have nothing to do with the true ones. The histogram describes the computed pseudo-orbit. It matches $\rho$, and so do the true orbits of almost every start, as the last section explains. Exact arithmetic, as for the doubling map in @fig:erg-opening, costs one bit per step.
:::

Long sums need care in floating point. Adding a small term to a large sum loses the low bits of the term, and over $10^6$ steps the losses add up. Compensated summation keeps them in a second variable.

::: algorithm alg:erg-average (Birkhoff averages with compensated summation)
1. input: a map $f$, a function $\varphi$, a start $x$ and increasing checkpoints $n_1 < n_2 < \cdots$
2. $s \leftarrow 0$, $c \leftarrow 0$, $k \leftarrow 0$
3. for each checkpoint $n_j$, while $k < n_j$: let $v \leftarrow \varphi(x)$ and $t \leftarrow s + v$; add to $c$ the bits lost in $t$, which are $(s - t) + v$ if $|s| \ge |v|$ and $(v - t) + s$ otherwise
4. then $s \leftarrow t$, $x \leftarrow f(x)$, $k \leftarrow k + 1$, and at $k = n_j$ output $(s + c)/n_j$
:::

The function `Average` of the package `ergodic` follows the algorithm.

```go file=examples/N10/ergodic/ergodic.go region=average
out := make([]float64, 0, len(checkpoints))
sum, comp := 0.0, 0.0
k := 0
for _, n := range checkpoints {
    for ; k < n; k++ {
        v := g(x)
        t := sum + v
        if math.Abs(sum) >= math.Abs(v) {
            comp += (sum - t) + v // the bits of v lost in t
        } else {
            comp += (v - t) + sum // the bits of sum lost in t
        }
        sum = t
        x = f(x)
    }
    out = append(out, (sum+comp)/float64(n))
}
return out
```

The test is the constant $0.1$, which has no exact binary form. A plain sum of $10^7$ copies misses $10^6$ by $1.61 \times 10^{-4}$, while the compensated sum gives $10^6$ to the last bit.

::: check chk:erg-averages
1. Find $A_n \varphi(0)$ for the rotation $R_{1/4}$ and $\varphi(x) = \cos 2\pi x$, for every $n$.
2. Why does $A_n \varphi(x)$ along the orbit of $0.45$ under $S$ fall like $c/n$ rather than tend to a positive number?
3. Derive the bound of @eq:erg-rotation-sum from $|\omega - 1| = 2 |\sin \pi k \alpha|$.
:::
