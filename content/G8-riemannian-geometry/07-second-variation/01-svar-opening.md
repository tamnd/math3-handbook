---
title: Arcs that are too long
---

## The computation on the sphere

Let $\gamma(t) = (\cos t, \sin t, 0)$ for $0 \le t \le L$ be an arc of the equator of $S^2$. Push it to the north by the height $u(t) = \varepsilon \sin\frac{\pi t}{L}$, which is $0$ at both ends:
$$ c_\varepsilon(t) = \cos u(t) \, \gamma(t) + \sin u(t) \, e_3 . $$ {#eq:svar-pushed}
The derivative has a part $u'$ along the meridian and a part $\cos u$ along the parallel. So
$$ L(c_\varepsilon) = \int_0^L \sqrt{u'^2 + \cos^2 u} \, dt = L + \frac12 \int_0^L (u'^2 - u^2) \, dt + O(\varepsilon^4) . $$ {#eq:svar-pushed-length}
The mean values of $\sin^2$ and $\cos^2$ on $[0, L]$ are $\frac12$ here, so
$$ L(c_\varepsilon) = L + \frac{\varepsilon^2 L}{4} \Big( \frac{\pi^2}{L^2} - 1 \Big) + O(\varepsilon^4) . $$ {#eq:svar-sphere-length}
For $L > \pi$ the coefficient of $\varepsilon^2$ is negative, and for small $\varepsilon \ne 0$ the curve $c_\varepsilon$ is shorter than the arc. For $L = 4$ the coefficient is $1 - \frac{\pi^2}{16}$ times $-1$, which is $-0.383$.

Two effects compete in @eq:svar-pushed-length. The term $u'^2$ is the cost of leaving the geodesic, and on a long arc the push can be gentle, so this cost is small. The term $-u^2$ is the gain: at the height $u$ the parallel is shorter than the equator, by the factor $\cos u$. This gain comes from the curvature $1$ of the sphere.

## The same computation in each dimension

On a manifold the push goes along a field $V(t) = \sin\frac{\pi t}{L} E(t)$, where $E$ is parallel, of length $1$ and orthogonal to $\gamma$. We shall see that the factor $1$ of $u^2$ becomes the sectional curvature $K(E, \gamma')$. If this curvature is at least $k > 0$ along a geodesic of length $L > \pi/\sqrt{k}$, the push shortens the curve. In dimension $n$ there are $n - 1$ orthogonal directions $E$. The sum of their curvatures is $\operatorname{Ric}(\gamma', \gamma')$. If this sum is at least $(n - 1)k$, then the push shortens the curve in at least one of the directions.

So in a complete manifold with $\operatorname{Ric} \ge (n-1)k > 0$ no shortest geodesic is longer than $\pi/\sqrt{k}$. By @thm:hori-hopf-rinow two points are always joined by a shortest one. Hence the diameter is at most $\pi/\sqrt{k}$. This is the theorem of Section 7.6. Section 7.2 gives the formula that the argument needs.

The sign of the second variation has more to tell. Sections 7.3 and 7.4 show that a geodesic stops being shortest among near curves at its first conjugate point, and that the number of independent ways to shorten it is the number of conjugate points inside. Section 7.5 describes the points where a geodesic stops being shortest among all curves. Section 7.8 uses closed geodesics in place of long ones, and Section 7.9 computes.

::: check chk:svar-opening
1. Compute the coefficient of $\varepsilon^2$ in @eq:svar-sphere-length for $L = 2$ and for $L = 2\pi$.
2. What is $L(c_\varepsilon) - L$ up to $O(\varepsilon^4)$ for the push $\varepsilon \sin\frac{2\pi t}{L}$ on an arc of length $L$? From which $L$ on does it shorten the arc?
3. In the plane, push the segment $(t, 0)$, $0 \le t \le L$, by $u(t) = \varepsilon \sin\frac{\pi t}{L}$. What takes the place of @eq:svar-sphere-length?
:::
