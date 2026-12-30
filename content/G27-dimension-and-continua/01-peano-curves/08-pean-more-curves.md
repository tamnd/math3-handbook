---
title: How smooth can a space-filling curve be?
---

The Hilbert curve satisfies a Hölder condition with exponent $\tfrac12$ (@prop:pean-hilbert-onto). Peano's curve does too (@exr:pean-peano-holder). No plane curve does better.

::: proposition prop:pean-holder-limit (The exponent one half is the limit) {lean="none: this library has not stated it yet"}
Let $\gamma \colon I \to \mathbb{R}^2$ satisfy $\lvert \gamma(s) - \gamma(t) \rvert \le M \lvert s - t \rvert^{\alpha}$ with $\alpha > \tfrac12$. Then $\gamma(I)$ contains no nonempty open set.
:::

::: proof
Cut $I$ into $m$ intervals of length $1/m$. The image of each lies in a square of side $M m^{-\alpha}$, so $\gamma(I)$ lies in $m$ squares of total area $M^2 m^{1 - 2 \alpha}$. If $\gamma(I)$ contained a square of area $A > 0$, then $A \le M^2 m^{1 - 2\alpha}$ for all $m$. As $1 - 2\alpha < 0$, this fails for large $m$.
:::

The same count proves @lem:pean-thin-image, with $n - 1$ in place of $1$. In $\mathbb{R}^n$ the same count works for each exponent above $1/n$.

A curve can be injective and still large. Osgood built in 1903 a Jordan curve, a homeomorphic image of a circle in the plane, whose outer area is positive [@osgood1903]. Such a curve contains no nonempty open set of the plane, since a small open set inside it would be homeomorphic to an open interval, against @cor:pean-invariance-dimension. So the area of a set does not decide whether it fills space.

Smoothness of another kind is possible: Lebesgue's curve of @ex:pean-lebesgue-curve is differentiable at each point off the Cantor set.

::: check chk:pean-more-curves
1. Is there a Lipschitz map of $I$ onto $I^2$?
2. Does @prop:pean-holder-limit show that the image of a Hölder curve with exponent $\tfrac23$ has area zero?
:::
