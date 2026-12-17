---
title: Exercises
---

::: exercise exr:erl-stabilizer-euclidean {level=1}
Write the stabilizer of the point $p = (3, 0)$ in $\mathrm{E}(2)$ as a set of maps $u \mapsto Q u + t$. Then find all elements of $\mathrm{E}(2)$ that map the set $\{(1, 0), (-1, 0)\}$ onto itself.
:::

::: exercise exr:erl-affine-triangles {level=1}
Find the affine map that sends $(0, 0)$, $(1, 0)$ and $(0, 1)$ to $(1, 1)$, $(3, 2)$ and $(2, 4)$. Use it to show that "the angle at $A$ is a right angle" is not an invariant property of affine geometry.
:::

::: exercise exr:erl-klein-half {level=1}
Compute $d_K((0, 0), (\tfrac12, 0))$ and $d_K((-\tfrac12, 0), (\tfrac12, 0))$ from @def:erl-cayley-klein-distance, and compare the two values.
:::

::: exercise exr:erl-klein-to-poincare {level=2}
Let $\sigma(x) = (x_1, x_2) / (1 + x_3)$ be the map of @exr:hyb-stereographic from $\mathbf{H}^2$ to the Poincaré disc. Show that $\sigma \circ \kappa^{-1}$ is the map $u \mapsto u / (1 + \sqrt{1 - |u|^2})$ from the Klein model to the Poincaré disc. Find the image of $(\tfrac12, 0)$, and show that the map moves each point toward the centre and fixes the centre.
:::

::: exercise exr:erl-elliptic-distance {level=2}
Let $P = [1 : 0 : 1]$ and $Q = [0 : 1 : 1]$. Find their elliptic distance. Find the two complex points $A$ and $B$ where the line $PQ$ meets the conic $x_1^2 + x_2^2 + x_3^2 = 0$, and check @prop:erl-elliptic-cayley-klein for this pair.
:::

::: exercise exr:erl-affine-from-euclidean {level=2}
Use @prop:erl-transfer with the affine group to prove two facts. First, the diagonals of a parallelogram bisect each other. Second, the triangle of the midpoints of the sides of a triangle has a quarter of its area.
:::

::: exercise exr:erl-sphere-quotient {level=2}
Show that $\mathrm{SO}(3)$ acts transitively on $S^2$, that the stabilizer of $e_3$ is the group of the matrices $\operatorname{diag}(R_\theta, 1)$, and so $S^2 = \mathrm{SO}(3) / \mathrm{SO}(2)$. Find a $g$ in $\mathrm{SO}(3)$ with $g e_3 = (1, 0, 0)$, and write the stabilizer of $(1, 0, 0)$ as $g\,\mathrm{SO}(2)\,g^{-1}$.
:::

::: exercise exr:erl-form-reflection-example {level=2}
Let $B(x, y) = x_1 y_1 - x_2 y_2$ on $\mathbb{R}^2$, and $v = (2, 1)$. Write the matrix of $r_v$ with @alg:erl-form-reflection. Check that $r_v$ fixes $(1, 2)$ and maps $v$ to $-v$. Does $r_v$ map the branch $x_1^2 - x_2^2 = 1$, $x_1 > 0$ of the hyperbola onto itself?
:::

::: exercise exr:erl-compute-decompose {level=2 compute=true}
Use the function Decompose of the package erlangen with $\varepsilon = 0$ on the glide reflection $u \mapsto (u_1 + 2, -u_2)$, and with $\varepsilon = -1$ on $B_1 R_{\pi/2}$. Name the lines of the reflections, explain the number of reflections in each case, and multiply the reflections back.
:::

::: exercise exr:erl-three-reflections-axis {level=3}
Give a second proof of @thm:erl-three-reflections for $\mathrm{O}(3)$. Show that each $A$ in $\mathrm{O}(3)$ has an eigenvector $u$ with the eigenvalue $\det A$, by computing $\det(A - \det A \cdot I)$. Then use $u$ in place of $e_3$.
:::

::: exercise exr:erl-cd-sharp {level=3}
Show that the rotation $\operatorname{diag}(R_\theta, R_\varphi)$ of $\mathbb{R}^4$, where neither $\theta$ nor $\varphi$ is a multiple of $2\pi$, is a product of exactly four reflections and of no fewer.
:::

::: exercise exr:erl-klein-perpendicular {level=3}
Let $L_m$ and $L_n$ be two lines of $\mathbf{H}^2$ that meet, and let $[m]$ be the pole of the line of $\kappa(L_m)$ with respect to $C$ (@def:pmap-polar). Use @prop:hyb-two-reflections to show that the lines meet at a right angle exactly when the line of $\mathbb{RP}^2$ that holds the chord $\kappa(L_n)$ passes through $[m]$. Find the pole of the chord $u_1 = \tfrac12$, and show that it is the point where the tangents to $C$ at the ends of the chord meet.
:::

::: exercise exr:erl-degenerate {level=3}
Let $B(x, y) = x_1 y_1 + x_2 y_2$ on $\mathbb{R}^3$, a degenerate form. Show that each reflection $r_v$ of $B$ fixes $e_3$ and has the form $(x', x_3) \mapsto (H x', x_3 + c \cdot x')$, where $x' = (x_1, x_2)$, $H$ is in $\mathrm{O}(2)$ and $c$ is in $\mathbb{R}^2$. Find an element of $\mathrm{O}(B)$ that is not a product of reflections.
:::

::: exercise exr:erl-principal-group {level=4 source=klein1872}
Klein calls the group of the motions, the similarity maps and the reflections of space the principal group, and he calls the properties that it keeps the geometric properties. Show that in the plane this group is $\mathrm{Sim}(2)$, and that the stabilizer of $0$ is the group of the maps $u \mapsto k Q u$ with $k > 0$ and $Q$ in $\mathrm{O}(2)$. Which of the properties "the triangle $ABC$ has a right angle" and "the segment $AB$ has the length $1$" are geometric in Klein's sense?
:::

::: exercise exr:erl-laguerre {level=4 source=cayley1859}
Cayley's construction also gives the Euclidean angle. Let $I = [1 : i : 0]$ and $\bar I = [1 : -i : 0]$, the two complex points of the line $z = 0$ on each circle $x^2 + y^2 = r^2 z^2$. Let two lines through $0$ have the directions $(\cos \alpha, \sin \alpha)$ and $(\cos \beta, \sin \beta)$, and let $L_\alpha = [\cos \alpha : \sin \alpha : 0]$ and $L_\beta$ be their points on $z = 0$. Show that $(I, \bar I; L_\alpha, L_\beta) = e^{2 i (\alpha - \beta)}$, so the angle between the lines is $\tfrac{1}{2i} \log$ of a cross ratio, up to sign and multiples of $\pi$.
:::

::: exercise exr:erl-transfer-conic {level=4 source=hawkins1984}
Klein's program compares two geometries through a bijection that carries one group action to the other. Let $\nu(t) = [1 : t : t^2]$ for $t$ in $\mathbb{R}$, and $\nu(\infty) = [0 : 0 : 1]$. Show that $\nu$ is a bijection from $\mathbb{RP}^1$ onto the conic $y^2 = x z$. For $g(t) = (a t + b) / (c t + d)$ with $a d - b c \ne 0$, find a $3 \times 3$ matrix $M$ with $\nu(g(t)) = [M (1, t, t^2)^{\mathsf T}]$. So the projective line with $\mathrm{PGL}_2(\mathbb{R})$ is a conic with projective maps that keep it.
:::

::: exercise exr:erl-product-geometry {level=4 source=thurston1982}
Let $X = S^2 \times \mathbb{R}$, and let $G = \mathrm{O}(3) \times \mathrm{E}(1)$ act by $(A, h) \cdot (x, s) = (A x, h(s))$, where $\mathrm{E}(1)$ is the group of the maps $s \mapsto \pm s + c$. Show that the action is transitive, find the stabilizer of $(e_3, 0)$, and write $X$ as $G / H$. Show that no element of the stabilizer maps a direction along $\mathbb{R}$ at $(e_3, 0)$ to a direction along $S^2$.
:::

## Talk about it

- Klein's program puts the group first and the space second. Is there a theorem of this volume that you would state more easily in terms of the group than in terms of the points?
- The three metric planes have the same stabilizer $\mathrm{O}(2)$, and @thm:erl-three-reflections has one proof for all three. Where in the proofs of this volume did the sign of the curvature matter, and where did it not?
