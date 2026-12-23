---
title: Computing heat traces
---

The Dirichlet eigenvalues of the unit disk are $j_{m,k}^2$, where $j_{m,k}$ is the $k$-th positive zero of the Bessel function $J_m$. They are simple for $m = 0$ and double for $m \ge 1$, from $J_m(r) e^{\pm im\theta}$. To compute many of them we need good starting points and safe brackets. McMahon's expansion gives the first: $j_{m,k} \approx \beta - \frac{\mu - 1}{8\beta} - \frac{4(\mu - 1)(7\mu - 31)}{3(8\beta)^3}$ with $\beta = (k + \frac m2 - \frac14)\pi$ and $\mu = 4m^2$. The brackets come from interlacing. Since $(x^{1-m} J_{m-1})' = -x^{1-m} J_m$ and $(x^m J_m)' = x^m J_{m-1}$, Rolle's theorem puts a zero of $J_m$ between two consecutive zeros of $J_{m-1}$, and a zero of $J_{m-1}$ between two consecutive zeros of $J_m$.

::: algorithm alg:trid-bessel-zeros (Dirichlet eigenvalues of the disk)
1. input: a bound $\lambda > 0$, and let $x = \sqrt\lambda$
2. find the zeros of $J_0$ below $x + 2\pi(x + 4)$ by Newton's method from McMahon's guesses, each in the interval of length $1$ about its guess
3. for $m = 1, 2, \ldots$ while the first zero of $J_{m-1}$ is below $x$: find the zero of $J_m$ between each two consecutive zeros of $J_{m-1}$. Use Newton's method from McMahon's guess, and bisect when a Newton step leaves the bracket
4. return the squares of the zeros below $x$, the zeros of $J_m$ with $m \ge 1$ twice, in increasing order
:::

```go file=examples/N12/heattrace/heattrace.go region=mcmahon
beta := (float64(k) + float64(m)/2 - 0.25) * math.Pi
mu := 4 * float64(m*m)
b8 := 8 * beta
return beta - (mu-1)/b8 - 4*(mu-1)*(7*mu-31)/(3*b8*b8*b8)
```

Each order loses its top zero, since the last bracket is open above, so the top moves down by a little more than $\pi/2$. Since $j_{m,1} > m$, orders up to $x$ are needed, and the margin $2\pi(x + 4)$ in step 2 covers the loss. The test checks $j_{0,1}$ and $j_{1,1}$ to $10^{-9}$, and $|J_m| < 10^{-12}$ at the zeros for $m \le 20$. With $\lambda = 9000$ it returns more than $2000$ eigenvalues, with $\lambda_{2000} = \lambda_{2001} = 8161.13$, so a cut at $2000$ splits a double pair. At this $\lambda$ Weyl's law with the term of Ivrii gives $N(\lambda) \approx \lambda/4 - \sqrt\lambda/2 = 1995$.

For a planar domain with a smooth boundary, $\operatorname{tr} e^{t\Delta_U} = \frac{A}{4\pi t} - \frac{L}{8\sqrt{\pi t}} + c + o(1)$ with the area $A$ and the length $L$ of the boundary, and $c = \frac16$ for a domain without holes. A least squares fit on a window of times recovers $A$, $L$ and $c$.

::: algorithm alg:trid-heat-fit (Area and length from a heat trace)
1. input: eigenvalues $\lambda_1, \ldots, \lambda_K$, a window $[t_0, t_1]$ and a number $n \ge 3$ of times
2. for $n$ equally spaced $t_i \in [t_0, t_1]$, let $Z_i = \sum_{k \le K} e^{-t_i \lambda_k}$ and $\phi(t_i) = \big( \frac{1}{4\pi t_i}, -\frac{1}{8\sqrt{\pi t_i}}, 1 \big)$
3. solve the normal equations $\sum_i \phi(t_i) \phi(t_i)^T x = \sum_i Z_i \phi(t_i)$ by Gaussian elimination
4. return $(A, L, c) = x$
:::

```go file=examples/N12/heattrace/heattrace.go region=fit
phi := [3]float64{1 / (4 * math.Pi * t), -1 / (8 * math.Sqrt(math.Pi*t)), 1}
z := Trace(eig, t)
for a := 0; a < 3; a++ {
    for b := 0; b < 3; b++ {
        g[a][b] += phi[a] * phi[b]
    }
    r[a] += phi[a] * z
}
```

With the first $2000$ eigenvalues of the disk, $n = 50$ and the window $[0.002, 0.02]$, the fit gives $A = 3.141690$, $L = 6.287627$ and $c = 0.170516$, against $\pi = 3.141593$, $2\pi = 6.283185$ and $\frac16$. The window is a compromise. At $t_0$ the missing eigenvalues contribute about $e^{-t_0 \lambda_{2000}}/(4t_0) \approx 10^{-5}$. At $t_1$ the terms of order $\sqrt t$ that the model leaves out are larger, and they move $c$ most. For the square the test checks @eq:trid-square-trace to $10^{-8}$ at $t = 0.01$.

::: check chk:trid-computing
1. Why does the fit of the disk give $A$ more accurately than $L$, and $L$ more accurately than $c$?
2. Which eigenvalue of the disk is $j_{2,1}^2$, counted with multiplicity, given $j_{2,1} = 5.1356$ and $j_{0,2} = 5.5201$?
:::
