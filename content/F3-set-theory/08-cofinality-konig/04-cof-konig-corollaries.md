---
title: Consequences of König's theorem
---

A singular cardinal is a union of fewer pieces than its size, each smaller than the whole. König's theorem turns this into an inequality for powers. @fig:cof-konig-pieces shows the pieces of $\aleph_\omega$.

::: figure fig:cof-konig-pieces {fig=f3-cof-konig-pieces width=0.75}
The cardinal $\aleph_\omega$ as the union of the pieces $A_n = \omega_n$ for $n < \omega$. There are $\omega$ pieces, and each piece has size $\aleph_n < \aleph_\omega$. The widths only show the order of the pieces, not their sizes.
:::

::: theorem thm:cof-power-cof (A cardinal is less than its power to its cofinality)
For each infinite cardinal $\kappa$, $\kappa < \kappa^{\operatorname{cf} \kappa}$.
:::

::: proof
Let $\theta = \operatorname{cf} \kappa$, and let $f : \theta \to \kappa$ be cofinal. The ordinal $\kappa$ is a limit, so each $\beta < \kappa$ lies below some $f(\xi)$, and $\kappa = \bigcup_{\xi < \theta} f(\xi)$. Send each $\beta < \kappa$ to the pair $(\xi, \beta)$, where $\xi$ is the least index with $\beta < f(\xi)$. This is an injection of $\kappa$ into the disjoint union of the sets $f(\xi)$. So
$$\kappa \le \sum_{\xi < \theta} |f(\xi)| < \prod_{\xi < \theta} \kappa = \kappa^\theta.$$
The strict inequality is König's theorem, since $|f(\xi)| < \kappa$ for each $\xi$.
:::

::: lean thm:cof-power-cof
:::

For a regular $\kappa$, the theorem says $\kappa < \kappa^\kappa = 2^\kappa$, which is Cantor's theorem. For a singular $\kappa$ it is new: for example $\aleph_\omega < \aleph_\omega^{\aleph_0}$.

::: corollary cor:cof-cof-power (The cofinality of a power)
Let $\kappa$ be an infinite cardinal and let $\lambda \ge 2$. Then $\operatorname{cf} \lambda^\kappa > \kappa$. In particular $\operatorname{cf} 2^\kappa > \kappa$.
:::

::: proof
Let $\mu = \lambda^\kappa$. Then $\mu \ge 2^\kappa > \kappa$, so $\mu$ is infinite. Suppose that $\operatorname{cf} \mu \le \kappa$. Then @thm:cof-power-cof, @prop:crd-power-laws and @thm:crd-hessenberg give
$$\mu < \mu^{\operatorname{cf} \mu} \le \mu^\kappa = (\lambda^\kappa)^\kappa = \lambda^{\kappa \cdot \kappa} = \lambda^\kappa = \mu.$$
This is false, so $\operatorname{cf} \mu > \kappa$.
:::

::: lean cor:cof-cof-power
:::

::: corollary cor:cof-continuum-not-aleph-omega (The continuum is not aleph omega)
$2^{\aleph_0} \ne \aleph_\omega$.
:::

::: proof
By @cor:cof-cof-power, $\operatorname{cf} 2^{\aleph_0} > \aleph_0$. By @prop:cof-aleph-omega, $\operatorname{cf} \aleph_\omega = \aleph_0$.
:::

::: lean cor:cof-continuum-not-aleph-omega
:::

The same proof shows that $2^{\aleph_0}$ is not $\aleph_\alpha$ for any limit $\alpha$ of cofinality $\omega$, such as $\omega \cdot 2$ or $\omega^2$ (@exr:cof-continuum-values). Cantor's theorem rules out $\aleph_0$. Section 8.5 says that ZFC rules out no other aleph.

::: check chk:cof-corollaries
1. Show that $2^{\aleph_1} \ne \aleph_{\omega_1}$.
2. Does König's theorem rule out $2^{\aleph_0} = \aleph_{\omega_1}$?
3. Which result gives $\aleph_\omega < \aleph_\omega^{\aleph_0}$?
:::
