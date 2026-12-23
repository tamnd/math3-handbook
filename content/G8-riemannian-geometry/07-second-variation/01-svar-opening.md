---
title: Arcs that are too long
---

## The computation on the sphere

Let $\gamma(t) = (\cos t, \sin t, 0)$ for $0 \le t \le L$ be an arc of the equator of $S^2$. Push it to the north by the height $u(t) = \varepsilon \sin\frac{\pi t}{L}$, which is $0$ at both ends. This is the curve $c_\varepsilon = \cos u \, \gamma + \sin u \, e_3$. The derivative has a part $u'$ along the meridian and a part $\cos u$ along the parallel. So
$$ L(c_\varepsilon) = \int_0^L \sqrt{u'^2 + \cos^2 u} \, dt = L + \frac12 \int_0^L (u'^2 - u^2) \, dt + O(\varepsilon^4) . $$ {#eq:svar-pushed-length}
The mean values of $\sin^2$ and $\cos^2$ on $[0, L]$ are $\frac12$ here, so
$$ L(c_\varepsilon) = L + \frac{\varepsilon^2 L}{4} \Big( \frac{\pi^2}{L^2} - 1 \Big) + O(\varepsilon^4) . $$ {#eq:svar-sphere-length}
For $L > \pi$ the coefficient of $\varepsilon^2$ is negative, and for small $\varepsilon \ne 0$ the curve $c_\varepsilon$ is shorter than the arc. For $L = 4$ the coefficient is $\frac{\pi^2}{16} - 1 = -0.383$.

Two effects compete in @eq:svar-pushed-length. The term $u'^2$ is the cost of leaving the geodesic. On a long arc the push is gentle, and the cost is small. The term $-u^2$ is the gain, since a parallel is shorter than the equator. It comes from the curvature $1$ of the sphere.

## The same computation in each dimension

On a manifold the push goes along a field $V(t) = \sin\frac{\pi t}{L} E(t)$, where $E$ is a parallel unit field orthogonal to $\gamma$. The factor $1$ of $u^2$ becomes the sectional curvature $K(E, \gamma')$. If this curvature is at least $k > 0$ along a geodesic of length $L > \pi/\sqrt{k}$, the push shortens the curve. In dimension $n$ there are $n - 1$ orthogonal directions $E$, and the sum of their curvatures is $\operatorname{Ric}(\gamma', \gamma')$. If it is at least $(n - 1)k$, the push shortens the curve in at least one direction.

So in a complete manifold with $\operatorname{Ric} \ge (n-1)k > 0$ no shortest geodesic is longer than $\pi/\sqrt{k}$. By @thm:hori-hopf-rinow two points are always joined by a shortest one. Hence the diameter is at most $\pi/\sqrt{k}$. This is the theorem of @sec:svar-bonnet-myers. The formula for it is in @sec:svar-second.

The second variation tells more. After its first conjugate point a geodesic is not shortest among near curves (@sec:svar-jacobi). The number of independent ways to shorten it is the number of conjugate points inside (@sec:svar-index). @sec:svar-cut asks where it stops being shortest among all curves. @sec:svar-synge uses closed geodesics in place of long ones.

::: check chk:svar-opening
1. Compute the coefficient of $\varepsilon^2$ in @eq:svar-sphere-length for $L = 2$ and for $L = 2\pi$.
2. What is $L(c_\varepsilon) - L$ up to $O(\varepsilon^4)$ for the push $\varepsilon \sin\frac{2\pi t}{L}$ on an arc of length $L$? From which $L$ on does it shorten the arc?
3. In the plane, push the segment $(t, 0)$, $0 \le t \le L$, by $u(t) = \varepsilon \sin\frac{\pi t}{L}$. What takes the place of @eq:svar-sphere-length?
:::
