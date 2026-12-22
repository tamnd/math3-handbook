---
title: Exercises
---

::: exercise exr:cint-compute-integrals {level=1}
1. Compute $\int_{[0, 2 + i]} (z^2 + 1) \, dz$ and $\int_{[1, i]} \bar z \, dz$.
2. Compute $\oint_{C(0, 2)} (z^3 - 4z + 1) \, dz$ and $\oint_{C(i, 1)} \frac{dz}{z - i}$.
3. Compute $\oint_\gamma \frac{dz}{z}$, where $\gamma$ is the boundary of the square with the vertices $\pm 1 \pm i$, run counterclockwise. Compute the integral along the right side $[1 - i, 1 + i]$ with $\int_{-1}^{1} \frac{i \, dy}{1 + iy}$, and use the symmetry of the square for the other three sides.
:::

::: exercise exr:cint-length-estimates {level=1}
1. Show that $\big| \oint_{C(0, 2)} \frac{e^z}{z^2 + 1} \, dz \big| \le \frac{4\pi e^2}{3}$.
2. Show that $\big| \int_{[i, 2 + i]} \frac{dz}{z^4} \big| \le 2$.
3. Let $S_R$ be the upper half of $C(0, R)$, from $R$ to $-R$. Show that $\int_{S_R} \frac{dz}{z^2 + 4} \to 0$ as $R \to \infty$, and find the rate.
:::

::: exercise exr:cint-indices-picture {level=1}
1. Sketch the curve $\gamma(t) = e^{it} + \frac12 e^{-it}$, $0 \le t \le 2\pi$, and find $n(\gamma, 0)$ and $n(\gamma, 2)$.
2. Sketch the limaçon $\gamma(t) = (1 + 2\cos t) e^{it}$, $0 \le t \le 2\pi$. Read the indices about $0.5$, $2$ and $-1$ from the picture by the ray rule of @sec:cint-index.
3. Let $\gamma$ run twice around $C(0, 1)$ and once around $-C(2, \frac12)$. Find the index about each point of $\mathbb{C} \setminus \gamma^*$.
:::

::: exercise exr:cint-reverse-join {level=1}
Let $\gamma_1 = [0, 1]$, $\gamma_2 = [1, 1 + i]$ and $\gamma_3 = [1 + i, 0]$.

1. Compute $\int f$ along $\gamma_1 + \gamma_2$ and along $-\gamma_3$ for $f(z) = z$ and $f(z) = \bar z$.
2. Explain why the two results agree for $z$ and differ for $\bar z$.
3. Find the length of the joined curve $\gamma_1 + \gamma_2 + \gamma_3$.
:::

::: exercise exr:cint-conjugate-area {level=2}
1. Show that $\oint_{C(c, r)} \bar z \, dz = 2\pi i r^2$.
2. Let $\gamma$ be the boundary of a region $D$ to which Green's theorem applies (@thm:green-general), run counterclockwise. Show that $\oint_\gamma \bar z \, dz = 2i \operatorname{Area}(D)$, with @prop:cint-green.
3. Check part 2 on the triangle with the vertices $0$, $1$ and $i$, where @sec:cint-goursat found the value $i$.
:::

::: exercise exr:cint-primitive-gauss {level=2}
1. Find a primitive of $z e^{z^2}$ on $\mathbb{C}$, and compute its integral along the upper half of $C(0, 1)$ from $1$ to $-1$.
2. Find $\int_\gamma z e^{z^2} \, dz$ for the curve $\gamma(t) = t + i t^2 (1 - t)$, $0 \le t \le 1$.
3. Show that $e^{z^2}$ has a primitive on $\mathbb{C}$, and that no primitive has the form $p(z) e^{z^2}$ with a polynomial $p$.
:::

::: exercise exr:cint-two-paths {level=2}
1. Compute $\int \frac{dz}{z}$ from $-i$ to $i$ along the right half of $C(0, 1)$ with the principal logarithm, and along the left half with a parametrization.
2. On the plane cut along the positive real axis, find a branch $L$ of the logarithm with $L(-1) = \pi i$. Use $L$ to compute the integral along the left half again.
3. Let $\gamma(t) = e^{it}$ on $[-\frac{\pi}{2}, \frac{5\pi}{2}]$, which runs from $-i$ to $i$ one and a half times around $0$. Compute $\int_\gamma \frac{dz}{z}$, and find all values of $\int \frac{dz}{z}$ along piecewise smooth curves from $-i$ to $i$ in $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:cint-index-components {level=2}
1. Let $\gamma$ be a closed piecewise smooth curve and $a \notin \gamma^*$. Show that
$$ \frac{n(\gamma, a + h) - n(\gamma, a)}{h} = \frac{1}{2\pi i} \oint_\gamma \frac{dz}{(z - a - h)(z - a)} , $$
and that this tends to $\frac{1}{2\pi i} \oint_\gamma \frac{dz}{(z - a)^2}$ as $h \to 0$.
2. Show that this limit is $0$, so that $a \mapsto n(\gamma, a)$ has the complex derivative $0$ on $\mathbb{C} \setminus \gamma^*$.
3. Conclude that the index is constant on each component of $\mathbb{C} \setminus \gamma^*$, and check this on the limaçon of @exr:cint-indices-picture with the program of @alg:cint-index.
:::

::: exercise exr:cint-exp-series {level=2}
1. Compute $\oint_{C(0, 1)} \frac{e^z}{z} \, dz$ from the power series of $e^z$ and @prop:cint-uniform-limit.
2. Write the integral with $z = e^{it}$, and deduce $\int_0^{2\pi} e^{\cos t} \cos(\sin t) \, dt = 2\pi$ and $\int_0^{2\pi} e^{\cos t} \sin(\sin t) \, dt = 0$.
3. Find $\int_0^{2\pi} e^{\cos t} \cos(t - \sin t) \, dt$ in the same way, from $\oint_{C(0, 1)} \frac{e^z}{z^2} \, dz$.
:::

::: exercise exr:cint-trapezoid-compute {level=2 compute=true}
Use the program of @alg:cint-trapezoid.

1. Compute $T_N$ for $\oint_{C(0, 1)} \frac{dz}{z - 2}$ with $N = 5, 10, 20, 40$, and compare with the exact error $-2\pi i/(2^N - 1)$.
2. Compute $\frac{1}{2\pi i} T_N$ for $\oint_{C(0, 1)} \frac{e^z}{z^{k+1}} \, dz$ with $N = 32$ and $k = 0, \dots, 10$, and compare with $1/k!$ as in @ex:cint-coefficients.
3. Repeat part 1 with $\frac{1}{z - 1.1}$, and explain from @eq:cint-trapezoid-error why the error falls more slowly.
:::

::: exercise exr:cint-lean {level=2 lean=true}
Mathlib writes the integral over $C(c, R)$ as `∮ z in C(c, R), f z`.

1. Use `circleIntegral.integral_sub_center_inv` to prove that $\oint_{C(c, 1)} \frac{dz}{z - c} = 2\pi i$ for each $c \in \mathbb{C}$.
2. Use `circleIntegral.integral_sub_zpow_of_ne` to prove that $\oint_{C(c, R)} (z - c)^2 \, dz = 0$, with the exponent as an integer.
3. Why does the second lemma need no condition on $R$?
:::

::: lean exr:cint-lean
:::

::: exercise exr:cint-goursat-rectangle {level=3}
Let $f$ be holomorphic on an open set $U$, and let $Q \subseteq U$ be a closed rectangle with sides parallel to the axes.

1. Cut $Q$ into four rectangles by the lines through its centre. Show that the integral along $\partial Q$ is the sum of the four integrals along the boundaries of the parts.
2. Prove that $\oint_{\partial Q} f(z) \, dz = 0$, following the proof of @thm:cint-goursat. Which two numbers take the place of the diameter and the perimeter of a triangle?
3. Deduce the result for triangles from the result for rectangles, with the primitive of @exr:cint-primitive-rectangles.
:::

::: exercise exr:cint-primitive-rectangles {level=3}
Let $f$ be continuous on a disc $D = D(c, R)$, with $\oint_{\partial Q} f = 0$ for each rectangle $Q \subseteq D$ with sides parallel to the axes.

1. For $z \in D$, let $\sigma_z$ be the path from $c$ that runs first horizontally to $\operatorname{Re} z + i \operatorname{Im} c$ and then vertically to $z$. Show that $\sigma_z$ lies in $D$, and define $F(z) = \int_{\sigma_z} f$.
2. Show that $F(z + h) - F(z) = \int_{[z, z + h]} f$ for real $h$ and for purely imaginary $h$ that are small.
3. Deduce that $\partial F/\partial x = f$ and $\partial F/\partial y = i f$, and that $F$ is holomorphic with $F' = f$, by the Cauchy-Riemann equations (@thm:hol-cr-sufficient).
:::

::: exercise exr:cint-close-curves {level=3}
Let $f$ be holomorphic on an open set $U$, and let $\gamma_0, \gamma_1 \colon [0, 1] \to U$ be closed piecewise smooth curves. Let $\delta > 0$ be such that $D(\gamma_0(s), \delta) \subseteq U$ for all $s$, and suppose that $|\gamma_0(s) - \gamma_1(s)| < \delta$ for all $s$.

1. Let $\eta = \delta - \max_s |\gamma_0(s) - \gamma_1(s)|$. Choose $n$ such that both curves move less than $\eta / 2$ on each interval $[\frac{j}{n}, \frac{j + 1}{n}]$. Show that the pieces of both curves on this interval lie in the disc $D(\gamma_0(\frac{j}{n}), \delta)$.
2. Use the primitives of $f$ on these discs to show that $\oint_{\gamma_0} f = \oint_{\gamma_1} f$.
3. Let $a \notin \gamma_0^*$, and let $\delta$ be the distance from $a$ to $\gamma_0^*$. Deduce that $n(\gamma_0, a) = n(\gamma_1, a)$ if $|\gamma_0(s) - \gamma_1(s)| < \delta$ for all $s$. Apply this to a polygon through $N$ points of a smooth closed curve.
:::

::: exercise exr:cint-square-root {level=3}
Let $U$ be a simply connected region and $f$ holomorphic on $U$ with no zeros.

1. Show that there is a holomorphic $h$ on $U$ with $h^2 = f$, from @cor:cint-log-simply-connected. Show that there are exactly two such functions.
2. The region $\mathbb{C} \setminus [-1, 1]$ is not simply connected. Show that $z^2 - 1$ still has a holomorphic square root there, namely $z \sqrt{1 - 1/z^2}$ with the principal square root. Show first that $1 - 1/z^2$ takes no value in $(-\infty, 0]$ for $z \notin [-1, 1]$.
3. Show that $z$ has no holomorphic square root on $\mathbb{C} \setminus \{0\}$. If $h^2 = z$, compare $\oint_{C(0, 1)} \frac{h'(z)}{h(z)} \, dz$, which is $2\pi i$ times the index of the curve $h \circ C(0, 1)$ about $0$, with $\frac12 \oint_{C(0, 1)} \frac{dz}{z}$.
:::

::: exercise exr:cint-fresnel {level=3}
Integrate $e^{-z^2}$ along the boundary of the sector $\{ re^{i\theta} : 0 \le r \le R, \ 0 \le \theta \le \frac{\pi}{4} \}$.

1. Show that the integral along the arc tends to $0$ as $R \to \infty$, with $\cos 2\theta \ge 1 - \frac{4\theta}{\pi}$ on $[0, \frac{\pi}{4}]$ and a bound sharper than the length estimate.
2. Deduce that $\int_0^\infty e^{-i t^2} \, dt = \frac{\sqrt{\pi}}{2} e^{-i\pi/4}$.
3. Conclude that $\int_0^\infty \cos(t^2) \, dt = \int_0^\infty \sin(t^2) \, dt = \frac12 \sqrt{\frac{\pi}{2}}$, the Fresnel integrals.
:::

::: exercise exr:cint-dixon {level=4 source=dixon1971}
This exercise follows Dixon's proof of @thm:cint-general. Let $f$ be holomorphic on $U$ and $\Gamma$ a cycle in $U$ with $n(\Gamma, a) = 0$ for $a \notin U$. Use the results of Chapter 4 on discs.

1. Let $g(z, w) = \frac{f(z) - f(w)}{z - w}$ for $z \ne w$ and $g(w, w) = f'(w)$. Show that $g$ is continuous on $U \times U$.
2. Let $V = \{ w \notin \Gamma^* : n(\Gamma, w) = 0 \}$. Define $h(w) = \oint_\Gamma g(z, w) \, dz$ for $w \in U$ and $h(w) = \oint_\Gamma \frac{f(z)}{z - w} \, dz$ for $w \in V$. Show that the two formulas agree on $U \cap V$ and that $U \cup V = \mathbb{C}$.
3. Show that $h$ is entire and tends to $0$ at infinity, so that $h = 0$ by Liouville's theorem. Deduce the integral formula $n(\Gamma, w) f(w) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(z)}{z - w} \, dz$, and then @eq:cint-general by applying it to $(z - w) f(z)$.
:::

::: exercise exr:cint-pringsheim {level=4 source=goursat1900}
Goursat's paper of 1900 used squares, and Pringsheim [@pringsheim1901] gave the proof with triangles.

1. Goursat's lemma: show that for each $\varepsilon > 0$ a square $Q \subseteq U$ can be cut into finitely many small squares $Q_j$, such that each $Q_j$ has a point $z_j$ with $|f(z) - f(z_j) - f'(z_j)(z - z_j)| < \varepsilon |z - z_j|$ for all $z \in Q_j$. Argue by contradiction with nested squares.
2. Deduce $\oint_{\partial Q} f = 0$ from part 1, with the bound $4\varepsilon \, \operatorname{diam}(Q_j) \, s_j$ on each small square of side $s_j$.
3. Explain why the triangle proof of @thm:cint-goursat avoids the covering argument of part 1, and why triangles fit better with the primitives of @cor:cint-primitive-star.
:::
