---
title: Exercises
---

::: exercise exr:bsfn-three-halves {level=1}
1. Find $J_{3/2}$ and $Y_{3/2}$ from @eq:bsfn-half with @eq:bsfn-derivative, and check your result with the Wronskian.
2. N4 shows that the numbers $j_{3/2,k}$ are the positive solutions of $\tan x = x$ (@exr:frob-bessel-half). Compute the two terms of McMahon's expansion for $k = 1$ and $k = 2$, and compare them with $4.493409$ and $7.725252$.
:::

::: exercise exr:bsfn-maxima {level=1}
1. Show that the local maxima of $J_0$ on $(0, \infty)$ are at the points $j_{1,2k}$ and the local minima at the points $j_{1,2k-1}$, for $k \ge 1$.
2. Use @eq:bsfn-energy-derivative to show that the numbers $|J_0(j_{1,k})|$ decrease with $k$.
3. Compare $J_0(j_{1,2}) = 0.300116$ with the amplitude $\sqrt{2/(\pi x)}$ of the leading term at $x = j_{1,2} = 7.015587$.
:::

::: exercise exr:bsfn-mean-height {level=1}
1. Compute $\int_0^a x \, J_0(x) \, dx$ for $a > 0$.
2. Show that the mean of the mode $J_0(j_{0,k} r)$ over the unit disc is $\frac{2 J_1(j_{0,k})}{j_{0,k}}$. What is the mean of a mode $J_n(j_{n,k} r) \cos n\theta$ with $n \ge 1$?
3. Find the coefficients of the Fourier-Bessel series of $f = 1$ with $\nu = 0$.
:::

::: exercise exr:bsfn-squares {level=1}
Show that $J_0(x)^2 + 2 \sum_{n=1}^{\infty} J_n(x)^2 = 1$ for real $x$, once with @eq:bsfn-fourier and once with @thm:bsfn-addition. Is the formula also true for complex $x$?
:::

::: exercise exr:bsfn-modulation {level=2}
1. Write $\cos(x \sin \theta)$ and $\sin(x \sin \theta)$ as Fourier series in $\theta$ for real $x$, and derive
$$ \sum_{m=0}^{\infty} (2m + 1) \, J_{2m+1}(x) = \frac x2 . $$
2. A radio station sends $\cos(\omega_0 t + x \sin \omega t)$, a wave whose frequency goes up and down. Write it as a sum of waves with constant frequencies. For which smallest $x > 0$ is there no wave with the frequency $\omega_0$ itself?
:::

::: exercise exr:bsfn-half-bound {level=2}
Show that $|J_n(x)| < \frac{1}{\sqrt2}$ for each integer $n \ge 1$ and each real $x$. Let $\varepsilon > 0$. Show that for fixed $x$ at most $\frac{1}{2 \varepsilon^2}$ of the integers $n \ge 1$ have $|J_n(x)| \ge \varepsilon$.
:::

::: exercise exr:bsfn-hankel-wronskian {level=2}
1. Show that $W(H_\nu^{(1)}, H_\nu^{(2)})(z) = -\frac{4i}{\pi z}$, and check this against the leading terms of the two functions.
2. Let $\nu$ be real and $x > 0$. Write $H_\nu^{(1)}(x) = M(x) \, e^{i\theta(x)}$ with $M > 0$ and a differentiable $\theta$. Show that $M(x)^2 \, \theta'(x) = \frac{2}{\pi x}$. Why is $M > 0$ possible?
:::

::: exercise exr:bsfn-kepler {level=2}
A planet moves on an ellipse with the semi-major axis $a$ and the eccentricity $0 < e < 1$. Its distance from the sun is $r = a (1 - e \cos E)$, where the angle $E$ is given by Kepler's equation $M = E - e \sin E$, and $M$ is proportional to the time. N4 writes $E$ as a series (@exr:frob-watson-paper). Now we want the distance.

1. Show that $\frac ar$ is an even function of $M$ of class $C^1$ with the period $2\pi$, and that
$$ \frac ar = 1 + 2 \sum_{n=1}^{\infty} J_n(ne) \cos nM , $$
with uniform convergence.
2. Find $\sum_{n=1}^{\infty} J_n(\frac n2)$.
:::

::: exercise exr:bsfn-k-half {level=2}
1. Find $K_{1/2}(z)$ and $K_{3/2}(z)$ in closed form, for $z$ in the slit plane.
2. All numbers $a_k(\frac12)$ with $k \ge 1$ are 0. Why does @cor:bsfn-modified-expansion still not prove your formula for $K_{1/2}$?
:::

::: exercise exr:bsfn-chain {level=2}
A chain of length $L$ and constant mass per length $\rho$ hangs from a hook. Let $x$ be the height above its free end, and let $u(x, t)$ be the small displacement to the side. The chain below $x$ has the weight $\rho g x$, and this is the tension at $x$. So Newton's law for a short piece gives the model
$$ \rho \, \frac{\partial^2 u}{\partial t^2} = \frac{\partial}{\partial x} \Big( \rho g x \, \frac{\partial u}{\partial x} \Big) , \qquad u(L, t) = 0 , $$
and $u$ is bounded at $x = 0$.

1. Find all solutions $u = y(x) \cos \omega t$ with $\omega > 0$. The substitution $s = 2 \omega \sqrt{x/g}$ helps.
2. What is the longest period of a chain with $L = 1$ m and $g = 9.81 \, \text{m/s}^2$? Compare it with a small mass on a light string of the same length, which has the period $2\pi \sqrt{L/g}$.
3. In the second mode one point of the chain besides the hook is at rest. At which height is it?
:::

::: exercise exr:bsfn-basel {level=2}
Use @cor:bsfn-rayleigh with $\nu = \pm \frac12$ to find $\sum_{k \ge 1} \frac{1}{k^2}$, $\sum_{k \ge 1} \frac{1}{k^4}$ and $\sum_{k \ge 1} \frac{1}{(2k - 1)^2}$.
:::

::: exercise exr:bsfn-ball {level=2}
Let $d \ge 2$, and let $f$ be 1 on the ball $|x| \le R$ in $\mathbb{R}^d$ and 0 elsewhere.

1. Show that $\hat f(\xi) = \big( \frac{R}{|\xi|} \big)^{d/2} J_{d/2}(2\pi R |\xi|)$ for $\xi \ne 0$. Write the result for $d = 3$ with $\sin$ and $\cos$.
2. Derive the volume of the ball from the limit $\xi \to 0$.
3. Use Plancherel's theorem (@thm:plch-plancherel) to show $\int_0^\infty J_{d/2}(t)^2 \, \frac{dt}{t} = \frac1d$. For $d = 2$ compare this with @ex:bsfn-star.
:::

::: exercise exr:bsfn-k-zero {level=2}
Show that $K_0(x) = -\ln \frac x2 - \gamma + o(1)$ as $x \to 0+$. Start with @eq:bsfn-macdonald and $s = \cosh t$, and compare the integral with $\int_1^\infty e^{-xs} \frac{ds}{s}$.
:::

::: exercise exr:bsfn-robin {level=3}
A cylinder that loses heat to the air leads to the equation $x J_\nu'(x) + c \, J_\nu(x) = 0$. Let $\nu > 0$ and $c \ge 0$, and let $F(z) = z^{-\nu} \big( z J_\nu'(z) + c \, J_\nu(z) \big)$.

1. Show that $F$ is an even entire function.
2. Show that all zeros of $F$ are real.
3. For $\nu = 1$ and $c = -2$ show that $F$ has two imaginary zeros. Which step of your proof fails?
:::

::: exercise exr:bsfn-nicholson {level=3}
Let $\nu$ be real and $x > 0$. Prove Nicholson's formula
$$ J_\nu(x)^2 + Y_\nu(x)^2 = \frac{8}{\pi^2} \int_0^\infty K_0(2x \sinh t) \, \cosh 2\nu t \, dt . $$

1. For $0 < \alpha < \frac\pi2$ let $z = x e^{i\alpha}$. Write $K_\nu(z) \, K_\nu(\bar z)$ as a double integral with @eq:bsfn-macdonald, and use the variables $T = \frac{s + t}{2}$ and $U = \frac{s - t}{2}$. Show that
$$ K_\nu(z) \, K_\nu(\bar z) = 2 \int_0^\infty K_0 \Big( 2x \sqrt{\sinh^2 T + \cos^2 \alpha} \, \Big) \cosh 2\nu T \, dT . $$
2. Let $\alpha \to \frac\pi2$.
3. Conclude that $x \big( J_\nu(x)^2 + Y_\nu(x)^2 \big)$ decreases in $x$ if $|\nu| > \frac12$, and increases if $|\nu| < \frac12$. What is its limit as $x \to \infty$?
:::

::: exercise exr:bsfn-distances {level=3}
Let $\nu > \frac12$ and $h_k = j_{\nu,k+1} - j_{\nu,k}$. Show that $h_1 > h_2 > h_3 > \cdots$ and that $h_k \to \pi$. Use @thm:strm-comparison for the function $u(x) = \sqrt x \, J_\nu(x)$ and a shifted copy of it. What changes for $0 \le \nu < \frac12$?
:::

::: exercise exr:bsfn-hurwitz {level=4 source=watson1922}
Hurwitz found in 1889 how many zeros of $z^{-\nu} J_\nu(z)$ are not real if $\nu < -1$ [@watson1922, Section 15.27]. Let $-2 < \nu < -1$. Show that there are exactly two such zeros, and that they are $\pm i t$ with some $t > 0$.

1. Show that $G_\nu(w) = (\nu + 1) \, G_{\nu+1}(w) + w \, G_{\nu+1}'(w)$ for the function of @eq:bsfn-series.
2. Use @thm:bsfn-product for the order $\nu + 1$. Show that for $w \in \mathbb{C} \setminus \mathbb{R}$ the quotient $G_\nu(w)/G_{\nu+1}(w)$ is not real. So all zeros of $G_\nu$ are real.
3. Show that $G_\nu$ has exactly one zero in $(-\infty, 0]$.
4. Find an equation for $t$ in the case $\nu = -\frac32$, and solve it to four digits.
:::

::: exercise exr:bsfn-zeros-two {level=2 compute=true}
Compute the first five positive zeros of $J_2$ to 12 digits after the point, with Newton's method and McMahon's expansion as the start. How do you make sure that no zero is missing in your list?
:::

::: exercise exr:bsfn-lean {level=1 lean=true}
Mathlib has the function $J_a(z)$ as `Complex.besselJ a z`, with the recurrence `Complex.two_mul_self_mul_besselJ`. Prove in Lean for an integer $n$ and $z \ne 0$ that
$$ J_{n+1}(z) + J_{n-1}(z) = \frac{2n}{z} \, J_n(z) , $$
and derive $J_3(z) = \big( \frac{8}{z^2} - 1 \big) J_1(z) - \frac4z \, J_0(z)$.
:::

## Talk about it

- A friend says that $J_0$ is "a cosine that gets tired". Which formulas of this chapter support this picture, and where is it wrong?
- A drum maker wants a drum with overtones like those of a string. Which facts about the zeros speak against a round membrane of constant thickness? What could one change?
- For the same function we now have a series, three integrals, an expansion and a product. For which question would you use each of them?
