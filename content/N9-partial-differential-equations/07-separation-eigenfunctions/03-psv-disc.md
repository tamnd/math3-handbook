---
title: The disc and the drum
---

## Bessel's equation

Let $B$ be the unit disc in $\mathbb{R}^2$. In polar coordinates
$$ \Delta u = u_{rr} + \frac1r u_r + \frac{1}{r^2} u_{\theta\theta} . $$ {#eq:psv-polar}
We look for products $u = R(r) \Theta(\theta)$ with $-\Delta u = \lambda u$ and $u = 0$ for $r = 1$. Multiply by $\frac{r^2}{R\Theta}$ and separate:
$$ \frac{r^2 R'' + r R'}{R} + \lambda r^2 = -\frac{\Theta''}{\Theta} = m^2 . $$
Since $\Theta$ has the period $2\pi$, $m$ is an integer $\ge 0$ and $\Theta$ is a combination of $\cos m\theta$ and $\sin m\theta$. The equation for $R$ is
$$ r^2 R'' + r R' + (\lambda r^2 - m^2) R = 0 . $$ {#eq:psv-radial}
For $\lambda > 0$ and $x = \sqrt\lambda \, r$ this is Bessel's equation of order $m$. So the equation of @sec:frob-bessel comes from the disc, and $R(r) = J_m(\sqrt\lambda \, r)$ is a solution. The rim asks for $J_m(\sqrt\lambda) = 0$. Let $j_{m,1} < j_{m,2} < \cdots$ be the positive zeros of $J_m$. There are infinitely many (@sec:frob-bessel-zeros), and @fig:psv-bessel shows the first ones.

::: figure fig:psv-bessel {fig=n9-psv-bessel width=0.8}
The Bessel functions $J_0$, $J_1$ and $J_2$ on $[0, 12]$ with their zeros. The first zeros are $j_{0,1} = 2.40483$, $j_{1,1} = 3.83171$ and $j_{2,1} = 5.13562$.
:::

::: theorem thm:psv-disc (Eigenfunctions of the disc) {lean="none: Mathlib has no Bessel functions and no zeros of them"}
1. For each integer $m \ge 0$ the functions $R_{m,k}(r) = J_m(j_{m,k} r)$, $k \ge 1$, are orthogonal and complete in the space $H$ of the functions $f$ on $(0, 1)$ with $\int_0^1 f^2 \, r \, dr < \infty$ and the inner product $\int_0^1 f g \, r \, dr$. Moreover
$$ \int_0^1 J_m(j_{m,k} r)^2 \, r \, dr = \tfrac12 J_{m+1}(j_{m,k})^2 . $$ {#eq:psv-bessel-norm}
2. The functions $J_m(j_{m,k} r) \cos m\theta$ for $m \ge 0$ and $J_m(j_{m,k} r) \sin m\theta$ for $m \ge 1$, with $k \ge 1$, are orthogonal and complete in $L^2(B)$.
3. Each function $u$ in part 2 has derivatives of all orders on $\mathbb{R}^2$. It vanishes on $\partial B$ and satisfies $-\Delta u = j_{m,k}^2 u$.
:::

The equation @eq:psv-radial is singular at $r = 0$, so the expansion theorem of @sec:strm-expansion does not apply. The boundary condition at $0$ is replaced by "$R$ is bounded". The proof is long, so here is the plan.

1. Write the problem $-(rR')' + \frac{m^2}{r} R = r f$, $R$ bounded, $R(1) = 0$, as $R = A_m f$ with an integral operator.
2. Show that $A_m$ is compact, self-adjoint and injective on $H$.
3. Find its eigenfunctions: they are the $R_{m,k}$. The spectral theorem gives part 1.
4. Pass to the disc with the Fourier coefficients in $\theta$.

::: proof
*Step 1.* The solutions of $(rR')' = \frac{m^2}{r} R$ are $r^m$ and $r^{-m}$, or $1$ and $\log r$ for $m = 0$. One of them is bounded at $0$, and a combination vanishes at $1$. For $0 < r, s < 1$ let $a = \min(r, s)$, $b = \max(r, s)$ and
$$ G_m(r, s) = \frac{1}{2m} a^m ( b^{-m} - b^m ) \quad (m \ge 1) , \qquad G_0(r, s) = -\log b . $$ {#eq:psv-disc-green}
Let $(A_m f)(r) = \int_0^1 G_m(r, s) f(s) \, s \, ds$ for $f \in H$. By the Cauchy-Schwarz inequality $\int_0^r s |f| \, ds \le \frac{r}{\sqrt2} \lVert f \rVert$, so the integrals below exist. For $u = A_m f$ and $m \ge 1$ we have
$$ u(r) = \frac{r^{-m} - r^m}{2m} \int_0^r s^{m+1} f(s) \, ds + \frac{r^m}{2m} \int_r^1 (s^{-m} - s^m) \, s f(s) \, ds , $$ {#eq:psv-disc-solve}
and $u(r) = -\log r \int_0^r s f \, ds - \int_r^1 s \log s \, f \, ds$ for $m = 0$. Differentiate. The terms with $f(r)$ cancel in $u'$, for almost every $r$. The rest is continuous and $u$ is its integral, so $u$ is $C^1$. A second derivative exists for almost every $r$:
$$ (r u')' = \frac{m^2}{r} u - r f , \qquad u(1) = 0 . $$ {#eq:psv-disc-ode}

*The behavior at $0$.* The function $u$ is bounded. For $m \ge 1$ the first integral in @eq:psv-disc-solve is at most $r^{m+1} \lVert f \rVert$. The second is at most $\big( \int_r^1 s^{1-2m} ds \big)^{1/2} \lVert f \rVert$, which is at most $r^{1-m} \lVert f \rVert$ for $m \ge 2$ and $|\log r|^{1/2} \lVert f \rVert$ for $m = 1$. For $m = 0$ use $r |\log r| \le 1$ and $\int_0^1 s \log^2 s \, ds < \infty$.

*Step 2.* We have $0 \le G_m \le \frac{1}{2m}$ for $m \ge 1$, and $\int_0^1 \int_0^1 \log^2 (\max(r, s)) \, r s \, dr \, ds < \infty$. The map $f \mapsto \sqrt r f$ takes $H$ onto $L^2(0, 1)$ and preserves the norm. It turns $A_m$ into the integral operator with the kernel $\sqrt{rs} \, G_m(r, s)$, which is square integrable, real and symmetric. So $A_m$ is self-adjoint, and it is compact by @thm:cst-hilbert-schmidt-kernel and @prop:cst-hs-compact. If $A_m f = 0$, then @eq:psv-disc-ode gives $r f = 0$ almost everywhere, so $f = 0$. Hence $A_m$ is injective.

*Step 3, each eigenfunction is some $R_{m,k}$.* Let $A_m f = \mu f$ with $f \ne 0$. Then $\mu \ne 0$, and $f = \frac1\mu A_m f$ is bounded and continuous. By @eq:psv-disc-ode it is of class $C^2$ on $(0, 1]$ and solves @eq:psv-radial with $\lambda = \frac1\mu$, and $f(1) = 0$. One solution of @eq:psv-radial is the power series
$$ f_1(r) = r^m \sum_{i=0}^\infty \frac{m!}{i! \, (i + m)!} \Big( -\frac{\lambda r^2}{4} \Big)^i . $$ {#eq:psv-regular-solution}
For another solution $f_2$, independent of $f_1$, the Wronskian is $f_1 f_2' - f_1' f_2 = \frac{c}{r}$ with $c \ne 0$. So $\big( \frac{f_2}{f_1} \big)' = \frac{c}{r f_1^2}$ near $0$. Here $f_1$ is close to $r^m$, so $\frac{f_2}{f_1}$ grows like $r^{-2m}$, or like $|\log r|$ for $m = 0$. Hence $f_2$ is unbounded in both cases. Therefore $f$ is a multiple of $f_1$. If $\lambda < 0$, all terms of @eq:psv-regular-solution are $\ge 0$ and the first is positive, so $f_1(1) > 0$, which is excluded. So $\lambda > 0$, $f_1$ is a multiple of $J_m(\sqrt\lambda \, r)$, and $\sqrt\lambda$ is a zero of $J_m$.

*Step 3, each $R_{m,k}$ is an eigenfunction.* Let $j = j_{m,k}$, $R = R_{m,k}$ and $v = j^2 A_m R - R$. By @eq:psv-disc-ode and @eq:psv-radial, $(rv')' = \frac{m^2}{r} v$. The function $v$ is bounded, so $v = C r^m$, and $v(1) = 0$ gives $v = 0$. So $A_m R = j^{-2} R$. Eigenfunctions for different eigenvalues are orthogonal, each eigenspace has the dimension $1$, and $A_m$ is injective. By @thm:cst-spectral the $R_{m,k}$ are complete in $H$.

*The norm.* Multiply $r(rR')' + (j^2 r^2 - m^2) R = 0$ by $2R'$. This gives $\big( (rR')^2 \big)' + (j^2 r^2 - m^2)(R^2)' = 0$. Integrate from $0$ to $1$, the second term by parts. The boundary terms with $R^2$ vanish, because $R(1) = 0$ and $m R(0) = 0$. So $R'(1)^2 = 2 j^2 \int_0^1 R^2 \, r \, dr$. By @eq:frob-bessel-derivative, $J_m'(j) = -J_{m+1}(j)$ at a zero $j$ of $J_m$, so $R'(1)^2 = j^2 J_{m+1}(j)^2$.

*Step 4.* Orthogonality follows from the integrals over $\theta$ and from part 1. Let $f \in L^2(B)$ be orthogonal to all functions in part 2. By Fubini's theorem in polar coordinates $\alpha_m(r) = \int_0^{2\pi} f(r, \theta) \cos m\theta \, d\theta$ exists for almost every $r$. By the Cauchy-Schwarz inequality it lies in $H$. It is orthogonal to all $R_{m,k}$, so $\alpha_m = 0$ almost everywhere. The same holds with $\sin m\theta$. So for almost every $r$ all Fourier coefficients of $f(r, \cdot) \in L^2(0, 2\pi)$ vanish. By @thm:hilb-trig-complete $f(r, \cdot) = 0$ almost everywhere, and $f = 0$ in $L^2(B)$.

*Part 3.* The function $r^m \cos m\theta$ is the real part of $(x + iy)^m$, and $r^m \sin m\theta$ is the imaginary part. By @eq:frob-bessel-series $J_m(jr)$ is $r^m$ times a power series in $r^2 = x^2 + y^2$ that converges everywhere. So $u$ is smooth on $\mathbb{R}^2$. The equation holds for $r > 0$ by the separation, and at $0$ by continuity.
:::

The data in the plane need one more remark. For $\lambda = 0$ the products are $r^m \cos m\theta$ and $r^m \sin m\theta$, which are harmonic. With them $\Delta u = 0$ in the disc is solved by the Fourier series of the boundary values, as @exr:psv-disc-data shows. That is Poisson's formula again.

## The tones of a drum

A drum of radius $a$ with the wave speed $c$ moves with $u_{tt} = c^2 \Delta u$ and $u = 0$ at the rim. The products $J_m\big( j_{m,k} \frac ra \big) \cos m\theta \, \cos \omega t$ solve this for $\omega = \frac{c}{a} \, j_{m,k}$. @fig:psv-drum shows the six lowest of them. The $m$ diameters and $k - 1$ circles in the picture are the nodal set.

::: figure fig:psv-drum {fig=n9-psv-drum width=0.95}
Six modes $J_m(j_{m,k} r) \cos m\theta$ of the unit disc in the order of their tones, with $(m, k) = (0,1)$, $(1,1)$, $(2,1)$, $(0,2)$, $(3,1)$, $(1,2)$. The number is the ratio $\frac{j_{m,k}}{j_{0,1}}$. Dark parts are positive, light parts negative.
:::

::: example ex:psv-drum (A drum has no clear pitch)
The four lowest tones have the frequencies $1$, $1.5933$, $2.1355$ and $2.2954$ in units of the lowest one, which is $\frac{2.40483 \, c}{2\pi a}$. For a string the numbers are $1, 2, 3, 4$. The motion of a string is periodic, but the ratios of a drum are not simple fractions, so the ear finds no common period. The tone $1$ comes from a mode without nodal lines. A stroke at the center excites only the modes with $m = 0$, since the others vanish there.
:::

## Computing the zeros

::: algorithm alg:psv-bessel-zeros (Zeros of a Bessel function)
Input: an integer $m \ge 0$ and a bound $x_{\max}$. Output: all zeros of $J_m$ in $(0, x_{\max}]$ in increasing order.

1. Go from $x = 0$ in steps of $1$ and compute $J_m$ at each point. Near $0$ the sign of $J_m$ is positive.
2. In each step with a change of sign, halve the interval until its length is below $10^{-13} x$, and keep the half with the change. Add the middle to the list.
:::

A step of length $1$ contains at most one zero. For $m \ge 1$ the zeros are at least $\pi$ apart (@sec:frob-bessel-zeros). For $m = 0$ the series gives $J_0 > 1 - \frac{x^2}{4} \ge 0$ on $(0, 2]$. For $x > 2$ the coefficient in @eq:frob-bessel-normal is at most $1 + \frac{1}{16}$, so by the same comparison the zeros are more than $3$ apart.

```go file=examples/N9/eigen/eigen.go region=zeros
// Zeros returns the zeros of the Bessel function J_m in (0, max].
func Zeros(m int, max float64) []float64 {
    var zeros []float64
    for a := 0.0; a < max; a++ {
        l, r := a, math.Min(a+1, max)
        positive := math.Jn(m, l) >= 0
        if (math.Jn(m, r) >= 0) == positive {
            continue
        }
        for r-l > 1e-13*r {
            c := (l + r) / 2
            if (math.Jn(m, c) >= 0) == positive {
                l = c
            } else {
                r = c
            }
        }
        zeros = append(zeros, (l+r)/2)
    }
    return zeros
}
```

::: check chk:psv-disc
1. Which are the three lowest different eigenvalues of a disc of radius $2$, and what are their multiplicities?
2. Why is the condition "$R$ is bounded near $0$" needed, and where does the proof use it?
3. Expand $f = 1$ in the functions $J_0(j_{0,k} r)$. Use $\big( x J_1(x) \big)' = x J_0(x)$.
4. A drum with a lowest tone of $100$ Hz is replaced by one with twice the radius and the same $c$. Find its two lowest tones.
:::
