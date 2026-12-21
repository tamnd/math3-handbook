---
title: Exercises
---

::: exercise exr:gpc-ellipse-vertices {level=1}
Let $a > b > 0$. Find the largest and the smallest value of the signed curvature of the ellipse $x^2/a^2 + y^2/b^2 = 1$, run counterclockwise, and the radii of the osculating circles at its four vertices. For which ellipse is the largest value $4$ times the smallest?
:::

::: exercise exr:gpc-limacon-index {level=1}
Find the rotation index of the limaçon $(b + \cos t)(\cos t, \sin t)$, $0 \le t \le 2\pi$, for $b = 2$, with the method of @ex:gpc-index-examples. Draw the curve for $b = \frac12$ and for $b = 2$, and mark the points where the tangent is horizontal.
:::

::: exercise exr:gpc-rounded-triangle {level=1}
Let $P$ be a convex polygon with perimeter $p$ and area $a$, and let $C_\rho$ be the boundary of the set of points at distance at most $\rho > 0$ from $P$. It consists of segments parallel to the sides of $P$ and of circular arcs of radius $\rho$ about the corners.

1. Show that $C_\rho$ is a convex curve of class $C^1$ with total curvature $2\pi$, by adding the angles of the arcs.
2. Show that $C_\rho$ has the length $p + 2\pi\rho$ and bounds the area $a + p\rho + \pi\rho^2$.
3. Check the isoperimetric inequality for $C_\rho$ when $P$ is the unit square.
:::

::: exercise exr:gpc-reflection-sign {level=2}
Let $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ be a rigid motion of the plane, with $Q$ an orthogonal $2 \times 2$ matrix.

1. Show that $QJ = (\det Q)\,JQ$.
2. Show that the curve $M \circ \boldsymbol{\beta}$ has the signed curvature $(\det Q)\,\kappa_s$.
3. Show that a closed curve and its mirror image have opposite rotation indices.
:::

::: exercise exr:gpc-rectangle-ratio {level=2}
1. Show that a rectangle with sides $a$ and $b$ has the isoperimetric ratio $\pi ab/(a + b)^2$, and that it is largest for the square.
2. Show that a closed curve of length $L$ that bounds the area $A$ lies in no disc of radius less than $\sqrt{A/\pi}$, and in some disc of radius $L/2$.
:::

::: exercise exr:gpc-closed-condition {level=2}
Let $\kappa$ be a continuous function with period $L$, and let $\boldsymbol{\beta}$ be the curve of @eq:gpc-rebuild with $s_0 = 0$.

1. Show that if $\boldsymbol{\beta}$ is closed with period $L$, then $\int_0^L \kappa\,ds$ is a multiple of $2\pi$.
2. Show with $\kappa = 0$ that the condition of part 1 does not make $\boldsymbol{\beta}$ closed.
3. Show that $\boldsymbol{\beta}$ is closed with period $L$ if and only if $\int_0^L \kappa\,ds = 2\pi n$ for an integer $n$ and $\int_0^L \mathbf{e}(\theta(s))\,ds = \mathbf{0}$.
4. Let $\kappa(s) = 1 + c\cos s$ with $\lvert c \rvert < 1$ and $L = 2\pi$. Show that $\boldsymbol{\beta}$ is closed only for $c = 0$. Use @lem:gpc-moment and @thm:gpc-four-vertex.
:::

::: exercise exr:gpc-parallel-curve {level=2}
Let $\boldsymbol{\beta}$ be an oval of length $L$ with signed curvature $\kappa_s$, and let $r > 0$. The [parallel curve]{.idx} at distance $r$ is $\boldsymbol{\beta}_r = \boldsymbol{\beta} - r\,J\mathbf{T}$, outside the oval.

1. Show that $\boldsymbol{\beta}_r$ is regular with the speed $1 + r\kappa_s$ and the signed curvature $\kappa_s/(1 + r\kappa_s)$.
2. Show that $\boldsymbol{\beta}_r$ has the length $L + 2\pi r$.
3. For which $r$ is the inner parallel curve $\boldsymbol{\beta} + r\,J\mathbf{T}$ regular?
:::

::: exercise exr:gpc-curvature-bound {level=2}
1. A closed curve in space has $\kappa \le 1/R$ everywhere. Show that its length is at least $2\pi R$.
2. A closed plane curve of class $C^2$ has rotation index $n \ne 0$ and $\lvert \kappa_s \rvert \le 1/R$. Show that its length is at least $2\pi R\lvert n \rvert$.
3. Show that both bounds are reached.
:::

::: exercise exr:gpc-epicycle-proof {level=3}
Let $k \ne 1$ be an integer with $k \ne 0$, let $a > 0$ with $a\lvert k \rvert \ne 1$, and let $\boldsymbol{\gamma}(t) = e^{it} + a\,e^{ikt}$ in complex notation, for $0 \le t \le 2\pi$.

1. Show that $\boldsymbol{\gamma}$ is regular.
2. Show that its rotation index is $1$ if $a\lvert k \rvert < 1$ and $k$ if $a\lvert k \rvert > 1$.
3. Which index has $e^{-it} + 0.4\,e^{2it}$, the fourth curve of @fig:gpc-rotation?
:::

::: exercise exr:gpc-hemisphere-sharp {level=3}
1. Find a closed curve of class $C^1$ on $S^2$ with length $2\pi$ that lies in no open hemisphere.
2. Show that a closed curve on $S^2$ lies in no open hemisphere if and only if it meets every great circle. Conclude that a closed curve on $S^2$ that meets every great circle has length at least $2\pi$.
3. Find the total curvature of the closed space curve $(\cos t, \sin t, c\sin 2t)$ numerically for $c = 0.1$ and $c = 1$, and compare with $2\pi$.
:::

::: exercise exr:gpc-wirtinger {level=3}
Let $f(s) = \sum_{k=-N}^{N} c_k e^{iks}$ and $g(s) = \sum_{k=-N}^{N} d_k e^{iks}$ be trigonometric polynomials with complex coefficients.

1. Show Parseval's formula $\frac{1}{2\pi}\int_0^{2\pi} \overline{f}\,g\,ds = \sum \overline{c_k}\,d_k$.
2. Prove Wirtinger's inequality: if $c_0 = 0$, then $\int_0^{2\pi} \lvert f' \rvert^2\,ds \ge \int_0^{2\pi} \lvert f \rvert^2\,ds$, with equality if and only if $f = c_1 e^{is} + c_{-1}e^{-is}$.
3. Hurwitz proved that the formula of part 1 holds for all bounded integrable functions with period $2\pi$, with the sums replaced by series of Fourier coefficients [@hurwitz1902, Nr. 1]. Assume this. Let $z(s) = x(s) + iy(s)$ be a positively oriented simple closed curve of class $C^1$ with unit speed and length $2\pi$, with the Fourier coefficients $c_k$. Show that $z'$ has the coefficients $ikc_k$, that $\sum k^2\lvert c_k \rvert^2 = 1$, and that the area is $A = \frac12\int_0^{2\pi} \operatorname{Im}(\overline{z}\,z')\,ds = \pi\sum k\lvert c_k \rvert^2$.
4. Conclude that $A \le \pi$, which is @eq:gpc-isoperimetric for $L = 2\pi$, with equality only for a circle. This is Hurwitz's proof.
:::

::: exercise exr:gpc-limacon-vertices {level=3}
1. Let $\boldsymbol{\gamma}(t) = r(t)(\cos t, \sin t)$ with $r > 0$ of class $C^2$. Show that its signed curvature is $(r^2 + 2r'^2 - rr'')/(r^2 + r'^2)^{3/2}$.
2. Derive @eq:gpc-limacon-curvature and the formula for $d\kappa_s/dt$ in @sec:gpc-four-vertex.
3. Show that for $b > 2$ the limaçon is an oval with exactly four vertices, and find them. What happens for $1 < b < 2$?
:::

::: exercise exr:gpc-rotation-compute {level=2 compute=true}
Use the program of @alg:gpc-rotation-index on the curves $e^{it} + a\,e^{3it}$ for $a = 0.2$, $0.3$ and $0.5$, sampled with $2000$ points. Check the indices against @exr:gpc-epicycle-proof. Then find, to two digits, the value of $a$ near which the program first fails with $100$ points, and explain why.
:::

::: exercise exr:gpc-lean {level=2 lean=true}
The circle with $\kappa_s = 1$ closes after the arc length $2\pi$, and its total curvature is $2\pi$. In Mathlib, `∫ s in a..b, f s` is the integral of `f` over $[a, b]$, and `Real.pi` is $\pi$. Complete the proof of the three integrals behind this statement.

```lean
open Real in
example : (∫ s in (0:ℝ)..2 * π, cos s) = 0 ∧ (∫ s in (0:ℝ)..2 * π, sin s) = 0 ∧
    (∫ s in (0:ℝ)..2 * π, (1:ℝ)) = 2 * π := by
  sorry
```

How do the first two integrals relate to @eq:gpc-rebuild?
:::

::: lean exr:gpc-lean
:::

::: exercise exr:gpc-hopf-paper {level=4 source=hopf1935}
Read Nr. 1 and Nr. 2 of Hopf's paper on the Umlaufsatz [@hopf1935]. Hopf proves the lifting for a map on a set that is star shaped about a point. Compare his proof with the proof of @thm:gpc-lifting, and explain how his triangle and the start at a lowest point match the proof of @thm:gpc-hopf. To whom does Hopf credit the theorem, and whom does he name for its first explicit statement with a proof?
:::

::: exercise exr:gpc-whitney-paper {level=4 source=whitney1937}
Read Whitney's paper [@whitney1937]. State his Theorem 1 and his Theorem 2 on curves whose only self-crossings are simple crossings, and explain how Theorem 2 gives @thm:gpc-hopf. Check Theorem 2 on the figure eight and on the limaçon of @ex:gpc-index-examples.
:::

::: exercise exr:gpc-hurwitz-paper {level=4 source=hurwitz1902}
Read Nr. 2 and Nr. 6 of Hurwitz's paper [@hurwitz1902]. Write his formulas for $L^2$ and the area $F$ in terms of Fourier coefficients in the notation of @exr:gpc-wirtinger. For which curves does his proof in Nr. 2 work, and what does Nr. 6 add?
:::

::: exercise exr:gpc-four-vertex-survey {level=4 source=deturck2006}
Read Sections 1 to 3 of the survey [@deturck2006] of DeTurck, Gluck, Pomerleano and Vick. Explain Osserman's proof of the four vertex theorem: why does the curve meet its smallest enclosing circle in at least two points or in an arc, and why does each piece give two vertices? Compare its use of a circle with the use of a line in the proof of @thm:gpc-four-vertex.
:::
