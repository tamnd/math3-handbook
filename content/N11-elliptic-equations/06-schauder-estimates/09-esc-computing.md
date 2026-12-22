---
title: Measuring and walking
---

## An exponent from integrals

@thm:esc-campanato is also a method of measurement. The root of $J(g, B_r) / |B_r|$ is the root of the mean square distance of $g$ to its mean. If it behaves as $r^\gamma$, then halving $r$ divides it by $2^\gamma$, and a logarithm shows $\gamma$.

::: algorithm alg:esc-oscillation (Exponent of a function at a point)
Input: a function $g$ on a disc around $0$ and an integer $k$. Output: the exponent that the scale $r = 2^{-k}$ shows. Compute the oscillation for the radii $r$ and $r/2$ with the midpoint rule in polar coordinates. Return the logarithm to the base $2$ of their quotient.
:::

```go file=examples/N11/schauder/schauder.go region=oscillation
// Oscillation returns the root of J(g, B_r)/|B_r| for the disc B_r around 0:
// the root of the mean square distance of g to its mean. It uses the midpoint
// rule with m rings and 4m angles.
func Oscillation(g func(x, y float64) float64, r float64, m int) float64 {
    var area, sum, square float64
    for i := 0; i < m; i++ {
        s := (float64(i) + 0.5) * r / float64(m)
        for k := 0; k < 4*m; k++ {
            t := (float64(k) + 0.5) * math.Pi / float64(2*m)
            v := g(s*math.Cos(t), s*math.Sin(t))
            area += s
            sum += s * v
            square += s * v * v
        }
    }
    mean := sum / area
    return math.Sqrt(math.Max(square/area-mean*mean, 0))
}

// Exponent returns the slope of log Oscillation against log r between the
// radii 2^-k and 2^-(k+1): the Hölder exponent that this scale shows.
func Exponent(g func(x, y float64) float64, k int) float64 {
    r := math.Pow(2, -float64(k))
    return math.Log2(Oscillation(g, r, 60) / Oscillation(g, r/2, 60))
}
```

::: example ex:esc-exponents (Two families, two answers)
For the functions @eq:esc-gamma-family the program computes $\partial_{12} u$ by difference quotients and then its exponent. For $\gamma = 0.1, 0.2, \dots, 0.9$ it returns $\gamma$ with an error below $0.0001$. The second derivatives are as smooth as the right side, and no less (@fig:esc-exponent).

For $u = xy \sqrt{-\log r}$ the numbers are different. The table gives the oscillations over $B_r$ with $r = 2^{-k}$, and the exponents.

| $k$ | osc. of $\Delta u$ | exponent | osc. of $\partial_{12} u$ | exponent |
| --- | --- | --- | --- | --- |
| $3$ | $0.4696$ | $0.1952$ | $0.1735$ | $0.1906$ |
| $6$ | $0.3382$ | $0.1068$ | $0.1258$ | $0.1052$ |
| $12$ | $0.2419$ | $0.0564$ | $0.0904$ | $0.0559$ |
| $24$ | $0.1721$ | $0.0291$ | $0.0644$ | $0.0289$ |
| $48$ | $0.1221$ | $0.0148$ | $0.0458$ | $0.0147$ |

Both exponents go to $0$, about as $0.7/k$. So $\Delta u$ is in no Hölder space, and @thm:esc-interior is silent. The last column has a second message. The oscillation of $\partial_{12} u$ goes to $0$, although $\partial_{12} u$ itself is not bounded: its mean over $B_r$ grows, and the integral $J$ does not see the mean.
:::

::: figure fig:esc-exponent {fig=n11-esc-exponent width=0.9}
Exponents that the program measures for $\partial_{12} u$. (a) For the family @eq:esc-gamma-family against $\gamma$, on the scale $r = 2^{-6}$. (b) For $u = xy \sqrt{-\log r}$ on the scales $r = 2^{-k}$.
:::

One scale proves nothing. On the scale $2^{-3}$ the second function looks like a function with the exponent $0.19$. A measured exponent is worth something only if it stays the same over many scales.

## The walk on a grid

The method of continuity can be run on a computer as it stands. We take the interval $(0, 1)$ with zero boundary values, $L_0 u = -u''$, and
$$ L_1 u = -\big( 1 + 2 \, |x - \tfrac12|^{1/2} \big) u'' + 3x \, u' + 5u , \qquad f = \sqrt x . $$ {#eq:esc-walk}
The coefficient of $u''$ is Hölder continuous with the exponent $\frac12$ and has no derivative at $\frac12$. On a grid with $n$ inner points central differences turn $L_0$ and $L_1$ into matrices. The inverse of $L_0$ is known: it consists of values of the Green's function.

::: algorithm alg:esc-continuation (Method of continuity)
Input: $L_0$, $L_1$ and $L_0^{-1}$. Output: $L_1^{-1}$. Start with $t = 0$. While $t < 1$, let $E = (L_0 - L_1) L_t^{-1}$ and choose $d \le 1 - t$ as large as possible with $d \, \lVert E \rVert \le \frac12$. Compute $L_{t+d}^{-1}$ by @eq:esc-walk-series, and take $t + d$ as the new $t$.
:::

The inverse after a step is a series in the old one:
$$ L_{t+d}^{-1} = L_t^{-1} \sum_{i \ge 0} (dE)^i . $$ {#eq:esc-walk-series}
The program adds the terms up to $i = 50$, so the relative error is at most $2^{-50}$.

```go file=examples/N11/schauder/schauder.go region=continuation
// Continue returns the inverse of l1 and the number of steps, from the inverse
// inv of l0. A step of the length d goes from t to t + d, with d so small that
// the operator d (l0 - l1) L_t^-1 has the norm 1/2 at most. It stops with the
// inverse at t < 1 if the steps are used up.
func Continue(l0, l1, inv Matrix, steps int) (Matrix, float64, int) {
    n := len(l0)
    zero := New(n, func(i, j int) float64 { return 0 })
    diff := New(n, func(i, j int) float64 { return l0[i][j] - l1[i][j] })
    t, k := 0.0, 0
    for ; t < 1 && k < steps; k++ {
        e := AddMul(zero, 1, diff, inv)
        d := math.Min(1-t, 1/(2*e.Norm()))
        next := inv
        for i := 0; i < 50; i++ { // the Neumann series up to the power 50
            next = AddMul(inv, d, next, e)
        }
        inv, t = next, t+d
    }
    return inv, t, k
}
```

::: example ex:esc-walk-arrives (Four steps)
For @eq:esc-walk the walk arrives after $4$ steps, with $n = 15$, $31$ and $47$ points alike. The solution differs from the result of Gaussian elimination by less than $10^{-15}$, and $u(\frac12)$ is $0.041$, $0.040$ and $0.040$. For the family of @ex:esc-walk-stops the walk is at $t = 0.2000$ after $1$ step, at $0.4544$ after $5$, at $0.4899$ after $10$ and at $0.4931$ after $20$. It never passes $\frac{\pi^2}{20} \approx 0.4935$, and with $n = 31$ the norm of the inverse has grown from $0.2$ after $1$ step to $3000$ after $20$.
:::

The order of the factors in $E$ is important. The proof of @thm:esc-continuity uses the operator $L_t^{-1} (L_0 - L_1)$, which acts on $X$. If the program measures it in the maximum norm of $u$, then it needs $13$, $19$ and $28$ steps for $n = 15$, $31$ and $63$. The number grows with the grid, because $L_0 - L_1$ contains $u''$, and the maximum of $|u|$ does not bound $u''$. This is the wrong norm on $X$. The operator $(L_0 - L_1) L_t^{-1}$ acts on $Y$: it takes a right side to second derivatives of its solution. In dimension $1$ it is bounded in the maximum norm, since the equation itself gives $u''$. In dimension $2$ this fails, by @prop:esc-counterexample. A bound that does not depend on the grid needs Hölder norms there, and this is the content of the Schauder estimate.

::: check chk:esc-computing
1. What does `Exponent` return for a linear function, and what for $g = |x|^{1/2} + 5$?
2. A program returns the exponent $0$ at a point where $g$ jumps. Why?
3. Show @eq:esc-walk-series from $L_{t+d} = (I - dE) L_t$.
4. Let $\lVert (L_0 - L_1) L_t^{-1} \rVert \le M$ for all $t$. How many steps does the walk need at most?
:::
