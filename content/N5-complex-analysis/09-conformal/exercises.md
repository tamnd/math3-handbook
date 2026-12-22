---
title: Exercises
---

::: exercise exr:conf-images {level=1}
1. Find the image of the line $\operatorname{Im} z = 1$ under $z \mapsto \frac{1}{z}$.
2. Find the image of the unit circle under $T(z) = \frac{z + 1}{z - 2}$, and of the disc $\mathbb{D}$.
3. Find the image of the imaginary axis under $T(z) = \frac{z - 1}{z + 1}$.
:::

::: exercise exr:conf-zero-one-inf {level=1}
Find the Möbius map that sends $0, 1, \infty$ to

1. $i, -1, -i$;
2. $\infty, 0, 1$;
3. $1, 2, 3$.

In each case write the matrix with determinant $1$.
:::

::: exercise exr:conf-fixed-types {level=1}
Find the fixed points and the type of each map, and the multiplier at one fixed point.

1. $T(z) = \frac{z}{2z + 1}$.
2. $T(z) = \frac{3z - 1}{z + 1}$.
3. $T(z) = \frac{iz + 1}{z + i}$.
4. $T(z) = 2z + 3$.
:::

::: exercise exr:conf-concyclic {level=2}
Let $z, z_1, z_2, z_3$ be distinct points of $\mathbb{C}$.

1. Show that $\arg (z, z_1, z_2, z_3) = \arg \frac{z - z_1}{z - z_3} - \arg \frac{z_2 - z_1}{z_2 - z_3}$ modulo $2\pi$.
2. Use the theorem of the inscribed angle to show without @thm:conf-circles that the cross-ratio is real when the four points lie on a circle.
3. Show that the cross-ratio is real when the four points lie on a line.
:::

::: exercise exr:conf-half-plane-disc {level=2}
1. Show that the conformal maps of $\mathbb{H}$ onto $\mathbb{D}$ that send $i$ to $0$ are the maps $e^{i\theta} \frac{z - i}{z + i}$.
2. Find the conformal map of $\mathbb{H}$ onto $\mathbb{D}$ with $f(i) = 0$ and $f'(i) > 0$.
3. Find a conformal map of the right half plane onto $\mathbb{D}$ that sends $1$ to $0$.
:::

::: exercise exr:conf-sector-power {level=2}
1. Find the image of the sector $0 < \arg z < \frac{\pi}{4}$ under $z^3$, and of the same sector minus the disc $\overline{\mathbb{D}}$.
2. Find a conformal map of the sector $0 < \arg z < \frac{\pi}{4}$ onto $\mathbb{D}$ that sends $e^{i\pi/8}$ to $0$.
3. Find a conformal map of $\mathbb{C} \setminus [0, \infty)$ onto $\mathbb{D}$.
:::

::: exercise exr:conf-distance-zero-r {level=2}
1. Show that $\int_0^r \frac{2 \, dt}{1 - t^2} = \log \frac{1 + r}{1 - r}$ for $0 \le r < 1$, and that this is $d(0, r)$.
2. Show that $d(0, z) = d(0, |z|)$, and compute $d(0, \frac{i}{2})$ and $d(\frac12, \frac{i}{2})$.
3. Show that $d(0, r) + d(r, s) = d(0, s)$ for $0 < r < s < 1$.
:::

::: exercise exr:conf-finite-order {level=2}
1. Let $T$ be elliptic with the multiplier $e^{i\alpha}$. Show that $T^n$ is the identity exactly when $n \alpha$ is a multiple of $2\pi$.
2. Show that $T(z) = \frac{1}{1 - z}$ satisfies $T^3 = \operatorname{id}$, and find its fixed points and its trace.
3. Show that a Möbius map with a real matrix of determinant $1$ and trace $\tau$ with $|\tau| < 2$ is conjugate to a turn by a Möbius map.
:::

::: exercise exr:conf-sine-rectangle {level=2}
1. Show that $\sin$ maps the segment $\{ x + iy : -\frac{\pi}{2} \le x \le \frac{\pi}{2} \}$ with $y > 0$ fixed onto the upper half of an ellipse with the foci $\pm 1$.
2. Find the image under $\sin$ of the rectangle $\{ -\frac{\pi}{2} < x < \frac{\pi}{2}, \ 0 < y < 1 \}$.
3. Show that $J(z) = z + \frac1z$ maps the annulus $\{ 1 < |z| < 2 \}$ onto the inside of an ellipse minus the segment $[-2, 2]$.
:::

::: exercise exr:conf-harmonic-measure {level=2}
Let $u(z) = \frac{1}{\pi} \big( \arg (z - 1) - \arg (z + 1) \big)$ on $\mathbb{H}$, with the arguments in $(0, \pi)$.

1. Show that $u$ is harmonic, bounded, and has the limit $1$ on $(-1, 1)$ and $0$ on $|x| > 1$.
2. Show that the level curves of $u$ are arcs of circles through $-1$ and $1$.
:::

::: exercise exr:conf-schwarz-general {level=3}
Prove the following forms of @thm:conf-schwarz-lemma.

1. If $f \colon \mathbb{D} \to \mathbb{D}$ is holomorphic and has a zero of order $m$ at $0$, then $|f(z)| \le |z|^m$.
2. If $f$ is holomorphic on the disc $|z| < R$, with $|f| \le M$ and $f(0) = 0$, then $|f(z)| \le \frac{M |z|}{R}$ and $|f'(0)| \le \frac{M}{R}$.
3. Deduce Liouville's theorem (@thm:cif-liouville) from part 2.
:::

::: exercise exr:conf-automorphisms-proof {level=3}
Give a second proof of @thm:conf-disc-automorphisms.

1. Let $g$ be an automorphism of $\mathbb{D}$ with $g(0) = 0$. Apply $|g'(0)| \le 1$ to $g$ and to $g^{-1}$, and show that $|g'(0)| = 1$.
2. Conclude with the case of equality for $f'(0)$ in the Schwarz lemma, and finish the proof as in the text.
3. Show that the automorphisms of $\mathbb{D}$ that fix a point $a$ are the maps $\varphi_{-a} \circ (e^{i\theta} \varphi_a)$.
:::

::: exercise exr:conf-schwarz-pick-proof {level=3}
1. Prove @thm:conf-schwarz-pick in detail, including the case of equality.
2. Let $f \colon \mathbb{H} \to \mathbb{H}$ be holomorphic. Show that $\frac{|f'(z)|}{\operatorname{Im} f(z)} \le \frac{1}{\operatorname{Im} z}$ with the Cayley transform.
3. Let $f \colon \mathbb{D} \to \mathbb{D}$ be holomorphic with $f(0) = \frac12$. Show that $|f(z)| \le \frac{|z| + \frac12}{1 + \frac12 |z|}$.
:::

::: exercise exr:conf-symmetry-orthogonal {level=3}
Let $C$ be the circle $|z - c| = R$, and let $z \ne c$ be a point off $C$.

1. Show that a circle with the centre $m$ and the radius $\rho$ meets $C$ at right angles exactly when $|m - c|^2 = R^2 + \rho^2$.
2. Show that every circle through $z$ and $z^* = c + \frac{R^2}{\overline{z - c}}$ meets $C$ at right angles, and that $z^*$ is the only point other than $z$ with this property.
3. Prove @thm:conf-symmetry again, from part 2 and the fact that Möbius maps keep circles and angles.
:::

::: exercise exr:conf-lorentz {level=4 source=needham2023}
Identify a point $(t, x, y, w)$ of space-time with the Hermitian matrix $X = \begin{pmatrix} t + w & x + iy \\ x - iy & t - w \end{pmatrix}$, so that $\det X = t^2 - x^2 - y^2 - w^2$.

1. Let $A$ be a complex $2 \times 2$ matrix with $\det A = 1$. Show that $X \mapsto A X A^*$ is a linear map of the Hermitian matrices that keeps the determinant, a Lorentz transformation.
2. A light ray from the origin is a matrix $X = \binom{\xi}{\eta} \binom{\xi}{\eta}^*$ of determinant $0$. Show that $A$ acts on these rays as the Möbius map $T_A$ acts on $\frac{\xi}{\eta} \in \hat{\mathbb{C}}$, so that each Lorentz transformation acts on the sky, the sphere of directions, as a Möbius map.
:::

::: exercise exr:conf-lemniscate {level=4 source=driscolltrefethen2002}
Let $\varpi = 2 \int_0^1 \frac{dt}{\sqrt{1 - t^4}}$, the lemniscate constant.

1. Show that $f(z) = \int_0^z \frac{d\zeta}{\sqrt{1 - \zeta^4}}$ maps the segments $[0, 1]$ and $[0, i]$ onto $[0, \frac{\varpi}{2}]$ and $[0, \frac{i\varpi}{2}]$, and that $f(iz) = i f(z)$.
2. The disc form of the Schwarz-Christoffel formula has $f'(z) = A \prod (1 - \frac{z}{z_k})^{-\alpha_k}$ with prevertices $z_k$ on the unit circle. Use it to explain why $f$ maps $\mathbb{D}$ onto a square with the corners $\pm \frac{\varpi}{2}$ and $\pm \frac{i\varpi}{2}$.
3. Write both integrals with $t = \sin u$, and show that $K(\frac{1}{\sqrt2}) = \sqrt2 \int_0^{\pi/2} \frac{du}{\sqrt{1 + \cos^2 u}} = \frac{\varpi}{\sqrt2}$, where $K$ is @eq:conf-k. Compute $\varpi = 2.6221$ with the program of @alg:conf-schwarz-christoffel.
:::

::: exercise exr:conf-three-points-compute {level=2 compute=true}
Use the program of @alg:conf-three-points.

1. Find the matrix of the map that sends $1, i, -1$ to $0, 1, \infty$, and check its values at the three points.
2. Compute $(z, 1, i, -1)$ for $z = -i$, $z = 2$ and $z = \frac{1 + i}{2}$, and decide which of these points lie on the unit circle.
3. Take a random Möbius map $T$ and four random points, and check @thm:conf-cross-ratio numerically. How large is the rounding error?
:::

::: exercise exr:conf-lean {level=2 lean=true}
Mathlib states the Schwarz lemma as `Complex.norm_le_norm_of_mapsTo_ball`: if `f` is complex differentiable on `ball 0 R`, maps it into `closedBall 0 R`, and `f 0 = 0`, then `‖f z‖ ≤ ‖z‖` for `‖z‖ < R`.

1. State @thm:conf-schwarz-lemma for $R = 1$ in Lean and prove it with this lemma.
2. Why is it enough that $f$ maps the open disc into the closed disc?
3. State and prove $|f'(0)| \le 1$ with `Complex.norm_deriv_le_one_of_mapsTo_ball`.
:::

::: lean exr:conf-lean
:::
