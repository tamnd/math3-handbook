---
title: What makes the Hilbert transform special
---

$H$ commutes with translations and with dilations $f \mapsto f(r \, \cdot)$, $r > 0$, and it anticommutes with the reflection $f \mapsto f(- \, \cdot)$. These three facts determine $H$ up to a constant factor.

::: proposition prop:hht-characterization (Characterization by symmetries) {lean="none: Mathlib has no Hilbert transform"}
Let $T$ be a bounded linear operator on the complex space $L^2(\mathbb{R})$ that commutes with all translations and with all dilations by $r > 0$.

1. There are $a, b \in \mathbb{C}$ with $T = aI + bH$.
2. If $T(f(- \, \cdot)) = -(Tf)(- \, \cdot)$ for all $f$, then $T = bH$.
:::

The proof is @exr:hht-characterization. A bounded operator that commutes with translations is a multiplication of $\hat f$ by a bounded function $m$. Dilations force $m(r \xi) = m(\xi)$ for $r > 0$. So $m$ is constant on each half-line, and only two constants are free.

::: example ex:hht-half-line (The projection to positive frequencies)
The operator $P$ with the symbol $1_{(0, \infty)}$ commutes with translations and dilations. So it has the form $aI + bH$. The values of the symbol on the two half-lines give $a - ib = 1$ and $a + ib = 0$. So $a = \frac12$, $b = \frac i2$, and $P = \frac12 (I + iH)$. Hence $P$ is bounded on $L^p(\mathbb{R})$ for $1 < p < \infty$. It is unbounded in the norm of $L^1$, because $H$ is.
:::

In $\mathbb{R}^n$ with $n \ge 2$ the orthogonal maps take the place of the reflection. Take $n$ bounded operators on $L^2(\mathbb{R}^n)$ that commute with translations and dilations, and that behave under orthogonal maps like the coordinates of a vector. They are a multiple of the family of Riesz transforms. Chapter 4 studies them.

::: check chk:hht-characterization
1. Which operators commute with translations, with dilations by $r > 0$ and with the reflection?
2. The translation $f \mapsto f(\cdot - 1)$ commutes with all translations. Which hypothesis of @prop:hht-characterization fails?
:::
