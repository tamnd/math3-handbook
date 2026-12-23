---
title: Trigonometric integrals
---

An integral over a full period of a rational function of $\cos \theta$ and $\sin \theta$ is a contour integral over the unit circle in disguise. On the circle $z = e^{i\theta}$,
$$ \cos \theta = \frac12 \Big( z + \frac1z \Big) , \qquad \sin \theta = \frac{1}{2i} \Big( z - \frac1z \Big) , \qquad d\theta = \frac{dz}{iz} . $$ {#eq:res-circle-substitution}

::: proposition prop:res-trigonometric (Trigonometric integrals) {lean="none: rests on thm:res-residue-theorem"}
Let $R(x, y)$ be a rational function of two variables with no pole on the circle $x^2 + y^2 = 1$. Let
$$ F(z) = \frac1z R\Big( \frac12 \Big( z + \frac1z \Big), \frac{1}{2i} \Big( z - \frac1z \Big) \Big) . $$
Then
$$ \int_0^{2\pi} R(\cos \theta, \sin \theta) \, d\theta = 2\pi \sum_{|a| < 1} \operatorname{Res}(F, a) , $$ {#eq:res-trigonometric}
where the sum runs over the poles of $F$ in the open unit disc.
:::

::: proof
By @eq:res-circle-substitution and the definition of the contour integral (@def:cint-contour-integral), the left side is $\oint_{C(0, 1)} \frac{1}{i} F(z) \, dz$. The function $F$ is rational, so it has finitely many poles, and none of them lies on the circle by the hypothesis on $R$. By @eq:res-inside the integral is $\frac{1}{i} \cdot 2\pi i$ times the sum of the residues inside.
:::

::: example ex:res-two-plus-cos (The integral of $1/(2 + \cos \theta)$)
Here $F(z) = \frac1z \cdot \frac{1}{2 + \frac12 (z + 1/z)} = \frac{2}{z^2 + 4z + 1}$. The poles are the roots $a = -2 + \sqrt3 \approx -0.268$ and $b = -2 - \sqrt3 \approx -3.732$, and only $a$ lies in the unit disc. By @eq:res-simple-pole, $\operatorname{Res}(F, a) = \frac{2}{2a + 4} = \frac{2}{2\sqrt3} = \frac{1}{\sqrt3}$. So
$$ \int_0^{2\pi} \frac{d\theta}{2 + \cos \theta} = \frac{2\pi}{\sqrt3} \approx 3.6276 . $$
:::

@fig:res-trigonometric shows the two poles and the circle. The product of the roots of $z^2 + 4z + 1$ is $1$, so one root lies inside the circle and the other outside. The same holds for $\frac{1}{a + \cos \theta}$ with any $a > 1$, which @exr:res-trig-a treats.

::: figure fig:res-trigonometric {fig=n5-res-trigonometric width=0.9 panels=2}
(a) The unit circle and the poles of $F(z) = \frac{2}{z^2 + 4z + 1}$: the pole $-2 + \sqrt3 \approx -0.268$ lies inside and contributes its residue $\frac{1}{\sqrt3}$, and the pole $-2 - \sqrt3 \approx -3.732$ lies outside. (b) The integrand $\frac{1}{2 + \cos \theta}$ on $[0, 2\pi]$, between $\frac13$ and $1$. The area under the graph is $\frac{2\pi}{\sqrt3} \approx 3.628$.
:::

A factor $\cos n\theta$ in the integrand would give a pole of order $n + 1$ at $0$ through $\frac12 (z^n + z^{-n})$. It is better to write $\cos n\theta = \operatorname{Re} e^{in\theta}$ and to integrate $z^n$ instead.

::: example ex:res-cos-two-theta (A Fourier coefficient)
We compute $I = \int_0^{2\pi} \frac{\cos 2\theta}{5 - 4\cos \theta} \, d\theta$. The integral $J = \int_0^{2\pi} \frac{e^{2i\theta}}{5 - 4\cos \theta} \, d\theta$ has $I = \operatorname{Re} J$. For $J$ the function is
$$ F(z) = \frac1z \cdot \frac{z^2}{5 - 2(z + 1/z)} = \frac{-z^2}{2z^2 - 5z + 2} = \frac{-z^2}{(2z - 1)(z - 2)} . $$
The pole $\frac12$ lies inside the circle, with the residue $\frac{-1/4}{2 \, (\frac12 - 2)} = \frac{1}{12}$. So $J = \frac{2\pi}{12} = \frac{\pi}{6}$. This number is real, so $I = \frac{\pi}{6}$ and $\int_0^{2\pi} \frac{\sin 2\theta}{5 - 4\cos \theta} \, d\theta = 0$.
:::

The method needs a full period. An even integrand on $[0, \pi]$, such as $\frac{1}{2 + \cos \theta}$, gives half of the integral over $[0, 2\pi]$, by the change of variable $\theta \mapsto 2\pi - \theta$ on $[\pi, 2\pi]$.

::: check chk:res-trigonometric
1. Write $\int_0^{2\pi} \frac{d\theta}{3 + \sin \theta}$ as an integral of a rational function over $C(0, 1)$.
2. Compute it with @prop:res-trigonometric.
3. Compute $\int_0^{\pi} \frac{d\theta}{2 + \cos \theta}$.
:::
