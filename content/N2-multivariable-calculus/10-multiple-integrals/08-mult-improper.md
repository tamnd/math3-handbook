---
title: Improper integrals and the integral of Lebesgue
---

The integral of this chapter needs a bounded function on a bounded set. As in N1 (@def:improper-integral), we can go further with limits. We do this only for functions that are not negative, where it is safe, and only briefly.

## Improper integrals

Let $f \ge 0$ be continuous on $\mathbb{R}^2$. The integrals of $f$ over the squares $Q_a = [-a, a]^2$ grow with $a$. If they stay bounded, they have a limit as $a \to \infty$, and we define
$$ \iint_{\mathbb{R}^2} f \, dA = \lim_{a \to \infty} \iint_{Q_a} f \, dA . $$
Discs give the same limit. The disc $D_a$ of radius $a$ about the origin lies in $Q_a$, and $Q_a$ lies in $D_{a\sqrt2}$. Since $f \ge 0$,
$$ \iint_{D_a} f \, dA \le \iint_{Q_a} f \, dA \le \iint_{D_{a\sqrt2}} f \, dA , $$
so the integrals over the discs and over the squares have the same limit, or both tend to infinity. The same argument works for any two increasing families of regions that fill the plane, each inside a member of the other family.

::: example ex:mult-gaussian (The Gaussian over the plane)
Let $f(x, y) = e^{-x^2 - y^2} = e^{-x^2} e^{-y^2}$. On the square $Q_a$, @ex:mult-product gives
$$ \iint_{Q_a} e^{-x^2 - y^2} \, dA = \Big( \int_{-a}^a e^{-x^2} \, dx \Big)^2 \to \big( \sqrt{\pi} \big)^2 = \pi , $$
by the Gaussian integral of N1 (@thm:gaussian-integral). So $\iint_{\mathbb{R}^2} e^{-x^2 - y^2} \, dA = \pi$. Chapter 11 computes the same integral over the discs $D_a$ in polar coordinates, where it is easy, and so gives a second proof that $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$.
:::

The same limits handle a function that is unbounded near one point. For example, for $f(x, y) = (x^2 + y^2)^{-p/2}$ on the unit disc without the origin we cut out a small disc $D_\varepsilon$ and let $\varepsilon \to 0$. Chapter 11 shows that the limit is finite exactly when $p < 2$.

::: pitfall pit:mult-improper-sign
For functions of both signs, the limit can depend on the regions that we use, and the iterated integrals can differ, as @pit:mult-fubini-unbounded showed. The safe case is a function whose absolute value has a finite improper integral. In that case the improper integral of the function itself does not depend on the regions, and the iterated integrals agree. In @pit:mult-fubini-unbounded the absolute value has an infinite integral near the origin.
:::

## What the integral of Lebesgue changes

The integral of this chapter is the integral of Riemann in several variables. It is enough for continuous functions on regions with a thin edge, and for this volume. But it has limits that matter in analysis and in probability, and the integral of Lebesgue removes them. The volume N6 Measure builds it. Here is what changes.

::: remark rem:mult-lebesgue (The integral of Lebesgue)
Lebesgue measures sets with countably many boxes instead of finitely many. Each set of measure zero (@rem:mult-measure-zero) is negligible, so the function that is 1 on the rational points of the square has the integral 0. More sets have a volume, and more functions are integrable. The function above is an example: it is bounded, but it is not continuous at any point of the square, so by the criterion of @rem:mult-measure-zero it has no integral in the sense of Riemann. Limits behave well: if $f_k \to f$ at each point and $|f_k| \le g$ with $\int g$ finite, then $\int f_k \to \int f$. Unbounded functions and unbounded sets need no separate limits. Fubini's theorem holds for each integrable function on $\mathbb{R}^{m+k}$, and Tonelli's theorem allows any order for functions that are not negative. Mathlib uses this integral. There, Fubini's theorem is `MeasureTheory.integral_prod`, and the change of order is `MeasureTheory.integral_integral_swap`. For continuous functions on boxes, both integrals give the same number, so every computation of this chapter stays valid.
:::

::: check chk:mult-improper
1. Use $\iint_{\mathbb{R}^2} e^{-x^2 - y^2} \, dA = \pi$ to find $\iint_{\mathbb{R}^2} e^{-(x^2 + 4y^2)} \, dA$.
2. Show that $\iint_{[1,\infty)^2} \frac{dA}{x^2 y^2}$ is finite and find its value.
:::
