---
title: A picture from its shadows
---

An X-ray becomes weaker in a body. The logarithm of the ratio of its intensities before and after is the integral of the density along the ray. A scanner measures this for all lines in one plane. Can we compute the density at each point?

::: definition def:imgp-radon (Radon transform)
For an angle $\varphi$ let $\theta = (\cos\varphi, \sin\varphi)$ and $\theta^\perp = (-\sin\varphi, \cos\varphi)$. The **Radon transform** of $f \in L^1(\mathbb{R}^2)$ is
$$ Rf(\varphi, s) = \int_{-\infty}^{\infty} f(s\theta + t\theta^\perp) \, dt . $$ {#eq:imgp-radon}
For fixed $\varphi$ the function $Rf(\varphi, \cdot)$ is the *projection* of $f$ at the angle $\varphi$.
:::

::: lean def:imgp-radon
:::

The line consists of the points $x$ with $\langle x, \theta \rangle = s$. By @thm:fub-fubini, in the coordinates $(s, t)$, the integral exists for each $\varphi$ and almost every $s$, and the projection is in $L^1(\mathbb{R})$. The angles $\varphi$ and $\varphi + \pi$ give the same lines, so $0 \le \varphi < \pi$ is enough.

::: example ex:imgp-discs (One disc and two discs)
Let $f$ be $1$ on the disc of radius $1$ about $0$, and $0$ outside. The line at the distance $|s| < 1$ meets the disc in a chord of the length $2\sqrt{1 - s^2}$. So every projection is $2\sqrt{1 - s^2}$ on $|s| \le 1$ and $0$ outside.

If the center moves to $a$, the projection moves by $\langle a, \theta \rangle$. For two discs of radius $1$ with the centers $(2, 0)$ and $(-2, 0)$ the projection at the angle $0$ consists of two half ellipses about $s = 2$ and $s = -2$. At the angle $90^\circ$ both lie on each other, and the projection is $4\sqrt{1 - s^2}$. The shadows do not overlap while $4 |\cos\varphi| \ge 2$, that is, up to $60^\circ$ from the axis of the centers.
:::

## Projections and the Fourier transform

::: theorem thm:imgp-fourier-slice (Fourier slice theorem) {lean="none: the Fourier slice theorem needs a rotation of the plane as a change of variables and Fubini for the Fourier transform of the projection, which has no short proof from Mathlib"}
Let $f \in L^1(\mathbb{R}^2)$. For every angle $\varphi$ and every $\sigma \in \mathbb{R}$ the Fourier transform of the projection is
$$ \int_{-\infty}^{\infty} Rf(\varphi, s) \, e^{-2\pi i s \sigma} \, ds = \hat f(\sigma \theta) . $$ {#eq:imgp-fourier-slice}
:::

::: proof
The map $(s, t) \mapsto x = s\theta + t\theta^\perp$ is a rotation, so it keeps the area, and $\langle x, \theta \rangle = s$. By @thm:fub-fubini
$$ \hat f(\sigma\theta) = \int_{\mathbb{R}^2} f(x) \, e^{-2\pi i \sigma \langle x, \theta \rangle} \, dx = \int_{-\infty}^{\infty} \Big( \int_{-\infty}^{\infty} f(s\theta + t\theta^\perp) \, dt \Big) e^{-2\pi i s \sigma} \, ds . $$
:::

So the projections determine $\hat f$, and with it $f$ almost everywhere (@cor:ftr-injective). For a function $w$ on $\mathbb{R}$ we write
$$ (B_w f)(x) = \int_0^\pi \int_{-\infty}^{\infty} |\sigma| \, w(\sigma) \, \hat f(\sigma\theta) \, e^{2\pi i \sigma \langle x, \theta \rangle} \, d\sigma \, d\varphi . $$ {#eq:imgp-back-projection}
By the slice theorem $B_w f$ depends only on $Rf$. The inner integral filters the projection at the angle $\varphi$ with the response $|\sigma| \, w(\sigma)$, and takes the result at $s = \langle x, \theta \rangle$. The outer integral adds the values over all lines through $x$. Together this is **filtered back-projection**.

::: theorem thm:imgp-filtered-back-projection (Filtered back-projection) {lean="none: the filtered back-projection formula needs the Fourier slice theorem and Fourier inversion in polar coordinates, which Mathlib does not give in this form"}
Let $f \in L^1(\mathbb{R}^2)$.

1. Let $w \colon \mathbb{R} \to \mathbb{C}$ be measurable and even with $\int |\sigma| \, |w(\sigma)| \, d\sigma < \infty$. Then the double integral @eq:imgp-back-projection converges absolutely for every $x$, and $B_w f = W * f$ with the bounded continuous function
$$ W(x) = \int_{\mathbb{R}^2} w(|\xi|) \, e^{2\pi i x \cdot \xi} \, d\xi . $$ {#eq:imgp-point-spread}
2. If $f$ is continuous and $\hat f \in L^1(\mathbb{R}^2)$, then for $w = 1$ the double integral converges absolutely for every $x$, and $B_1 f(x) = f(x)$.
:::

::: proof
For a nonnegative or integrable Borel function $G$ on $\mathbb{R}^2$, @thm:cvar-polar and the splitting of the circle into two halves give
$$ \int_{\mathbb{R}^2} G(\xi) \, d\xi = \int_0^\pi \int_{-\infty}^{\infty} G(\sigma\theta) \, |\sigma| \, d\sigma \, d\varphi . $$ {#eq:imgp-polar}

Part 1. We may change $w$ on a set of measure $0$ and take it as a Borel function. By @eq:imgp-polar with $G = |w(|\xi|)|$, the function $w(|\xi|)$ is integrable on $\mathbb{R}^2$. So $W$ exists and is bounded, and it is continuous by @thm:mct-dominated. Since $|\hat f| \le \lVert f \rVert_1$, the function $G(\xi) = w(|\xi|) \, \hat f(\xi) \, e^{2\pi i x \cdot \xi}$ is integrable too. Now @eq:imgp-polar and the definition of $\hat f$ give
$$ (B_w f)(x) = \int_{\mathbb{R}^2} w(|\xi|) \Big( \int_{\mathbb{R}^2} f(y) \, e^{-2\pi i y \cdot \xi} \, dy \Big) e^{2\pi i x \cdot \xi} \, d\xi = \int_{\mathbb{R}^2} f(y) \, W(x - y) \, dy . $$
We may exchange the integrals, since $|w(|\xi|)| \, |f(y)|$ is integrable on $\mathbb{R}^2 \times \mathbb{R}^2$.

Part 2. By @eq:imgp-polar with $G(\xi) = \hat f(\xi) e^{2\pi i x \cdot \xi}$, the double integral converges absolutely and is $\int \hat f(\xi) e^{2\pi i x \cdot \xi} d\xi$. This is $f(x)$ by part 2 of @thm:ftr-inversion.
:::

In part 2 the inner integral exists for almost every $\varphi$. Part 1 needs nothing about $f$ beyond $L^1$, so it covers discs and other pictures with edges. The price is a small blur.

## The program

Suppose that we have $M$ angles $\varphi_k = \frac{\pi k}{M}$ and the values at $s = l d$. Samples with the distance $d$ carry frequencies up to $\frac{1}{2d}$, so we take $w = 1$ for $|\sigma| \le \frac{1}{2d}$ and $w = 0$ beyond. The filter $|\sigma|$ on this band has the kernel $K$ with
$$ K(0) = \frac{1}{4d^2} , \qquad K(ld) = 0 \text{ for even } l \ne 0 , \qquad K(ld) = -\frac{1}{\pi^2 l^2 d^2} \text{ for odd } l $$ {#eq:imgp-ramp-kernel}
(@exr:imgp-ramp-kernel).

::: algorithm alg:imgp-back-projection (Filtered back-projection)
Input: `p[k][l+r]`, the projection at the angle $\varphi_k$ and the place $ld$ for $|l| \le r$. `Kernel(l, d)` is $d \, K(ld)$, so the sum over `j` approximates the integral of the convolution. The projections must be $0$ for $|s| > rd$. The program returns a function that approximates $f$ for $|x| \le rd$. Farther out it leaves out some of the lines through $x$, and its values are wrong.

```go file=examples/C6/imaging/radon.go region=backprojection
q := New(angles, 2*r+1, func(k, l int) float64 { // filter each projection
    s := 0.0
    for j := range p[k] {
        s += Kernel(l-j, d) * p[k][j]
    }
    return s
})
return func(x, y float64) float64 {
    s := 0.0
    for k := range q { // add the value on the line through (x, y) with the angle phi
        phi := math.Pi * float64(k) / float64(angles)
        at := (x*math.Cos(phi)+y*math.Sin(phi))/d + float64(r)
        l := int(math.Floor(at))
        if l >= 0 && l < 2*r {
            s += q[k][l] + (at-float64(l))*(q[k][l+1]-q[k][l])
        }
    }
    return s * math.Pi / float64(angles)
}
```
:::

For the disc of @ex:imgp-discs with $180$ angles and $d = \frac1{64}$ the program gives $0.9997$ at the center. @fig:imgp-back-projection shows it on a picture of seven ellipses.

::: figure fig:imgp-back-projection {fig=c6-imgp-back-projection width=0.95}
From left to right: the picture, its projections with $\varphi$ from top to bottom and $s$ from left to right, and the results from $8$, $32$ and $180$ angles.
:::

Few angles leave streaks. On $64 \times 64$ pixels the root of the mean square error is $0.393$ for $8$ angles, $0.112$ for $32$ and $0.063$ for $180$. The corners of the square lie outside the disc $|x| \le 1$ and carry $30$ percent of the last squared error.

The factor $|\sigma|$ magnifies high frequencies, and so the noise. Let the samples of the projections have independent noise with the standard deviation $\sigma_0$. At the center no interpolation is needed. Since $\sum_l d^2 K(ld)^2 = \frac{1}{12 d^2}$ over all whole $l$, the noise in the result there is about
$$ \frac{\pi}{M} \sqrt{ \frac{M \sigma_0^2}{12 d^2} } = \frac{\pi \sigma_0}{d \sqrt{12 M}} . $$ {#eq:imgp-scan-noise}
For $\sigma_0 = 0.01$, $M = 180$ and $d = \frac1{64}$ this is $0.043$. Half the distance $d$ gives twice the noise.

::: check chk:imgp-radon
1. What is $\int Rf(\varphi, s) \, ds$, and how does it depend on $\varphi$?
2. A small dense ball lies at the point $(1, 1)$. Where is its shadow at the angles $0^\circ$, $45^\circ$ and $135^\circ$?
3. Which part of @fig:imgp-back-projection would change if the filter $|\sigma|$ were left out?
:::
