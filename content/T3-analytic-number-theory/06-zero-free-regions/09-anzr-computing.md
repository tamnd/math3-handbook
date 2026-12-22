---
title: Computing regions
---

The proofs work for all heights and give a thin strip. A computer can treat a bounded set and give a large one. We do two such computations, and we say what they prove.

## No zero in a rectangle

By @thm:argp-argument-principle the number of zeros of $\zeta$ in a rectangle that does not contain $1$ is the number of turns of $\zeta(s)$ around $0$, when $s$ runs once around the boundary. Sample points show the turns only if $\zeta$ does nothing unexpected between them. So we need a bound for $\zeta'$. Differentiate @eq:anzf-zeta-em with $K = 0$. The remainder is holomorphic for $\sigma > -1$, and @eq:cif-estimates on the circle of radius $\frac12$ about $s$ bounds its derivative. For $\sigma \ge 0$ and $N \ge 2$ this gives
$$ |\zeta'(s)| \le \sum_{n < N} \frac{\log n}{n^\sigma} + N^{1 - \sigma} \Big( \frac{\log N}{|s - 1|} + \frac{1}{|s - 1|^2} \Big) + \frac{\log N}{2N^\sigma} + \frac{(|s| + \frac12)(|s| + \frac32)}{6 (\sigma + \frac12) N^{\sigma + 1/2}} . $$ {#eq:anzr-derivative-bound}

::: algorithm alg:anzr-certificate (No zero in a rectangle)
**Input:** a rectangle in the half-plane $t \ge 1$, and a bound $\varepsilon$ for the error of one value of $\zeta$.

1. Begin with the four sides as pieces of the boundary.
2. For a piece with the midpoint $m$ and the half length $r$, compute $\zeta(m)$ and a bound $D$ for $|\zeta'|$ on the piece from @eq:anzr-derivative-bound.
3. If $|\zeta(m)| > Dr + 3\varepsilon$, the image of the piece is in a disc that does not contain $0$. Add the change of the angle over the piece. Otherwise cut the piece into two halves and go to step 2.

**Output:** the sum of the angles divided by $2\pi$. This is the number of zeros in the rectangle.
:::

```go file=examples/T3/regions/certificate.go region=certificate
corner := []complex128{lo, complex(real(hi), imag(lo)), hi, complex(real(lo), imag(hi)), lo}
angle := 0.0
var walk func(a, b complex128) bool
walk = func(a, b complex128) bool {
    m, r := (a+b)/2, cmplx.Abs(b-a)/2
    v, eps := value(m)
    t := math.Min(imag(a), imag(b))
    size := cmplx.Abs(m) + r
    D := DerivativeBound(math.Min(real(a), real(b)), size, t, int(size)+10)
    if cmplx.Abs(v) > D*r+3*eps { // the image of [a, b] lies in the disc about v with the radius D*r
        va, _ := value(a)
        vb, _ := value(b)
        angle += cmplx.Phase(v/va) + cmplx.Phase(vb/v)
        pieces++
        return true
    }
    return r > 1e-9 && walk(a, m) && walk(m, b)
}
for i := 0; i < 4; i++ {
    if !walk(corner[i], corner[i+1]) {
        return 0, pieces, false
    }
}
return int(math.Round(angle / (2 * math.Pi))), pieces, true
```

The algorithm stops if no zero lies on the boundary. For the rectangle $0.51 \le \sigma \le 1$, $1 \le t \le 50$ it uses $2323$ pieces and finds $0$ turns (@fig:anzr-argument). For $0.4 \le \sigma \le 1$ it uses $2005$ pieces and finds $10$ turns. These are the ten zeros of Section 2.9. By the symmetry about $\sigma = \frac12$, the rectangle $0 \le \sigma \le 0.49$ is free of zeros too.

What is proved here? The bound for $\zeta'$ and the bound for the truncation error are proved. The rounding errors of the machine are not: the program allows $10^{-10}$ for one value, and we did not prove that this is enough. A computation with intervals would close this gap.

::: figure fig:anzr-argument {fig=t3-anzr-argument width=0.7}
The image of the boundary of the rectangle $0.51 \le \sigma \le 1$, $1 \le t \le 20$ under $\zeta$. The left side of the rectangle is solid, the right side is dashed, and the two short sides are dotted. The curve passes near the cross at $0$ but does not go around it.
:::

## No real zero

For a real character $\chi$ modulo $q$ let $S(x) = \sum_{n \le x} \chi(n)$. By partial summation, for $\sigma > 0$ and $\chi \neq \chi_0$,
$$ L(\sigma, \chi) = \sigma \int_1^\infty S(x) \, x^{-\sigma - 1} \, dx . $$ {#eq:anzr-l-integral}
If no $S(x)$ is negative, then $L(\sigma, \chi) > 0$ for all $\sigma > 0$. This proof takes one minute by hand for small $q$. The sums of $\chi_{-7}$ are $1, 2, 1, 2, 1, 0$. For $\chi_5$ they are $1, 0, -1, 0$, and the test fails.

Then we go from $\frac12$ to $1$ in steps. Differentiate @eq:anzr-l-integral and use $|1 - \sigma \log x| \le 1 + \sigma \log x$. This gives
$$ |L'(\sigma, \chi)| \le \int_1^\infty |S(x)| \, (1 + \sigma \log x) \, x^{-\sigma - 1} \, dx . $$ {#eq:anzr-slope}
The integrand falls when $\sigma$ grows. So a bound at $\sigma$ holds for all larger values.

::: algorithm alg:anzr-real-zeros (No real zero of L)
**Input:** a fundamental discriminant $D$, with $q = |D|$.

1. Compute $S(1), \dots, S(q - 1)$. If none is negative, stop: $L(\sigma, \chi_D) > 0$ for $\sigma > 0$.
2. Put $\sigma = \frac12$.
3. Compute a lower bound $v$ for $L(\sigma, \chi_D)$ with @alg:anch-l-value and an upper bound $B$ for the right side of @eq:anzr-slope. If $v$ is not positive, stop with no result.
4. Replace $\sigma$ by $\sigma + 0.99 \frac vB$. If $\sigma \le 1$, go to step 3.

**Output:** a proof that $L(\sigma, \chi_D) > 0$ for $\frac12 \le \sigma \le 1$, apart from rounding.
:::

```go file=examples/T3/regions/realzeros.go region=realzeros
S, low, _ := PartialSums(D)
if low >= 0 {
    return 0, math.Inf(1), true
}
chi := characters.Quadratic(D)
least = math.Inf(1)
for sigma := 0.5; sigma <= 1; values++ {
    v, bound := characters.LValue(complex(sigma, 0), chi, 3, 6)
    least = math.Min(least, real(v))
    step := (real(v) - bound - Round) / SlopeBound(S, sigma)
    if step < 1e-7 {
        return values, least, false
    }
    sigma += 0.99 * step
}
return values, least, true
```

| $\lvert D \rvert \le$ | discriminants | step 1 is enough | values of $L$ | most for one $D$ | least value |
|---|---|---|---|---|---|
| $200$ | $122$ | $42$ | $346$ | $30$ | $0.0671$ |
| $1000$ | $607$ | $158$ | $2074$ | $30$ | $0.0671$ |
| $10000$ | $6086$ | $1157$ | $27299$ | $80$ | $0.0223$ |

In the first two rows the most difficult discriminant is $-163$, in both senses. In the last row it is $7213$ for the number of values, and $-2787$ for the least value. No case fails (@fig:anzr-real-zeros). So there is no real zero of $L(s, \chi_D)$ on $[\frac12, 1]$ for $|D| \le 10^4$, and hence, by @prop:anch-zeros, none on $(0, 1)$. The remark about rounding holds here too.

::: figure fig:anzr-real-zeros {fig=t3-anzr-real-zeros width=0.85}
$L(\sigma, \chi_D)$ on $[\frac12, 1]$ for the $122$ fundamental discriminants with $1 < |D| \le 200$. The thick curve is $D = -163$. No curve reaches $0$.
:::

::: check chk:anzr-computing
1. The certificate finds $0$ turns although it fails for a rectangle with a zero on its side. What happens in that case?
2. Find the partial sums of $\chi_{-8}$ and prove that $L(\sigma, \chi_{-8}) > 0$ for $\sigma > 0$.
3. Does the table prove that there is no exceptional zero for $q \le 10^4$?
:::
