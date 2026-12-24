---
title: Hearing the area of a drum
---

The Dirichlet eigenvalues of the square $Q = (0, \pi)^2$ are the numbers $j^2 + k^2$ with $j, k \ge 1$ (@ex:qfrm-box). To count those below $\lambda$ is to count lattice points in a quarter disk, and the count has no closed form. A smoothed count does.

::: example ex:trid-square-trace (The heat trace of the square)
For $0 < t \le 1$,
$$ \sum_{j, k \ge 1} e^{-t(j^2 + k^2)} = \frac{\pi}{4t} - \frac12 \sqrt{\frac{\pi}{t}} + \frac14 + r(t) , \qquad 0 < r(t) \le \frac{2\pi}{t} \, e^{-\pi^2/t} . $$ {#eq:trid-square-trace}
The sum is $S(t)^2$ with $S(t) = \sum_{j \ge 1} e^{-tj^2}$. In the notation of @thm:psum-theta, $2S(t) + 1 = \vartheta(t/\pi) = \sqrt{\pi/t} \, \vartheta(\pi/t)$, so $S(t) = a + \delta$ with $a = \frac12 \sqrt{\pi/t} - \frac12$ and $\delta = \sqrt{\pi/t} \sum_{m \ge 1} e^{-\pi^2 m^2/t}$. Then $a^2$ gives the three terms, and $r = \delta (2a + \delta)$. For $t \le 1$ the sum in $\delta$ is at most $1.01 \, e^{-\pi^2/t}$, which gives the bound.
:::

The square has the area $|Q| = \pi^2$ and the perimeter $|\partial Q| = 4\pi$. So the first term is $|Q| / (4\pi t)$, the second is $-|\partial Q| / (8\sqrt{\pi t})$, and the constant $\frac14$ comes from the four corners (@exr:trid-polygon). So the eigenvalues determine the area and the perimeter. In 1966 Kac asked how much of a plane region its Dirichlet eigenvalues determine [@kac1966]. In 1992 Gordon, Webb and Wolpert found two different polygons with the same eigenvalues [@gordonwebbwolpert1992].

For a general open set $U$ with $|U| < \infty$ no formula exists, but the first term survives (@sec:trid-heat-trace), and it is enough for Weyl's law (@sec:trid-weyl). Sections 2 to 4 build the trace ideals, and Section 5 uses them to count bound states.

::: check chk:trid-opening
1. Evaluate the three terms of @eq:trid-square-trace at $t = 0.1$.
2. The square of side $a$ has the eigenvalues $(\pi/a)^2 (j^2 + k^2)$. Find its three terms, and check that the constant does not depend on $a$.
:::
