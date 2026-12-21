---
title: The Baire theorem beyond metric spaces
---

The condition of @def:baire-space uses only open sets and dense sets. So it makes sense in each topological space, and from now on a topological space is a [[baire-space|Baire space]] when each countable intersection of dense open sets is dense. By @cor:cplt-baire each completely metrizable space is a Baire space. The second large class has no metric.

::: lemma lem:cplt-lch-closures (Small compact closures)
Let $X$ be a locally compact Hausdorff space, let $W$ be open in $X$ and let $x \in W$. Then there is an open set $V$ with $x \in V$, $\overline{V}$ compact and $\overline{V} \subseteq W$.
:::

::: proof
The one-point compactification $X^*$ is a compact Hausdorff space (@thm:tcpt-one-point), so it is normal by @thm:sax-compact-normal, and its points are closed. The set $W$ is open in $X^*$. So there is an open set $V$ of $X^*$ with $x \in V$ and closure in $X^*$ inside $W$; we may take $V \subseteq W$, so $V$ is open in $X$. Its closure in $X^*$ is a closed subset of a compact space, so it is compact, and it lies in $X$. So it is also the closure of $V$ in $X$.
:::

::: lean lem:cplt-lch-closures
:::

::: theorem thm:cplt-baire-lch (Baire theorem for locally compact spaces)
Each locally compact Hausdorff space is a Baire space.
:::

::: proof
Let $U_1, U_2, \dots$ be dense open sets of $X$, and let $W$ be a nonempty open set. We find a point of $\bigcap_n U_n$ in $W$. The set $W \cap U_1$ is open and not empty, since $U_1$ is dense. By @lem:cplt-lch-closures there is a nonempty open set $V_1$ with $\overline{V_1}$ compact and $\overline{V_1} \subseteq W \cap U_1$. Given $V_n$, the set $V_n \cap U_{n + 1}$ is open and not empty, and we choose a nonempty open $V_{n + 1}$ with $\overline{V_{n + 1}} \subseteq V_n \cap U_{n + 1}$ (@fig:cplt-baire-lch). The closed sets $\overline{V_n}$ are nonempty and nested, and they lie in the compact set $\overline{V_1}$. A finite family of them has the smallest one as intersection, which is not empty. So by @thm:tcpt-fip they have a common point $p$. Then $p \in \overline{V_1} \subseteq W$, and $p \in \overline{V_{n + 1}} \subseteq U_{n + 1}$ for each $n$, and $p \in U_1$.
:::

::: lean thm:cplt-baire-lch
:::

::: figure fig:cplt-baire-lch {fig=g1-cplt-baire-lch width=0.75}
The proof of @thm:cplt-baire-lch. Each open set $V_{n + 1}$ has its compact closure inside $V_n \cap U_{n + 1}$, where the dense open set $U_{n + 1}$ misses the curves drawn in the figure. Compactness replaces completeness: the nested closures have a common point $p$.
:::

The proof is the proof of @thm:baire-category with compactness in the place of completeness. The two classes are different. The compact Hausdorff spaces $[0, \omega_1]$ and $[0, 1]^{\mathbb{R}}$ are Baire spaces and are not metrizable, and the Polish space $\mathcal{N}$ is not locally compact (@chk:cplt-polish). Here is a use of the theorem in spaces with no metric.

::: proposition prop:cplt-countable-lch (Countable locally compact spaces)
A nonempty countable locally compact Hausdorff space has an isolated point. A countable locally compact Hausdorff topological group is discrete.
:::

::: proof
Let $X = \{ x_1, x_2, \dots \}$. Each point is closed, since $X$ is a Hausdorff space. If no point is isolated, then each set $X \setminus \{ x_n \}$ is open and dense, and their intersection is empty. This contradicts @thm:cplt-baire-lch. For a group $G$, some $\{ g \}$ is open. For each $h \in G$ the map $x \mapsto h g^{-1} x$ is a homeomorphism of $G$ that maps $g$ to $h$, so $\{ h \}$ is open.
:::

::: lean prop:cplt-countable-lch
:::

So $\mathbb{Q}$, which has no isolated point, is not locally compact, and the group $\mathbb{Q}/\mathbb{Z}$ with the topology of a subspace of the circle is not locally compact. The space $\mathbb{Q}$ is also not a Baire space: the proof above applies to it as it stands.

::: check chk:cplt-baire
1. Is the space $[0, \omega_1)$ a Baire space? (Each interval $[0, \alpha]$ with $\alpha < \omega_1$ is compact and open.)
2. Where does the proof of @thm:cplt-baire-lch use that the sets $U_n$ are open?
3. Give a countable compact Hausdorff space with exactly one point that is not isolated.
:::
