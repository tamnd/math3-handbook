---
title: Computing
---

The programs of this chapter are in the package `examples/T3/critical`. They use the zeros of Section 7.9 and the proved signs of $Z(t)$ from the package `zeta`.

## Gram points and Turing's bound

The method of Newton finds $g_n$ in a few steps, because $\vartheta'(t)$ is close to $\frac12 \log \frac{t}{2\pi}$:

```go file=examples/T3/critical/gram.go region=gram
t := 2 * math.Pi * math.E * math.Max(math.E, float64(n+1))
for {
    slope := math.Log(t/(2*math.Pi)) / 2
    step := (zeta.Theta(t) - math.Pi*float64(n)) / slope
    t -= step
    if math.Abs(step) < 1e-11*t {
        return t
    }
}
```

The upper bound @eq:anrh-turing-method is short too. The integral of the smooth part needs only Simpson's rule:

```go file=examples/T3/critical/turing.go region=turing
a, b := x[0], x[len(x)-1]
smooth := func(t float64) float64 { return 1 + zeta.Theta(t)/math.Pi }
area := 2 + math.Log(b)/5 + simpson(smooth, a, b, 200)
for _, u := range x[1:] {
    area -= b - u
}
return area / (b - a)
```

::: algorithm alg:anrh-hardy-z (Zeros between two heights)
**Input:** heights $0 < a < b$ and a step $h$.

1. Compute $Z(t)$ for $t = a, a + h, a + 2h, \dots$ up to $b$.
2. For each two neighbors $t, t'$ with opposite signs:
   | Halve the interval until it is shorter than the wanted precision, and keep the half with the sign change.
3. Prove the signs between two neighbors of the list with @eq:anzf-em-bound.

**Output:** a list of zeros on the critical line, each of them proved. The list may be incomplete.
:::

## All zeros up to 1 000

The program finds 649 zeros up to 1 000. It takes a point between each two neighbors, and it proves all signs. So there are at least 649 zeros on the line. Now we continue to $x_m > 1000$ and compute the bound $U$ for $N(1000)$:

| $x_m$ | 1005 | 1010 | 1020 | 1030 |
| --- | --- | --- | --- | --- |
| $U$ | 650.0475 | 649.8188 | 649.6546 | 649.5989 |

The first interval is too short. With $x_m = 1010$ we have $U < 650$. By @alg:anrh-turing exactly 649 zeros have $0 < \gamma_\rho \le 1000$. They all lie on the critical line, and they are simple. The command `go test ./T3/critical/ -args -long` runs these checks and those for the other tables of the chapter. It takes about RUNTIME seconds on a server with 6 cores.

The signs come with a bound for the error of the Euler-Maclaurin formula. The rounding of the floating-point numbers is estimated, but it is not proved. Interval arithmetic would remove this gap.

## Spacings

The mean distance of the zeros near the height $t$ is about $\frac{2\pi}{\log(t/2\pi)}$. We normalize:
$$ \delta_n = (\gamma_{n+1} - \gamma_n) \, \frac{1}{2\pi} \log \frac{\gamma_n}{2\pi} . $$ {#eq:anrh-spacing}
For the 649 zeros up to 1 000 the mean of $\delta_n$ is 0.998. The least value is 0.236, at $\gamma_n = 750.656$, and the largest is 2.201, at $\gamma_n = 650.669$. Only 45 of the 648 values are below $\frac12$. For independent random points about 255 would be expected there. Zeros seem to repel each other.

::: figure fig:anrh-spacing {fig=t3-anrh-spacing width=0.9}
The normalized spacings $\delta_n$ of the first 1 000 zeros. Solid curve: the density $\frac{32}{\pi^2} u^2 e^{-4u^2/\pi}$. It is Wigner's formula for the nearest neighbors of eigenvalues of random Hermitian matrices, a good approximation of the exact law. Dashed curve: $e^{-u}$ for independent points.
:::

The curve in @fig:anrh-spacing is for neighbors. The density @eq:anrh-pair-density counts all pairs of zeros, so it is a different function.

Two zeros can be very close. Lehmer found in 1956 that $Z(t)$ has zeros at $7005.06287$ and $7005.10056$ [@lehmer1956]. Between them $|Z(t)|$ stays below $0.00397$, and the normalized spacing is 0.0421. If the curve had turned back a little earlier, two zeros would be missing on the line. A program with a step of 0.1 can miss such a pair, and only an upper bound like Turing's shows that something is missing.

::: check chk:anrh-computing
1. Why is $x_m = 1005$ not enough for the proof?
2. The program with a step of 0.1 misses Lehmer's pair. How does Turing's method show it?
:::
