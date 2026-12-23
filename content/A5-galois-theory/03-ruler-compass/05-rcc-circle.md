---
title: Squaring the circle
---

A circle of radius 1 has area $\pi$. A square with the same area has side $\sqrt\pi$. So the circle can be squared exactly when $\sqrt\pi$ is constructible.

## Lindemann's theorem

If $\sqrt\pi$ were constructible, then so would be its square $\pi$, by @prop:rcc-field. By @thm:rcc-wantzel, $\pi$ would then be algebraic over $\mathbb{Q}$. In 1882 Ferdinand von Lindemann proved that it is not [@lindemann1882].

::: proposition prop:rcc-squaring (The circle cannot be squared) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
The number $\pi$ is transcendental over $\mathbb{Q}$ (Lindemann, @thm:cns-lindemann). So $\sqrt\pi$ is not constructible, and the circle cannot be squared with ruler and compass.
:::

::: proof
The second sentence follows from the first by the argument above. The first is Lindemann's theorem, which we do not prove; its proof uses analysis.
:::

Wantzel's method reduces the problem to a statement about the number $\pi$, and algebra cannot prove that statement. Lindemann's proof shows more: $e^\alpha$ is transcendental for every algebraic $\alpha \neq 0$. Since $e^{i\pi} = -1$ is algebraic, $i\pi$ is not algebraic, and neither is $\pi$.

## Most numbers are not constructible

It is easier to see that most real numbers are not constructible than to find one. A construction is a finite list of steps, and each step chooses among finitely many lines, circles and meeting points. So there are countably many constructions, and countably many constructible numbers. The real numbers are uncountable. Chapter 11 uses the same count to show that transcendental numbers exist, without naming one. Both counts say nothing about $\pi$, which is why Lindemann's theorem is needed.

::: example ex:rcc-355-113 (A good approximation)
The fraction $\frac{355}{113} = 3.14159292\ldots$ differs from $\pi = 3.14159265\ldots$ by less than $3 \cdot 10^{-7}$. A square of side $\sqrt{355/113}$ is constructible, and its area differs from that of the unit circle by less than one part in ten million. In the sense of @pit:rcc-approximate, this is no squaring of the circle.
:::

::: check chk:rcc-circle
1. Show that if the circle could be squared, then a segment of length $\pi$ could be constructed.
2. Is the number $\pi + \sqrt 2$ constructible? Is $\pi^2$?
3. The constructible numbers are countable. Are the algebraic numbers of degree 2 over $\mathbb{Q}$ countable?
:::
