---
title: Exercises
---

::: exercise exr:hos-quartic {level=1}
Show that $\int_{-\infty}^\infty e^{i\lambda x^4} \, dx = 2\Gamma(\frac54) \, e^{i\pi/8} \, \lambda^{-1/4}$ as an improper integral for $\lambda > 0$. Here $2\Gamma(\frac54) = 1.8128$.
:::

::: exercise exr:hos-critical-points {level=1}
Let $\varphi(x) = \frac{x^3}{3} - x$. Find the critical points and the numbers $\varphi''$ there. What is the order of the integral of $e^{i\lambda\varphi} a$ for $a \in C_c^\infty(J)$ with $J = (-1, 1)$ and with $J = (0, 2)$? Give the main term for $J = (0, 2)$.
:::

::: exercise exr:hos-two-bounds {level=1}
Which bounds does @thm:hos-van-der-corput give for $\int_0^1 e^{i\lambda(x^2 + x)} \, dx$ with $k = 1$ and with $k = 2$? For which $\lambda$ is the first bound better?
:::

::: exercise exr:hos-saddle {level=1}
Let $a \in C_c^\infty(\mathbb{R}^2)$. Find the signature of the critical point of $\varphi(x, y) = x^2 - y^2$ and the main term of the integral of $e^{i\lambda\varphi} a$.
:::

::: exercise exr:hos-monotone {level=2}
For $\lambda = 1, 2, 3, \dots$ find a smooth $\varphi_\lambda$ on $[0, \frac{4\pi}{3}]$ with $\varphi_\lambda' \ge 1$ and $\int_0^{4\pi/3} e^{i\lambda\varphi_\lambda(x)} \, dx = \frac\pi3$. So @thm:hos-van-der-corput needs a monotone $\varphi'$ for $k = 1$. Use a wave that is slow where $\cos(\lambda\varphi) > 0$: let $\frac{dx}{ds} = \frac{1}{3\lambda} (2 + \cos s)$ for $s = \lambda\varphi_\lambda(x)$.
:::

::: exercise exr:hos-amplitude {level=2}
Prove @prop:hos-amplitude.
:::

::: exercise exr:hos-bessel {level=2}
Prove @eq:hos-bessel.
:::

::: exercise exr:hos-dirichlet {level=2}
Prove that $\big| \int_a^b \frac{\sin x}{x} \, dx \big| \le 8$ for all real $a < b$. Use @prop:hos-amplitude for the part with $|x| \ge 1$.
:::

::: exercise exr:hos-segment {level=2}
Let $\mu$ be the measure $\psi(t) \, dt$ on the segment $\{(t, 0) : 0 < t < 1\}$ in the plane, with $\psi \in C_c^\infty((0, 1))$ and $\int \psi \, dt \ne 0$. Find $\hat\mu$. Show that it has no decay in one direction, and that it falls faster than each power of $\frac{1}{|\xi|}$ in the set $|\xi_1| \ge c |\xi_2|$ for each $c > 0$.
:::

::: exercise exr:hos-morse {level=3}
Prove @lem:hos-morse.
:::

::: exercise exr:hos-cubic {level=3}
Let $\mu$ be the measure $\psi(t) \, dt$ on the curve $(t, t^3)$, with $\psi \in C_c^\infty((-1, 1))$. Prove that $|\hat\mu(\xi)| \le C |\xi|^{-1/3}$ for $\xi \ne 0$. Show that no larger exponent is possible if $\psi(0) \ne 0$.
:::

::: exercise exr:hos-ball {level=3}
Prove that the number of points of $\mathbb{Z}^3$ in the ball of radius $R \ge 1$ is $\frac{4\pi}{3} R^3 + O(R^{3/2})$.
:::

::: exercise exr:hos-schrodinger {level=3}
Let $u$ be the solution of the free Schrödinger equation (@thm:fpde-schrodinger) for a Schwartz function $f$ whose transform is $0$ for $|\xi| \ge 1$. Deduce $|u(x, t)| \le C (1 + |t|)^{-n/2} \, \lVert f \rVert_1$ from @thm:hos-stationary-phase, with $C = C(n)$. Do not use @prop:fpde-dispersion.
:::

::: exercise exr:hos-spherical-needed {level=3}
Let $n \ge 2$ and $p = \frac{n}{n-1}$. Show that $M_S f \notin L^p(\mathbb{R}^n)$ for the indicator function $f$ of the unit ball. Is there a weak bound $|\{M_S f > \alpha\}| \le C\alpha^{-p} \, \lVert f \rVert_p^p$ for all Borel functions $f \in L^p(\mathbb{R}^n)$?
:::

::: exercise exr:hos-huxley {level=4 source=huxley2003}
Prove that $N(R) = \pi R^2 + O(R^\theta)$ for some $\theta < \frac23$.
:::

::: exercise exr:hos-stein-wainger {level=4 source=steinwainger1978}
1. Prove that for each $d$ there is a constant $C_d$ with $\big| \int_{a < |x| < b} e^{iP(x)} \, \frac{dx}{x} \big| \le C_d$ for all $0 < a < b$ and all real polynomials $P$ of degree at most $d$. So the same holds for the integral of $\frac{\sin P(x)}{x}$.
2. For $f \in C_c^\infty(\mathbb{R}^2)$ let $H_{a, b} f(x) = \int_{a < |t| < b} f(x_1 - t, x_2 - t^2) \, \frac{dt}{t}$. Prove that $\lVert H_{a, b} f \rVert_2 \le C \lVert f \rVert_2$ with a constant that does not depend on $a$ and $b$.
:::

::: exercise exr:hos-best-constant {level=2 compute=true}
Let $C$ be the smallest number with $\big| \int_a^b e^{i\lambda\varphi(x)} \, dx \big| \le C\lambda^{-1/2}$ for all $\lambda > 0$, all $a < b$ and all quadratic polynomials $\varphi$ with $|\varphi''| \ge 1$. Show that $C = \sqrt2 \sup_{u < v} |F(v) - F(u)|$ with the function $F$ of Section 10.1. Compute $C$ to three decimals and compare it with $c_2 = 8$.
:::

::: exercise exr:hos-lean {level=1 lean=true}
Prove in Lean that the disc of radius $10$ contains exactly $317$ integer points.
:::

## Talk about it

- Explain to a friend with a picture of the spiral in the introduction why the point where the phase stands still gives the main part of the integral.
- Discuss: in which proofs of this chapter does the curvature decide the result, and what replaces it on a flat piece?
- Project: draw circles of radius $R$ on squared paper and count the points inside for $R = 1, \dots, 12$. Compare the errors with $R^{2/3}$.
