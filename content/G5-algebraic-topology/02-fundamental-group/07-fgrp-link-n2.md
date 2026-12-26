---
title: "Link: winding numbers"
---

N2 counts how often a closed curve goes round a point by a line integral, and N5 and N10 count the turns of a curve or of a circle map in their own ways. This section shows that all these counts are the degree of @sec:fgrp-circle. The later chapters do not depend on it.

## The degree is the winding number {#sec:fgrp-link-winding link=N2,N5,N10}

N2 defines the winding number $w(\boldsymbol{\gamma}, \mathbf{p})$ of a closed piecewise smooth curve $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$ round a point $\mathbf{p}$ off its trace as $1/2\pi$ times the line integral of the angle field (@def:winding-number, @eq:li-winding). Let $\hat{\gamma}(s) = \boldsymbol{\gamma}(a + s(b - a)) - \mathbf{p}$, a loop in $\mathbb{R}^2 \setminus \{ 0 \}$.

::: proposition prop:fgrp-winding-degree (Winding number and degree) {lean="none: the statement uses the winding number of a loop in the plane around a point, which Mathlib does not have"}
$w(\boldsymbol{\gamma}, \mathbf{p}) = \deg \hat{\gamma}$, the degree of $\hat{\gamma}$ round $0$.
:::

::: proof
The proof of @thm:winding-integer builds a continuous $\theta \colon [a, b] \to \mathbb{R}$ with $\boldsymbol{\gamma}(t) - \mathbf{p} = r(t)(\cos\theta(t), \sin\theta(t))$, where $r(t) > 0$, and with $\theta(b) - \theta(a) = 2\pi \, w(\boldsymbol{\gamma}, \mathbf{p})$. So $s \mapsto \theta(a + s(b - a)) / 2\pi$ is a lift of the loop $\hat{\gamma} / |\hat{\gamma}|$, in the sense of @sec:fgrp-circle. By @def:fgrp-loop-degree its degree is $(\theta(b) - \theta(a)) / 2\pi = w(\boldsymbol{\gamma}, \mathbf{p})$.
:::

So the degree extends the winding number to continuous closed curves, where the line integral has no meaning. It also explains the behaviour of $w$. Move $\mathbf{p}$ along a path $\mathbf{q}(t)$ that misses the trace. The loops $\hat{\gamma}$ with $\mathbf{q}(t)$ in place of $\mathbf{p}$ form a homotopy through loops in $\mathbb{R}^2 \setminus \{ 0 \}$, so their degrees agree by @lem:fgrp-degree-homotopy. Thus $w(\boldsymbol{\gamma}, \cdot)$ is constant on each path component of the complement of the trace. For the limaçon of @fig:li-winding-number it takes the values $2$, $1$ and $0$.

N5 counts zeros with the index $n(\gamma, a) = \frac{1}{2\pi i} \oint_\gamma dz / (z - a)$ of @def:cint-index. For $a = 0$, write $z = x + i y$. Then $dz / z = (x \, dx + y \, dy) / (x^2 + y^2) + i (-y \, dx + x \, dy) / (x^2 + y^2)$. The real part is the gradient of $\log |z|$, so its integral along a closed curve is $0$, and the imaginary part is the angle field. So $n(\gamma, 0) = w(\gamma, 0)$. The argument principle (@thm:argp-argument-principle) then says, in the form @eq:argp-winding, that the zeros minus the poles of $f$ inside $\gamma$ are the degree of the loop $f \circ \gamma$ round $0$. The proof of @cor:fgrp-algebra used this count for a polynomial and a large circle, with homotopies in place of integrals.

N10 writes the circle as $\mathbb{S} = \mathbb{R}/\mathbb{Z}$ and defines the degree $d$ of a circle map $f$ by a lift $F$ with $F(x + 1) = F(x) + d$ (@def:orb-degree). Under the homeomorphism $\mathbb{S} \cong S^1$ of N10, induced by $p$, the restriction of $F$ to $I$ is a lift of the loop $s \mapsto f(p(s))$. So the N10 degree is $F(1) - F(0)$, the degree of this loop.

::: example ex:fgrp-cubic (Counting zeros of a cubic)
Let $g(z) = z^3 + \frac12 z$ and $\gamma_r(s) = r e^{2\pi i s}$. On the circle $|z| = \frac12$ we have $|z^3| = \frac18 < \frac14 = |\frac12 z|$. So $g_t(z) = t z^3 + \frac12 z$ has no zero on the circle for $t \in I$, and as in the proof of @cor:fgrp-algebra, $\deg(g \circ \gamma_{1/2}) = \deg(\frac12 \gamma_{1/2}) = 1$. On the circle $|z| = 1$ we have $|\frac12 z| = \frac12 < 1 = |z^3|$, and the homotopy $z^3 + \frac{t}{2} z$ gives $\deg(g \circ \gamma_1) = \deg \omega_3 = 3$. By the argument principle, $g$ has one zero in the disc $|z| < \frac12$ and three in $|z| < 1$, counted with order. This agrees with the zeros $0$ and $\pm i / \sqrt{2}$, where $1 / \sqrt{2} \approx 0.707$. The comparison of the two terms is the idea of Rouché's theorem (@thm:argp-rouche). The test `TestCubicImage` takes $64$ points of each image curve as a polygon loop, and both algorithms give the degrees $1$ and $3$.
:::

::: check chk:fgrp-link-n2
1. Let $\boldsymbol{\gamma}$ run twice round the unit circle. What are $w(\boldsymbol{\gamma}, (\tfrac12, 0))$ and $w(\boldsymbol{\gamma}, (2, 0))$?
2. Let $f(z) = z^3$ and let $\gamma$ be the unit circle. What is the degree of $f \circ \gamma$, and what does the argument principle say?
:::
