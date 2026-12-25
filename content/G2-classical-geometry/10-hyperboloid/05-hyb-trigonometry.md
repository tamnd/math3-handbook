---
title: Trigonometry
---

The law of cosines of @thm:hyb-triangle-inequality starts a full trigonometry. In this section we derive the laws of a hyperbolic triangle, compare them with @sec:sph-trigonometry, and prove that the angle sum is less than $\pi$.

::: definition def:hyb-triangle (Hyperbolic triangle)
A **hyperbolic triangle** consists of three points $A$, $B$, $C$ of $\mathbf{H}^2$ that do not lie on one line, and the three segments between them. Its sides are $a = d(B, C)$, $b = d(C, A)$ and $c = d(A, B)$, and its angles at $A$, $B$, $C$ are $\alpha$, $\beta$, $\gamma$.
:::

::: lean def:hyb-triangle
:::

Each angle lies in $(0, \pi)$, and the triangle inequality is strict. In the proofs we write $x = \cosh a$, $y = \cosh b$ and $z = \cosh c$.

::: theorem thm:hyb-law-cosines (Law of cosines) {lean="none: the proof needs the hyperbolic triangle inequality, which this library has not stated yet"}
In a hyperbolic triangle, $\cosh c = \cosh a \cosh b - \sinh a \sinh b \cos \gamma$.
:::

::: proof
Apply @thm:hyb-triangle-inequality at the vertex $C$.
:::

Put $i a$ and $i b$ in place of $a$ and $b$. Since $\cosh(i a) = \cos a$ and $\sinh(i a) = i \sin a$, the law becomes the spherical law of @thm:sph-law-cosines. The hyperbolic plane behaves like a sphere of imaginary radius. For $\gamma = \pi / 2$ we get the next fact.

::: theorem thm:hyb-pythagoras (Right triangles) {lean="none: the proof needs the hyperbolic law of cosines, which this library has not stated yet"}
If $\gamma = \pi / 2$, then $\cosh c = \cosh a \cosh b$.
:::

::: theorem thm:hyb-law-sines (Law of sines) {lean="none: the proof needs the hyperbolic law of cosines, which this library has not stated yet"}
In a hyperbolic triangle,
$$\frac{\sin \alpha}{\sinh a} = \frac{\sin \beta}{\sinh b} = \frac{\sin \gamma}{\sinh c}.$$
:::

::: proof
By the law of cosines, $\cos \gamma = (x y - z) / (\sinh a \sinh b)$. Then
$$\sin^2 \gamma = \frac{(x^2 - 1)(y^2 - 1) - (x y - z)^2}{\sinh^2 a \sinh^2 b} = \frac{\Delta}{\sinh^2 a \sinh^2 b}, \qquad \Delta = 1 - x^2 - y^2 - z^2 + 2 x y z.$$
So $\sin^2 \gamma / \sinh^2 c = \Delta / (\sinh^2 a \sinh^2 b \sinh^2 c)$, which is symmetric in $a$, $b$, $c$.
:::

::: theorem thm:hyb-dual-law-cosines (Law of cosines for angles) {lean="none: this library has not stated it yet"}
In a hyperbolic triangle, $\cos \gamma = -\cos \alpha \cos \beta + \sin \alpha \sin \beta \cosh c$.
:::

::: proof
The proof of @thm:hyb-law-sines gives $\sin \alpha = \sqrt{\Delta} / (\sinh b \sinh c)$ and $\sin \beta = \sqrt{\Delta} / (\sinh a \sinh c)$. Insert these and the law of cosines for $\cos \alpha$ and $\cos \beta$, and multiply by $\sinh a \sinh b \sinh^2 c$. The claim becomes
$$-(y z - x)(x z - y) + \Delta z = (z^2 - 1)(x y - z),$$
and both sides expand to $x y z^2 - x y + z - z^3$.
:::

This law has no Euclidean analogue. The angles fix the sides, so there are no similar triangles of different sizes (@exr:hyb-aaa).

For the right triangle with the legs $1$ and $1$, $\cosh c = \cosh^2 1$ and $c \approx 1.513$, while the Euclidean value is $\sqrt{2} \approx 1.414$. Small triangles are nearly Euclidean, as on the sphere (@prop:sph-small-triangles), but the third side comes out longer.

::: theorem thm:hyb-angle-sum (Angle sum) {lean="none: the proof is long and is left to a later pass"}
The angles of a hyperbolic triangle satisfy $\alpha + \beta + \gamma < \pi$.
:::

::: proof
Insert the law of cosines and use $\sinh 2a + \sinh 2b = 2 \sinh(a + b) \cosh(a - b)$:
$$\cos \alpha + \cos \beta = \frac{(y z - x) \sinh a + (x z - y) \sinh b}{\sinh a \sinh b \sinh c} = \frac{\sinh(a + b) (\cosh c - \cosh(a - b))}{\sinh a \sinh b \sinh c}.$$
Since $c > |a - b|$, this is positive. So $\cos \alpha > \cos(\pi - \beta)$ and $\alpha + \beta < \pi$. Since $\cosh c > 1$, @thm:hyb-dual-law-cosines gives $\cos \gamma > -\cos \alpha \cos \beta + \sin \alpha \sin \beta = \cos(\pi - \alpha - \beta)$. Both angles lie in $(0, \pi)$, so $\gamma < \pi - \alpha - \beta$.
:::

::: definition def:hyb-defect (Defect)
The **defect of a triangle** in $\mathbf{H}^2$ is the number $\delta = \pi - (\alpha + \beta + \gamma)$.
:::

::: lean def:hyb-defect
:::

The defect is positive. In each Hilbert plane the angle sum is at most $\pi$ (@thm:hax-saccheri-legendre), and in $\mathbf{H}^2$ it never equals $\pi$. On the sphere the angle sum exceeds $\pi$ by the excess (@def:sph-excess), which is the area (@thm:sph-girard). Chapter 11 proves that the defect is the area of a hyperbolic triangle.

::: example ex:hyb-equilateral (Equilateral triangles)
Let $a = b = c = s$, so that all angles equal some $\alpha$. The law of cosines gives
$$\cos \alpha = \frac{\cosh^2 s - \cosh s}{\sinh^2 s} = \frac{\cosh s}{1 + \cosh s}.$$
As $s \to 0$ this tends to $1/2$, so $\alpha \to \pi / 3$. As $s \to \infty$ it tends to $1$, so $\alpha \to 0$ (@fig:hyb-trigonometry).
:::

::: figure fig:hyb-trigonometry {fig=g2-hyb-trigonometry width=0.66}
The angle sum $3 \alpha$ of the equilateral triangle with the side $s$. It decreases from $\pi$ to $0$. The gap to the dashed line $\pi$ is the defect.
:::

::: check chk:hyb-trigonometry
1. A right triangle has the legs $1$ and $1$. Find its hypotenuse.
2. Is there a hyperbolic triangle with three angles of $\pi / 3$?
3. What happens to the defect of the equilateral triangle as $s \to \infty$?
:::
