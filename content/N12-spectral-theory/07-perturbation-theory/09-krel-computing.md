---
title: Computing eigenvalues of perturbed operators
---

In the Hermite basis $g_n$ of @ex:sadj-oscillator, $x = (a + a^*)/\sqrt2$ with $a g_n = \sqrt n \, g_{n-1}$, so $x$ is tridiagonal with $\langle g_{n-1}, x g_n \rangle = \sqrt{n/2}$. Then $x^2 g_i$ lies in the span of $g_{i-2}, \ldots, g_{i+2}$ and $x^4 g_i$ in the span of $g_{i-4}, \ldots, g_{i+4}$. So the $n \times n$ blocks of the powers of the $(n + 4) \times (n + 4)$ matrix of $x$ are exact. Since $-\frac{d^2}{dx^2} = H_{osc} - x^2$ and $H_{osc} g_i = (2i + 1) g_i$, the matrix of $-\frac{d^2}{dx^2} + c_2 x^2 + c_4 x^4$ follows.

::: algorithm alg:krel-hermite-matrix (The anharmonic oscillator in the Hermite basis)
1. input: the size $n$ and the coefficients $c_2$, $c_4$
2. let $X$ be the $(n + 4) \times (n + 4)$ matrix with $X_{m-1, m} = X_{m, m-1} = \sqrt{m/2}$, and $X_2 = X X$, $X_4 = X_2 X_2$
3. let $h_{ij} = (c_2 - 1) (X_2)_{ij} + c_4 (X_4)_{ij} + (2i + 1) \delta_{ij}$ for $0 \le i, j < n$
4. return the eigenvalues of $h$, computed by the cyclic Jacobi method
:::

```go file=examples/N12/perturbation/perturbation.go region=hermite-matrix
x := XMatrix(n + 4)
x2 := mul(x, x)
x4 := mul(x2, x2)
h := make([][]float64, n)
for i := range h {
    h[i] = make([]float64, n)
    for j := range h[i] {
        h[i][j] = (c2-1)*x2[i][j] + c4*x4[i][j]
    }
    h[i][i] += float64(2*i + 1)
}
```

The lowest eigenvalue of $h$ is the least value of the form on the unit vectors of the span of $g_0, \ldots, g_{n-1}$. So it is an upper bound for the ground state, and it does not increase as $n$ grows. Adding an odd $g_{2j+1}$ changes nothing, since the matrix splits into even and odd blocks.

| $n$ | $-\frac{d^2}{dx^2} + x^2 + x^4$ | $-\frac{d^2}{dx^2} + x^4$ |
| --- | --- | --- |
| $4$ | $1.412602834411$ | $1.071091654200$ |
| $8$ | $1.394907011271$ | $1.065027659535$ |
| $12$ | $1.392566045772$ | $1.060452950654$ |
| $16$ | $1.392355491642$ | $1.060387843121$ |
| $20$ | $1.392353919521$ | $1.060365527703$ |
| $60$ | $1.392351641530$ | $1.060362090484$ |

On average both errors fall at about the same rate, by a factor of $10$ for every four or five more basis functions (@fig:krel-x4).

::: figure fig:krel-x4 {fig=n12-krel-x4 width=0.95}
(a) The lowest eigenvalue of the $n \times n$ matrix of @alg:krel-hermite-matrix for $-\frac{d^2}{dx^2} + x^4$ against $n$, decreasing to $1.0603620905$ (dashed). (b) Its error against $n$ on a log scale, together with the error for $-\frac{d^2}{dx^2} + x^2 + x^4$.
:::

## The series

Write the ground state of $H(\beta)$ as $e^{-x^2/2} \sum_k \beta^k P_k$ with $P_0 = 1$. Since $H(\beta) (e^{-x^2/2} P) = e^{-x^2/2} (L P + P + \beta x^4 P)$ with $L = -\frac{d^2}{dx^2} + 2x \frac{d}{dx}$, the terms of order $\beta^k$ give
$$ L P_k = \sum_{j=1}^{k} E_j P_{k-j} - x^4 P_{k-1} , \qquad L x^{2m} = 4m \, x^{2m} - 2m(2m - 1) \, x^{2m-2} . $$ {#eq:krel-bender-wu-recursion}
$P_k$ is even of degree $4k$, and we choose it with no constant term. With $P_k = \sum_{m=1}^{2k} c_m x^{2m}$ and the right side $\sum_m r_m x^{2m} + E_k$, the coefficient of $x^{2m}$ gives $4m \, c_m - (2m + 2)(2m + 1) c_{m+1} = r_m$, which is solved from $m = 2k$ down, and the constant term gives $E_k = -2 c_1 - r_0$.

::: algorithm alg:krel-bender-wu (The Bender-Wu recursion)
1. input: the order $K$
2. let $P_0 = 1$ and $E_0 = 1$
3. for $k = 1, \ldots, K$: form the coefficients $r_m$ of $\sum_{j=1}^{k-1} E_j P_{k-j} - x^4 P_{k-1}$; let $c_{2k+1} = 0$ and $c_m = (r_m + (2m + 2)(2m + 1) c_{m+1}) / (4m)$ for $m = 2k, \ldots, 1$; let $E_k = -2 c_1 - r_0$ and $P_k = \sum_m c_m x^{2m}$
4. return $E_0, \ldots, E_K$, as exact rationals
:::

```go file=examples/N12/perturbation/perturbation.go region=bender-wu
for m, c := range p[order-1] {
    rhs[m+2].Sub(rhs[m+2], c)
}
// E_order times P_0 is the unknown part; the other terms are known.
for j := 1; j < order; j++ {
    for m, c := range p[order-j] {
        rhs[m].Add(rhs[m], new(big.Rat).Mul(e[j], c))
    }
}
c := make([]*big.Rat, top+2)
for m := range c {
    c[m] = new(big.Rat)
}
for m := top; m >= 1; m-- {
    v := new(big.Rat).Mul(big.NewRat(int64((2*m+2)*(2*m+1)), 1), c[m+1])
    v.Add(v, rhs[m])
    c[m].Quo(v, big.NewRat(int64(4*m), 1))
}
// The constant term: -2 c_1 = rhs_0 + E_order.
eo := new(big.Rat).Mul(big.NewRat(-2, 1), c[1])
eo.Sub(eo, rhs[0])
e = append(e, eo)
p = append(p, c[:top+1])
```

The output starts $1, \frac34, -\frac{21}{16}, \frac{333}{64}, -\frac{30885}{1024}, \frac{916731}{4096}$, as in @eq:krel-anharmonic-series. The partial sums against the exact $E(\beta)$ from $80$ Hermite functions:

| order | $\beta = 0.01$ | $\beta = 0.1$ | $\beta = 1$ |
| --- | --- | --- | --- |
| $1$ | $1.0075$ | $1.075$ | $1.75$ |
| $2$ | $1.00736875$ | $1.061875$ | $0.4375$ |
| $3$ | $1.00737395313$ | $1.067078125$ | $5.640625$ |
| $4$ | $1.00737365151$ | $1.06406201172$ | $-24.5205078125$ |
| $6$ | $1.0073736719$ | $1.06430066159$ | $-1800.17$ |
| $8$ | $1.00737367208$ | $1.06392147877$ | $-226712.26$ |
| $10$ | $1.00737367208$ | $1.06239645755$ | $-44781121.4$ |
| exact | $1.00737367208$ | $1.06528550954$ | $1.39235164153$ |
