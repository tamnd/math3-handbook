---
title: Multiplication turns and stretches
---

In Chapter 6 we multiplied $a + bi$ and $c + di$ with the rule $i^2 = -1$. The result $(ac - bd) + (ad + bc)i$ has no clear picture. In polar form the product becomes simple.

::: theorem thm:polar-product (The product in polar form)
Let $z = r(\cos\alpha + i\sin\alpha)$ and $w = s(\cos\beta + i\sin\beta)$. Then
$$ zw = rs\big(\cos(\alpha + \beta) + i\sin(\alpha + \beta)\big). $$ {#eq:polar-product}
:::

The plan of the proof: multiply out, and find the two addition formulas @eq:polar-addition in the real part and in the imaginary part.

::: proof
By the rule for products,
$$ zw = rs\big[(\cos\alpha\cos\beta - \sin\alpha\sin\beta) + i(\sin\alpha\cos\beta + \cos\alpha\sin\beta)\big]. $$
By @eq:polar-addition, the real part in the brackets is $\cos(\alpha + \beta)$, and the imaginary part is $\sin(\alpha + \beta)$.
:::

::: lean thm:polar-product
:::

So to multiply two complex numbers, multiply the moduli and add the arguments. Since $rs > 0$, @eq:polar-product is a polar form of $zw$, and we read off two facts.

::: corollary cor:polar-mod-arg (Modulus and argument of a product)
For complex numbers $z \ne 0$ and $w \ne 0$:

1. $|zw| = |z|\,|w|$;
2. if $\alpha$ is an argument of $z$ and $\beta$ is an argument of $w$, then $\alpha + \beta$ is an argument of $zw$.
:::

::: lean cor:polar-mod-arg
:::

The first fact holds for $z = 0$ or $w = 0$ too, since both sides are then $0$.

## The picture

Fix $w = s(\cos\beta + i\sin\beta)$ and multiply each complex number $z$ by $w$. The modulus of $z$ is multiplied by $s$, and the argument grows by $\beta$. So multiplication by $w$ turns the plane about $0$ through the angle $\beta$, and it stretches each distance from $0$ by the factor $s = |w|$ (@fig:polar-product).

::: figure fig:polar-product {fig=s23-polar-product width=0.95}
Multiplication by $w = 1 + \sqrt{3}\,i$, with $|w| = 2$ and $\arg w = \pi/3$, applied to $z = 1 + i$. (a) The two numbers. (b) Turn $z$ about $0$ through $\pi/3$. (c) Stretch the result by $2$. The end point is $zw = (1 - \sqrt{3}) + (1 + \sqrt{3})i$.
:::

::: example ex:polar-product
Let $z = 1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$ and $w = 1 + \sqrt{3}\,i = 2\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$. By @thm:polar-product,
$$ zw = 2\sqrt{2}\left(\cos\frac{7\pi}{12} + i\sin\frac{7\pi}{12}\right). $$
Multiplied out, $zw = 1 + \sqrt{3}\,i + i - \sqrt{3} = (1 - \sqrt{3}) + (1 + \sqrt{3})i$. Compare the real parts: $2\sqrt{2}\cos\frac{7\pi}{12} = 1 - \sqrt{3}$. So we found the exact value $\cos 105^\circ = \frac{1 - \sqrt{3}}{2\sqrt{2}} = \frac{\sqrt{2} - \sqrt{6}}{4}$.
:::

The number $i = \cos\frac{\pi}{2} + i\sin\frac{\pi}{2}$ has modulus $1$. So multiplication by $i$ is a quarter turn about $0$, with no stretch (@fig:polar-times-i). In components, $i(a + bi) = -b + ai$. This is the turn of $(a, b)$ to $(-b, a)$ from @sec:angle in Chapter 3. In the same way, multiplication by $-1$ is a half turn, and multiplication by $-i$ is a quarter turn clockwise.

::: figure fig:polar-times-i {fig=s23-polar-times-i width=0.5}
Multiplication by $i$ is a quarter turn: $z = 3 + i$, $iz = -1 + 3i$, $i^2 z = -3 - i$ and $i^3 z = 1 - 3i$. Four quarter turns give $i^4 z = z$.
:::

A multiplication by a positive real number $s$ only stretches, since $\arg s = 0$. A multiplication by a number with modulus $1$ only turns.

::: remark rem:polar-similar
Multiplication by $z$ sends $0$ to $0$, $1$ to $z$ and $w$ to $zw$. Since it turns and stretches the whole plane, the triangle with the corners $0$, $1$, $w$ and the triangle with the corners $0$, $z$, $zw$ are similar (@fig:polar-similar-triangles). This gives a construction of the product with ruler and compass: on the side from $0$ to $z$, draw a triangle similar to the triangle $0$, $1$, $w$.
:::

::: figure fig:polar-similar-triangles {fig=s23-polar-similar-triangles width=0.45}
The triangle $0$, $1$, $w$ for $w = 1 + i$, and its image $0$, $z$, $zw$ under the multiplication by $z = 2 + i$. Each side is turned through $\theta = \arg z$ and stretched by $|z| = \sqrt{5}$.
:::

## Quotients

Division is multiplication by an inverse, so it divides the moduli and subtracts the arguments.

::: proposition prop:polar-quotient (The quotient in polar form)
Let $z = r(\cos\alpha + i\sin\alpha)$ and $w = s(\cos\beta + i\sin\beta)$. Then
$$ \frac{1}{w} = \frac{1}{s}\big(\cos(-\beta) + i\sin(-\beta)\big) \quad\text{and}\quad \frac{z}{w} = \frac{r}{s}\big(\cos(\alpha - \beta) + i\sin(\alpha - \beta)\big). $$
:::

::: proof
By @thm:polar-product, $w$ times the first right side is $s \cdot \frac{1}{s}(\cos 0 + i\sin 0) = 1$. So the first right side is $1/w$. Then $z/w = z \cdot (1/w)$, and @thm:polar-product gives the second formula.
:::

::: lean prop:polar-quotient
:::

For example, $\dfrac{1 + \sqrt{3}\,i}{1 + i} = \dfrac{2}{\sqrt{2}}\left(\cos\left(\dfrac{\pi}{3} - \dfrac{\pi}{4}\right) + i\sin\left(\dfrac{\pi}{3} - \dfrac{\pi}{4}\right)\right) = \sqrt{2}\left(\cos\dfrac{\pi}{12} + i\sin\dfrac{\pi}{12}\right)$.

## The principal argument of a product

@cor:polar-mod-arg says that $\arg z + \arg w$ is an argument of $zw$. It does not say that it is the principal argument.

::: remark rem:polar-arg-product
Let $z = w = -1 + i$. Then $\arg z + \arg w = 3\pi/4 + 3\pi/4 = 3\pi/2$, which is more than $\pi$. The product is $zw = (-1 + i)^2 = -2i$, and $\arg(zw) = -\pi/2$ (@fig:polar-arg-sum). The two angles differ by $2\pi$. The correct rule is
$$ \arg(zw) = \arg z + \arg w + 2\pi k, $$
where the integer $k$ is $-1$, $0$ or $1$, chosen so that the right side lies in $(-\pi, \pi]$. The sum $\arg z + \arg w$ lies between $-2\pi$ and $2\pi$, so one of these three values of $k$ always works.
:::

::: figure fig:polar-arg-sum {fig=s23-polar-arg-sum width=0.45}
For $z = w = -1 + i$ the sum of the principal arguments is $3\pi/2$, and the product $zw = -2i$ has $\arg(zw) = -\pi/2$. The two angles end on the same ray.
:::

In Mathlib, the same fact is stated for angles taken modulo $2\pi$: the argument of a product is the sum of the arguments as an angle, but not as a real number.

::: check chk:polar-product
1. Compute $2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right) \cdot 3\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$.
2. Without multiplying out, find $|(3 + 4i)(5 - 12i)|$.
3. Describe multiplication by $-2$ and by $3i$ as a turn and a stretch.
4. Let $z = w = -i$. Find $\arg z + \arg w$ and $\arg(zw)$.
:::
