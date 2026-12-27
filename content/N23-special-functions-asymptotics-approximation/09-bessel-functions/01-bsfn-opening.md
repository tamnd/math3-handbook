---
title: A drum and a star
---

## The tones of a drum

A round drum of radius 1 vibrates in modes. N4 found them by the method of separated variables (@sec:frob-bessel-zeros). In the mode $(n, k)$ the shape of the membrane is
$$ J_n(j_{n,k} \, r) \cos n\theta , \qquad n \ge 0 , \; k \ge 1 , $$
where $j_{n,k}$ is the positive zero number $k$ of the [[bessel-function|Bessel function]] $J_n$, and the frequency is a fixed multiple of $j_{n,k}$. @fig:bsfn-drum shows the first six modes.

A string has the frequencies $1, 2, 3, \dots$ times the lowest one, and we hear one tone. For the drum the second frequency divided by the first is
$$ \frac{j_{1,1}}{j_{0,1}} = \frac{3.8317059702}{2.4048255577} = 1.5933405057 , $$
and this is not close to a fraction with small numbers. All the overtones have such ratios. So the sound of a drum is a question about the zeros of $J_n$. Where are they? How do they move if $n$ grows? How large is $j_{0,1000}$, if a computer has no list of zeros?

## The image of a star

A star is so far away that its light reaches a telescope as a plane wave. The image is still not a point. The light goes through a round opening of radius $a$, and each point of the opening sends a wave in all directions. In a direction with the angle $\alpha$ to the axis these waves arrive with different phases, and their sum is, up to a factor,
$$ A = \int_{y_1^2 + y_2^2 \le a^2} e^{-2\pi i y_1 (\sin \alpha)/\lambda} \, dy_1 \, dy_2 , $$
where $\lambda$ is the wavelength. The eye sees the intensity $|A|^2$.

We put $x = \frac{2\pi a}{\lambda} \sin \alpha$ and use polar coordinates $y = a r (\cos \theta, \sin \theta)$:
$$ A = a^2 \int_0^1 r \int_0^{2\pi} e^{-i x r \cos \theta} \, d\theta \, dr . $$
In the series of the exponential function the odd powers of $\cos \theta$ have the integral 0. For the even powers N1 gives $\int_0^{2\pi} \cos^{2m} \theta \, d\theta = 2\pi \, \frac{(2m)!}{4^m (m!)^2}$ (@eq:tech-wallis-integrals). The series converges uniformly in $\theta$, so
$$ \int_0^{2\pi} e^{-is \cos \theta} \, d\theta = 2\pi \sum_{m=0}^{\infty} \frac{(-1)^m}{(m!)^2} \Big( \frac s2 \Big)^{2m} = 2\pi \, J_0(s) . $$
From $(s J_1(s))' = s J_0(s)$ (@eq:frob-bessel-derivative) we get $\int_0^1 r J_0(xr) \, dr = J_1(x)/x$. The result is
$$ A = 2\pi a^2 \, \frac{J_1(x)}{x} , \qquad \frac{|A|^2}{|A(0)|^2} = \Big( \frac{2 J_1(x)}{x} \Big)^2 , $$ {#eq:bsfn-star}
because $J_1(x)/x \to \frac12$ as $x \to 0$. The star is a bright disc with faint rings around it, and @fig:bsfn-star shows the intensity. Between the rings the light is 0 at the zeros of $J_1$.

::: figure fig:bsfn-star {fig=n23-bsfn-star width=0.9}
The intensity $(2J_1(x)/x)^2$ in the image of a star, on a logarithmic scale, for $0 \le x \le 20$. It is 0 at the zeros $3.8317$, $7.0156$, $10.1735$, $\dots$ of $J_1$, which are the dark rings (dashed). The first two bright rings have the heights $0.0175$ and $0.0042$.
:::

::: example ex:bsfn-star (The first dark ring)
The first dark ring is at $x = j_{1,1} = 3.8317059702 = 1.2196698913 \, \pi$. If $D = 2a$ is the diameter of the opening, then $x = \frac{\pi D}{\lambda} \sin \alpha$, and the ring has the angle
$$ \sin \alpha = 1.2196698913 \, \frac{\lambda}{D} . $$
For a mirror with $D = 10$ cm and light with $\lambda = 550$ nm the angle is $6.708 \cdot 10^{-6}$, which is $1.38$ seconds of arc. Two stars that are much nearer to each other look like one star.

How much of the light is inside the first dark ring? With $J_0' = -J_1$ and $J_1' = J_0 - J_1/x$ (@eq:frob-bessel-derivative),
$$ \frac{d}{dx} \big( J_0(x)^2 + J_1(x)^2 \big) = -\frac2x \, J_1(x)^2 . $$ {#eq:bsfn-energy-derivative}
The light inside the circle with the parameter $x$ is proportional to $\int_0^x \big( \frac{2 J_1(t)}{t} \big)^2 t \, dt = 4 \int_0^x \frac{J_1(t)^2}{t} \, dt = 2 \big( 1 - J_0(x)^2 - J_1(x)^2 \big)$. By @sec:bsfn-hankel both functions tend to 0 as $x \to \infty$. So the part of the light inside is
$$ 1 - J_0(x)^2 - J_1(x)^2 , $$ {#eq:bsfn-energy}
and at $x = j_{1,1}$ this is $1 - J_0(j_{1,1})^2 = 0.837785$. The disc has $83.7785$ percent of the light.
:::

## The series is no help for large x

The series of $J_0$ converges for all $x$. Its terms have the moduli $(x/2)^{2m}/(m!)^2$, and for $x = 50$ the largest term (for $m = 25$, and also for $m = 24$) is $3.3 \cdot 10^{19}$. The sum is $J_0(50) = 0.0558123277$. A computer with 16 digits adds numbers of the size $10^{19}$ with errors of the size $10^3$. In our test it returned $655.29$, and no digit is correct.

| $x$ | largest term | $J_0(x)$ | sum with 16 digits |
| --- | --- | --- | --- |
| 10 | $6.8 \cdot 10^2$ | $-0.2459357644513$ | $-0.2459357644514$ |
| 20 | $7.6 \cdot 10^6$ | $0.16702466434$ | $0.16702466426$ |
| 30 | $1.1 \cdot 10^{11}$ | $-0.086368$ | $-0.086380$ |
| 50 | $3.3 \cdot 10^{19}$ | $0.055812$ | $655.29$ |

The series is made for the point 0. For large $x$ we need a formula that is made for the point $\infty$, and it must show the waves: $J_0$ oscillates and decreases slowly. N4 stated such a formula without proof (@eq:frob-bessel-asymptotic).

This chapter gives the proofs. We first need a second solution of [[bessel-equation|Bessel's equation]] and the functions $J_\nu$ for complex $\nu$ and $z$. Then integrals for $J_\nu$ lead to a pair of solutions that behave like $e^{iz}/\sqrt z$ and $e^{-iz}/\sqrt z$. From these we get the behavior for large $z$, the zeros, and the expansion of a function on a disc into the modes of the drum. At last we say how to compute all of this.

::: check chk:bsfn-opening
1. The intensity in the image of a star has a maximum on the first bright ring. Show that the maxima for $x > 0$ are at the zeros of $J_2$.
2. A telescope with a mirror of $2.4$ m looks at light with $\lambda = 500$ nm. What is the angle of the first dark ring in seconds of arc? One radian has $206265$ seconds.
3. Use @eq:bsfn-energy to find the part of the light inside the second dark ring, from $J_0(j_{1,2}) = 0.300116$.
:::
