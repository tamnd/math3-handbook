---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:n9-are-you-ready at the start of the book. After each answer, the brackets name the section of an earlier book that teaches the skill. If you missed a question, read that section, and then do the question again.

1. $\operatorname{div} F = 3$, so the first integral is $3 \cdot \frac{4}{3}\pi = 4\pi$. On the sphere $\nu = x$, so $F \cdot \nu = |x|^2 = 1$, and the second integral is the area $4\pi$ of the sphere. The divergence theorem says that they are equal. (N2, Sections 15.4 and 15.5.)
2. The second derivatives of the polynomial are 2, 2 and $-4$, so its Laplacian is 0. For $w(r) = r^{-1}$ we have $w' = -r^{-2}$ and $w'' = 2r^{-3}$, so $\Delta w = 2r^{-3} - 2r^{-3} = 0$. Both functions are harmonic, the second one away from 0. (N2, Section 6.6.)
3. The sphere of radius $r$ has the area $4\pi r^2$, so the integral is $\int_0^1 r^2 \cdot 4\pi r^2 \, dr = 4\pi/5$. The volume of $B$ is $4\pi/3$, so the mean is $3/5$. (N2, Section 11.4.)
4. $x'/x^2 = 1$ gives $-1/x = t - 1/a$, so $x(t) = a/(1 - at)$. The solution exists for $t < 1/a$ and tends to infinity as $t$ tends to $1/a$. So the flow of this field is not defined for all $t$: a point with $a > 0$ leaves in the finite time $1/a$. (N4, Sections 3.3, 3.4 and 3.6.)
5. For $\lambda = \mu^2$ with $\mu > 0$, a solution with $y(0) = 0$ is a multiple of $\sin\mu x$, and $\sin\mu = 0$ gives $\mu = k\pi$. So $\lambda = k^2\pi^2$ for $k = 1, 2, \ldots$, with the solutions $c\sin k\pi x$. If $y$ is a solution, multiply the equation by $y$ and integrate by parts: $\lambda\int_0^1 y^2 = \int_0^1 y'^2$. This forces $\lambda > 0$ unless $y' = 0$ everywhere, and then $y = 0$. (N4, Section 7.5.)
6. $y(x) = (1 - x)\int_0^x s \, ds + x\int_x^1 (1 - s) \, ds = \frac{1}{2}(1 - x)x^2 + \frac{1}{2}x(1 - x)^2 = \frac{1}{2}x(1 - x)$. So $y'' = -1$, and $y(0) = y(1) = 0$. (N4, Section 7.3.)
7. $u$ is the real part of $e^z$, since $e^{x + iy} = e^x(\cos y + i\sin y)$. By the mean value property the mean over the circle is $u(0, 0) = 1$, for this radius and for every other. (N5, Section 8.2.)
8. Cauchy's estimate on the circle $|z| = r$ gives $|f^{(k)}(0)| \le k!/r^k$ for every $r < 2$. Let $r$ tend to 2. Then $|f^{(k)}(0)| \le k!/2^k$. (N5, Section 4.3.)
9. By Fubini's theorem the integral is the $n$-th power of $\int_{\mathbb{R}} e^{-s^2/(4t)} \, ds$. The substitution $s = 2\sqrt{t}\,v$ turns this into $2\sqrt{t}\int_{\mathbb{R}} e^{-v^2} \, dv = \sqrt{4\pi t}$. So the integral is $(4\pi t)^{n/2}$. (N6, Section 11.5.)
10. Let $|g| \le C$. For $t > t_0/2$ the derivative of the integrand in $t$ is at most $Cx^2e^{-t_0x^2/2}$ in absolute value. This bound is integrable and does not depend on $t$, so you can differentiate under the integral sign at $t_0$. (N6, Section 6.5.)
11. $(\eta_\varepsilon * g)(x)$ is the integral of $\eta_\varepsilon(x - y)$ over $-1 \le y \le 1$, and $\eta_\varepsilon(x - y)$ vanishes for $|x - y| \ge \varepsilon$. So the value is 1 for $|x| \le 1 - \varepsilon$ and 0 for $|x| \ge 1 + \varepsilon$. Between these sets the function is smooth and takes values from 0 to 1. For some $\eta$ the sets with the values 1 and 0 are a little larger. (N6, Section 8.6.)
12. $w(x) = x$. By Riesz's theorem $\|\ell\| = \|w\| = (\int_0^1 x^2 \, dx)^{1/2} = 1/\sqrt{3}$. (N7, Section 2.4.)
13. $T$ is the limit in norm of the operators that keep only the first $m$ terms, since the rest has norm $(m + 1)^{-2}$. These operators have finite rank, so $T$ is compact. For a unit vector $v = \sum_{k \ge 2} a_k e_k$ we have $\langle Tv, v \rangle = \sum_{k \ge 2} k^{-2}|a_k|^2 \le 1/4$, with equality for $v = e_2$. The value $1/4$ is the second eigenvalue. (N7, Sections 9.2, 10.2 and 10.3.)
14. $u(\theta, t) = e^{-t}\cos\theta + e^{-9t}\cos 3\theta$. At $\theta = 0$ and $t = 1$ the terms are $e^{-1}$ and $e^{-9}$, so the first is larger by the factor $e^8 \approx 2981$. (N8, Section 4.5.)
15. The transform of $u''$ is $(2\pi i\xi)^2\hat{u} = -4\pi^2\xi^2\hat{u}$, so $(1 + 4\pi^2\xi^2)\hat{u} = \hat{f}$ and $\hat{u} = \hat{f}/(1 + 4\pi^2\xi^2)$. The denominator is at least 1. For $u + u'' = f$ the factor is $1 - 4\pi^2\xi^2$, which vanishes at $\xi = \pm 1/(2\pi)$. So a Schwartz solution can exist only if $\hat{f}$ vanishes at these two points. (N8, Sections 5.3 and 5.5.)
