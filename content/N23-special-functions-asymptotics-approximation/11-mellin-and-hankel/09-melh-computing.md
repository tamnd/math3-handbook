---
title: Computing on a grid in ln x
---

## The trapezoidal rule in $\ln x$

With $x = e^u$ the Mellin transform is $f^*(s) = \int_{-\infty}^\infty F(u) \, du$ with $F(u) = f(e^u) \, e^{su}$. In the fundamental strip $F$ decays exponentially at both ends. So we take the trapezoidal rule on the whole line, with a step $h > 0$:
$$ S_h(s) = h \sum_{j=-\infty}^\infty f(e^{jh}) \, e^{jhs} . $$ {#eq:melh-trapezoid}
The nodes $e^{jh}$ are equally spaced on a logarithmic scale, and there are many of them near 0. A singular factor $x^{s-1}$ does no harm.

*The error.* Let $s = \sigma + it$, let $f$ be holomorphic in the sector $|{\operatorname{Arg} z}| < \alpha$ with $\alpha \le \pi$, and let
$$ M = \sup_{|\theta| < \alpha} e^{-t\theta} \int_0^\infty |f(x e^{i\theta})| \, x^{\sigma - 1} \, dx < \infty . $$ {#eq:melh-sector-bound}
Then $F$ is holomorphic for $|\operatorname{Im} z| < \alpha$, and $\int |F(u + i\theta)| \, du \le M$. If also $F(u + i\theta) \to 0$ for $|u| \to \infty$, uniformly on each smaller strip, @thm:eums-trapezoid-line gives
$$ |S_h(s) - f^*(s)| \le \frac{2M}{e^{2\pi\alpha/h} - 1} . $$ {#eq:melh-trapezoid-error}
So half the step squares the exponential factor, and the number of correct digits doubles. If @thm:psum-poisson applies to $u \mapsto h F(hu)$, there is an exact form too:
$$ S_h(s) = \sum_{m=-\infty}^\infty f^* \Big( s + \frac{2\pi i m}{h} \Big) . $$ {#eq:melh-aliasing}
The error is the sum of the terms with $m \ne 0$. They are small if $f^*$ is small far up and down on the line.

::: example ex:melh-grid (The value $\Gamma(\frac12)$)
Let $f(x) = e^{-x}$ and $s = \frac12$. In the sector with $\alpha < \frac\pi2$ we have $\int_0^\infty e^{-x \cos\theta} x^{-1/2} \, dx = \sqrt{\pi / \cos\theta}$. So $M = \sqrt{\pi/\cos\alpha}$, and we may take the $\alpha$ with the best bound. The errors $S_h - \sqrt\pi$ are the numbers $2 \operatorname{Re} \sum_{m \ge 1} \Gamma(\frac12 + \frac{2\pi i m}{h})$.

| $h$ | error | bound @eq:melh-trapezoid-error |
| --- | --- | --- |
| 1 | $1.37 \cdot 10^{-4}$ | $1.1 \cdot 10^{-3}$ |
| $\frac12$ | $1.24 \cdot 10^{-8}$ | $7.9 \cdot 10^{-8}$ |
| $\frac14$ | $2.9 \cdot 10^{-17}$ | $3.0 \cdot 10^{-16}$ |

The sum must be cut off. At the right end $e^{-e^u}$ is below $10^{-23}$ for $u \ge 4$. At the left end $F$ decays only like $e^{u/2}$, and the part below $u = -U$ is about $2 e^{-U/2}$. For $U = 64$ this is $2.5 \cdot 10^{-14}$, and with $h = \frac12$ we need 137 nodes on $[-64, 4]$. A left end with slow decay costs more nodes than the accuracy in the middle. One can improve it by @thm:melh-direct: subtract the first terms of $f$ at 0, whose integrals over $(0, e^{-U})$ are known.
:::

@fig:melh-grid (a) shows the function $F$ of the example with the nodes. Part (b) compares the rule with a rule in $x$. There the singular factor $x^{-1/2}$ limits the order, and the error decreases only like the square root of the step.

::: figure fig:melh-grid {fig=n23-melh-grid width=1}
The transform of $e^{-x}$ at $s = \frac12$. (a) The function $F(u) = e^{u/2} e^{-e^u}$ for $-8 \le u \le 3$ and the nodes with $h = \frac12$. (b) The modulus of the error against the number of nodes. Dots: the trapezoidal rule in $u = \ln x$ on $[-64, 4]$. Squares: the midpoint rule in $x$ for $e^{-x} x^{-1/2}$ on $[0, 50]$.
:::

*Many values at once.* For $s = c + \frac{2\pi i k}{Nh}$ and $N$ nodes $u_j = u_0 + jh$ the sum is
$$ h \, e^{2\pi i k u_0/(Nh)} \sum_{j=0}^{N-1} f(e^{u_j}) \, e^{c u_j} \, e^{2\pi i jk/N} . $$
The numbers for $-\frac N2 \le k < \frac N2$ form one [[discrete-fourier-transform]]. The fast Fourier transform computes them with a multiple of $N \log_2 N$ operations instead of $N^2$. The inverse transform on the line $\operatorname{Re} s = c$ is a sum of the same kind.

## The Hankel transform as a correlation

Let $x = e^u$ and $y = e^w$. Then
$$ \mathcal{H}_\nu f(e^w) = \int_{-\infty}^\infty f(e^u) \, e^{2u} \, J_\nu(e^{u + w}) \, du . $$ {#eq:melh-correlation}
The kernel depends on $u + w$ only. With $u_j = u_0 + jh$ and $w_k = w_0 + kh$ for $0 \le j, k < N$ the trapezoidal rule gives
$$ \mathcal{H}_\nu f(e^{w_k}) \approx \sum_{j=0}^{N-1} a_j \, b_{j+k} , \qquad a_j = h \, f(e^{u_j}) \, e^{2u_j} , \quad b_m = J_\nu(e^{u_0 + w_0 + mh}) . $$ {#eq:melh-discrete-hankel}
We need only $2N - 1$ values of $J_\nu$ and not $N^2$. If we put $a_j$ at the place $-j$ of a cyclic array, the sum becomes a cyclic convolution, and three Fourier transforms compute it. The array must have at least $2N - 1$ places, filled with zeros, so that no index comes around and meets a wrong value.

```go file=examples/N23/mellin/grid.go region=hankel
size := 1
for size < 2*n {
    size *= 2
}
a, b := make([]complex128, size), make([]complex128, size)
for j, v := range f {
    a[(size-j)%size] = complex(h*v*math.Exp(2*(u0+float64(j)*h)), 0)
}
for m := 0; m < 2*n-1; m++ {
    b[m] = complex(J(math.Exp(u0+w0+float64(m)*h)), 0)
}
fft(a, 1)
fft(b, 1)
for i := range a {
    a[i] *= b[i]
}
fft(a, -1)
g := make([]float64, n)
for k := range g {
    g[k] = real(a[k]) / float64(size)
}
return g
```

::: example ex:melh-hankel-check (A check with eigenfunctions)
By @thm:melh-hankel-plancherel, $\phi_0(x) = e^{-x^2/2}$ and $\phi_1(x) = e^{-x^2/2}(1 - x^2)$ satisfy $\mathcal{H}_0 \phi_0 = \phi_0$ and $\mathcal{H}_0 \phi_1 = -\phi_1$. We take $N$ nodes with $u$ and $w$ from $-11.5$ to $2.3$, so $x$ and $y$ go from $1.0 \cdot 10^{-5}$ to $10.0$. The table has the largest error in modulus at the $N$ points $y$.

| $N$ | $h$ | error for $\phi_0$ | error for $\phi_1$ |
| --- | --- | --- | --- |
| 32 | 0.445 | $7.5 \cdot 10^{-2}$ | $2.0 \cdot 10^{-1}$ |
| 64 | 0.219 | $5.2 \cdot 10^{-3}$ | $1.9 \cdot 10^{-2}$ |
| 128 | 0.109 | $2.4 \cdot 10^{-6}$ | $3.1 \cdot 10^{-5}$ |
| 256 | 0.0541 | $4.9 \cdot 10^{-11}$ | $4.9 \cdot 10^{-11}$ |

The last error is the part of the integral below $x_0 = e^{-11.5}$, which is close to $\frac{x_0^2}{2} = 5.1 \cdot 10^{-11}$. More nodes do not help there, and one must move the left end. The large errors belong to large $y$. In the sector $|{\operatorname{Arg} z}| < \alpha$ the factor $J_0(yz)$ grows like $e^{y |z| \sin\alpha}$, so $M$ depends strongly on $y$, and $h$ must be small enough for the largest $y$.

For $f(x) = e^{-x^2}$, which has $\mathcal{H}_0 f(y) = \frac12 e^{-y^2/4}$, we applied the program two times on the same grid with $N = 256$. The result agrees with $f$ up to $2.6 \cdot 10^{-9}$.
:::

::: pitfall pit:melh-cutoff (A cutoff that changes the result)
Let $f(x) = x^{-1/2}$. The integral $\mathcal{H}_0 f(1) = \int_0^\infty \sqrt x \, J_0(x) \, dx$ does not converge, because $J_0(x)$ decays only like $\sqrt{\frac{2}{\pi x}}$. A program must stop at some $R$ and prints a number:

| $R$ | 50 | 51 | 52 | 53 |
| --- | --- | --- | --- | --- |
| $\int_0^R \sqrt x \, J_0(x) \, dx$ | $-0.215$ | $0.435$ | $1.125$ | $1.220$ |

The value goes up and down with the amplitude $\sqrt{2/\pi} = 0.798$ for every $R$, however large. The grid in $\ln x$ hides this, because its cutoff is far away and its step there is larger than a period of $J_0$. With a factor $e^{-\delta x}$ the integral converges. For $\delta = 0.1$, $0.01$ and $0.001$ it is $0.5244$, $0.4832$ and $0.4785$. The limit for $\delta \to 0+$ is $\frac{\sqrt2 \, \Gamma(3/4)}{\Gamma(1/4)} = 0.4780$, as the solution of @exr:melh-bessel shows. Before one computes, one must say which of these numbers is meant.
:::

::: check chk:melh-computing
1. How does the error @eq:melh-aliasing for $f(x) = \frac{1}{1 + x}$ at $s = \frac12$ depend on $h$? Give the first term.
2. Why can the formula @eq:melh-discrete-hankel be used with $w_0 \ne u_0$, and what does this change in the work?
3. A program computes $\mathcal{H}_0$ of the indicator of $[0, 1]$ on a grid in $\ln x$. Does @eq:melh-trapezoid-error apply?
:::
