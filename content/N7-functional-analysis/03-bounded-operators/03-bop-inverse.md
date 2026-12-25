---
title: Inverses and the Neumann series
---

An operator $T \in B(X, Y)$ is an **invertible operator** if there is an $R \in B(Y, X)$ with $R T = I$ on $X$ and $T R = I$ on $Y$. Then $R$ is unique, and we write $R = T^{-1}$. The equation $T x = y$ then has exactly one solution $x = T^{-1} y$ for each $y$, and $\lVert x \rVert \le \lVert T^{-1} \rVert \, \lVert y \rVert$. So a small change in $y$ makes a small change in $x$.

For a square matrix, a linear map that is one to one is also onto. For operators this fails in both directions.

- The right shift $S$ is one to one, but $e_1$ is not in its range. The left shift $S^*$ is onto, but $S^* e_1 = 0$.
- The operator $M$ is one to one, since $x f(x) = 0$ almost everywhere forces $f = 0$ almost everywhere. But $1$ is not in its range, since $1/x$ is not in $L^2[0, 1]$.
- $M_g$ is invertible exactly when $|g| \ge c$ almost everywhere for some $c > 0$, and then $M_g^{-1} = M_{1/g}$ (@exr:bop-mult-range).

A linear bijection between Banach spaces always has a bounded inverse. This is the bounded inverse theorem of Chapter 5. Here we build inverses by hand.

## The Neumann series

N3 proved that $I - T$ is invertible on a Banach space $X$ when $\sum_k \lVert T^k \rVert < \infty$, with the inverse $\sum_k T^k$. If $\lVert T \rVert < 1$, then $\lVert (I - T)^{-1} \rVert \le 1/(1 - \lVert T \rVert)$ (@prop:cmap-neumann). As a consequence, an operator close to an invertible operator is invertible (@cor:cmap-invertible-open). So the invertible operators form an open set in $B(X)$.

For $V$ the condition $\lVert T \rVert < 1$ gives the inverse of $I - \lambda V$ only for $|\lambda| < \pi/2$. The powers of $V$ do much better. N3 showed that $\lVert V^n \rVert \le 1/n!$ on $C[0, 1]$ (@exr:nsp-volterra, @thm:cmap-volterra). The same holds on $L^2[0, 1]$.

::: proposition prop:bop-volterra-powers (The powers of $V$)
For $n \ge 1$, $V^n$ is the integral operator with the kernel
$$ k_n(x, y) = \frac{(x - y)^{n-1}}{(n - 1)!} \ \text{ for } y < x , \qquad k_n(x, y) = 0 \ \text{ for } y \ge x . $$
Its norm satisfies $\lVert V^n \rVert \le 1/\big( (n - 1)! \sqrt{2n (2n - 1)} \big) \le 1/n!$.
:::

::: proof
The case $n = 1$ is the definition of $V$. Suppose that the formula holds for $n$. Then
$$ V^{n+1} f(x) = \int_0^x \int_0^t \frac{(t - y)^{n-1}}{(n - 1)!} f(y) \, dy \, dt = \int_0^x f(y) \int_y^x \frac{(t - y)^{n-1}}{(n - 1)!} \, dt \, dy = \int_0^x \frac{(x - y)^n}{n!} f(y) \, dy . $$
Fubini's theorem allows the change of order, since the kernel is bounded and $f$ is integrable on $[0, 1]$. For the norm, @prop:bop-kernel-bound gives
$$ \lVert V^n \rVert^2 \le \int_0^1 \!\! \int_0^x \frac{(x - y)^{2n-2}}{\big( (n - 1)! \big)^2} \, dy \, dx = \int_0^1 \frac{x^{2n-1}}{(2n - 1) \big( (n - 1)! \big)^2} \, dx = \frac{1}{2n (2n - 1) \big( (n - 1)! \big)^2} . $$
Since $n^2 \le 2n (2n - 1)$ for $n \ge 1$, this is at most $1/n!^2$.
:::

::: lean prop:bop-volterra-powers
:::

So $\lVert V^n \rVert^{1/n} \le (1/n!)^{1/n} \to 0$, although $\lVert V \rVert = 2/\pi$. Chapter 8 calls the limit of $\lVert T^n \rVert^{1/n}$ the spectral radius of $T$, and it shows that the spectrum of $V$ is $\{0\}$. @fig:bop-volterra-powers shows the functions $V^n 1 = x^n/n!$.

::: figure fig:bop-volterra-powers {fig=n7-bop-volterra-powers width=0.7}
The functions $V^n 1 = x^n/n!$ on $[0, 1]$ for $n = 0, 1, \dots, 5$. At $x = 1$ their values are $1/n!$, and they fall faster than any geometric sequence.
:::

::: theorem thm:bop-volterra-inverse (The inverse of $I - \lambda V$)
For each real $\lambda$ the operator $I - \lambda V$ is invertible in $B(L^2[0, 1])$, with $\lVert (I - \lambda V)^{-1} \rVert \le e^{|\lambda|}$. Its inverse is $I + R_\lambda$, where $R_\lambda$ is the integral operator with the kernel
$$ r_\lambda(x, y) = \lambda \, e^{\lambda (x - y)} \ \text{ for } y < x , \qquad r_\lambda(x, y) = 0 \ \text{ for } y \ge x . $$
:::

::: proof
By @prop:bop-volterra-powers, $\sum_n \lVert \lambda^n V^n \rVert \le \sum_n |\lambda|^n/n! = e^{|\lambda|}$. So @prop:cmap-neumann makes $I - \lambda V$ invertible, with the inverse $\sum_{n \ge 0} \lambda^n V^n$ of norm at most $e^{|\lambda|}$. The partial sum $\sum_{n = 1}^N \lambda^n V^n$ is the integral operator with the kernel
$$ \rho_N(x, y) = \sum_{n = 1}^N \lambda^n \frac{(x - y)^{n-1}}{(n - 1)!} \qquad (y < x) , $$
and $\rho_N = 0$ for $y \ge x$. These kernels converge to $r_\lambda$ uniformly on the square, so also in $L^2([0, 1]^2)$. By @prop:bop-kernel-bound applied to $\rho_N - r_\lambda$, the partial sums converge in $B(L^2[0, 1])$ to $R_\lambda$. So $\sum_{n \ge 1} \lambda^n V^n = R_\lambda$.
:::

::: lean thm:bop-volterra-inverse
:::

The theorem solves the Volterra equation $f - \lambda V f = g$ for every $g \in L^2[0, 1]$:
$$ f(x) = g(x) + \lambda \int_0^x e^{\lambda (x - y)} g(y) \, dy . $$
For a continuous $g$ there is a second way to see this. The function $F = V f$ has $F(0) = 0$ and $F' = f = g + \lambda F$, a linear differential equation of first order. Its solution is $F(x) = \int_0^x e^{\lambda (x - y)} g(y) \, dy$, and $f = g + \lambda F$.

::: example ex:bop-volterra-solve (Two Volterra equations)
Let $\lambda = 1$. For $g = 1$, $f(x) = 1 + \int_0^x e^{x - y} \, dy = e^x$. Indeed $e^x - \int_0^x e^y \, dy = 1$. For $g = x$, $f(x) = x + \int_0^x e^{x - y} y \, dy = x + (e^x - 1 - x) = e^x - 1$. The partial sums of the Neumann series for $g = 1$ are $\sum_{k \le N} V^k 1 = \sum_{k \le N} x^k/k!$, the Taylor polynomials of $e^x$. @fig:bop-neumann shows them.
:::

::: figure fig:bop-neumann {fig=n7-bop-neumann width=0.7}
The partial sums $\sum_{k \le N} V^k 1 = 1 + x + \dots + x^N/N!$ for $N = 0, 1, 2, 3$, and their limit $(I - V)^{-1} 1 = e^x$ on $[0, 1]$. The gap at $x = 1$ is less than $2/(N + 1)!$.
:::

## Computing the inverse

On a computer we replace $V$ by the matrix $A$ of @alg:bop-discretize and sum the Neumann series for $A$.

::: algorithm alg:bop-neumann (The Neumann series for $(I - A)^{-1} g$)
1. given a square matrix $A$, a vector $g$ and a tolerance $\tau$
2. let $f = g$ and $t = g$
3. repeat: let $t = A t$ and $f = f + t$
4. if $\max_i |t_i| < \tau$, return $f$
:::

```go file=examples/N7/opnorm/opnorm.go region=neumann
f := append([]float64(nil), g...)
term := append([]float64(nil), g...)
for m := 1; m <= maxTerms; m++ {
    term = MatVec(a, term)
    big := 0.0
    for i, t := range term {
        f[i] += t
        big = math.Max(big, math.Abs(t))
    }
    if big < tol {
        return f, m
    }
}
return f, maxTerms
```

For the matrix of $V$ with $\frac{h}{2}$ on the diagonal and $g = 1$, the terms $A^m g$ are close to $x^m/m!$, so $18$ terms reach $\tau = 10^{-15}$ for $n = 100$ and $n = 1000$, and $19$ terms for $n = 10$. The largest gap between $f$ and $e^{x_i}$ is $5.3 \cdot 10^{-3}$ for $n = 10$, $5.6 \cdot 10^{-5}$ for $n = 100$ and $5.7 \cdot 10^{-7}$ for $n = 1000$. It falls by the factor $100$ when $n$ grows by the factor $10$, so the error is of the order $h^2$.

::: check chk:bop-inverse
1. Solve $f - V f = e^x$.
2. Is $M + 2 I$ invertible? If so, find its inverse and its norm.
3. Why does @prop:cmap-neumann with $\lVert \lambda V \rVert < 1$ give the inverse of $I - \lambda V$ only for $|\lambda| < \pi/2$?
:::
