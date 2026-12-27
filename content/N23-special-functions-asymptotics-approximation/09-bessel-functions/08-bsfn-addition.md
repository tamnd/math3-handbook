---
title: Addition theorems and waves
---

On a pond the wave $J_0(|x|)$ has its center at 0. The same wave with its center at another point $p$ is $J_0(|x - p|)$. Can we write it with functions that belong to the center 0? This section answers the question for circular waves and then for a plane wave in space, which has no center at all.

## Neumann's addition theorem

For real $a$, $b$ and $\theta$ put $\rho = \sqrt{a^2 + b^2 - 2ab \cos \theta}$. For $a, b \ge 0$ this is the distance between two points at the distances $a$ and $b$ from 0, with the angle $\theta$ between them. The number under the root is $|a - b e^{-i\theta}|^2 \ge 0$. The function $J_0$ is even, so $J_0(\rho)$ would be the same with the other root.

::: theorem thm:bsfn-addition (Neumann's addition theorem) {lean="none: Mathlib has no addition theorem for Complex.besselJ"}
For all real $a$, $b$ and $\theta$,
$$ J_0 \big( \sqrt{a^2 + b^2 - 2ab \cos \theta} \big) = \sum_{n=-\infty}^{\infty} J_n(a) \, J_n(b) \, e^{in\theta} = J_0(a) J_0(b) + 2 \sum_{n=1}^{\infty} J_n(a) \, J_n(b) \cos n\theta , $$ {#eq:bsfn-neumann}
and the series converge absolutely, uniformly in $\theta$.
:::

::: proof
Write $a - b e^{-i\theta} = \rho e^{i\alpha}$ with a real $\alpha$. For each real $\varphi$ the imaginary part of $e^{i\varphi}(a - b e^{-i\theta})$ is
$$ a \sin \varphi - b \sin(\varphi - \theta) = \rho \sin(\varphi + \alpha) . $$
By @eq:bsfn-fourier with $n = 0$, and because the integral over a full period does not change under a shift,
$$ J_0(\rho) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i\rho \sin(\varphi + \alpha)} \, d\varphi = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{ia \sin \varphi} \, e^{-ib \sin(\varphi - \theta)} \, d\varphi . $$
We put in the two series $e^{ia \sin \varphi} = \sum_n J_n(a) \, e^{in\varphi}$ and $e^{-ib \sin(\varphi - \theta)} = \sum_m J_m(b) \, e^{-im(\varphi - \theta)}$. The second one is the complex conjugate of @eq:bsfn-fourier. By @eq:bsfn-bound both converge absolutely and uniformly in $\varphi$, and so does their product. Term by term only the pairs with $m = n$ remain, and they give $\sum_n J_n(a) J_n(b) \, e^{in\theta}$. For the last form we use $J_{-n}(a) J_{-n}(b) = J_n(a) J_n(b)$.
:::

The convergence is fast as soon as $n$ is larger than $a$ and $b$. For $a = 2$, $b = 1$ and $\theta = \frac\pi3$ we have $\rho = \sqrt3$ and $J_0(\sqrt3) = 0.379439$. The terms with $n = 0, \dots, 4$ of the last form are $0.171321$, $0.253788$, $-0.040542$, $-0.005045$ and $-0.000084$, with the sum $0.379438$.

There is a version for all orders, due to Graf. Let $0 < b < a$, let $\theta$ be real, and let $\psi \in (-\frac\pi2, \frac\pi2)$ be the angle with $a - b \cos \theta = \rho \cos \psi$ and $b \sin \theta = \rho \sin \psi$. Then for each complex $\nu$, and for $C = J$ as well as for $C = Y$,
$$ C_\nu(\rho) \, e^{i\nu\psi} = \sum_{n=-\infty}^{\infty} C_{\nu + n}(a) \, J_n(b) \, e^{in\theta} . $$ {#eq:bsfn-graf}
The proof is in [@watson1922, Section 11.3]. We use the formula nowhere in this volume. It is the tool for waves that several round obstacles scatter, because it moves the center of a wave from one obstacle to another.

## Spherical Bessel functions

For waves in space the orders $n + \frac12$ come up, with a factor $z^{-1/2}$. In @eq:bsfn-series this factor removes the only root, so we get functions on the whole plane.

::: definition def:bsfn-spherical (Spherical Bessel functions) {lean="none: Mathlib has no spherical Bessel functions"}
Let $n \ge 0$ be an integer. The **spherical Bessel function** $j_n$ is the entire function
$$ j_n(z) = \frac{\sqrt\pi}{2} \sum_{m=0}^{\infty} \frac{(-1)^m}{m! \, \Gamma(n + m + \frac32)} \Big( \frac z2 \Big)^{n + 2m} . $$ {#eq:bsfn-spherical}
In the slit plane this is $j_n(z) = \sqrt{\pi/(2z)} \; J_{n+1/2}(z)$.
:::

At $z = 0$ the series gives $j_0(0) = 1$ and $j_n(0) = 0$ for $n \ge 1$. The letter $j$ now has two uses. With one index, $j_n(z)$ is a function. With two indices, $j_{\nu,k}$ is a number, a zero of $J_\nu$. For example, the positive zeros of the function $j_0$ are the numbers $j_{1/2,k} = k\pi$.

By @eq:bsfn-half we have $j_0(z) = \frac{\sin z}{z}$. The second formula of @eq:bsfn-derivative with $\nu = n + \frac12$, divided by $z$, is
$$ \Big( \frac1z \frac{d}{dz} \Big) \big( z^{-n} j_n(z) \big) = - z^{-n-1} \, j_{n+1}(z) . $$
By induction on $n$ this gives
$$ j_n(z) = (-z)^n \Big( \frac1z \frac{d}{dz} \Big)^n \, \frac{\sin z}{z} . $$ {#eq:bsfn-spherical-rayleigh}
So each $j_n$ is a combination of $\sin z$ and $\cos z$ with polynomials in $\frac1z$ as coefficients. The first ones are
$$ j_1(z) = \frac{\sin z}{z^2} - \frac{\cos z}{z} , \qquad j_2(z) = \Big( \frac{3}{z^3} - \frac1z \Big) \sin z - \frac{3}{z^2} \cos z . $$
For small $z$ the large terms cancel, and the series is the better formula there. From @eq:bsfn-equation we get the equation $z^2 j_n'' + 2z \, j_n' + (z^2 - n(n + 1)) \, j_n = 0$.

## A plane wave

In space the wave $e^{i x \cdot \eta}$ with $|\eta| = 1$ moves in the direction $\eta$. At a point $x$ with $|x| = r$ and the angle $\theta$ between $x$ and $\eta$ it is $e^{ir \cos \theta}$. The next theorem writes it as a sum of waves around the origin. Each term is a function of $r$ times a [[legendre-polynomial-ode|Legendre polynomial]] of $\cos \theta$.

::: theorem thm:bsfn-plane-wave (Expansion of a plane wave) {lean="none: Mathlib has no spherical Bessel functions"}
For real $r \ge 0$ and real $\theta$,
$$ e^{ir \cos \theta} = \sum_{n=0}^{\infty} (2n + 1) \, i^n \, j_n(r) \, P_n(\cos \theta) , $$ {#eq:bsfn-plane-wave}
and the series converges uniformly in $\theta$, and uniformly for $r$ in each interval $[0, R]$.
:::

The plan: with $t = \cos \theta$ we compute the integral of $e^{irt} P_n(t)$. The integral is the coefficient of $P_n$ if a uniformly convergent expansion exists. Then we show that the series with these coefficients converges, and that its sum is $e^{irt}$, because both have the same moments.

::: proof
*Step 1: the coefficients.* We claim that for $n \ge 0$ and $r \ge 0$
$$ \int_{-1}^1 e^{irt} P_n(t) \, dt = \frac{(ir)^n}{2^n \, n!} \int_{-1}^1 e^{irt} (1 - t^2)^n \, dt = 2 i^n j_n(r) . $$ {#eq:bsfn-legendre-coefficient}
For the first equality we put in the formula $P_n(t) = \frac{1}{2^n n!} \frac{d^n}{dt^n} (t^2 - 1)^n$ of Rodrigues (@prop:frob-rodrigues) and integrate by parts $n$ times. The boundary terms are 0, because the derivatives of $(t^2 - 1)^n$ of order less than $n$ are 0 at $\pm 1$. Each step gives a factor $-ir$, and $(-1)^n (t^2 - 1)^n = (1 - t^2)^n$. For the second equality let $r > 0$. By @eq:bsfn-poisson-line with $\nu = n + \frac12$ the integral on the right is $\sqrt\pi \, n! \, (\frac r2)^{-n-1/2} J_{n+1/2}(r)$. The factor before it makes this $i^n \sqrt{2\pi/r} \; J_{n+1/2}(r) = 2 i^n j_n(r)$. At $r = 0$ both sides are continuous.

*Step 2: convergence.* At $r = 0$ the second integral of @eq:bsfn-legendre-coefficient is $\frac{2^{2n+1} (n!)^2}{(2n+1)!}$, by @eq:bsfn-beta or by parts. So for $r \ge 0$
$$ |j_n(r)| \le \frac12 \cdot \frac{r^n}{2^n \, n!} \cdot \frac{2^{2n+1} (n!)^2}{(2n + 1)!} = \frac{r^n}{1 \cdot 3 \cdot 5 \cdots (2n + 1)} . $$ {#eq:bsfn-spherical-bound}
Rodrigues' formula and the rule of Leibniz for $(t - 1)^n (t + 1)^n$ give $P_n(t) = 2^{-n} \sum_k \binom nk^2 (t - 1)^{n-k} (t + 1)^k$. For $|t| \le 1$ both factors are at most 2 in modulus. Hence $|P_n(t)| \le \sum_k \binom nk^2 = \binom{2n}{n} \le 4^n$. The terms of the series are at most $(2n + 1) \, (4R)^n / (1 \cdot 3 \cdots (2n + 1))$ for $r \le R$, and the sum of these numbers is finite. So the series converges uniformly, and for fixed $r$ its sum $S(t)$ is continuous on $[-1, 1]$.

*Step 3: the sum.* Because of the uniform convergence we may multiply $S$ by $P_m$ and integrate term by term. By @thm:frob-legendre-orthogonal and @eq:frob-legendre-norm only the term $n = m$ remains, and $\int_{-1}^1 S(t) P_m(t) \, dt = 2 i^m j_m(r)$. So $g(t) = e^{irt} - S(t)$ satisfies $\int_{-1}^1 g(t) P_m(t) \, dt = 0$ for all $m \ge 0$. The polynomial $P_m$ has the degree $m$, so each power $t^k$ is a combination of $P_0, \dots, P_k$. Hence all moments of the real part and of the imaginary part of $g$ are 0. By @prop:sw-moments $g = 0$.
:::

How many terms does the sum need? By @eq:bsfn-spherical-bound the terms become small as soon as $1 \cdot 3 \cdots (2n + 1)$ wins against $r^n$. This happens for $n$ somewhat larger than $r$. So a ball of radius $r$ "sees" about $r$ different terms of a plane wave of wave number 1. In physics the terms with $n = 0, 1, 2$ have the names $s$, $p$ and $d$ waves. A slow particle that meets a small ball has a small $r$, and the ball scatters almost only the $s$ wave.

::: check chk:bsfn-addition
1. Take the mean of @eq:bsfn-neumann over $\theta \in [-\pi, \pi]$. What is the mean of the wave $J_0(|x - p|)$ over the circle $|x| = a$?
2. Put $\theta = 0$ in @eq:bsfn-plane-wave. What do you get for the real part?
3. Multiply @eq:bsfn-plane-wave by its complex conjugate and integrate over $t = \cos \theta$ from $-1$ to 1. Which sum do you get?
:::
