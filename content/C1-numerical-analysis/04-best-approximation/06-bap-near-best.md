---
title: Near-best approximation in practice
---

The Remez algorithm gives the best polynomial, but it is nonlinear and each step solves a dense system and searches for extreme points. Interpolation at Chebyshev points costs one sum, or one FFT. How much accuracy does the cheap method lose? @fig:bap-near-best answers for two functions: hardly any.

::: figure fig:bap-near-best {fig=c1-bap-near-best width=0.95}
The best error $E_n(f)$ (dots) and the largest error of the interpolant at the Chebyshev points (hollow dots, joined), on a scale of powers of ten. The functions are $e^{x}$ with $n = 1, \dots, 12$ (black) and for Runge's function with even $n$ up to $40$ (accent). In both cases the two errors differ by a factor of about 2 or less.
:::

## The near-best bound

::: proposition prop:bap-near-best (Chebyshev interpolation is near-best) {lean="none: this library has only the bound with the Lebesgue constant, not the bound with the logarithm"}
Let $p_n$ interpolate $f \in C[-1, 1]$ at the Chebyshev points $\cos(j\pi/n)$, $j = 0, \dots, n$. Then
$$ \lVert f - p_n \rVert_\infty \le \Bigl( 2 + \frac{2}{\pi} \log(n + 1) \Bigr) E_n(f) . $$ {#eq:bap-near-best}
:::

::: proof
By Lebesgue's inequality (@thm:itp-lebesgue), applied with the minimax approximation $p^*$, $\lVert f - p_n \rVert_\infty \le (1 + \Lambda_n) E_n(f)$. For the Chebyshev points $\Lambda_n \le \frac{2}{\pi} \log(n + 1) + 1$, the bound quoted in @sec:itp-runge from [@trefethen2019, Chapter 15].
:::

The factor is $4.9$ for $n = 100$, $6.4$ for $n = 1000$ and less than $10$ for $n \le 10^{5}$. So Chebyshev interpolation loses less than one decimal digit against the best polynomial of the same degree, for every continuous $f$. In practice the loss is smaller still. The Go example of the package prints $E_n(e^{x})$, the error of the interpolant and their ratio:

```text
1  2.7880e-01  5.5760e-01  2.000
2  4.5017e-02  7.8526e-02  1.744
3  5.5284e-03  1.0880e-02  1.968
4  5.4667e-04  1.0660e-03  1.950
5  4.5206e-05  8.9592e-05  1.982
6  3.2109e-06  6.3634e-06  1.982
7  1.9983e-07  3.9737e-07  1.989
8  1.1064e-08  2.2030e-08  1.991
```

The ratio tends to 2. The reason is in the proof of @thm:bap-analytic-decay. When the coefficients fall fast, $f - f_n$ is close to $a_{n + 1} T_{n + 1}$, which equioscillates, so $E_n(f) \approx \lvert a_{n + 1} \rvert$. At the nodes $T_{n + 1}$ has the values of $T_{n - 1}$, so $f - p_n$ is close to $a_{n + 1} (T_{n + 1} - T_{n - 1})$, whose largest value is close to $2 \lvert a_{n + 1} \rvert$. A non-example: for equispaced points the same argument gives the factor $1 + \Lambda_n$ with $\Lambda_n$ growing like $2^{n}$, so the bound is useless beyond $n \approx 20$.

## How many points?

@thm:bap-analytic-decay turns into a rule for the degree. If $f$ is analytic inside $E_\rho$, the error of $p_n$ is about $\rho^{-n}$, so a relative accuracy $\varepsilon$ needs
$$ n \approx \frac{\log(1/\varepsilon)}{\log \rho} . $$ {#eq:bap-degree}
For Runge's function with $\varepsilon = 10^{-16}$ this gives $n \approx 185$, and the interpolant of degree 182 is the first with error below $10^{-15}$. For $e^{x}$ the interpolant of degree 14 already has error $8.9 \cdot 10^{-16}$. For $\lvert x \rvert$ the error falls like $1/n$, and 16 digits would need about $10^{15}$ points. Such functions are split at the bad point, and each piece is smooth.

## Computing with Chebyshev interpolants

Once $f$ is replaced by $p_n = \sum_{k = 0}^{n} c_k T_k$ on $[-1, 1]$, many operations become operations on the coefficients.

*Values.* Clenshaw's algorithm evaluates the sum without computing the $T_k$. Put $b_{n + 1} = b_{n + 2} = 0$ and $b_k = c_k + 2x \, b_{k + 1} - b_{k + 2}$ for $k = n, \dots, 1$; then $p_n(x) = c_0 + x \, b_1 - b_2$. To see this, write $c_k = b_k - 2x b_{k + 1} + b_{k + 2}$ in the sum and use @eq:bap-chebyshev-rec: the sum telescopes, and only the terms with $T_0$ and $T_1$ remain [@clenshaw1955].

```go file=examples/C1/approx/approx.go region=clenshaw
var b1, b2 float64
for k := len(c) - 1; k >= 1; k-- {
    b1, b2 = c[k]+2*x*b1-b2, b1
}
return c[0] + x*b1 - b2
```

*Integrals.* From $T_k(\cos \theta) = \cos k\theta$ one finds $\int_{-1}^{1} T_k \, dx = 2/(1 - k^2)$ for even $k$ and $0$ for odd $k$. So $\int_{-1}^{1} p_n \, dx = \sum_{k \text{ even}} 2 c_k/(1 - k^2)$. For $e^{x}$ with $n = 14$ this gives $2.350402387287603$, with error $4.4 \cdot 10^{-16}$. This is Clenshaw-Curtis quadrature, the subject of a section of Chapter 6.

*Roots.* The real zeros of $f$ in $[-1, 1]$ are approximated by those of $p_n$. They are the eigenvalues of an $n \times n$ matrix built from the $c_k$, the colleague matrix, that lie in $[-1, 1]$; Chapter 9 computes eigenvalues.

*Remez against interpolation.* The Remez algorithm costs $O(n^3)$ operations in each step for the dense system, and more for the search for extreme points; the interpolant costs $O(n \log n)$ with the FFT of Chapter 5. The best approximation is worth its cost when a polynomial is computed once and evaluated billions of times. An example is the mathematical library of a computer, where a uniform bound on the error is part of the specification. For computing with functions, the interpolant is the better tool.

::: pitfall pit:bap-near-best-factor
"Near-best" is a statement relative to $E_n(f)$, not a promise of small errors. For $\lvert x \rvert$ both $E_n$ and the error of the interpolant fall like $1/n$. Estimate the size of $E_n(f)$ first, from the decay of the coefficients $c_k$, and choose $n$ from that.
:::

::: check chk:bap-near-best
1. Evaluate $p(x) = 1 + 2T_1(x) + 3T_2(x)$ at $x = \frac{1}{2}$ by Clenshaw's algorithm, and check the answer with $T_2 = 2x^2 - 1$.
2. A function is analytic inside $E_2$. About what degree gives 12 correct digits?
3. Compute $\int_{-1}^{1} T_2 \, dx$ from the formula above and directly.
:::
