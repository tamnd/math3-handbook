---
title: Computing f(A)
---

By @prop:spub-laplacian, $f(-\frac{d^2}{dx^2}) = \mathcal{F}^{-1} M_{f(4\pi^2 \xi^2)} \mathcal{F}$ on the line. A computer replaces the line by a periodic box $[-\frac L2, \frac L2)$ and the transform by the discrete transform on $N$ points. The box operator $A_L$, the periodic operator of @ex:spub-periodic on an interval of length $L$, has compact resolvent, the orthonormal eigenvectors $L^{-1/2} e^{2\pi i k x/L}$ and the eigenvalues $4\pi^2 k^2/L^2$. So $f(A_L)$ multiplies the $k$-th Fourier coefficient by $f(4\pi^2 \xi_k^2)$ with $\xi_k = k/L$.

## The periodic box

Sample $u$ at $x_j = -\frac L2 + j h$, $h = L/N$, $j = 0, \dots, N-1$, with $N$ a power of two. A trigonometric polynomial with frequencies $k/L$, $-\frac N2 \le k < \frac N2$, is determined by its samples, and the discrete transform computes its coefficients exactly. The fast Fourier transform does this in $O(N \log N)$ operations.

::: algorithm alg:spub-fft-calculus (f(A) on a periodic box)
1. input: a function $f$ on $[0, \infty)$, the length $L$, and the samples $u_j = u(x_j)$ for $j = 0, \dots, N-1$
2. compute $c_k = \sum_j u_j e^{-2\pi i j k/N}$ by the fast Fourier transform
3. multiply $c_k$ by $f(4\pi^2 \xi_k^2)$, where $\xi_k = k/L$ for $k < \frac N2$ and $\xi_k = (k - N)/L$ otherwise
4. return $v_j = \frac1N \sum_k c_k e^{2\pi i j k/N}$
:::

```go file=examples/N12/functionalcalculus/functionalcalculus.go region=periodic
for k := range c {
    xi := Frequency(k, n, l)
    c[k] *= complex(f(4*math.Pi*math.Pi*xi*xi), 0) // the multiplier f(4 pi^2 xi^2)
}
```

The index $k \ge \frac N2$ stands for the negative frequency $k - N$, since $e^{2\pi i j k/N} = e^{2\pi i j (k - N)/N}$ on the grid. Using $k/L$ for all $k$ would treat a slowly varying function as a fast one and give a wrong answer.

How far is the box from the line? For $g \in \mathcal{S}(\mathbb{R})$, let $\Pi g(x) = \sum_m g(x + m L)$ be its periodization. Integrating term by term, the $k$-th Fourier coefficient of $\Pi g$ on the box is $L^{-1/2} \hat g(k/L)$. Both $\Pi f(A) g$ and $f(A_L) \Pi g$ therefore have the coefficients $L^{-1/2} f(4\pi^2 k^2/L^2) \hat g(k/L)$, whenever $f$ is bounded and continuous and $f(A) g$ again lies in $\mathcal{S}(\mathbb{R})$, as for the heat operator. So
$$ f(A_L) \, \Pi g = \Pi \, f(A) g . $$ {#eq:spub-periodization}
For the heat operator and $u = e^{-\pi x^2}$ this says that the box computes $\sum_m u(t, x + mL)$, with the exact solution $u(t, x) = (1 + 4\pi t)^{-1/2} e^{-\pi x^2/(1 + 4\pi t)}$ of @ex:spub-gaussian. The error is largest at the edge $x = -\frac L2$, where the image $u(t, \frac L2)$ adds
$$ (1 + 4\pi t)^{-1/2} e^{-\pi L^2 / (4 (1 + 4\pi t))} . $$
The sampling adds a second error, from the frequencies $|\xi| \ge \frac{N}{2L}$ that the grid cannot hold, of the order of $\hat u(\frac{N}{2L}) = e^{-\pi N^2/(4L^2)}$. With $N = 512$ and $L \le 40$ it is below $10^{-80}$. At $t = 1$ the image error is about $8 \times 10^{-4}$ for $L = 10$ and $2 \times 10^{-11}$ for $L = 20$, and for $L = 40$ only rounding remains (@fig:spub-computing). The tests check that the error is below $10^{-10}$ for $L = 40$, $N = 512$ and $t \le 1$.

::: figure fig:spub-computing {fig=n12-spub-computing width=0.95}
The error of $e^{t\Delta} u$ for $u = e^{-\pi x^2}$, computed by @alg:spub-fft-calculus with $N = 512$ points, against the exact solution, on a $\log_{10}$ scale. (a) The largest error over the grid for $0 \le t \le 1$ on boxes of length $L = 10$, $20$ and $40$, with the image error of @eq:spub-periodization dashed. (b) The error over the box of length $L = 10$ at $t = 1$: it comes from the edges, where the images enter.
:::

## The spectral measure on the grid

The same transform gives the spectral measure of a grid function for $A_L$. With $\hat u_k = h c_k$, an approximation of $\hat u(\xi_k)$ up to a phase, the measure has the atoms $4\pi^2 \xi_k^2$ with the weights $|\hat u_k|^2 / L$. By Parseval for the discrete transform, $\sum_k |c_k|^2 = N \sum_j |u_j|^2$, so the weights add up to $h \sum_j |u_j|^2$, the trapezoid rule for $\lVert u \rVert^2$. As $L \to \infty$, the sums $\sum_k \varphi(4\pi^2 \xi_k^2) |\hat u(\xi_k)|^2 / L$ are Riemann sums with step $1/L$ for $\int \varphi(4\pi^2 \xi^2) |\hat u(\xi)|^2 \, d\xi = \int \varphi \, d\mu_u$. For $u = e^{-\pi x^2}$ the limit is the measure with the density @eq:spub-gaussian-density, of mass $\frac{1}{\sqrt 2}$ and moments $\int \lambda^k \, d\mu_u = (2\pi)^{k - 1/2} \Gamma(k + \frac12)$. For a smooth function that decays fast the Riemann sums converge faster than any power of $1/L$, and the tests check the moments for $k \le 4$ to a relative error of $10^{-8}$ with $L = 40$ and $N = 512$.

## The Dirichlet operator on an interval

On $(0, a)$ with the Dirichlet condition the eigenfunctions are $\sin(k\pi x/a)$, by @ex:spub-dirichlet-interval and a change of scale. On the grid $x_j = j a/m$, $j = 1, \dots, m-1$, the vectors $s_k = (\sin(\pi j k/m))_j$, $k = 1, \dots, m-1$, are orthogonal. Extend a grid function $u$ to an odd sequence of length $2m$. The odd extension of $s_k$ is $(e^{\pi i j k/m} - e^{-\pi i j k/m})/2i$, whose discrete transform lives at the indices $k$ and $2m - k$. So multiplying the transform at $k$ and $2m - k$ by $f((k\pi/a)^2)$ multiplies the $s_k$-component of $u$ by $f$ of the eigenvalue of $\sin(k\pi x/a)$.

::: algorithm alg:spub-sine-calculus (f(A) for the Dirichlet operator)
1. input: a function $f$ on $[0, \infty)$, the length $a$, and the samples $u_j = u(j a/m)$ for $j = 1, \dots, m-1$, with $m$ a power of two
2. set $v_0 = v_m = 0$, $v_j = u_j$ and $v_{2m - j} = -u_j$ for $1 \le j < m$
3. compute the transform $V_k$ of $v$, of length $2m$
4. multiply $V_k$ by $f((k\pi/a)^2)$ for $k \le m$ and by $f(((2m - k)\pi/a)^2)$ for $k > m$
5. return the entries $1, \dots, m-1$ of the inverse transform, divided by $2m$
:::

```go file=examples/N12/functionalcalculus/functionalcalculus.go region=sine
// odd extension of length 2m: v_0 = v_m = 0, v_j = u_j, v_{2m-j} = -u_j
v := make([]complex128, 2*m)
for j := 1; j < m; j++ {
    v[j] = complex(u[j-1], 0)
    v[2*m-j] = complex(-u[j-1], 0)
}
if err := FFT(v, false); err != nil {
    return nil, err
}
// V_k = -2i sum_j u_j sin(pi j k / m), and V_{2m-k} = -V_k
for k := range v {
    kk := k
    if k > m {
        kk = 2*m - k
    }
    lam := float64(kk) * math.Pi / a
    v[k] *= complex(f(lam*lam), 0)
}
if err := FFT(v, true); err != nil {
    return nil, err
}
```

The result is exact for sums of $\sin(k\pi x/a)$ with $k < m$, and the tests check this for the heat operator on $(0, \pi)$ to $10^{-13}$. For the heat operator of @ex:spub-heat-interval and a general $u$ the algorithm computes the heat flow of the sine interpolant, whose terms beyond $k = m$ are damped by $e^{-k^2 t}$ in the exact solution as well.

::: pitfall
The box has compact resolvent and the line does not. The spectral measure of $u$ for $A_L$ is a sum of atoms, and $A_L$ has eigenvalues, while $-\frac{d^2}{dx^2}$ on the line has none (@prop:spub-laplacian). The atoms approximate $\mu_u$ only in the sense of integrals of continuous functions. The weight of a single atom tends to $0$ as $L \to \infty$, and $\mu_u(\{\lambda\}) = 0$ for every $\lambda$.
:::

::: check chk:spub-computing
1. What does @alg:spub-fft-calculus return for $u_j = \cos(6\pi x_j/L)$, $N \ge 8$, and $f(\lambda) = e^{-t\lambda}$?
2. Why does the frequency $(k - N)/L$ appear in step 3, and what goes wrong for $u_j = \cos(2\pi x_j/L)$ if $k/L$ is used for every $k$?
:::
