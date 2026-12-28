---
title: Solutions
---

## Check yourself

::: answer chk:bsfn-opening
1. By @eq:frob-bessel-derivative $\big( \frac{J_1(x)}{x} \big)' = -\frac{J_2(x)}{x}$. So the derivative of the intensity is $-8 \, \frac{J_1(x) \, J_2(x)}{x^2}$. Between two neighboring zeros of $J_1$ the intensity is positive, and it is 0 at both ends. So it has a maximum there, where $J_2 = 0$. There is only one zero of $J_2$ in this interval (@ex:frob-interlace). Between 0 and $j_{1,1}$ there is none.
2. We have $\sin \alpha = 1.21967 \cdot \frac{500 \cdot 10^{-9}}{2.4} = 2.5410 \cdot 10^{-7}$, and this is $0.0524$ seconds of arc.
3. $1 - 0.300116^2 = 0.909930$, because $J_1(j_{1,2}) = 0$. So about $91.0$ percent of the light is inside.
:::

::: answer chk:bsfn-second-solution
1. With $f = \sqrt{2/(\pi z)}$ the functions are $J = f \sin z$ and $Y = -f \cos z$. The terms with $f'$ cancel, and $W = f^2 (\sin^2 z + \cos^2 z) = \frac{2}{\pi z}$.
2. The multiples of $J_\nu$. Each solution is $\alpha J_\nu + \beta Y_\nu$, and $Y_\nu(x) \to -\infty$ as $x \to 0+$, by @rem:bsfn-second for $\nu > 0$ and by @eq:bsfn-y0 for $\nu = 0$.
3. At a common zero $W(J_\nu, Y_\nu)$ would be 0, but it is $\frac{2}{\pi z} \ne 0$.
:::

::: answer chk:bsfn-integrals
1. The integral is $\int_0^\pi \cos(z \cos \theta) \sin \theta \, d\theta = \int_{-1}^1 \cos zt \, dt = \frac{2 \sin z}{z}$. The factor is $\sqrt{z/(2\pi)}$. The product is $\sqrt{2/(\pi z)} \sin z = J_{1/2}(z)$.
2. For $t = 1$ we get $1 = J_0(x) + 2 J_2(x) + 2 J_4(x) + \cdots$. For $t = i$ the left side is $e^{ix}$, and the real part is $\cos x = J_0(x) - 2 J_2(x) + 2 J_4(x) - \cdots$. The imaginary part is $\sin x = 2 J_1(x) - 2 J_3(x) + \cdots$.
3. By @ex:bsfn-disc with $R = 1$ this happens for $|\xi| = \frac{j_{1,k}}{2\pi}$ with $k \ge 1$.
:::

::: answer chk:bsfn-hankel
1. By @eq:bsfn-half $H_{1/2}^{(1)}(z) = \sqrt{\frac{2}{\pi z}} \, (\sin z - i \cos z) = -i \sqrt{\frac{2}{\pi z}} \, e^{iz}$.
2. We need $\ell \ge 4 - \frac12$, so $\ell \ge 4$. For $\ell \le 3$ the exponent $\nu - \frac12 - \ell$ in the remainder of Taylor's formula is positive. Then $\big| 1 + \frac{isu}{2x} \big|^{\nu - 1/2 - \ell}$ is not at most 1.
3. $H_0^{(1)}(iy)$, because its size is $|e^{i \cdot iy}| = e^{-y}$ times a power of $y$. The other one grows like $e^y$.
:::

::: answer chk:bsfn-zeros
1. $J_{-1/2}(x) = \sqrt{2/(\pi x)} \cos x$. For $\nu = -\frac12$ we have $\beta = (k - \frac12)\pi$, and for $\nu = \frac12$ we have $\beta = k\pi$. In both cases $4\nu^2 - 1 = 0$, and $\beta$ is the zero itself.
2. The sum is $\frac{1}{4 \cdot 2} = \frac18$. Its first term is less than the sum, so $j_{1,1}^2 > 8$ and $j_{1,1} > 2.828$.
3. We use it for the theorem of Hurwitz. The limit function may not have a zero on the unit circle. If it had one, a zero of the functions $G_{\mu_i}$ could cross the circle.
:::

::: answer chk:bsfn-modified
1. $I_{1/2}(z) = \sqrt{\frac{2}{\pi z}} \, \sinh z$. The series is that of $J_{1/2}$ without the signs.
2. We have $z^{-\nu} I_\nu(z) = 2^{-\nu} G_\nu(-z^2)$. By @thm:bsfn-zeros this is 0 only for $-z^2 = j_{\nu,k}^2$, that is, for $z = \pm i \, j_{\nu,k}$.
3. The multiples of $K_\nu$. Each solution is $\alpha I_\nu + \beta K_\nu$. By @cor:bsfn-modified-expansion $I_\nu(x) \to \infty$ and $K_\nu(x) \to 0$, so $\alpha = 0$.
:::

::: answer chk:bsfn-fourier-bessel
1. It says $\frac{2}{\pi^2 \sqrt{kl}} \int_0^1 \sin k\pi r \, \sin l\pi r \, dr = 0$ for $k \ne l$. This is the orthogonality of the sines. The Fourier-Bessel series of $f$ is the Fourier sine series of $\sqrt r \, f(r)$, divided by $\sqrt r$.
2. In step 1. At a zero of $D$ that is not one of the $\pm j_k$ we would know nothing about $A$, and $A/D$ could have a pole there.
3. No. The theorem gives convergence in the norm of $L^2((0, 1), r \, dr)$. A single point has measure 0.
:::

::: answer chk:bsfn-addition
1. Only the term with $n = 0$ remains, by uniform convergence, and the mean is $J_0(a) \, J_0(b)$. So the mean of the wave over the circle $|x| = a$ is $J_0(a) \, J_0(|p|)$.
2. We have $P_n(1) = 1$. The real part has the terms with even $n = 2m$: $\cos r = \sum_{m=0}^{\infty} (4m + 1) (-1)^m j_{2m}(r)$.
3. The left side is $\int_{-1}^1 1 \, dt = 2$. On the right side only the squares remain, with $\int_{-1}^1 P_n^2 \, dt = \frac{2}{2n + 1}$. So $\sum_{n=0}^{\infty} (2n + 1) \, j_n(r)^2 = 1$.
:::

::: answer chk:bsfn-computing
1. Hankel's expansion for $J_0(50)$, the series for $J_{40}(10)$, and the recurrence downward for $J_{30}(35)$.
2. In both directions. All orders are less than $x = 30$, so the way upward is harmless too, by @pit:bsfn-upward.
3. Three: $j_{0,1} = 2.40$ once, and $j_{1,1} = 3.83$ twice, for $n = 1$ and $n = -1$. The next one is $j_{2,1} = 5.14$. Pólya's bound is $\frac{4^2}{4} = 4$.
:::

::: answer chk:bsfn-link-ball
1. The condition that $R$ is bounded. For $l = 0$ the solutions are $\frac{\sin \kappa r}{r}$ and $\frac{\cos \kappa r}{r}$, and the second one is not bounded.
2. For $l = 0$ and $\kappa > 0$ the condition is $j_0'(\kappa) = -j_1(\kappa) = 0$. This is $\tan \kappa = \kappa$. The lowest tone is $\kappa = j_{3/2,1} = 4.49341$. For $\kappa = 0$ the solution is constant, and there is no tone.
:::

## Solutions

::: solution exr:bsfn-three-halves
1. The second formula of @eq:bsfn-derivative with $\nu = \frac12$ is $J_{3/2} = \frac{1}{2z} J_{1/2} - J_{1/2}'$. By @rem:bsfn-second it holds for $Y$ too. With @eq:bsfn-half
$$ J_{3/2}(z) = \sqrt{\frac{2}{\pi z}} \, \Big( \frac{\sin z}{z} - \cos z \Big) , \qquad Y_{3/2}(z) = - \sqrt{\frac{2}{\pi z}} \, \Big( \frac{\cos z}{z} + \sin z \Big) . $$
For the check write $J_{3/2} = f p$ and $Y_{3/2} = f q$ with $f = \sqrt{2/(\pi z)}$. Then $W = f^2 (p q' - p' q)$. Here $p' = \frac{\cos z}{z} - \frac{\sin z}{z^2} + \sin z$ and $q' = \frac{\sin z}{z} + \frac{\cos z}{z^2} - \cos z$. All terms with $\frac1z$, $\frac{1}{z^2}$ and $\frac{1}{z^3}$ cancel in $p q' - p' q$, and 1 remains. So $W = \frac{2}{\pi z}$.
2. For $\nu = \frac32$ we have $\beta = (k + \frac12) \pi$ and $\frac{4\nu^2 - 1}{8} = 1$. So the two terms are $\beta - \frac1\beta$. For $k = 1$ this is $4.712389 - 0.212207 = 4.500182$, with the error $6.8 \cdot 10^{-3}$. For $k = 2$ it is $7.853982 - 0.127324 = 7.726658$, with the error $1.4 \cdot 10^{-3}$. The errors are the approximation minus the zero.
:::

::: solution exr:bsfn-maxima
1. We have $J_0' = -J_1$. The zeros of $J_1$ are simple (@thm:bsfn-zeros), and $J_1 > 0$ on $(0, j_{1,1})$. So $J_0'$ is negative before $j_{1,1}$, and it changes its sign at each $j_{1,k}$. For odd $k$ the change is from minus to plus, and this gives a minimum. For even $k$ it is from plus to minus, and this gives a maximum.
2. By @eq:bsfn-energy-derivative the function $J_0^2 + J_1^2$ is decreasing. It is strictly decreasing, because $J_1$ has only isolated zeros. At $x = j_{1,k}$ its value is $J_0(j_{1,k})^2$.
3. The amplitude is $\sqrt{2/(\pi \cdot 7.015587)} = 0.301237$. The difference is only $0.0011$.
:::

::: solution exr:bsfn-mean-height
1. $(x J_1(x))' = x J_0(x)$ gives $\int_0^a x \, J_0(x) \, dx = a \, J_1(a)$.
2. The disc has the area $\pi$. With $j = j_{0,k}$ and $x = jr$ the mean is $\frac1\pi \cdot 2\pi \int_0^1 J_0(jr) \, r \, dr = \frac{2}{j^2} \cdot j \, J_1(j) = \frac{2 J_1(j)}{j}$. For $k = 1$ it is $0.431755$, and for $k = 2$ it is $-0.123283$. For $n \ge 1$ the mean is 0, because $\int_0^{2\pi} \cos n\theta \, d\theta = 0$.
3. By @eq:bsfn-fb-coefficients and part 2, $c_k = \frac{2}{J_1(j)^2} \cdot \frac{J_1(j)}{j} = \frac{2}{j_{0,k} \, J_1(j_{0,k})}$. For example, $c_1 = 1.601975$.
:::

::: solution exr:bsfn-squares
*With the Fourier series.* For real $x$ the function $e^{ix \sin \theta}$ has the modulus 1. By @eq:bsfn-fourier its Fourier coefficients are $J_n(x)$, and the series converges uniformly in $\theta$. We multiply the series by its complex conjugate and integrate term by term: $\sum_{n \in \mathbb{Z}} J_n(x)^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} 1 \, d\theta = 1$. Since $J_{-n}^2 = J_n^2$, this is the claim.

*With the addition theorem.* In @eq:bsfn-neumann put $a = b = x$ and $\theta = 0$. The left side is $J_0(0) = 1$.

*Complex $x$.* The formula is true. By @eq:bsfn-bound and $J_{-n} = (-1)^n J_n$ the series converges uniformly for $|x| \le R$, so the left side is an entire function. It is 1 for real $x$, and hence everywhere (@thm:cif-identity). But the terms are then no longer positive, and $|J_n(x)| \le 1$ is false: for example, $J_0(iy) = I_0(y) > 1$ for $y > 0$.
:::

::: solution exr:bsfn-modulation
1. These are the real and the imaginary part of $e^{ix \sin \theta} = \sum_n J_n(x) \, e^{in\theta}$. With $J_{-n} = (-1)^n J_n$
$$ \cos(x \sin \theta) = J_0(x) + 2 \sum_{m=1}^{\infty} J_{2m}(x) \cos 2m\theta , \qquad \sin(x \sin \theta) = 2 \sum_{m=0}^{\infty} J_{2m+1}(x) \sin (2m + 1)\theta . $$
We differentiate the second series in $\theta$. The new series converges uniformly, because $|J_n(x)| \le \frac{|x/2|^n}{n!}$, so this is allowed. At $\theta = 0$ it gives $x = 2 \sum_m (2m + 1) \, J_{2m+1}(x)$.
2. We take the real part of $e^{i\omega_0 t} e^{ix \sin \omega t}$:
$$ \cos(\omega_0 t + x \sin \omega t) = \sum_{n=-\infty}^{\infty} J_n(x) \cos (\omega_0 + n\omega) t . $$
The wave with the frequency $\omega_0$ has the amplitude $J_0(x)$. It is 0 for the first time at $x = j_{0,1} = 2.404826$. Here we assume that no other term has the frequency $-\omega_0$. For a radio station this is no restriction, because $\omega$ is much smaller than $\omega_0$ and the terms with large $|n|$ are extremely small.
:::

::: solution exr:bsfn-half-bound
By @exr:bsfn-squares $2 J_n(x)^2 \le 1$. Equality would mean that $J_m(x) = 0$ for all $m \ge 0$ with $m \ne n$. Then $x \ne 0$, because $J_0(0) = 1$, and $\frac{2n}{x} J_n(x) = J_{n-1}(x) + J_{n+1}(x) = 0$. This is a contradiction.

If $N$ of the integers $n \ge 1$ have $|J_n(x)| \ge \varepsilon$, then $2 N \varepsilon^2 \le 2 \sum_{n \ge 1} J_n(x)^2 \le 1$.
:::

::: solution exr:bsfn-hankel-wronskian
1. The Wronskian is linear in each function, and $W(J, J) = W(Y, Y) = 0$. So
$$ W(J + iY, J - iY) = -i \, W(J, Y) + i \, W(Y, J) = -2i \, W(J_\nu, Y_\nu) = - \frac{4i}{\pi z} $$
by @eq:bsfn-second-wronskian. The leading terms are $f e^{i\omega}$ and $f e^{-i\omega}$ with $f = \sqrt{2/(\pi z)}$ and $\omega' = 1$. Their Wronskian is $f^2 (-i - i) = -\frac{4i}{\pi z}$, the same function.
2. For real $\nu$ and $x > 0$ the functions $J_\nu$ and $Y_\nu$ are real, and they have no common zero (@chk:bsfn-second-solution). So $H = H_\nu^{(1)}$ is never 0, and we can choose $M = |H| > 0$ and a differentiable angle $\theta$. Then $H' = (M' + i M \theta') \, e^{i\theta}$, and $\operatorname{Im} (\overline H H') = M^2 \theta'$. On the other hand, $\operatorname{Im} \big( (J - iY)(J' + iY') \big) = J Y' - J' Y = \frac{2}{\pi x}$.
:::

::: solution exr:bsfn-kepler
1. The function $M(E) = E - e \sin E$ has the derivative $1 - e \cos E \ge 1 - e > 0$. So $E$ is a function of $M$ of class $C^\infty$. It is odd, and $E(M + 2\pi) = E(M) + 2\pi$. Hence $g = \frac ar = \frac{1}{1 - e \cos E} = \frac{dE}{dM}$ is even, has the period $2\pi$ and is of class $C^\infty$. For $n \ge 0$ we substitute $M = E - e \sin E$:
$$ \frac1\pi \int_{-\pi}^{\pi} g(M) \cos nM \, dM = \frac1\pi \int_{-\pi}^{\pi} \cos(nE - ne \sin E) \, dE = 2 J_n(ne) $$
by @eq:bsfn-fourier. For $n = 0$ this is 2, so the constant term of the Fourier series is 1. Two integrations by parts show that the coefficients are $O(n^{-2})$. So their sum converges absolutely, and by @thm:fser-absolute-convergence the series converges uniformly to $g$.
2. For $M = 0$ we have $E = 0$ and $\frac ar = \frac{1}{1 - e}$. With $e = \frac12$ this gives $2 = 1 + 2 \sum_n J_n(\frac n2)$, so the sum is $\frac12$.
:::

::: solution exr:bsfn-k-half
1. By @eq:bsfn-i-series $I_{1/2}(z) = \sqrt{\frac{2}{\pi z}} \sinh z$ and $I_{-1/2}(z) = \sqrt{\frac{2}{\pi z}} \cosh z$. With $\sin \frac\pi2 = 1$ the definition gives
$$ K_{1/2}(z) = \frac\pi2 \sqrt{\frac{2}{\pi z}} \, (\cosh z - \sinh z) = \sqrt{\frac{\pi}{2z}} \, e^{-z} . $$
By @eq:bsfn-modified-recurrence with $\nu = \frac12$ and $K_{-1/2} = K_{1/2}$ we get $K_{3/2}(z) = K_{1/2}(z) + \frac1z K_{1/2}(z) = \sqrt{\frac{\pi}{2z}} \, e^{-z} \big( 1 + \frac1z \big)$.
2. The corollary says only that the error is smaller than each power of $\frac1z$. The function $\sqrt{\frac{\pi}{2z}} \, e^{-z} (1 + e^{-z})$ has the same expansion for $z > 0$. An asymptotic expansion does not determine the function.
:::

::: solution exr:bsfn-chain
1. For $u = y(x) \cos \omega t$ the equation is $(x y')' + \frac{\omega^2}{g} \, y = 0$. Let $s = 2\omega \sqrt{x/g}$ and $y(x) = w(s)$. Then $x \frac{d}{dx} = \frac s2 \frac{d}{ds}$. We multiply the equation by $x$ and get $\frac s2 \big( \frac s2 w' \big)' + \frac{s^2}{4} w = 0$, that is, $s^2 w'' + s w' + s^2 w = 0$. This is Bessel's equation of order 0. The solution must be bounded at $s = 0$, so $w = C J_0(s)$. The hook asks for $J_0(2\omega \sqrt{L/g}) = 0$. Hence
$$ \omega_k = \frac{j_{0,k}}{2} \sqrt{\frac gL} , \qquad y_k(x) = C \, J_0 \big( j_{0,k} \sqrt{x/L} \big) . $$
2. The period is $\frac{2\pi}{\omega_1} = \frac{4\pi}{j_{0,1}} \sqrt{\frac Lg} = 1.668$ s. The mass on the string has the period $2.006$ s. The chain is faster, because its mass is spread over the length and is on average nearer to the hook.
3. At the height $x$ with $j_{0,2} \sqrt{x/L} = j_{0,1}$. This is $\frac xL = \big( \frac{2.404826}{5.520078} \big)^2 = 0.1898$, so about 19 cm above the free end.
:::

::: solution exr:bsfn-basel
For $\nu = \frac12$ the zeros are $k\pi$. The two sums of @eq:bsfn-rayleigh are
$$ \sum_{k=1}^{\infty} \frac{1}{k^2 \pi^2} = \frac{1}{4 \cdot \frac32} = \frac16 , \qquad \sum_{k=1}^{\infty} \frac{1}{k^4 \pi^4} = \frac{1}{16 \cdot \frac94 \cdot \frac52} = \frac{1}{90} . $$
So $\sum \frac{1}{k^2} = \frac{\pi^2}{6}$ and $\sum \frac{1}{k^4} = \frac{\pi^4}{90}$. For $\nu = -\frac12$ the zeros are $(k - \frac12)\pi$, and $\sum_k \frac{4}{(2k - 1)^2 \pi^2} = \frac{1}{4 \cdot \frac12} = \frac12$. Hence $\sum \frac{1}{(2k - 1)^2} = \frac{\pi^2}{8}$.
:::

::: solution exr:bsfn-ball
1. Let $\rho = |\xi|$. By @thm:bsfn-radial-fourier and $\big( s^{d/2} J_{d/2}(s) \big)' = s^{d/2} J_{d/2-1}(s)$, with $s = 2\pi r \rho$,
$$ \begin{aligned} \hat f(\xi) &= 2\pi \rho^{1 - d/2} \int_0^R J_{d/2-1}(2\pi r \rho) \, r^{d/2} \, dr \\ &= 2\pi \rho^{1 - d/2} \, \frac{R^{d/2} \, J_{d/2}(2\pi R \rho)}{2\pi \rho} = \Big( \frac R\rho \Big)^{d/2} J_{d/2}(2\pi R \rho) . \end{aligned} $$
For $d = 3$ and $s = 2\pi R \rho$ the formula for $J_{3/2}$ gives $\hat f(\xi) = \frac{R}{\pi \rho^2} \big( \frac{\sin s}{s} - \cos s \big)$.
2. As $\rho \to 0$ the first term of the series gives $\big( \frac R\rho \big)^{d/2} \frac{(\pi R \rho)^{d/2}}{\Gamma(d/2 + 1)} = \frac{\pi^{d/2} R^d}{\Gamma(\frac d2 + 1)}$. The function $\hat f$ is continuous, and $\hat f(0)$ is the volume.
3. The volume is also $\int |f|^2 = \int |\hat f|^2$. In polar coordinates and with $t = 2\pi R \rho$ this is $\sigma_d \int_0^\infty \big( \frac R\rho \big)^d J_{d/2}(2\pi R \rho)^2 \, \rho^{d-1} \, d\rho = \sigma_d \, R^d \int_0^\infty J_{d/2}(t)^2 \, \frac{dt}{t}$. The volume of the ball is $\int_0^R \sigma_d \, r^{d-1} dr = \frac{\sigma_d R^d}{d}$. So the integral is $\frac1d$. For $d = 2$ it is $\frac12$. In @ex:bsfn-star we have $4 \int_0^\infty J_1^2 \, \frac{dt}{t} = 2$, which is the same.
:::

::: solution exr:bsfn-k-zero
With $s = \cosh t$ the formula @eq:bsfn-macdonald for $\nu = 0$ is $K_0(x) = \int_1^\infty \frac{e^{-xs}}{\sqrt{s^2 - 1}} \, ds$. We write $\frac{1}{\sqrt{s^2 - 1}} = \frac1s + d(s)$ with $d(s) > 0$.

*The part with $d$.* We have $\int_1^S d(s) \, ds = \ln \big( S + \sqrt{S^2 - 1} \big) - \ln S \to \ln 2$ as $S \to \infty$. So $d$ is integrable, and $\int_1^\infty e^{-xs} d(s) \, ds \to \ln 2$ as $x \to 0+$ by dominated convergence (@thm:mct-dominated).

*The part with $\frac1s$.* With $u = xs$ and an integration by parts
$$ \int_1^\infty e^{-xs} \, \frac{ds}{s} = \int_x^\infty e^{-u} \, \frac{du}{u} = - e^{-x} \ln x + \int_x^\infty e^{-u} \ln u \, du . $$
Here $e^{-x} \ln x = \ln x + O(x \ln x)$, and the last integral tends to $\int_0^\infty e^{-u} \ln u \, du = \Gamma'(1) = \psi(1) = -\gamma$ (@sec:gmfn-digamma).

Together $K_0(x) = -\ln x + \ln 2 - \gamma + o(1)$. For $x = 0.1$ the formula gives $2.41852$, and $K_0(0.1) = 2.42707$.
:::

::: solution exr:bsfn-robin
1. We have $z^{-\nu} J_\nu(z) = 2^{-\nu} G_\nu(z^2)$ and $z J_\nu' = \nu J_\nu - z J_{\nu+1}$. From the series
$$ F(z) = 2^{-\nu} \sum_{m=0}^{\infty} \frac{(-1)^m (\nu + c + 2m)}{m! \, \Gamma(\nu + m + 1)} \Big( \frac z2 \Big)^{2m} . $$
The series converges for all $z$ and has only even powers.
2. Let $F(a) = 0$ with a complex $a$. We use $u_a$ and @eq:bsfn-lommel from the proof of @thm:bsfn-zeros. From $u_a(r) = \big( \frac r2 \big)^\nu G_\nu(a^2 r^2)$ and the series above we get $u_a'(1) + c \, u_a(1) = F(a) = 0$. Suppose that $a^2$ is not real, and put $b = \bar a$. Then $u_b = \overline{u_a}$ satisfies the same condition, and the right side of @eq:bsfn-lommel is $-c \, u_a(1) u_b(1) + c \, u_a(1) u_b(1) = 0$. So $\int_0^1 r \, |u_a|^2 \, dr = 0$, a contradiction. Suppose that $a^2 \le 0$. Then all terms of the series of $F(a)$ are $\ge 0$, and the first one is positive, because $\nu + c > 0$. So $F(a) > 0$. The only case left is $a^2 > 0$.
3. For $z = iy$ the series of $F$ has the terms $\frac{2m - 1}{2 \cdot m! \, (m + 1)!} \big( \frac y2 \big)^{2m}$. The first one is $-\frac12$, and all others are positive. So $F(iy)$ increases from $-\frac12$ to $\infty$ for $y > 0$, and it has one zero there. Numerically it is $y = 2.172476$. The step for $a^2 \le 0$ fails, since it needs $\nu + c > 0$. The argument for the numbers $a^2$ that are not real is still correct.
:::

::: solution exr:bsfn-nicholson
1. The integrand of @eq:bsfn-macdonald is even, so $K_\nu(z) = \frac12 \int_{-\infty}^{\infty} e^{-z \cosh s + \nu s} \, ds$. The product of two such integrals is an absolutely convergent double integral, because $\operatorname{Re} z = x \cos \alpha > 0$. We put $s = T + U$ and $t = T - U$, with $ds \, dt = 2 \, dT \, dU$. By the addition theorems of $\cosh$
$$ \begin{aligned} & z \cosh(T + U) + \bar z \cosh(T - U) = 2x \, (p \cosh U + i q \sinh U) , \\ & p = \cos \alpha \cosh T , \quad q = \sin \alpha \sinh T . \end{aligned} $$
Let $\rho = \sqrt{p^2 + q^2}$ and $\varphi = \arctan \frac qp \in (-\frac\pi2, \frac\pi2)$. Then the bracket is $\rho \cosh(U + i\varphi)$, and $\rho^2 = \cos^2 \alpha \, (1 + \sinh^2 T) + \sin^2 \alpha \sinh^2 T = \sinh^2 T + \cos^2 \alpha$. In the integral over $U$ we move the line of integration from $\operatorname{Im} = \varphi$ to the real line. In the strip between them $\operatorname{Re} \cosh(U + i\eta) = \cosh U \cos \eta \ge \cosh U \cos \varphi$, so the ends give nothing, and by Cauchy's theorem
$$ \int_{-\infty}^{\infty} e^{-2x\rho \cosh(U + i\varphi)} \, dU = \int_{-\infty}^{\infty} e^{-2x\rho \cosh U} \, dU = 2 K_0(2x\rho) . $$
So $K_\nu(z) K_\nu(\bar z) = \frac14 \cdot 2 \int_{-\infty}^{\infty} e^{2\nu T} \, 2 K_0(2x\rho) \, dT = 2 \int_0^\infty K_0(2x\rho) \cosh 2\nu T \, dT$.
2. The function $K_\nu$ is continuous in the slit plane. So the left side tends to $K_\nu(ix) \, K_\nu(-ix)$. By @eq:bsfn-modified-turn with $z = -ix$ we have $K_\nu(-ix) = \frac{\pi i}{2} \, e^{i\nu\pi/2} H_\nu^{(1)}(x)$, and $K_\nu(ix)$ is its complex conjugate. The product is $\frac{\pi^2}{4} \, |H_\nu^{(1)}(x)|^2 = \frac{\pi^2}{4} (J_\nu^2 + Y_\nu^2)$. On the right side $K_0$ is decreasing, so the integrand is at most $K_0(2x \sinh T) \cosh 2\nu T$. This is integrable: at 0 it is $O(1 + |\ln T|)$ by @exr:bsfn-k-zero, and for large $T$ it is $O(e^{-2x \sinh T + 2|\nu| T})$. By dominated convergence the limit is $2 \int_0^\infty K_0(2x \sinh T) \cosh 2\nu T \, dT$. We multiply by $\frac{4}{\pi^2}$.
3. With $s = x \sinh t$ and $dt = \frac{ds}{x \cosh t}$
$$ x \big( J_\nu(x)^2 + Y_\nu(x)^2 \big) = \frac{8}{\pi^2} \int_0^\infty K_0(2s) \, \frac{\cosh 2\nu t}{\cosh t} \, ds , \qquad \sinh t = \frac sx . $$
For fixed $s$ the number $t$ decreases if $x$ increases. The logarithmic derivative of $\frac{\cosh 2\nu t}{\cosh t}$ in $t$ is $2\nu \tanh 2\nu t - \tanh t$. For $t > 0$ this is positive if $|2\nu| > 1$ and negative if $|2\nu| < 1$. This gives the claim. By @thm:bsfn-hankel-expansion $|H_\nu^{(1)}(x)|^2 \sim \frac{2}{\pi x}$, so the limit is $\frac2\pi$. For $\nu = \pm \frac12$ the product is constant.
:::

::: solution exr:bsfn-distances
By @eq:frob-bessel-normal $u'' + Q u = 0$ with $Q(x) = 1 - \frac{\nu^2 - 1/4}{x^2}$. This $Q$ is strictly increasing. Let $h = h_k$ and $v(x) = u(x + h)$. Then $v'' + Q(x + h) \, v = 0$ and $Q(x + h) > Q(x)$. The function $u$ has the consecutive zeros $j_{\nu,k}$ and $j_{\nu,k+1}$. By @thm:strm-comparison with $p = 1$ the function $v$ has a zero strictly between them. So $u$ has a zero $x_0$ with $j_{\nu,k+1} < x_0 < j_{\nu,k+1} + h$. Hence $j_{\nu,k+2} \le x_0$ and $h_{k+1} < h_k$.

The limit comes from @thm:bsfn-mcmahon: $h_k = \beta_{\nu,k+1} - \beta_{\nu,k} + O(\frac1k) = \pi + O(\frac1k)$.

For $0 \le \nu < \frac12$ the function $Q$ is decreasing. We take the shift to the left, $v(x) = u(x - h_k)$, on the interval from $j_{\nu,k+1}$ to $j_{\nu,k+2}$. Here $Q(x - h_k) > Q(x)$, so $v$ has a zero $x_1$ inside this interval. The zero $x_1 - h_k$ of $u$ is larger than $j_{\nu,k}$, so it is at least $j_{\nu,k+1}$. Hence $j_{\nu,k+1} + h_k \le x_1 < j_{\nu,k+2}$ and $h_k < h_{k+1}$. The distances increase to $\pi$. For $\nu = 0$ they are $3.11525$, $3.13365$, $3.13781$, and for $\nu = 1$ they are $3.18388$, $3.15788$, $3.15022$.
:::

::: solution exr:bsfn-hurwitz
1. The coefficient of $\big( -\frac w4 \big)^m$ on the right side is $\frac{\nu + 1 + m}{m! \, \Gamma(\nu + m + 2)} = \frac{1}{m! \, \Gamma(\nu + m + 1)}$. This is the coefficient on the left side.
2. The order $\nu + 1$ is in $(-1, 0)$. So by @thm:bsfn-product $G_{\nu+1}(w) = \frac{1}{\Gamma(\nu + 2)} \prod_k (1 - \frac{w}{a_k})$ with $a_k = j_{\nu+1,k}^2 > 0$. The product converges locally uniformly, so we may take the logarithmic derivative factor by factor (@thm:cif-weierstrass). With part 1, for $w$ that is not real,
$$ \frac{G_\nu(w)}{G_{\nu+1}(w)} = \nu + 1 + \sum_{k=1}^{\infty} \frac{w}{w - a_k} , \qquad \operatorname{Im} \frac{w}{w - a_k} = \frac{\operatorname{Im} \big( w (\bar w - a_k) \big)}{|w - a_k|^2} = - \frac{a_k \operatorname{Im} w}{|w - a_k|^2} . $$
All the imaginary parts have the same sign and none of them is 0. So the quotient is not real, and $G_\nu(w) \ne 0$.
3. For $s \ge 0$ we have $G_\nu(-s) = \sum_m \frac{(s/4)^m}{m! \, \Gamma(\nu + m + 1)}$. For $m = 0$ the coefficient is negative, because $\Gamma < 0$ on $(-1, 0)$. For $m \ge 1$ the number $\nu + m + 1$ is positive, so all other coefficients are positive. Thus $G_\nu(-s)$ increases strictly from a negative number to $\infty$, and it has exactly one zero $s_0 > 0$.

   Now $z^{-\nu} J_\nu(z) = 2^{-\nu} G_\nu(z^2)$. By parts 2 and 3 a zero $z$ has $z^2 > 0$ or $z^2 = -s_0$. In the first case $z$ is real, and the second case gives the two zeros $\pm i \sqrt{s_0}$.

4. By @eq:bsfn-three-term $J_{-3/2} = -\frac1z J_{-1/2} - J_{1/2} = -\sqrt{\frac{2}{\pi z}} \, \big( \frac{\cos z}{z} + \sin z \big)$. For $z = it$ the bracket is $i \big( \sinh t - \frac{\cosh t}{t} \big)$. So the equation is $t \tanh t = 1$, and $t = 1.1997$.
:::

::: solution exr:bsfn-zeros-two
For $\nu = 2$ the start is $\beta - \frac{15}{8\beta}$ with $\beta = (k + \frac34)\pi$. The function `Zero` of the package `examples/N23/bessel` makes the steps $x - \frac{J_2(x)}{J_2'(x)}$ with $J_2'(x) = \frac2x J_2(x) - J_3(x)$.

| $k$ | start | $j_{2,k}$ |
|---|---|---|
| 1 | 5.156741 | 5.135622301841 |
| 2 | 8.422350 | 8.417244140400 |
| 3 | 11.621818 | 11.619841172149 |
| 4 | 14.796916 | 14.795951782351 |
| 5 | 17.960361 | 17.959819494988 |

*No zero is missing.* The distance of two zeros of $J_2$ is at least $\pi$ (@sec:frob-bessel-zeros). The distances in the table are less than $3.3$, so there is no zero between two of them. A zero $x_0$ before the first one would be at most $5.1357 - \pi < 2$. But by @cor:bsfn-rayleigh $\frac{1}{x_0^2} < \sum_k j_{2,k}^{-2} = \frac{1}{12}$, so $x_0 > 3.4$, a contradiction.
:::

::: solution exr:bsfn-lean
The recurrence of Mathlib is $2a \, J_a(x) = x J_{a-1}(x) + x J_{a+1}(x)$ for all complex $a$ and $x$. It has no division. We divide by $z \ne 0$. The second formula is the first one for $n = 2$ plus $\frac4z$ times the first one for $n = 1$.

```lean
import Mathlib.Analysis.SpecialFunctions.Bessel

open Complex

theorem besselJ_three_term (n : ℤ) {z : ℂ} (hz : z ≠ 0) :
    besselJ (n + 1) z + besselJ (n - 1) z = 2 * n / z * besselJ n z := by
  have h := two_mul_self_mul_besselJ (n : ℂ) z
  rw [div_mul_eq_mul_div, h]
  field_simp
  ring

theorem besselJ_three {z : ℂ} (hz : z ≠ 0) :
    besselJ 3 z = (8 / z ^ 2 - 1) * besselJ 1 z - 4 / z * besselJ 0 z := by
  have h1 := besselJ_three_term 1 hz
  have h2 := besselJ_three_term 2 hz
  norm_num at h1 h2
  linear_combination h2 + 4 / z * h1
```
:::
