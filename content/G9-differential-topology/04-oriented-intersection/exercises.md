---
title: Exercises
---

::: exercise exr:oint-sine {level=1}
Let $X$ be the graph of $y = \sin x$ in the plane, directed to the right, and let $Z$ be the $x$-axis, directed to the right.

1. Find the sign of each crossing of $X$ with $Z$ by @eq:oint-sign.
2. Take the part of $X$ over $[-10, 10]$. What is the sum of the signs? Why does it not have to be $0$, and why can the sum over such a part only be $-1$, $0$ or $1$?
:::

::: exercise exr:oint-double {level=1}
Let $V(x, y) = (x^2 - y^2, 2xy)$.

1. Find the index of the zero $\mathbf{0}$ from the angle of $V$ on the unit circle.
2. Find the zeros of $(x^2 - y^2 - \varepsilon, 2xy)$ for $\varepsilon > 0$ and for $\varepsilon < 0$ and their indices from the determinant. Compare with part 1.
:::

::: exercise exr:oint-gradients {level=1}
1. Find the index at $\mathbf{0}$ of the gradient of $xy$ and of the gradient of $x^3 - 3xy^2$.
2. Let $f$ be the real part of $z^n$ for $n \geq 2$. Show that its gradient is $n \bar{z}^{n-1}$, and find the index.
3. How many valleys go down from the point $\mathbf{0}$ of the graph of $f$? Express the index by this number.
:::

::: exercise exr:oint-square-plus-one {level=1}
Let $f(z) = z^2 + 1$ and $f(\infty) = \infty$, a map of the sphere $\mathbb{C} \cup \{\infty\}$ to itself.

1. Show that $f$ is smooth near $\infty$, and find its degree from the preimages of $0$.
2. What is the degree of $z \mapsto \bar{z}^2 + 1$?
3. Find the fixed points of $f$ and check @eq:oint-lefschetz.
:::

::: exercise exr:oint-lean-index {level=1 lean=true}
The index of the field $z^k$ at $0$ is $\frac{1}{2\pi i} \oint \frac{(z^k)'}{z^k} \, dz$ over a circle around $0$. Prove in Lean that this number is $k$ for each integer $k$. For $k < 0$ the field $z^k$ is $\bar{z}^{|k|}$ times a positive function.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral
import Mathlib.Analysis.Calculus.Deriv.ZPow

open Complex Real

example (k : ℤ) (R : ℝ) (hR : 0 < R) :
    (2 * π * I)⁻¹ * ∮ z in C(0, R), deriv (fun w : ℂ => w ^ k) z / z ^ k = k := by
  sorry
```
:::

::: exercise exr:oint-circle-self {level=2}
Let $N$ be a connected oriented surface without boundary, and $C \subset N$ a submanifold that is a circle, with an orientation.

1. Show $C \cdot C = 0$ without @prop:oint-symmetry: find a curve homotopic to $C$ that does not meet $C$.
2. Show that $N \setminus C$ is connected exactly if there is a loop $f$ in $N$ with $I(f, C) = 1$.
:::

::: exercise exr:oint-symmetry-linear {level=2}
Let $V$ be an oriented vector space, and let $A, B \subseteq V$ be oriented subspaces with $A + B = V$, of the codimensions $\alpha$ and $\beta$. Orient $A \cap B$ as the preimage of $B$ under the inclusion $A \to V$.

1. Show $A \cap B = (-1)^{\alpha\beta} \, B \cap A$ as oriented spaces.
2. Which part of @prop:oint-symmetry is the case $\alpha + \beta = \dim V$?
3. Let $A$ be the plane $z = 0$ with the basis $(\mathbf{e}_1, \mathbf{e}_2)$ and $B$ the plane $x = 0$ with the basis $(\mathbf{e}_2, \mathbf{e}_3)$ in $\mathbb{R}^3$. Find the direction of $A \cap B$ and that of $B \cap A$.
:::

::: exercise exr:oint-outward-ball {level=2}
Let $D \subset \mathbb{R}^m$ be the closed unit ball, $m \geq 1$, and let $V \colon D \to \mathbb{R}^m$ be continuous.

1. Let $V(\mathbf{x}) \cdot \mathbf{x} > 0$ on $\partial D$. Show with the degree of $V/|V|$ on $\partial D$ that $V$ has a zero.
2. Show that it is enough that $V(\mathbf{x})$ is not of the form $-c\mathbf{x}$ with $c \geq 0$ on $\partial D$.
3. Deduce the theorem of Brouwer: each continuous $f \colon D \to D$ has a fixed point.
4. In part 1 let $V$ have finitely many zeros. What is the sum of their indices?
:::

::: exercise exr:oint-hairy-sphere {level=2}
1. Show with @thm:oint-poincare-hopf that each continuous vector field on $S^{2n}$ has a zero, for $n \geq 1$.
2. Find a field on $S^2$ with exactly one zero, and its index.
3. Is there a field on $S^2$ whose zeros all have the index $-1$? One whose zeros all have the index $1$, and there are three of them?
:::

::: exercise exr:oint-product-field {level=2}
1. Write down a field without zeros on $S^1 \times S^2$.
2. Let $M$ and $N$ be closed manifolds. Use the field $(V(x), W(y))$ on $M \times N$ to show $\chi(M \times N) = \chi(M)\chi(N)$ from @thm:oint-poincare-hopf.
3. Let $M$ and $N$ be connected and let $M \times N$ have a field without zeros. Does $M$ or $N$ have one?
:::

::: exercise exr:oint-link-direction {level=2}
Let $K$ and $L$ be disjoint closed oriented curves in $\mathbb{R}^3$.

1. How does $\operatorname{lk}(K, L)$ change if one curve changes its direction, and if both do?
2. Let $\rho$ be a reflection of $\mathbb{R}^3$. Show that $\operatorname{lk}(\rho(K), \rho(L)) = - \operatorname{lk}(K, L)$.
3. A continuous motion of $\mathbb{R}^3$ is a family of homeomorphisms that starts at the identity. Suppose that such a motion takes $K$ to its mirror image $\rho(K)$ and $L$ to $\rho(L)$, with the directions. What is $\operatorname{lk}(K, L)$?
:::

::: exercise exr:oint-surface-sphere {level=2}
Let $\Sigma$ be a closed connected oriented surface.

1. Show that a map $f \colon \Sigma \to S^2$ is homotopic to a constant map exactly if $\int_\Sigma f^* \sigma = 0$ for the area form $\sigma$ of $S^2$.
2. Let $\Sigma \subset \mathbb{R}^3$, and let $n \colon \Sigma \to S^2$ be the unit normal vector with $\mathbb{R}n(x) \oplus T_x\Sigma = \mathbb{R}^3$. Let $\pm \mathbf{v}$ be regular values of $n$. Show that $V(x) = \mathbf{v} - (\mathbf{v} \cdot n(x)) \, n(x)$ is a field on $\Sigma$ with nondegenerate zeros, and that $\deg n = \chi(\Sigma)/2$.
3. For which $\Sigma \subset \mathbb{R}^3$ is $n$ homotopic to a constant map?
:::

::: exercise exr:oint-gauss-random {level=2 compute=true}
Take random closed curves $x(t) = \sum_{f=1}^3 (\mathbf{a}_f \cos ft + \mathbf{b}_f \sin ft)$ in $\mathbb{R}^3$ whose coefficients are normally distributed with the standard deviation $1/f$.

1. For $50$ pairs of curves with a distance of at least $0.15$, compare the integral of Gauss by the trapezoidal rule with the number of @alg:oint-linking for polygons on the curves. Which linking numbers occur? How large is the error of the integral for $400$ points on each curve?
2. What goes wrong for two curves that come close to each other? What does the polygon need, so that its linking number is that of the curve?
:::

::: exercise exr:oint-torus-fixed {level=3}
Let $A$ be an integer $n \times n$ matrix with $\det(1 - A) \neq 0$, and $f_A$ the map of $T^n = \mathbb{R}^n/\mathbb{Z}^n$ with this matrix. By @thm:lef-torus it has $|\det(1 - A)|$ fixed points. Let $f \colon T^n \to T^n$ be continuous and homotopic to $f_A$.

1. Show that $f$ is given by a map $F(x) = Ax + g(x)$ of $\mathbb{R}^n$, where $g$ is continuous and has the periods $\mathbb{Z}^n$.
2. Show that $F(x) = x + c$ has a solution for each $c \in \mathbb{Z}^n$.
3. Deduce that $f$ has at least $|\det(1 - A)|$ fixed points.
4. Let $f$ be smooth with nondegenerate fixed points. What is the sum of their signs?
:::

::: exercise exr:oint-odd-euler {level=3}
Let $M$ be a closed manifold of dimension $m$.

1. Compare the indices of $V$ and $-V$, and prove $\chi(M) = 0$ for odd $m$ without homology with coefficients modulo $2$. Is an orientation needed?
2. Let $M$ be connected and oriented. Show that $\Delta \cdot \Delta = \chi(M)$ in $M \times M$, and give a second proof for odd $m$.
3. Let $\phi_t$ be a continuous flow on a closed manifold $M$ with $\chi(M) \neq 0$. Show that all $\phi_t$ together have a common fixed point.
:::

::: exercise exr:oint-hopf-map {level=3}
Let $S^3 = \{(z, w) \in \mathbb{C}^2 : |z|^2 + |w|^2 = 1\}$, and let $p \colon S^3 \to S^2 = \mathbb{C} \cup \{\infty\}$, $p(z, w) = z/w$, be the Hopf map. For two disjoint oriented curves in $S^3$ take a point outside both, and let the linking number be that of their images under the stereographic projection from this point, which preserves the orientation. Use without proof that the point does not matter.

1. Show that $p^{-1}(0)$ and $p^{-1}(\infty)$ have the linking number $\pm 1$. Show that any two different fibres of $p$ have the same linking number $h = \pm 1$, with the preimage orientations.
2. Let $q \colon S^2 \to S^2$ be smooth of degree $d$, and let $a \neq b$ be regular values of $q$. Show that $(q \circ p)^{-1}(a)$ and $(q \circ p)^{-1}(b)$ have the linking number $d^2 h$.
:::

::: exercise exr:oint-cp2-maps {level=3}
1. Let $d \geq 2$ and $f([x, y, z]) = [x^d, y^d, z^d]$ on $\mathbb{C}P^2$. Find all fixed points, show that they are nondegenerate with the sign $+1$, and count them.
2. Let $f \colon \mathbb{C}P^2 \to \mathbb{C}P^2$ be continuous. By G5, $f$ acts on $H^2$ as an integer $d$ and on $H^4$ as $d^2$. Show that $f$ has a fixed point (compare @prop:lef-even-projective), and that a smooth $f$ with nondegenerate fixed points and $d \neq 0, -1$ has at least three.
3. Show that $\mathbb{C}P^2$ has no map to itself of degree $-1$.
:::

::: exercise exr:oint-calugareanu {level=4 source=fuller1971}
A ribbon is a smooth closed curve $x(s)$ in $\mathbb{R}^3$ without double points, with arc length $s \in \mathbb{R}/\ell\mathbb{Z}$, and a smooth field $u(s)$ of unit vectors with $u \perp T = x'$. For small $\varepsilon > 0$ the curve $K$ and its second edge $K_\varepsilon$, $x + \varepsilon u$, are disjoint. Let $\operatorname{Lk} = \operatorname{lk}(K, K_\varepsilon)$, and
$$ \operatorname{Tw} = \frac{1}{2\pi} \oint \det(T, u, u') \, ds , \qquad \operatorname{Wr} = \frac{1}{4\pi} \oint \oint \frac{\det \bigl( x(s) - x(t), \, x'(s), \, x'(t) \bigr)}{|x(s) - x(t)|^3} \, ds \, dt . $$
These are the linking number, the *twist* and the *writhe*. Prove the formula of Călugăreanu
$$ \operatorname{Lk} = \operatorname{Wr} + \operatorname{Tw} . $$ {#eq:oint-calugareanu}

1. Let $A$ be the set of the pairs $(s, t)$ with $s \leq t \leq s + \ell$, where $(s, t)$ and $(s + \ell, t + \ell)$ are identified. Show that $e(s, t) = (x(t) - x(s))/|x(t) - x(s)|$ extends to a smooth map $A \to S^2$, with $e(s, s) = T(s)$ and $e(s, s + \ell) = -T(s)$. Deduce that $4\pi \operatorname{Wr} = \int_A e^*\sigma$ is finite.
2. For $c(s, \varphi) = \cos\varphi \, u(s) + \sin\varphi \, T(s)$, $|\varphi| \leq \pi/2$, show that $\int c^* \sigma = 4\pi \operatorname{Tw}$.
3. Let $\lambda_\varepsilon$ be the map of @eq:oint-linking for $K$ and $K_\varepsilon$, and $h > 0$ small. Study $\int \lambda_\varepsilon^*\sigma$ over the part $|t - s| \geq h$ and over the strip $|t - s| \leq h$, let first $\varepsilon \to 0$ and then $h \to 0$, and prove @eq:oint-calugareanu.
4. Compute $\operatorname{Wr}$ for a curve in a plane. Which of the three numbers depend only on the curve $x$, and which are integers?
:::

## Talk about it

- Hold a belt, make one full twist in it and close the buckle. Now put the closed belt on a table so that it lies flat, with a loop. Where did the twist go? Use the words of @exr:oint-calugareanu.
- A map of the wind on the earth shows some points without wind. A friend counts three calm points and says that each of them is the centre of a storm with circles around it. Is this possible? Which other kind of calm point must there be?
- Two people count the crossings of two closed curves in the same diagram and get different signs for every crossing. What can be different in their conventions? Which statements of this chapter stay true for both?

*Project.* Write a program that reads a drawing of a plane field, a grid of arrows. From the turns of the arrows on the boundaries of the small squares it finds the squares with an index different from $0$. Test it on @ex:oint-powers with a small error added to each arrow. When does a coarse grid give a wrong index, although the sum over all squares is still right?
