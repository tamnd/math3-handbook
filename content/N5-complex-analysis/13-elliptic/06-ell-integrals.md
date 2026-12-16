---
title: Elliptic integrals and the AGM
---

Historically the inverse problem came first. Elliptic integrals appeared in the length of an ellipse and in the motion of a pendulum, and elliptic functions were found as their inverses. This section shows how $\wp$ inverts an elliptic integral, and how the arithmetic-geometric mean of Gauss computes the periods.

## Inverting an integral

::: definition def:ell-elliptic-integral (Elliptic integral)
An **elliptic integral** is an integral $\int R(t, \sqrt{p(t)}) \, dt$, where $R$ is a rational function of two variables and $p$ is a polynomial of degree $3$ or $4$ with distinct roots.
:::

The integral $K$ of @eq:conf-k is one example, with $p(t) = (1 - t^2)(1 - k^2 t^2)$. With $t = \sin \varphi$ it becomes
$$ K(k) = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} , \qquad E(k) = \int_0^{\pi/2} \sqrt{1 - k^2 \sin^2 \varphi} \, d\varphi , $$ {#eq:ell-legendre-k}
the complete integrals of the first and second kind, in the notation of Legendre. The ellipse $x = a \sin \varphi$, $y = b \cos \varphi$ with $a \ge b$ and eccentricity $e = \sqrt{1 - b^2/a^2}$ has length $4 \int_0^{\pi/2} \sqrt{a^2 \cos^2 \varphi + b^2 \sin^2 \varphi} \, d\varphi = 4 a E(e)$. This was the first elliptic integral, and it gave the name.

The function $\wp$ inverts the integral with $p(t) = 4t^3 - g_2 t - g_3$. Take a rectangular lattice with $\omega_1 > 0$ and $\omega_2 \in i \mathbb{R}$. As @fig:ell-wp-real shows, $\wp$ is real on $(0, \frac{\omega_1}{2}]$ and falls from $+\infty$ to $e_1$, so $\wp' < 0$ there. By @eq:ell-differential-equation, $\wp' = -\sqrt{4 \wp^3 - g_2 \wp - g_3}$ on this interval. For $0 < z \le \frac{\omega_1}{2}$, the substitution $t = \wp(s)$ gives
$$ z = \int_{\wp(z)}^{\infty} \frac{dt}{\sqrt{4t^3 - g_2 t - g_3}} , \qquad \frac{\omega_1}{2} = \int_{e_1}^{\infty} \frac{dt}{\sqrt{4t^3 - g_2 t - g_3}} . $$ {#eq:ell-inversion}
So $z \mapsto \wp(z)$ is the inverse function of the integral, and the half period is a complete elliptic integral. Abel and Jacobi studied the inverse functions in this way, and they saw that the inverse functions are simpler than the integrals [@abel1827b; @jacobi1829].

## The pendulum

A pendulum of length $L$ satisfies $\theta'' = -\frac{g}{L} \sin \theta$, where $\theta$ is the angle from the vertical and $g$ is the acceleration of gravity. For small angles $\sin \theta \approx \theta$, and the period is $T_0 = 2\pi \sqrt{L/g}$, independent of the amplitude. For large angles this is false.

Let the pendulum swing between $-\theta_0$ and $\theta_0$. Multiply the equation by $\theta'$ and integrate. Since $\theta' = 0$ at $\theta = \theta_0$,
$$ \theta'^2 = \frac{2g}{L} (\cos \theta - \cos \theta_0) = \frac{4g}{L} \left( k^2 - \sin^2 \frac{\theta}{2} \right) , \qquad k = \sin \frac{\theta_0}{2} . $$
A quarter of the period is the time from $\theta = 0$ to $\theta = \theta_0$, which is $\int_0^{\theta_0} d\theta / \theta'$. Substitute $\sin \frac{\theta}{2} = k \sin \varphi$. Then $\frac12 \cos \frac{\theta}{2} \, d\theta = k \cos \varphi \, d\varphi$ and $k^2 - \sin^2 \frac{\theta}{2} = k^2 \cos^2 \varphi$, so
$$ \frac{d\theta}{\theta'} = \sqrt{\frac{L}{g}} \, \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} , \qquad T = 4 \sqrt{\frac{L}{g}} \, K \left( \sin \frac{\theta_0}{2} \right) . $$ {#eq:ell-pendulum}
@fig:ell-pendulum compares $T$ with $T_0$.

::: figure fig:ell-pendulum {fig=n5-ell-pendulum width=0.65}
The period $T$ of a pendulum that swings to the angle $\theta_0$, divided by the period $T_0$ of small swings. The ratio is $\frac{2}{\pi} K(\sin \frac{\theta_0}{2})$. It is $1.0174$ at $30^\circ$ and $1.1803$ at $90^\circ$, and it grows without bound as $\theta_0$ tends to $180^\circ$.
:::

## The arithmetic-geometric mean

Gauss found a fast way to compute these integrals.

::: definition def:ell-agm (Arithmetic-geometric mean)
For $a \ge b > 0$ let $a_0 = a$, $b_0 = b$ and
$$ a_{n+1} = \frac{a_n + b_n}{2} , \qquad b_{n+1} = \sqrt{a_n b_n} . $$ {#eq:ell-agm}
The common limit $M(a, b)$ of the two sequences is the **arithmetic-geometric mean** of $a$ and $b$.
:::

The limit exists. By the inequality between the arithmetic and the geometric mean, $b_n \le b_{n+1} \le a_{n+1} \le a_n$. So $(a_n)$ falls, $(b_n)$ rises, and both converge. Also
$$ a_{n+1} - b_{n+1} = \frac{(\sqrt{a_n} - \sqrt{b_n})^2}{2} = \frac{(a_n - b_n)^2}{2 (\sqrt{a_n} + \sqrt{b_n})^2} \le \frac{(a_n - b_n)^2}{8 b} , $$ {#eq:ell-agm-quadratic}
so the two limits are equal, and the number of correct digits roughly doubles at each step. @fig:ell-agm shows the first steps for $a = \sqrt 2$ and $b = 1$.

::: figure fig:ell-agm {fig=n5-ell-agm width=0.7}
The arithmetic-geometric mean of $\sqrt2$ and $1$. Row $n$ shows the interval $[b_n, a_n]$. The lengths of the intervals are $0.414$, $0.018$, $3.3 \cdot 10^{-5}$ and $1.2 \cdot 10^{-10}$, and the last row is the point $M(\sqrt 2, 1) = 1.19814023$.
:::

::: theorem thm:ell-agm-period (Gauss)
For $a \ge b > 0$,
$$ \int_0^{\pi/2} \frac{d\varphi}{\sqrt{a^2 \cos^2 \varphi + b^2 \sin^2 \varphi}} = \int_0^{\infty} \frac{dt}{\sqrt{(t^2 + a^2)(t^2 + b^2)}} = \frac{\pi}{2 M(a, b)} . $$ {#eq:ell-agm-period}
:::

::: proof
The substitution $t = b \tan \varphi$ turns the first integral into the second. Call the second one $J(a, b)$. We show that $J(a, b) = J(a_1, b_1)$.

Substitute $t = \frac12 (s - \frac{ab}{s})$ in $J(a_1, b_1)$. As $s$ runs over $(0, \infty)$, $t$ runs over $\mathbb{R}$ once, and $dt = \frac{1}{2s} (s + \frac{ab}{s}) \, ds$. A short computation gives
$$ t^2 + a_1^2 = \frac{(s^2 + a^2)(s^2 + b^2)}{4 s^2} , \qquad t^2 + b_1^2 = \frac14 \left( s + \frac{ab}{s} \right)^2 . $$
So
$$ \frac{dt}{\sqrt{(t^2 + a_1^2)(t^2 + b_1^2)}} = \frac{2 \, ds}{\sqrt{(s^2 + a^2)(s^2 + b^2)}} . $$
The integrand of $J$ is even in $t$, so $2 J(a_1, b_1) = \int_{-\infty}^{\infty} = 2 J(a, b)$.

By induction $J(a, b) = J(a_n, b_n)$ for all $n$. Since $b_n \le a_n$, the integrand of $J(a_n, b_n)$ lies between $(t^2 + a_n^2)^{-1}$ and $(t^2 + b_n^2)^{-1}$. With $\int_0^\infty \frac{dt}{t^2 + c^2} = \frac{\pi}{2c}$ we get $\frac{\pi}{2 a_n} \le J(a, b) \le \frac{\pi}{2 b_n}$. As $n \to \infty$ both bounds tend to $\frac{\pi}{2 M(a, b)}$.
:::

With $a = 1$ and $b = k' = \sqrt{1 - k^2}$, the first integral in @eq:ell-agm-period is $K(k)$ of @eq:ell-legendre-k, since $\cos^2 \varphi + k'^2 \sin^2 \varphi = 1 - k^2 \sin^2 \varphi$. So
$$ K(k) = \frac{\pi}{2 M(1, \sqrt{1 - k^2})} . $$ {#eq:ell-k-agm}
This is the value that @alg:conf-schwarz-christoffel uses as a check. For the lemniscate constant $\varpi$ of @exr:conf-lemniscate, $\varpi = \sqrt2 \, K(\frac{1}{\sqrt 2}) = \pi / M(\sqrt 2, 1)$. Gauss found this relation numerically on 30 May 1799, and he wrote in his diary that it opens a new field of analysis [@cox1984].

The theorem also gives the periods of $\wp$. In @eq:ell-inversion substitute $t = e_1 + s^2$. With @eq:ell-roots, $4t^3 - g_2 t - g_3 = 4 s^2 (s^2 + e_1 - e_2)(s^2 + e_1 - e_3)$, and so
$$ \frac{\omega_1}{2} = \int_0^\infty \frac{ds}{\sqrt{(s^2 + e_1 - e_2)(s^2 + e_1 - e_3)}} = \frac{\pi}{2 M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})} . $$ {#eq:ell-half-period}
For the square lattice, $e_2 = 0$ and $e_3 = -e_1$, so $\frac12 = \frac{\pi}{2 \sqrt{e_1} M(\sqrt2, 1)}$. This gives $e_1 = \varpi^2 \approx 6.875186$, the value in @fig:ell-wp-real.

## Computing

The lattice sum @eq:ell-wp converges slowly, but with an error bound. @eq:ell-wp-term bounds the terms with $|\omega| \ge 2|z|$, and the argument of @prop:ell-lattice-sum bounds the tail.

::: algorithm alg:ell-wp (The function ℘ by a lattice sum)
1. given $\omega_1, \omega_2$, a point $z \notin \Lambda$ and a cut-off $n$ with $2|z| \le n h$
2. sum the terms of @eq:ell-wp and @eq:ell-wp-prime over $\omega = m \omega_1 + k \omega_2$ with $\max(|m|, |k|) \le n$
3. bound the rest by the terms with $\max(|m|, |k|) > n$: ring $j$ has $4j$ pairs $\pm \omega$, each with $|\omega| \ge j h$
4. return the two sums and the two bounds
:::

The error is of order $n^{-2}$, so each extra digit costs ten times the work. The program below follows the algorithm.

```go file=examples/N5/elliptic/elliptic.go region=wp
// Wp returns the values of the Weierstrass function and of its derivative at
// z, summed over the lattice points m W1 + k W2 with max(|m|, |k|) <= n, and
// a bound for the error of each sum. The point z must not be a lattice point.
func (L Lattice) Wp(z complex128, n int) (p, dp complex128, errP, errD float64, err error) {
    h := L.height()
    if h == 0 {
        return 0, 0, 0, 0, ErrDegenerate
    }
    if 2*cmplx.Abs(z) > float64(n)*h {
        return 0, 0, 0, 0, ErrTooLarge
    }
    p = 1 / (z * z)
    dp = -2 / (z * z * z)
    for m := -n; m <= n; m++ {
        for k := -n; k <= n; k++ {
            if m == 0 && k == 0 {
                continue
            }
            w := complex(float64(m), 0)*L.W1 + complex(float64(k), 0)*L.W2
            d := z - w
            p += 1/(d*d) - 1/(w*w)
            dp += -2 / (d * d * d)
        }
    }
    // The terms for w and -w together are at most 104/9 |z|^2/|w|^4 and
    // 832/27 |z|/|w|^4 when |w| >= 2|z|; ring j has 4j pairs, |w| >= j h.
    a := cmplx.Abs(z)
    tail := 1 / (2 * math.Pow(float64(n), 2) * math.Pow(h, 4))
    errP = 4 * 104.0 / 9 * a * a * tail
    errD = 4 * 832.0 / 27 * a * tail
    return p, dp, errP, errD, nil
}
```

The arithmetic-geometric mean is much faster. @eq:ell-half-period needs the roots $e_j$, and then a few steps of @eq:ell-agm.

::: algorithm alg:ell-agm (Periods by the arithmetic-geometric mean)
1. given real roots $e_1 > e_2 > e_3$ of $4x^3 - g_2 x - g_3$
2. set $a = \sqrt{e_1 - e_3}$ and $b = \sqrt{e_1 - e_2}$
3. repeat $(a, b) \leftarrow (\frac{a + b}{2}, \sqrt{ab})$ until $a$ and $b$ agree to the working precision
4. return $\frac{\omega_1}{2} = \frac{\pi}{2a}$
:::

```go file=examples/N5/elliptic/elliptic.go region=agm
// AGM returns the arithmetic-geometric mean of a > 0 and b > 0 and the
// number of steps until the two means agree to the precision of float64.
func AGM(a, b float64) (m float64, steps int) {
    for steps = 0; steps < 64; steps++ {
        if math.Abs(a-b) <= 4e-16*a {
            break
        }
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    return a, steps
}

// RealHalfPeriod returns the integral of 1/sqrt(4(x-e1)(x-e2)(x-e3)) over
// [e1, infinity), for real roots e1 > e2 > e3. It is the real half period
// of the lattice whose cubic has these roots.
func RealHalfPeriod(e1, e2, e3 float64) float64 {
    m, _ := AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
    return math.Pi / (2 * m)
}
```

For $M(\sqrt2, 1)$ the loop stops after $4$ steps with $1.1981402347355923$. For the square lattice and $n = 200$, the lattice sum gives $e_1 = 6.875180$ with the error bound $1.5 \cdot 10^{-4}$; the true value is $\varpi^2 = 6.875186$. With this $e_1$ the program gets the half period $0.5000002$.

::: check chk:ell-integrals
(a) Compute $a_1, b_1, a_2, b_2$ for $a = 2$, $b = 1$, and give $M(2, 1)$ to three digits. (b) What does @eq:ell-pendulum give for $T/T_0$ when $\theta_0 = 60^\circ$, if $K(\frac12) = 1.68575$? (c) Use @eq:ell-agm-period to show $M(ca, cb) = c M(a, b)$ for $c > 0$.
:::
