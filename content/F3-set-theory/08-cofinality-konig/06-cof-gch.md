---
title: Powers under the generalized continuum hypothesis
---

Under $\mathsf{GCH}$, each power $\kappa^\lambda$ of infinite cardinals has a value that the cofinality of $\kappa$ decides. We first name the cardinals that powers of smaller cardinals do not reach.

::: definition def:cof-strong-limit (Strong limit cardinal)
An infinite cardinal $\kappa$ is a **strong limit cardinal** if $2^\lambda < \kappa$ for each cardinal $\lambda < \kappa$.
:::

::: lean def:cof-strong-limit
:::

The cardinal $\aleph_0$ is a strong limit, since $2^n$ is finite for each $n$. The beth number $\beth_\omega$ is a strong limit (@def:crd-beth). Each $\lambda < \beth_\omega$ is below some $\beth_n$, and then $2^\lambda \le 2^{\beth_n} = \beth_{n + 1} < \beth_\omega$. A strong limit is a limit cardinal, since $2^\lambda \ge \lambda^+$. Under $\mathsf{GCH}$, $2^\lambda = \lambda^+$, so each limit cardinal is a strong limit.

::: proposition prop:cof-gch-powers (Powers under GCH)
Assume $\mathsf{GCH}$. Let $\kappa$ and $\lambda$ be infinite cardinals.

1. If $\kappa \le \lambda$, then $\kappa^\lambda = \lambda^+$.
2. If $\operatorname{cf} \kappa \le \lambda < \kappa$, then $\kappa^\lambda = \kappa^+$.
3. If $\lambda < \operatorname{cf} \kappa$, then $\kappa^\lambda = \kappa$.
:::

::: proof
1. $2^\lambda \le \kappa^\lambda \le (2^\kappa)^\lambda = 2^{\kappa \cdot \lambda} = 2^\lambda$, and $2^\lambda = \lambda^+$.
2. By @thm:cof-power-cof and part 1, $\kappa < \kappa^{\operatorname{cf} \kappa} \le \kappa^\lambda \le \kappa^\kappa = \kappa^+$.
3. Here $\lambda < \kappa$. Each function $f : \lambda \to \kappa$ has a range of size at most $\lambda < \operatorname{cf} \kappa$. By @lem:cof-bounded, the range lies in some $\alpha < \kappa$. So the set of the functions from $\lambda$ to $\kappa$ is the union, over $\alpha < \kappa$, of the sets of the functions from $\lambda$ to $\alpha$. For $\alpha < \kappa$, let $\mu = \max(|\alpha|, \lambda)$, an infinite cardinal below $\kappa$. Then $|\alpha|^\lambda \le \mu^\mu = 2^\mu = \mu^+ \le \kappa$. The union bound gives $\kappa^\lambda \le \kappa \cdot \kappa = \kappa$, and $\kappa \le \kappa^\lambda$.
:::

::: lean prop:cof-gch-powers
:::

@fig:cof-gch-table lists the powers for five cardinals. Only the singular $\aleph_\omega$ has a row in which part 2 applies.

::: figure fig:cof-gch-table {fig=f3-cof-gch-table width=0.7}
The powers $\kappa^\lambda$ under $\mathsf{GCH}$, with $\kappa$ in the rows and $\lambda$ in the columns. On and above the diagonal, $\kappa^\lambda = \lambda^+$. Below the diagonal, $\kappa^\lambda = \kappa$, except in the shaded cells of the row $\aleph_\omega$, where $\operatorname{cf} \aleph_\omega \le \lambda$ and $\kappa^\lambda = \aleph_{\omega + 1}$.
:::

Without $\mathsf{GCH}$, the powers of successor alephs still reduce to smaller powers. This is Hausdorff's formula.

::: theorem thm:cof-hausdorff (Hausdorff's formula)
For all ordinals $\alpha$ and $\beta$,
$$\aleph_{\alpha + 1}^{\aleph_\beta} = \aleph_{\alpha + 1} \cdot \aleph_\alpha^{\aleph_\beta}.$$
:::

::: proof
The right side is at most the left side, since both factors are at most $\aleph_{\alpha + 1}^{\aleph_\beta}$, and a product of infinite cardinals is their maximum (@prop:crd-max). For the converse, there are two cases.

If $\beta \ge \alpha + 1$, then $2 \le \aleph_\alpha < \aleph_{\alpha + 1} \le 2^{\aleph_\beta}$. So $\aleph_{\alpha + 1}^{\aleph_\beta} \le (2^{\aleph_\beta})^{\aleph_\beta} = 2^{\aleph_\beta} \le \aleph_\alpha^{\aleph_\beta}$.

If $\beta \le \alpha$, then $\aleph_\beta < \aleph_{\alpha + 1} = \operatorname{cf} \aleph_{\alpha + 1}$, by @thm:cof-successor-regular. As in part 3 of @prop:cof-gch-powers, each function from $\omega_\beta$ to $\omega_{\alpha + 1}$ has its range in some $\gamma < \omega_{\alpha + 1}$, and $|\gamma| \le \aleph_\alpha$. The union bound gives $\aleph_{\alpha + 1}^{\aleph_\beta} \le \aleph_{\alpha + 1} \cdot \aleph_\alpha^{\aleph_\beta}$.
:::

::: lean thm:cof-hausdorff
:::

For example, $\aleph_1^{\aleph_0} = \aleph_1 \cdot \aleph_0^{\aleph_0} = \aleph_1 \cdot 2^{\aleph_0} = 2^{\aleph_0}$. By induction, $\aleph_n^{\aleph_0} = \aleph_n \cdot 2^{\aleph_0}$ for each $n < \omega$ (@exr:cof-hausdorff-powers).

::: check chk:cof-gch
1. Under $\mathsf{GCH}$, find $\aleph_\omega^{\aleph_0}$, $\aleph_\omega^{\aleph_\omega}$, $\aleph_1^{\aleph_0}$ and $\aleph_{\omega_1}^{\aleph_0}$.
2. Is $\aleph_1$ a strong limit cardinal?
3. Use Hausdorff's formula to show that $\aleph_2^{\aleph_0} = \aleph_2 \cdot 2^{\aleph_0}$.
:::
