---
title: Paracompact spaces recalled
---

This section collects what G1 proved about paracompact spaces, and adds three kinds of families and one lemma on shrinking a cover.

## What G1 proved

A space is [[paracompact-space|paracompact]] when each open cover has a [[locally-finite-family|locally finite]] open refinement (@def:metz-paracompact). The definition asks for no separation axiom, and this chapter keeps it so. Each result below names the axiom it needs. A refinement of a cover is again a cover (@def:metz-refinement), and its members need not be open unless we say so.

Four results of G1 carry most of the weight:

1. The closures of a locally finite family form a locally finite family, and the union of a locally finite family of closed sets is closed (@lem:metz-closure-union).
2. Each metrizable space is paracompact (@thm:metz-stone).
3. A paracompact Hausdorff space is normal (@thm:metz-paracompact-normal).
4. Each open cover of a paracompact Hausdorff space has a [[partition-of-unity|partition of unity]] dominated by it (@thm:metz-partition).

Regular and normal spaces are $T_1$, as in G1 (@def:sax-regular, @def:sax-normal). So "regular" and "normal" include points that are closed.

## Three kinds of families

::: definition def:pcpt-families (Point-finite, discrete and σ-discrete families) {lean="none: Mathlib has LocallyFinite but not these three conditions; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $(A_i)_{i \in I}$ be a family of subsets of a space $X$.

1. It is a **point-finite family** when each point of $X$ lies in $A_i$ for only finitely many $i$.
2. It is a **discrete family** when each point of $X$ has a neighbourhood that meets $A_i$ for at most one $i$.
3. It is a **σ-discrete family** when it is the union of countably many discrete families.
:::

A discrete family is locally finite, and a locally finite family is point-finite. A σ-discrete family is [[sigma-locally-finite|σ-locally finite]] (@def:metz-sigma-locally-finite). In $\mathbb{R}$ the intervals $[2n, 2n + 1]$ with $n \in \mathbb{Z}$ form a discrete family. The intervals $(n - 1, n + 1)$ form a locally finite family that is not discrete, since each neighbourhood of the point $n$ meets three of them. The intervals $(0, 1/n)$ with $n \ge 1$ form a point-finite family in $\mathbb{R}$ that is not locally finite at $0$. Each countable family is σ-discrete, since a family with one member is discrete.

## Shrinking a cover

In a normal space a closed set has closed neighbourhoods inside each open set that contains it (@prop:sax-regular-nbhd). The next lemma does this for all the members of a cover at once.

::: definition def:pcpt-shrinking (Shrinking) {lean="none: Mathlib has shrinkings as ShrinkingLemma.PartialRefinement inside a proof, not as a definition; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $(U_s)_{s \in S}$ be a cover of a space $X$. A **shrinking** of it is a cover $(V_s)_{s \in S}$ of $X$ with the same index set and $\overline{V_s} \subseteq U_s$ for each $s$. It is an open shrinking when each $V_s$ is open.
:::

Chapter 7 of G1 found open shrinkings of finite open covers of a normal space (@lem:ury-shrinking), by replacing the members one at a time. For an infinite cover we replace them all, and Zorn's lemma takes the place of the induction.

::: proposition prop:pcpt-shrinking (Shrinking lemma) {lean="none: Mathlib has it as exists_iUnion_eq_closure_subset; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $X$ be a normal space. Each point-finite open cover $(U_s)_{s \in S}$ of $X$ has an open shrinking.
:::

::: proof
A partial shrinking is a pair $(T, V)$: a set $T \subseteq S$ and open sets $V_t$ for $t \in T$ with $\overline{V_t} \subseteq U_t$, such that the sets $V_t$ for $t \in T$ and $U_s$ for $s \notin T$ cover $X$. Order the partial shrinkings by extension: $(T, V) \le (T', V')$ when $T \subseteq T'$ and $V'_t = V_t$ for $t \in T$. The pair $(\emptyset, \cdot)$ is a partial shrinking.

Let $\{ (T_k, V^k) \}$ be a chain. Put $T = \bigcup_k T_k$, and let $V_t = V^k_t$ for any $k$ with $t \in T_k$; the chain makes this independent of $k$. Here point-finiteness is used. Let $x \in X$, and let $F$ be the finite set of the $s$ with $x \in U_s$. If some $s \in F$ is not in $T$, then $x \in U_s$ with $s \notin T$. Otherwise $F \subseteq T$, and since $F$ is finite and the $T_k$ form a chain, $F \subseteq T_k$ for one $k$. As $(T_k, V^k)$ is a partial shrinking, $x \in V^k_t$ for some $t \in T_k$, or $x \in U_s$ for some $s \notin T_k$. The second case would put $s$ in $F \subseteq T_k$, so the first case holds, and $x \in V_t$. So $(T, V)$ is a partial shrinking and an upper bound of the chain.

By [[zorn-lemma|Zorn's lemma]] (@thm:cho-zorn) there is a maximal partial shrinking $(T, V)$. Suppose that some $s_0 \in S$ is not in $T$. The set
$$ A = X \setminus \Bigl( \bigcup_{t \in T} V_t \cup \bigcup_{s \notin T, \, s \ne s_0} U_s \Bigr) $$
is closed, and $A \subseteq U_{s_0}$ since the partial shrinking covers $X$. By normality there is an open $W$ with $A \subseteq W \subseteq \overline{W} \subseteq U_{s_0}$ (@prop:sax-regular-nbhd). Then $T \cup \{ s_0 \}$ with $V_{s_0} = W$ is a larger partial shrinking. This contradicts maximality, so $T = S$, and $(V_s)$ is an open shrinking.
:::

Without point-finiteness the union of a chain can fail to cover. In $\mathbb{R}$ take the sets $U_n = (-\infty, n)$ for $n \in \mathbb{N}$, and the chain whose step $k$ replaces $U_0, \dots, U_k$ by $\emptyset$; each step covers $\mathbb{R}$, but the union of the chain covers nothing.

A locally finite cover is point-finite. So by Dieudonné's theorem the lemma applies to each locally finite open cover of a paracompact Hausdorff space. Section 2.4 uses it in this form.

::: check chk:pcpt-recall
1. Give a point-finite open cover of $(0, 1)$ that is not locally finite in $(0, 1)$, or show that none exists.
2. Is a discrete family of nonempty open sets in a compact space finite?
3. Find an open shrinking of the cover of $\mathbb{R}$ by the intervals $(n - 1, n + 1)$ with $n \in \mathbb{Z}$.
:::
