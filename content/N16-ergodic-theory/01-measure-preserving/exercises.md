---
title: Exercises
---

::: exercise exr:mps-square {level=1}
Does $Tx = x^2$ keep Lebesgue measure on $[0, 1]$? Find two probabilities on $[0, 1]$ that it keeps.
:::

::: exercise exr:mps-tent {level=1}
Prove that the tent map $x \mapsto 1 - \lvert 1 - 2x \rvert$ on $[0, 1]$ keeps $m$.
:::

::: exercise exr:mps-words {level=1}
Compute the measures of all cylinders of length $2$ of the Markov shift of @ex:mps-markov. Why do $01$ and $10$ have the same measure?
:::

::: exercise exr:mps-kernel {level=1}
How many points of $\mathbb{T}^2$ go to $0$ under the toral map of the matrix with the rows $(3, 1)$ and $(1, 1)$? Find them.
:::

::: exercise exr:mps-increase {level=2}
Let $T$ keep the probability $\mu$, and let $f : X \to \mathbb{R}$ be measurable with $f \circ T \ge f$ almost everywhere. Prove that $f \circ T = f$ almost everywhere. The function $f$ need not be integrable.
:::

::: exercise exr:mps-factor-ergodic {level=2}
Prove that a factor of an ergodic system is ergodic. Is an extension of an ergodic system ergodic?
:::

::: exercise exr:mps-square-not-ergodic {level=2}
Find an ergodic system $(X, \mathcal{B}, \mu, T)$ such that $T^2$ is not ergodic.
:::

::: exercise exr:mps-boole {level=2}
Let $Tx = x - \frac1x$ for real $x \ne 0$, and $T0 = 0$. Show that each $y$ has two preimages $x, x' \neq 0$ with $x + x' = y$. Conclude that $T$ keeps Lebesgue measure on $\mathbb{R}$.
:::

::: exercise exr:mps-translation {level=2}
Prove that the translation of $\mathbb{T}^2$ by $(\alpha_1, \alpha_2)$ is ergodic exactly if $1, \alpha_1, \alpha_2$ are linearly independent over $\mathbb{Q}$.
:::

::: exercise exr:mps-det-preimages {level=3}
Let $A$ be a $d \times d$ matrix of integers with $\det A \ne 0$. Prove that its toral map takes each value exactly $\lvert \det A \rvert$ times.
:::

::: exercise exr:mps-interval-exchange {level=3}
Cut $[0, 1)$ into three intervals with the lengths $a, b, c > 0$, in this order from the left, and put them back in another order by translations. Show that this map keeps $m$. Find an order that is not the old one and for which the map is not ergodic, even if $a, b, c$ are linearly independent over $\mathbb{Q}$.
:::

::: exercise exr:mps-extension-ergodic {level=3}
Prove that the natural extension of a standard system is ergodic exactly if the system is.
:::

::: exercise exr:mps-baker {level=3}
Prove @prop:mps-baker.
:::

::: exercise exr:mps-piecewise-linear {level=3}
Let $0 = t_0 < t_1 < \dots < t_n = 1$ and $I_i = (t_{i-1}, t_i)$. On each $I_i$ let $T$ be affine with the slope $s_i \ne 0$, and let $T$ send $I_i$ onto a union of some of these intervals, up to finitely many points. Prove that $T$ keeps a probability with a density that is constant on each $I_i$.
:::

::: exercise exr:mps-boole-ergodic {level=4 source=adlerweiss1973}
Let $T$ be Boole's map of @exr:mps-boole. Prove that a Borel set $A \subseteq \mathbb{R}$ with $T^{-1}A = A$ satisfies $m(A) = 0$ or $m(\mathbb{R} \setminus A) = 0$. Hint: for $z = x + iy$ with $y > 0$ let $\omega_z$ be the probability on $\mathbb{R}$ with the density $\frac1\pi \cdot \frac{y}{(x - t)^2 + y^2}$. Show that $T_*\omega_z = \omega_{Tz}$ with $Tz = z - \frac1z$.
:::

::: exercise exr:mps-ulam-converges {level=4 source=li1976}
Let $0 = t_0 < \dots < t_r = 1$, and let $T$ be a map of $[0, 1]$ that is $C^2$ on each $[t_{i-1}, t_i]$, after a change of its values at the ends, with $\lvert T' \rvert \ge \lambda > 2$. Suppose that exactly one probability with a density is kept by $T$, and let $\rho$ be its density. Let $\rho_n \ge 0$ be a density that is constant on the $n$ cells of Ulam's method and is fixed by one step of the method. Prove that $\rho_n$ exists and that $\lVert \rho_n - \rho \rVert_1 \to 0$.
:::

::: exercise exr:mps-beta {level=2 compute=true}
Compute the invariant density of $x \mapsto \beta x \bmod 1$ for $\beta = 1.5$, $1.8$ and $\pi$ by Ulam's method with $1024$ cells. Compare it with the histogram of an orbit of $10^6$ points. Which values does the density have near $0$ and near $1$?
:::

::: exercise exr:mps-lean {level=2 lean=true}
Let $T$ keep the measure $\mu$. Prove in Lean with Mathlib that $\mu(T^{-n}A) = \mu(A)$ for each $n$ and each measurable $A$.
:::

## Talk about it

A friend computes orbits of the doubling map in floating point and says that all orbits end at $0$. What does the program show, and what does it not show? Which questions about the map can a computer answer with finitely many bits?
