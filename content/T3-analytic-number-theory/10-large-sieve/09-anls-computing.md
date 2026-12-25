---
title: Computing the constant
---

For given points and $N$ we can compute the best constant $\Delta$ in @eq:anls-ls. How far is the theorem from it?

## A matrix

By @lem:anls-duality, $\Delta$ is the largest value of $\sum_n \big|\sum_r b_r e(n\alpha_r)\big|^2$ on the sphere $\sum |b_r|^2 = 1$. The sum over $n$ is a geometric series with the middle frequency $c = M + \frac{N + 1}2$:
$$ \sum_{n = M + 1}^{M + N} e(n\theta) = e(c\theta) \, \frac{\sin \pi N\theta}{\sin \pi\theta} . $$
The factor $e(c(\alpha_r - \alpha_s))$ goes away if we put $b'_r = b_r e(c\alpha_r)$ in place of $b_r$, and $|b'_r| = |b_r|$. So $\Delta$ does not depend on $M$, and it is the largest eigenvalue of the real symmetric matrix
$$ K = (k_{rs}) , \qquad k_{rr} = N , \quad k_{rs} = \frac{\sin \pi N(\alpha_r - \alpha_s)}{\sin \pi(\alpha_r - \alpha_s)} \quad (r \ne s) . $$ {#eq:anls-kernel}
Its form is a sum of squares, so no eigenvalue is negative.

::: algorithm alg:anls-best-constant (Best constant for given points)
**Input:** points $\alpha_1, \dots, \alpha_R$, the length $N$ and the number of steps.

1. Compute the matrix $K$ of @eq:anls-kernel.
2. Start with a vector $x$ in $\mathbb R^R$ with $Kx \ne 0$.
3. In each step compute $y = Kx$ and the quotient $\rho = \frac{x \cdot y}{x \cdot x}$. Replace $x$ by $\frac y{\lVert y \rVert_2}$, where $\lVert y \rVert_2 = \sqrt{y \cdot y}$.

**Output:** the last quotient $\rho$.
:::

```go file=examples/T3/largesieve/constant.go region=power
// Power returns the quotient x·Kx / x·x after the given number of steps x -> Kx, for a symmetric matrix K.
func Power(K [][]float64, steps int) float64 {
    x := make([]float64, len(K))
    for r := range x {
        x[r] = 1 + 1/float64(r+2)
    }
    quotient := 0.0
    for range steps {
        y := make([]float64, len(K))
        xy := 0.0
        for r, row := range K {
            for s, k := range row {
                y[r] += k * x[s]
            }
            xy += x[r] * y[r]
        }
        quotient = xy / Energy(x)
        size := math.Sqrt(Energy(y))
        for r := range y {
            x[r] = y[r] / size
        }
    }
    return quotient
}
```

Every quotient $\rho$ is a value of the form on a vector, so $\rho \le \Delta$ after every step (@prop:rayleigh-quotient-extremum). It tends to $\Delta$ if the first vector has a part in the space of the largest eigenvalue. For a bound from above we use the trace. The eigenvalues of $K^j$ are the powers of the eigenvalues of $K$, and none is negative, so
$$ \Delta \le \big(\operatorname{tr} K^j\big)^{1/j} \le R^{1/j} \Delta . $$ {#eq:anls-trace}
For $j = 2^{16}$ we need 16 squarings of the matrix, and $R^{1/j} < 1.0001$ for $R \le 128$. Both bounds agree in all digits of the table. These digits are computed with floating-point numbers and not proved. The bounds in the last two columns are proved.

| $Q$ | $N$ | Points | Best constant | $N + \frac1\delta - 1$ | $N + Q^2$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 50 | 32 | 81.39 | 139 | 150 |
| 10 | 100 | 32 | 137.05 | 189 | 200 |
| 10 | 200 | 32 | 228.54 | 289 | 300 |
| 20 | 200 | 128 | 352.58 | 579 | 600 |

The theorem is within a factor 2 here. It uses only the least distance, and most neighbours in @fig:anls-farey are further apart. @fig:anls-constant shows all $N$ up to 200. For $N = 1$ the best constant is the number 32 of the points.

::: figure fig:anls-constant {fig=t3-anls-constant width=0.85}
The fractions with denominators up to 10. Solid: the best constant for $N \le 200$. Dashed: $N + \frac1\delta - 1 = N + 89$. Dotted: $N + Q^2 = N + 100$. Dash and dot: $\pi N + 90$ from @prop:anls-weak.
:::

## The bound of the sieve

The second program finds the best $Q$ in @thm:anls-sieve. It computes $L$ for all $Q$ at once.

::: algorithm alg:anls-sieve-bound (Bound of the sieve)
**Input:** the length $N$, a limit $Q$ and the numbers $\nu(p)$ for the primes $p \le Q$.

1. Put $h(q) = 1$ for $1 \le q \le Q$.
2. For each prime $p \le Q$ and each multiple $q \le Q$ of $p$, multiply $h(q)$ by $\frac{\nu(p)}{p - \nu(p)}$, and by 0 if $p^2 \mid q$.
3. Compute $L(q) = h(1) + \dots + h(q)$ for each $q$.

**Output:** the least value of $\frac{N + q^2}{L(q)}$ for $1 \le q \le Q$, and this $q$.
:::

The work is $O(Q \log\log Q)$, as in the sieve of Eratosthenes. The program is `examples/T3/largesieve/sieve.go`, and the second column of the table in @sec:anls-sieve comes from it. A test compares the bound with the true number for 100 random sets of classes. The number is never above the bound.

::: check chk:anls-computing
1. Compute $K$ for $N = 4$ and the points $0, \frac12$. Which $\Delta$ do you get?
2. Why is the trace of $K$ equal to $RN$, and which bound does @eq:anls-trace give for $j = 1$?
:::
