---
title: Examples and products
---

Michael's theorem gives paracompactness for the Lindelöf regular spaces. Products behave worse: two paracompact factors can fail, while a compact factor always works.

## Lindelöf spaces and the Sorgenfrey line

Section 2.3 showed that a regular Lindelöf space is paracompact (@def:sax-lindelof). So are the regular spaces with a countable base, and the regular σ-compact spaces, since in both each open cover has a countable subcover.

::: example ex:pcpt-sorgenfrey (The Sorgenfrey line is paracompact)
The Sorgenfrey line $\mathbb{R}_{\ell}$ is Lindelöf (@prop:sax-sorgenfrey) and regular (@prop:sax-sorgenfrey-plane). So it is paracompact by condition (2) of @thm:pcpt-michael. It is also Hausdorff, so it is normal, which G1 proved in another way.

Its square $\mathbb{R}_{\ell}^2$ is Hausdorff and not normal (@prop:sax-sorgenfrey-plane). By Dieudonné's theorem it is not paracompact. So the product of two paracompact Hausdorff spaces need not be paracompact. Section 2.1 gave an explicit open cover of $\mathbb{R}_{\ell}^2$ without a locally finite open refinement.
:::

## A compact factor

The product of two compact spaces is compact (@thm:tcpt-finite-product). The same proof, with the tube lemma, works when one factor is only paracompact.

::: theorem thm:pcpt-product-compact (Paracompact times compact) {lean="none: Mathlib has it as an instance in Mathlib.Topology.Compactness.Paracompact; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $X$ be paracompact and $Y$ compact. Then $X \times Y$ is paracompact. If $X$ and $Y$ are also Hausdorff, then $X \times Y$ is paracompact and Hausdorff, and so normal.
:::

::: proof
Let $\mathcal{W}$ be an open cover of $X \times Y$. Fix $x \in X$. Each point $(x, y)$ lies in a member of $\mathcal{W}$, so in a box $G \times H$ inside that member, with $G$ open in $X$ and $H$ open in $Y$. The slice $\{ x \} \times Y$ is homeomorphic to $Y$, so it is compact, and finitely many such boxes $G_1 \times H_1, \dots, G_k \times H_k$ cover it. Here compactness of $Y$ is used.

Their union $N$ is an open set that contains the slice. By the tube lemma (@thm:tcpt-tube), which again uses compactness of $Y$, there is an open $O_x \ni x$ with $O_x \times Y \subseteq N$ (@fig:pcpt-tube). So $O_x \times Y$ is covered by the $k$ boxes, and each box lies in a member of $\mathcal{W}$. Call these members $W_{x, 1}, \dots, W_{x, k}$, with $k = k(x)$.

The sets $O_x$ form an open cover of $X$. Here paracompactness of $X$ is used: let $\mathcal{V}$ be a locally finite open refinement, and for each $V \in \mathcal{V}$ choose $x = x(V)$ with $V \subseteq O_x$. Consider the open sets
$$ (V \times Y) \cap W_{x(V), i} , \qquad V \in \mathcal{V} , \ 1 \le i \le k(x(V)) . $$
Each lies in a member of $\mathcal{W}$. They cover $X \times Y$: if $(a, b) \in X \times Y$, choose $V \ni a$; then $(a, b) \in O_{x(V)} \times Y$, which is covered by the sets $W_{x(V), i}$. They form a locally finite family: a point $(a, b)$ has a neighbourhood $M \times Y$, where $M$ meets only finitely many $V \in \mathcal{V}$, and each $V$ gives only finitely many sets.

If $X$ and $Y$ are Hausdorff, so is $X \times Y$, and Dieudonné's theorem (@thm:metz-paracompact-normal) makes it normal.
:::

::: figure fig:pcpt-tube {fig=g27-pcpt-tube width=0.8}
The proof of @thm:pcpt-product-compact. The slice $\{ x \} \times Y$ is covered by three boxes $G_i \times H_i$, each inside a member of $\mathcal{W}$. The tube $O_x \times Y$, shaded, lies in their union. A locally finite refinement of the cover by the sets $O_x$ then gives finitely many pieces over each of its members.
:::

The proof needs no separation axiom. In Mathlib the same result is an instance for `ParacompactSpace (X × Y)` with `[ParacompactSpace X] [CompactSpace Y]`, and it has no separation hypothesis either. Dieudonné proved the theorem in 1944 [@dieudonne1944], as Dowker notes in a paper that proves the analogue for countable covers [@dowker1951].

Without compactness the theorem fails, by the Sorgenfrey plane. With a compact factor it gives new paracompact spaces from old: the cylinder $X \times I$ over each paracompact Hausdorff space $X$ is paracompact and Hausdorff. @exr:pcpt-dowker shows that for countable covers the normality of $X \times I$ already says something about $X$.

::: check chk:pcpt-examples
1. Why is the slice $\{ x \} \times Y$ compact?
2. Is the product $[0, \omega_1) \times [0, 1]$ paracompact?
3. Show that $\mathbb{R}_{\ell} \times [0, 1]$ is paracompact and Hausdorff.
:::
