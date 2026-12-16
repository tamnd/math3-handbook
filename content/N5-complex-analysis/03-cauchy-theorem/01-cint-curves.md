---
title: Curves in the plane
---

N2, Chapter 12 integrates vector fields along each [[piecewise-smooth-curve]] in $\mathbb{R}^n$. In this chapter the plane is $\mathbb{C}$, and a curve is a function of a real variable with complex values. This section fixes the notation and the operations on curves that the later sections use.

## Curves as complex functions

A curve in $\mathbb{C}$ is a continuous map $\gamma \colon [a, b] \to \mathbb{C}$. We write $\gamma(t) = x(t) + i y(t)$ with real functions $x$ and $y$, so that $\gamma$ is the curve $t \mapsto (x(t), y(t))$ of $\mathbb{R}^2$. The curve is of class $C^1$ when $x$ and $y$ are, and then its derivative is
$$ \gamma'(t) = x'(t) + i y'(t) = \lim_{h \to 0} \frac{\gamma(t + h) - \gamma(t)}{h} , $$ {#eq:cint-curve-derivative}
where $h$ is real. It is the velocity vector of N2, written as a complex number. The curve is piecewise smooth when there is a partition $a = t_0 < t_1 < \dots < t_k = b$ such that $\gamma$ is of class $C^1$ on each $[t_{j-1}, t_j]$, with one-sided derivatives at the ends (@def:piecewise-smooth-curve). It is a [[closed-curve]] when $\gamma(a) = \gamma(b)$. The image $\gamma([a, b])$ is the trace of $\gamma$, and we write $\gamma^*$ for it. By @thm:mcont-compact-image the trace is a compact set.

From now on, a curve is piecewise smooth unless we say otherwise. The rules for derivatives of complex-valued functions of a real variable are those of real functions, applied to the real and imaginary parts. The product rule holds, and so does the chain rule $\frac{d}{dt} F(\gamma(t)) = F'(\gamma(t)) \gamma'(t)$ for a function $F$ with a complex derivative at $\gamma(t)$, with the proof of N1.

Four curves serve again and again.

- The segment $[z_0, z_1]$ is $\gamma(t) = z_0 + t(z_1 - z_0)$ for $0 \le t \le 1$, with $\gamma'(t) = z_1 - z_0$.
- The circle $C(c, r)$ with centre $c$ and radius $r > 0$ is $\gamma(t) = c + r e^{it}$ for $0 \le t \le 2\pi$, run once counterclockwise. Here $e^{it} = \cos t + i \sin t$, and $\gamma'(t) = i r e^{it}$ by Chapter 2.
- The polygon $[z_0, z_1, \dots, z_m]$ runs along the segments $[z_{j-1}, z_j]$ one after another. It is closed when $z_m = z_0$.
- The boundary $\partial T$ of a triangle $T$ with the vertices $z_0, z_1, z_2$ is the closed polygon $[z_0, z_1, z_2, z_0]$.

A triangle here is a closed set, the convex hull of its three vertices, so it contains its inside and its boundary. The orientation of $\partial T$ depends on the order of the vertices, and a change of order may reverse it.

## Reversed and joined curves

The reversed curve of $\gamma \colon [a, b] \to \mathbb{C}$ is $-\gamma$, with $(-\gamma)(t) = \gamma(a + b - t)$. It has the same trace and runs the other way. If $\gamma_1$ ends where $\gamma_2$ starts, the joined curve $\gamma_1 + \gamma_2$ runs along $\gamma_1$ and then along $\gamma_2$, as in N2. @fig:cint-curves shows both operations.

::: figure fig:cint-curves {fig=n5-cint-curves width=1}
(a) The segment $\gamma_1 = [0, 2]$ and the upper half of the circle $C(1, 1)$ from $2$ to $0$, called $\gamma_2$. Joined, they make the closed curve $\gamma_1 + \gamma_2$, of length $2 + \pi \approx 5.142$. (b) The same circle arc and its reverse $-\gamma_2$, which runs from $0$ to $2$ over the same trace. The reverse is drawn a little inside the arc, so that both can be seen.
:::

For closed curves we also allow formal sums such as $\gamma_1 + \gamma_2$ when $\gamma_1$ and $\gamma_2$ do not meet. The cycles of @sec:cint-general give these sums a meaning. Until then, a sum of curves is a joined curve.

## Reparametrization

Let $\varphi \colon [c, d] \to [a, b]$ be a bijection that is of class $C^1$ with $\varphi' > 0$. Then $\gamma \circ \varphi$ is a reparametrization of $\gamma$. It runs through the same points in the same order, at another speed. For example, $C(0, 1)$ is $e^{it}$ on $[0, 2\pi]$, and $e^{2\pi i s}$ on $[0, 1]$ is a reparametrization of it, with $\varphi(s) = 2\pi s$. When $\varphi' < 0$ the composed curve runs the other way, and it is a reparametrization of $-\gamma$.

The curve $e^{2it}$ on $[0, 2\pi]$ is not a reparametrization of $C(0, 1)$. It runs around the circle twice, and the index of @sec:cint-index tells the two curves apart.

## Length

The length of a piecewise smooth curve is
$$ L(\gamma) = \int_a^b |\gamma'(t)| \, dt = \sum_{j=1}^{k} \int_{t_{j-1}}^{t_j} \sqrt{x'(t)^2 + y'(t)^2} \, dt , $$ {#eq:cint-length}
the [[arc-length]] of N2. The segment $[z_0, z_1]$ has the length $|z_1 - z_0|$, and the circle $C(c, r)$ has the length $\int_0^{2\pi} |i r e^{it}| \, dt = 2\pi r$. The length of a polygon is the sum of the lengths of its segments.

A reparametrization does not change the length, by the substitution $t = \varphi(s)$. The reversed curve has the same length, and $L(\gamma_1 + \gamma_2) = L(\gamma_1) + L(\gamma_2)$.

::: check chk:cint-curves
1. Write the segment from $1$ to $i$ and the circle of radius $2$ about $-1$ as functions of $t$, and compute their derivatives.
2. Is $\gamma(t) = e^{-it}$ on $[0, 2\pi]$ a reparametrization of $C(0, 1)$ or of $-C(0, 1)$?
3. Find the length of the boundary of the triangle with the vertices $0$, $3$ and $4i$.
:::
