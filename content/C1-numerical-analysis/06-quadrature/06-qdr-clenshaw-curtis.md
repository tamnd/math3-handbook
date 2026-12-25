---
title: Clenshaw-Curtis quadrature
---

Gauss rules have the highest degree, but their nodes must be computed, and the rules for $n$ and $2n$ nodes share no values. Chapter 4 showed that interpolation in the Chebyshev points $x_j = \cos(j\pi/n)$ is close to best approximation, and Chapter 5 computed the Chebyshev coefficients of the interpolant with one FFT. Integrating that interpolant gives a rule with explicit nodes, positive weights and a fast algorithm. On most integrands it is about as accurate as Gauss.

## The rule

Each Chebyshev polynomial has a simple integral. With $x = \cos \theta$,
$$ \int_{-1}^{1} T_k(x) \, dx = \int_0^{\pi} \cos k\theta \, \sin \theta \, d\theta = \begin{cases} \dfrac{2}{1 - k^{2}} , & k \text{ even} , \\ 0 , & k \text{ odd} , \end{cases} $$ {#eq:qdr-chebyshev-moments}
since $2 \cos k\theta \sin \theta = \sin(k + 1)\theta - \sin(k - 1)\theta$ and $\int_0^{\pi} \sin m\theta \, d\theta = (1 - (-1)^{m})/m$ for $m \ne 0$. The case $k = 1$ is direct.

::: definition def:qdr-clenshaw-curtis (Clenshaw-Curtis rule)
Let $n \ge 1$ and let $p_n = \sum_{k = 0}^{n} c_k T_k$ be the interpolant of $f$ in the $n + 1$ Chebyshev points $x_j = \cos(j\pi/n)$ of @def:itp-chebyshev-points. The Clenshaw-Curtis rule is
$$ Q^{\mathrm{CC}}_{n}(f) = \int_{-1}^{1} p_n(x) \, dx = \sum_{\substack{k = 0 \\ k \text{ even}}}^{n} \frac{2 \, c_k}{1 - k^{2}} . $$
**Clenshaw-Curtis quadrature** is integration with these rules, on other intervals after a linear change of variable.
:::

::: lean def:qdr-clenshaw-curtis
:::

The coefficients $c_k$ come from one FFT of length $2n$, by @prop:tgi-chebyshev-dct, so the rule costs $O(n \log n)$ operations besides the $n + 1$ values of $f$. The Go function `ClenshawCurtis` calls `ChebCoeffsFFT` of Chapter 5 and adds the even terms. The rule is interpolatory with $n + 1$ nodes, so its degree of exactness is at least $n$, and it is $n + 1$ for even $n$ by symmetry.

## The weights

The weights follow by putting @eq:bap-coeff-sum into the definition.

::: proposition prop:qdr-clenshaw-curtis-weights (Clenshaw-Curtis weights) {lean="none: the proof is long: sums of cosines from the Chebyshev series of the interpolant"}
Let $n$ be even. The Clenshaw-Curtis rule is $\sum_{j = 0}^{n} w_j f(x_j)$ with
$$ w_j = \frac{\gamma_j}{n} \Bigl( 1 - \sum_{k = 1}^{n/2} \frac{b_k}{4k^{2} - 1} \cos \frac{2kj\pi}{n} \Bigr) , $$ {#eq:qdr-cc-weights}
where $\gamma_0 = \gamma_n = 1$ and $\gamma_j = 2$ otherwise, and $b_k = 2$ for $k < n/2$ and $b_{n/2} = 1$. All the weights are positive.
:::

::: proof
By @eq:bap-coeff-sum, $c_k = \frac{2}{n} \sum''_{j} f(x_j) \cos(jk\pi/n)$, where the double prime halves the terms $j = 0$ and $j = n$, and $c_0$ and $c_n$ are halved again. Put this into the definition and collect the coefficient of $f(x_j)$. The term $k = 0$ gives $\frac{2}{n} \cdot \frac{1}{2} \cdot 2 = \frac{2}{n}$. An even $k = 2m$ with $0 < 2m < n$ gives $\frac{2}{n} \cos(2mj\pi/n) \cdot \frac{2}{1 - 4m^{2}}$, and $k = n$ gives half of that. Taking out $\frac{2}{n}$, and the factor $\frac{1}{2}$ for $j = 0$ and $j = n$, gives @eq:qdr-cc-weights. For positivity, $\frac{1}{4k^{2} - 1} = \frac{1}{2} \bigl( \frac{1}{2k - 1} - \frac{1}{2k + 1} \bigr)$, so $\sum_{k \ge 1} \frac{2}{4k^{2} - 1} = 1$ by telescoping. Since $b_{n/2} = 1 < 2$, the sum $\sum_{k} b_k/(4k^{2} - 1)$ is less than 1, so the bracket is positive for every $j$.
:::

For $n = 4$ the weights are $\frac{1}{15}, \frac{8}{15}, \frac{4}{5}, \frac{8}{15}, \frac{1}{15}$. A cosine transform computes all the weights in $O(n \log n)$ operations.

```go file=examples/C1/quad/quad.go region=clenshaw-curtis
w := make([]float64, n+1)
for j := 0; j <= n; j++ {
    s := 1.0 // the term k = 0
    for k := 1; k <= n/2; k++ {
        b := 2.0
        if 2*k == n {
            b = 1 // the last term is halved
        }
        s -= b / float64(4*k*k-1) * math.Cos(float64(2*k*j)*math.Pi/float64(n))
    }
    w[j] = 2 * s / float64(n)
}
w[0] /= 2
w[n] /= 2
return w
```

The Go test checks that the weights are positive and sum to 2. The Chebyshev points for $n$ are among those for $2n$, so doubling $n$ reuses all the old values, which gives a free error estimate.

## Gauss against Clenshaw-Curtis

With $N$ values of $f$, the Gauss rule has the degree $2N - 1$ and the Clenshaw-Curtis rule about $N$. One expects Gauss to need half as many values. @fig:qdr-gauss-vs-cc shows the comparison for three functions.

::: figure fig:qdr-gauss-vs-cc {fig=c1-qdr-gauss-vs-cc width=0.95}
The errors of Gauss-Legendre (black dots) and Clenshaw-Curtis (accent circles) on $[-1, 1]$ against the number $N$ of values of $f$, for $N = 3, 5, \dots, 65$. (a) $f = e^{x}$: Gauss reaches the rounding level at $N = 7$ and Clenshaw-Curtis at $N = 13$. (b) $f = 1/(1 + 16x^{2})$: the two errors are close down to about $10^{-10}$, and at $N = 65$ they are $1.3 \cdot 10^{-14}$ and $9.5 \cdot 10^{-13}$. (c) $f = \lvert x \rvert^{3}$: both errors fall like $N^{-4}$, and at $N = 65$ they are $8.8 \cdot 10^{-8}$ and $9.7 \cdot 10^{-8}$.
:::

Only for the entire function $e^{x}$ is the factor 2 visible. The Go example prints the comparison for the second function, with $n$ Gauss nodes and $n + 1$ Chebyshev points:

```text
4   1.5e-01  2.6e-01
8   2.3e-02  3.1e-02
16  4.4e-04  5.8e-04
32  1.6e-07  2.3e-07
```

Trefethen explained this [@trefethen2008]. Clenshaw-Curtis is exact only up to the degree $n + 1$, but it integrates $T_k$ for $n < k < 2n$ almost correctly. At the points $x_j$, $T_k$ takes the same values as $T_{2n - k}$, which is aliasing as in Chapter 5, so the rule returns $\int T_{2n - k} = 2/(1 - (2n - k)^{2})$ in place of $2/(1 - k^{2})$. The two numbers differ much only when $k$ is near $2n$, and there the coefficient of $T_k$ in a smooth function is already as small as the error of Gauss. So the error of the rule on $f = \sum a_k T_k$ is roughly $\sum_{k > n} \lvert a_k \rvert$ times small factors. For a function analytic in $E_\rho$ the coefficients fall like $\rho^{-k}$, and the Clenshaw-Curtis error is $O(\rho^{-n})$, against $O(\rho^{-2n})$ for Gauss. Trefethen also showed that the Clenshaw-Curtis error first falls at about the Gauss rate $\rho^{-2n}$, and changes to the slower rate only when it is already small; in panel (b) the change comes near $10^{-10}$. For a function with $k$ derivatives of bounded variation, both errors are $O(n^{-k})$, with similar constants [@trefethen2008].

A non-example: Clenshaw-Curtis rules with equispaced nodes in place of Chebyshev points would be the Newton-Cotes rules, with their negative weights. The positivity of @prop:qdr-clenshaw-curtis-weights depends on the clustering of the points near $\pm 1$.

::: pitfall pit:qdr-count-values
Compare rules at the same number of values of $f$, not at the same $n$. The Go function `ClenshawCurtis(f, n)` uses $n + 1$ values, and `Gauss(f, a, b, n)` uses $n$. For expensive integrands the count of values is the cost, and the reuse of values when $n$ doubles also counts in favor of Clenshaw-Curtis.
:::

::: check chk:qdr-clenshaw-curtis
1. Show with @eq:qdr-cc-weights that the Clenshaw-Curtis rule for $n = 2$ is Simpson's rule.
2. Check that the weights for $n = 4$ sum to 2.
3. For which of the three functions of @fig:qdr-gauss-vs-cc would you prefer Gauss, and why?
:::
