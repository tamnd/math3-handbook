---
title: Counting and finding zeros
---

The argument principle turns the count of zeros into an integral, or into a change of argument along a curve. Both can be computed from values of $f$ on the curve. With $z^p$ in the integrand, the same integral gives the sums of the powers of the zeros, and from these the zeros themselves.

## Power sums of the zeros

::: theorem thm:argp-power-sums (Sums over the zeros) {lean="none: rests on thm:argp-argument-principle"}
Let $f$ and $g$ be holomorphic on an open set $U$, and let $\gamma$ be a closed curve that runs once around a bounded region $D$ with $\bar D \subseteq U$. Suppose that $f$ has no zero on $\gamma^*$, and let $z_1, \dots, z_N$ be its zeros in $D$, repeated by their orders. Then
$$ \frac{1}{2\pi i} \oint_\gamma g(z) \, \frac{f'(z)}{f(z)} \, dz = \sum_{j = 1}^{N} g(z_j) . $$ {#eq:argp-sums}
In particular, the power sums $s_p = z_1^p + \dots + z_N^p$ are $s_p = \frac{1}{2\pi i} \oint_\gamma z^p f'(z)/f(z) \, dz$, and $s_0 = N$.
:::

::: proof
Near a zero $a$ of order $m$, $f'/f = m/(z - a) + h(z)$ with $h$ holomorphic, by the proof of @prop:argp-log-derivative-residues. So $g f'/f = m g(a)/(z - a) + (\text{holomorphic})$, and $\operatorname{Res}(g f'/f, a) = m \, g(a)$. The function $g f'/f$ is holomorphic at the other points of $D$, and the residue theorem (@thm:res-residue-theorem) gives @eq:argp-sums.
:::

The power sums fix the zeros. Let $P(z) = \prod_j (z - z_j) = z^N - e_1 z^{N - 1} + e_2 z^{N - 2} - \dots + (-1)^N e_N$, where $e_k$ is the sum of the products of $k$ distinct zeros. By @eq:argp-power-series, $P'(z) = P(z) \sum_{p \ge 0} s_p z^{-p - 1}$ for large $|z|$. Compare the coefficients of $z^{N - k - 1}$ on both sides. This gives Newton's identities
$$ k \, e_k = \sum_{i = 1}^{k} (-1)^{i - 1} e_{k - i} \, s_i , \qquad e_0 = 1 , \quad k = 1, \dots, N . $$ {#eq:argp-newton}
They give $e_1 = s_1$, then $e_2 = (s_1^2 - s_2)/2$, and so on. So the polynomial $P$ with the same zeros as $f$ in $D$ can be computed from $s_1, \dots, s_N$.

## The method of power sums

On a circle $C(c, r)$ the integrals of @eq:argp-sums are periodic integrals, and the trapezoid rule of Chapter 4 computes them with few points. With $z_k = c + r \omega^k$ and $\omega = e^{2\pi i/N_q}$, we have $dz = i (z - c) \, dt$, and
$$ s_p \approx \frac{1}{N_q} \sum_{k = 0}^{N_q - 1} z_k^p \, \frac{f'(z_k)}{f(z_k)} \, (z_k - c) . $$ {#eq:argp-trapezoid}

::: algorithm alg:argp-power-sums (Zeros in a disc by power sums)
1. given $f$, $f'$, a circle $C(c, r)$ with no zero of $f$ on it, and a number $N_q$ of points
2. for $k = 0, \dots, N_q - 1$, set $z_k = c + r e^{2\pi i k/N_q}$ and $q_k = f'(z_k) (z_k - c)/(N_q f(z_k))$
3. for $p = 0, 1, \dots, p_{\max}$, set $s_p = \sum_k z_k^p q_k$
4. round $s_0$ to the nearest integer $N$, the number of zeros in the disc
5. compute $e_1, \dots, e_N$ from @eq:argp-newton
6. return the zeros of $z^N - e_1 z^{N - 1} + \dots + (-1)^N e_N$
:::

The Go function computes all the sums with one pass over the points. The package also turns the sums into the coefficients of $P$ by @eq:argp-newton.

```go file=examples/N5/zeros/zeros.go region=sums
s := make([]complex128, pmax+1)
for k := 0; k < n; k++ {
    w := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(n))
    z := c + w
    fz := f(z)
    if fz == 0 {
        return nil, ErrZeroOnPath
    }
    q := df(z) / fz * w / complex(float64(n), 0)
    zp := complex(1, 0)
    for p := 0; p <= pmax; p++ {
        s[p] += zp * q
        zp *= z
    }
}
```

::: example ex:argp-power-sums (Two zeros of $e^z - 5z^2$)
Let $f(z) = e^{z} - 5z^2$. On the unit circle $|5z^2| = 5 > e \ge |e^{z}|$, so $f$ has two zeros in the unit disc by @thm:argp-rouche. They are real: $-0.371418$ and $0.605267$. The third real zero, $4.7079$, lies outside. @alg:argp-power-sums on $C(0, 1)$ gives these errors.

| $N_q$ | error of $s_0$ | error of the zero $0.605267$ |
|---|---|---|
| $8$ | $1.9 \cdot 10^{-2}$ | $7.5 \cdot 10^{-3}$ |
| $16$ | $3.2 \cdot 10^{-4}$ | $1.4 \cdot 10^{-4}$ |
| $32$ | $1.1 \cdot 10^{-7}$ | $4.4 \cdot 10^{-8}$ |
| $64$ | $1.1 \cdot 10^{-14}$ | $4.7 \cdot 10^{-15}$ |

The error falls like $0.605^{N_q}$. With $N_q = 64$ the polynomial is $z^2 - 0.233849 z - 0.224807$, correct to all the digits shown.
:::

The rate comes from the aliasing error of @prop:cif-trapezoid-error, as @exr:argp-delves-lyness shows. A zero $a$ inside the circle adds errors of size $(|a|/r)^{N_q}$, and a zero outside of size $(r/|a|)^{N_q}$. So the circle should keep a margin from all zeros.

Newton's identities lose accuracy when $N$ is large, since the polynomial with given zeros is badly conditioned. Delves and Lyness proposed the method for a few zeros at a time. If $s_0$ is large, cut the disc into smaller discs and treat each one separately.

## Counting by the change of argument

The count $s_0$ needs $f'$. The change of argument along the curve does not. By @eq:argp-winding, the number of zeros of a holomorphic $f$ inside a closed polygon is $\frac{1}{2\pi}$ times the change of a continuous argument of $f$ along it. As in @alg:cint-index, the change along a short step from $z$ to $z'$ is the principal argument $\operatorname{Arg}(f(z')/f(z))$, as long as the true change is less than $\pi$ in absolute value.

::: algorithm alg:argp-count (Zeros in a polygon by the change of argument)
1. given $f$, the corners $v_0, \dots, v_{m-1}$ of a closed polygon, and a number $n$ of steps per edge
2. set $s = 0$
3. for each edge, and each of its $n$ steps $[z, z']$
4. | if $f(z) = 0$ or $f(z') = 0$, stop with an error
5. | if $|\operatorname{Arg}(f(z')/f(z))| > \pi/4$, halve the step and treat the two halves
6. | otherwise add $\operatorname{Arg}(f(z')/f(z))$ to $s$
7. return the integer nearest to $s/2\pi$
:::

```go file=examples/N5/zeros/zeros.go region=count
total := 0.0
for i, a := range vertices {
    b := vertices[(i+1)%len(vertices)]
    z0, f0 := a, f(a)
    for k := 1; k <= n; k++ {
        z1 := a + (b-a)*complex(float64(k)/float64(n), 0)
        f1 := f(z1)
        d, err := step(f, z0, z1, f0, f1, 0)
        if err != nil {
            return 0, err
        }
        total += d
        z0, f0 = z1, f1
    }
}
return int(math.Round(total / (2 * math.Pi))), nil
```

The halving rule is a heuristic. The values at the two ends of a step cannot show how often $f$ turned in between. A bound makes the rule safe. If $|f(\zeta) - f(z)| < |f(z)|$ for all $\zeta$ on the step, then $f(\zeta)/f(z)$ stays in $D(1, 1)$, and the principal argument is the true change. With $|f'| \le M$ near the polygon, this holds for steps shorter than $\min |f|/M$ along the polygon.

For $p(z) = z^5 + 3z + 1$ and the squares $|\operatorname{Re} z|, |\operatorname{Im} z| < h$, the Go function returns $1$, $3$ and $5$ zeros for $h = 0.5$, $1$ and $1.5$, with at most $74$ values of $p$. This agrees with the zeros in @fig:argp-annulus.

::: check chk:argp-counting
1. Compute $\frac{1}{2\pi i} \oint_{C(0, 2)} z^2 \, \frac{f'(z)}{f(z)} \, dz$ for $f(z) = z^3 - z$.
2. Three zeros have the power sums $s_1 = 0$, $s_2 = 2$ and $s_3 = 0$. Find the polynomial with these zeros.
3. Why is $\frac{1}{2\pi i} \oint_{C(0, 3)} \frac{z f'(z)}{f(z)} \, dz = 0$ for $f(z) = \sin z$?
:::
