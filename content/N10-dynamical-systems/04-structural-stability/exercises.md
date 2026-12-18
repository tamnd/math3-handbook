---
title: Exercises
---

::: exercise exr:sst-c1-distance {level=1}
1. Find $d_1(f, g)$ on $[0, 1]$ for $f(x) = \frac x2$ and $g(x) = \frac x2 + 0.01 \sin 10x$.
2. Find $d_1(f, g)$ on $[0, 1]$ for $f(x) = x^2$ and $g(x) = x^2 + \delta x^2(1 - x)$ with $\delta > 0$.
3. For the circle maps with the lifts $F(x) = 2x$ and $G(x) = 2x + 0.05 \sin 2\pi x + 1$, find $d_1(f, g)$.
:::

::: exercise exr:sst-cat-fixed {level=1}
Show that $0$ is the only fixed point of the cat map, by solving $(A - I)x \in \mathbb{Z}^2$ for $x \in [0, 1)^2$. Compare with $|\det(A - I)|$.
:::

::: exercise exr:sst-cat-fifth {level=1}
Compute the orbit of $(\frac15, 0)$ under the cat map, and find its prime period. How many points of the grid $G_5$ lie on this orbit?
:::

::: exercise exr:sst-linear-line {level=1}
Let $f(x) = x + a x(1 - x)$ on $[0, 1]$ with $0 < |a| < 1$.

1. Show that $f$ is an increasing diffeomorphism of $[0, 1]$, and find its fixed points and their multipliers.
2. Deduce from @thm:sst-interval that $f$ is structurally stable. Which endpoint attracts the orbits when $a > 0$?
3. Why is the case $a = 0$ excluded?
:::

::: exercise exr:sst-cat-period-two {level=2}
1. Compute $A^2 - I$ for the cat map and its determinant.
2. Find the five solutions of $(A^2 - I)x \in \mathbb{Z}^2$ in $[0, 1)^2$.
3. Show that the four solutions other than $0$ form two orbits of prime period $2$.
:::

::: exercise exr:sst-cubic {level=2}
The fixed point $0$ of $f(x) = x + x^3$ is not hyperbolic. For $\varepsilon \in \mathbb{R}$ let $g_\varepsilon(x) = x + x^3 - \varepsilon x$.

1. Show that $d_1(f, g_\varepsilon) = 2|\varepsilon|$ on $[-1, 1]$.
2. For $0 < \varepsilon < 1$, find the fixed points of $g_\varepsilon$ in $[-1, 1]$, and show that they are hyperbolic. Which attract?
3. For $\varepsilon < 0$, show that $0$ is the only fixed point of $g_\varepsilon$ in $[-1, 1]$. Conclude that the conclusion of @thm:sst-persistence fails at $0$: the number of fixed points near $0$ is not stable.
:::

::: exercise exr:sst-pendulum-connection {level=2}
Let $x' = y$, $y' = -\sin x - \varepsilon y$ with $\varepsilon \ge 0$, and $E(x, y) = \frac12 y^2 - \cos x$.

1. For $\varepsilon = 0$, show that the curves $y = \pm 2\cos(x/2)$, $-\pi < x < \pi$, are invariant, and that they are saddle connections between the saddles $(-\pi, 0)$ and $(\pi, 0)$.
2. For $\varepsilon > 0$, show that $\frac{d}{dt} E = -\varepsilon y^2$, and that there is no orbit from $(-\pi, 0)$ to $(\pi, 0)$ or back.
3. Is the undamped pendulum structurally stable on a region containing $[-\pi, \pi] \times [-2, 2]$?
:::

::: exercise exr:sst-doubling-first-order {level=2}
Let $F_\varepsilon(x) = 2x + \varepsilon \sin 2\pi x$ for small $\varepsilon$, and let $H_\varepsilon = I + u_\varepsilon$ be the conjugacy of @thm:sst-expanding.

1. Write $u_\varepsilon = \varepsilon u_1 + O(\varepsilon^2)$, and show from @eq:sst-expanding-equation that $2u_1(x) - u_1(2x) = \sin 2\pi x$.
2. Solve this equation by the series $u_1(x) = \sum_{k \ge 0} 2^{-k-1} \sin(2^{k+1} \pi x)$, and show that the series converges uniformly.
3. The maximum of $u_1$ is about $0.665$. Compare $0.12 \cdot 0.665$ with the maximum $0.0635$ of $h(x) - x$ in @fig:sst-expanding, and explain the difference.
:::

::: exercise exr:sst-gradient-torus {level=2}
Let $V(x, y) = \cos 2\pi x + \cos 4\pi y$ on the torus.

1. Find the eight critical points of $V$, and classify them as maxima, minima and saddles.
2. Find the stable and unstable manifolds of the saddles of the gradient flow.
3. Show that the gradient flow is a Morse-Smale system.
:::

::: exercise exr:sst-persistence-family {level=2}
For the family $f_\mu(x) = x + 0.2(\mu + x - x^3)$ of @ex:sst-fold-family:

1. Derive $p'(\mu) = 1/(3p^2 - 1)$ from @eq:sst-branch, and again by differentiating $\mu = p^3 - p$.
2. At $\mu = 0$ the fixed point $p = 1$ has $L = (f'(1) - 1)^{-1}$. Use @eq:sst-move to bound how far it moves for $\mu = 0.01$, and compare with $p'(0) \cdot 0.01$.
3. Show that a fixed point $p$ of $f_\mu$ is attracting exactly when $1/\sqrt3 < |p| < \sqrt{11/3}$.
:::

::: exercise exr:sst-periodic-persistence {level=3}
Let $f$ be a $C^1$ map of an open set $U \subseteq \mathbb{R}^n$ with a hyperbolic periodic point $p$ of prime period $k$.

1. Let $K \subseteq U$ be compact with $f^j(K) \subseteq U$ for $j < k$. Show that for every $\eta > 0$ there is an $\varepsilon > 0$ such that $d_1(f, g) < \varepsilon$ on a neighbourhood of $K \cup f(K) \cup \cdots \cup f^{k-1}(K)$ implies $d_1(f^k, g^k) < \eta$ on $K$. Use the chain rule and the uniform continuity of $Df$ on compact sets.
2. Deduce that every $g$ that is $C^1$ close enough to $f$ near the orbit of $p$ has a hyperbolic periodic point of prime period $k$ near $p$.
:::

::: exercise exr:sst-homoclinic-dense {level=3}
For the cat map, write each $m \in \mathbb{Z}^2$ as $m = a(m) e_u + b(m) e_s$.

1. Show that the point $a(m) e_u$ of the unstable line is, modulo $\mathbb{Z}^2$, also a point of the stable line through $0$. So it is a homoclinic point of $0$, unless it is $0$ in $T^2$.
2. Show that $a(m) = \alpha m_1 + \beta m_2$ with $\alpha/\beta$ irrational, and deduce that the numbers $a(m)$ are dense in $\mathbb{R}$.
3. Using @prop:sst-cat-dense-lines, show that the homoclinic points of $0$ are dense in $T^2$.
:::

::: exercise exr:sst-expanding-reversing {level=3}
Let $f$ be a $C^1$ map of the circle with $f' < -1$, of degree $d \le -2$.

1. Show that the operator $S$ of the proof of @thm:sst-expanding is still a contraction.
2. Show that $H_n = F^n/d^n$ is increasing for every $n$, and complete the proof that $f$ is conjugate to $E_d$.
3. For $d = -2$ and $F(0) = 0$, find the two arcs that play the role of $[0, c)$ and $[c, 1)$ in @eq:sst-coding.
:::

::: exercise exr:sst-upright-torus {level=3}
Stand a torus upright, with the height $V(\theta, \varphi) = (R + r\cos\varphi) \sin\theta$, $R > r > 0$, on the torus of the angles $(\theta, \varphi)$. Take the gradient flow $\theta' = -\partial_\theta V$, $\varphi' = -\partial_\varphi V$ in these coordinates.

1. Find the four critical points of $V$, their values and their types.
2. Show that the circle $\varphi = \pi$ is invariant, and that it consists of the two saddles and two saddle connections.
3. For $\delta \ne 0$ small, let $V_\delta = V + \delta \sin\varphi$, a slightly tilted height. Show that $V_\delta$ still has four nondegenerate critical points, and explain why the argument of part 2 no longer applies.
:::

::: exercise exr:sst-anosov {level=4 source=anosov1967}
Anosov's monograph [@anosov1967] proves the structural stability of the systems now named after him.

1. State Anosov's definition of a U-system for a diffeomorphism and for a flow, and check that the cat map is one.
2. Find his theorem on geodesic flows. Which condition on the curvature does he require, and why does it give a U-system?
3. Compare his proof of structural stability with the proof of @thm:sst-cat-map. Which step replaces the periodicity of the lift?
:::

::: exercise exr:sst-peixoto-paper {level=4 source=peixoto1962}
Peixoto's paper [@peixoto1962] proves the theorem stated as @thm:sst-peixoto.

1. State his main theorem. Which conditions does he put on the singular points, the closed orbits and the separatrices?
2. Which topology does he use on the space of vector fields, and how does it compare with the $C^1$ distance?
3. Peixoto proves density by small changes of the field. Describe the change that removes a saddle connection, and compare it with @prop:sst-saddle-connection.
:::

::: exercise exr:sst-compute-periods {level=2 compute=true}
Use the package `torus`, or your own program of @alg:sst-cat-period, for the following.

1. Compute the period of the cat map on the $N \times N$ grid for $2 \le N \le 200$. Check that it equals half the Pisano period $\pi(N)$ for $N \ge 3$, and find the largest period and the $N$ where it occurs.
2. Show that $F_{m-1}^2 \equiv (-1)^m$ modulo $F_m$, from Cassini's identity $F_{m+1}F_{m-1} - F_m^2 = (-1)^m$. Deduce that $M^m \equiv F_{m-1} I$ modulo $F_m$, and that the period on the $F_m \times F_m$ grid divides $m$ if $m$ is even and $2m$ if $m$ is odd.
3. Compute the periods for $N = 55$, $89$, $144$, $233$ and $377$, and compare with part 2.
:::

::: exercise exr:sst-lean {level=2 lean=true}
Define the cat matrix in Lean as `!![2, 1; 1, 1]` of type `Matrix (Fin 2) (Fin 2) ℤ`. Prove that its determinant is $1$ with `Matrix.det_fin_two_of`, that its square is `!![5, 3; 3, 2]` with `Matrix.mul_fin_two`, and that $\det(A^2 - I) = -5$.
:::
