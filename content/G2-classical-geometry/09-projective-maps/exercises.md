---
title: Exercises
---

::: exercise exr:pmap-cross-ratio-example {level=1}
Compute the cross ratio $(0, 1; \infty, 2)$ on the real projective line. Which point $D$ gives $(0, 1; \infty, D) = -1$?
:::

::: exercise exr:pmap-diagonal {level=1}
Find the points and the lines of $\mathbf{P}^2(\mathbb{R})$ that the map $[\operatorname{diag}(1, 2, 3)]$ fixes.
:::

::: exercise exr:pmap-polar-example {level=1}
Find the polar of the point $(2, 0)$ with respect to the unit circle. Find the two points where it meets the circle, and check that the tangent lines at these points pass through $(2, 0)$.
:::

::: exercise exr:pmap-six-values-example {level=2}
For which values $\lambda \ne 0, 1$ in $\mathbb{C}$ are the six values of @thm:pmap-six-values not all distinct? Which of these values are real?
:::

::: exercise exr:pmap-fourth-harmonic {level=2}
Let $A$, $B$, $C$ be distinct points of a line $\ell$ in $\mathbf{P}^2(F)$, with $\operatorname{char} F \ne 2$. Choose a point $P$ off $\ell$ and a point $R$ on the line $PC$ other than $P$ and $C$. Let $Q = PA \cap RB$, $S = PB \cap RA$ and $D = QS \cap \ell$. Prove that $(A, B; C, D) = -1$. Conclude that $D$ does not depend on the choice of $R$ and $P$.
:::

::: exercise exr:pmap-three-fixed {level=2}
Let $A$ be an invertible $2 \times 2$ matrix such that $[A]$ fixes three distinct points of $\mathbf{P}^1(F)$. Prove, with eigenvectors, that $A$ is a multiple of $I$. Then find all projective maps of the real line that fix $0$ and $\infty$, and all that fix $\infty$ and no other point.
:::

::: exercise exr:pmap-affine-types {level=2}
Find a projective transformation that maps the circle $x^2 + y^2 = z^2$ to the conic $x^2 - y^2 = z^2$, and one that maps it to $xz = y^2$. In the chart $z = 1$ the images are a hyperbola and a parabola. In each case, which line goes to the line at infinity, and in how many points does it meet the circle?
:::

::: exercise exr:pmap-pappus {level=2}
Let $A$, $C$, $E$ be points of the line $x = 0$ and $B$, $D$, $F$ points of the line $z = 0$ in $\mathbf{P}^2(\mathbb{R})$, all different from $[0 : 1 : 0]$. Find points $A_\varepsilon, \dots, F_\varepsilon$ of the conic $xz = \varepsilon y^2$ that tend to $A, \dots, F$ as $\varepsilon \to 0$. Use @thm:pmap-pascal and the cross product to get @thm:rpp-pappus for these points, when the six points and the lines of the hexagon are distinct.
:::

::: exercise exr:pmap-conjugation {level=2}
Prove that the collineation $[x : y : z] \mapsto [\bar{x} : \bar{y} : \bar{z}]$ of $\mathbf{P}^2(\mathbb{C})$ is not a projective transformation. Use the standard frame.
:::

::: exercise exr:pmap-pgl-count {level=3}
Count the ordered frames of $\mathbf{P}^2(\mathbb{F}_q)$: choose the four points one at a time. Then count $\mathrm{GL}_3(\mathbb{F}_q)$ by choosing the columns one at a time, and divide by the kernel of @prop:pmap-pgl-kernel. Check that both counts give $q^3(q^3 - 1)(q^2 - 1)$.
:::

::: exercise exr:pmap-perspectivity-fixed {level=3}
Let $\ell \ne m$ be lines of $\mathbf{P}^2(F)$ that meet at $X_0$, and let $\varphi \colon \ell \to m$ be a projective map with $\varphi(X_0) = X_0$. Prove that $\varphi$ is a perspectivity.
:::

::: exercise exr:pmap-five-points {level=3}
Let $\operatorname{char} F \ne 2$. Prove that five points of $\mathbf{P}^2(F)$, no three on a line, lie on exactly one projective conic. Use @thm:pmap-steiner with two of the points as $P$ and $Q$, and the dual of @exr:pmap-perspectivity-fixed.
:::

::: exercise exr:pmap-polar-ruler {level=3}
Let $P$ be a point off a conic $C$. Draw two lines through $P$ that meet $C$ at $A$, $B$ and at $C'$, $D'$. Prove that the points $AC' \cap BD'$ and $AD' \cap BC'$ lie on the polar of $P$. First show that the polar meets the line $AB$ at the harmonic conjugate of $P$ with respect to $A$ and $B$. This gives the polar with a ruler and no compass.
:::

::: exercise exr:pmap-rectify {level=3 compute=true}
A photograph shows a rectangular sheet with corners $(0, 0)$, $(2, 0)$, $(2, 1)$, $(0, 1)$. In the photograph the corners are at $(0, 0)$, $(4, 0)$, $(3, 2)$, $(1, 2)$. Use @alg:pmap-four-points over $\mathbb{R}$ to find the projective map $H$ from the sheet to the photograph, and its inverse. Where in the photograph is the centre of the sheet? Check that it is the meet of the diagonals. Find the image of the line at infinity, the horizon of the photograph.
:::

::: exercise exr:pmap-pascal-hexagram {level=4 source=pascal1640}
Six distinct points of a conic, taken in all orders, give $6!$ hexagons. Two orders give the same hexagon when they differ by a rotation or a reversal. Show that there are $60$ hexagons, and so $60$ Pascal lines. Take six points of a real ellipse and compute the $60$ lines by program. Find the points that lie on three or more of the lines, and count them.
:::

::: exercise exr:pmap-von-staudt {level=4 source=staudt1847}
Von Staudt defined a projectivity of the real line as a bijection that maps harmonic quadruples to harmonic quadruples. Let $f$ be such a bijection of $\mathbf{P}^1(\mathbb{R})$ with $f(\infty) = \infty$, $f(0) = 0$ and $f(1) = 1$. Use @ex:pmap-midpoint to show that $f$ maps midpoints to midpoints, and deduce $f(x + y) = f(x) + f(y)$. Use the harmonic quadruple $(x, -x; 1, x^2)$ for $x > 0$ to show $f(x^2) = f(x)^2$. Conclude that $f$ keeps the order of $\mathbb{R}$, and so $f$ is the identity.
:::

::: exercise exr:pmap-poncelet-reciprocal {level=4 source=poncelet1822}
Poncelet turned theorems about a circle into theorems about conics with the polars of a fixed circle. Take the unit circle as the fixed circle, and let $K$ be the circle $(x - c)^2 + y^2 = r^2$ with $r > 0$. Prove that the polars of the points of $K$ are the tangent lines of a conic. Prove that this conic is an ellipse, a parabola or a hyperbola in the chart $z = 1$ when $|c| < r$, $|c| = r$ or $|c| > r$.
:::

## Talk about it

- A projective map can send a circle to a hyperbola. Which properties of a figure in a photograph can you trust, and which can you not?
- Pascal's theorem has a proof of a few lines with coordinates, and Pascal had none of them. What does a proof by coordinates tell you, and what does it hide?
