---
title: Subspaces
---

N3 gives each subset $Y$ of a metric space its own open sets, and proves that they are the traces $Y \cap V$ of the open sets $V$ of the whole space (@prop:mtop-relatively-open). The trace form uses no metric, so it works in each topological space.

::: definition def:spq-subspace (Subspace)
Let $X$ be a topological space and let $A \subseteq X$. The **subspace topology** on $A$ is the family of the sets $U \cap A$ with $U$ open in $X$. With this topology $A$ is a subspace of $X$.
:::

::: lean def:spq-subspace
:::

These sets form a topology on $A$. The sets $\varnothing \cap A$ and $X \cap A$ are $\varnothing$ and $A$. For unions and finite intersections,
$$ \bigcup_i (U_i \cap A) = \Big( \bigcup_i U_i \Big) \cap A , \qquad (U_1 \cap A) \cap (U_2 \cap A) = (U_1 \cap U_2) \cap A . $$
The topology depends on $X$. In $Y = [0, 1]$ the set $[0, \tfrac12)$ is open, as the trace of $(-\tfrac12, \tfrac12)$, but it is not open in $\mathbb{R}$ (@fig:spq-subspace). The open sets of the subspace topology are the relatively open sets of N3 when $X$ is a metric space, so each subset of $\mathbb{R}^n$ keeps the topology it had there.

::: figure fig:spq-subspace {fig=g1-spq-subspace width=0.95}
(a) An open disc $D$ of the plane meets the line $A$ in an open interval, which is open in $A$. (b) In the subspace $Y = [0, 1]$ of $\mathbb{R}$, the set $[0, \tfrac12)$ is open, as the trace of $(-\tfrac12, \tfrac12)$.
:::

The closed sets of $A$ are the sets $F \cap A$ with $F$ closed in $X$, since $A \setminus (U \cap A) = (X \setminus U) \cap A$. Closures behave in the same way. For $B \subseteq A$ write $\overline{B}$ for the closure in $X$. The set $\overline{B} \cap A$ is closed in $A$ and holds $B$. A set closed in $A$ that holds $B$ has the form $F \cap A$ with $F$ closed in $X$ and $B \subseteq F$, so $\overline{B} \subseteq F$. So the closure of $B$ in $A$ is $\overline{B} \cap A$. If $\mathcal{B}$ is a basis of $X$, the sets $B \cap A$ with $B \in \mathcal{B}$ are a basis of $A$, since $U \cap A$ is the union of the sets $B \cap A$ with $B \subseteq U$.

Some subspaces have no new open sets. If $A$ is open in $X$, a set $U \cap A$ is an intersection of two open sets of $X$, so the open sets of $A$ are the open sets of $X$ that lie in $A$. In the same way, if $A$ is closed in $X$, the closed sets of $A$ are the closed sets of $X$ that lie in $A$.

The inclusion $\iota \colon A \to X$ is continuous, since $\iota^{-1}(U) = U \cap A$. The subspace topology is the initial topology of $\iota$ (@def:tmap-initial), the coarsest topology on $A$ for which $\iota$ is continuous. So @thm:tmap-initial-universal gives its universal property.

::: theorem thm:spq-subspace-universal (Maps into a subspace)
Let $A$ be a subspace of $X$ with the inclusion $\iota \colon A \to X$. A map $g \colon Z \to A$ is continuous exactly when $\iota \circ g \colon Z \to X$ is continuous.
:::

::: lean thm:spq-subspace-universal
:::

The theorem gives two rules that we use all the time. If $f \colon X \to Y$ is continuous and $A \subseteq X$, the restriction $f|_A = f \circ \iota$ is continuous. If $f(X) \subseteq B \subseteq Y$, the map $f$ with its range cut down to $B$ is continuous, since its composite with the inclusion of $B$ is $f$. For example, $x \mapsto (\cos x, \sin x)$ is continuous from $\mathbb{R}$ into the subspace $S^1$ of the plane, since its coordinates are continuous.

The subspace topology is the only topology on $A$ with the universal property. If a topology $\mathcal{T}$ on $A$ has it, apply it to the identity of $(A, \mathcal{T})$: then $\iota$ is continuous for $\mathcal{T}$, so $\mathcal{T}$ is finer than the subspace topology. Apply it to the identity from $A$ with the subspace topology: that map is continuous into $(A, \mathcal{T})$, so $\mathcal{T}$ is coarser.

Embeddings are now easy to describe. By @def:tmap-embedding, an injective map $f \colon X \to Y$ is an embedding when $f \colon X \to f(X)$ is a homeomorphism onto the subspace $f(X)$. This holds exactly when the topology of $X$ is the initial topology of $f$: the open sets of $X$ are the sets $f^{-1}(V)$ with $V$ open in $Y$. The map $x \mapsto (x, 0)$ embeds $\mathbb{R}$ in the plane, and the graph of each continuous map $\mathbb{R} \to \mathbb{R}$ is a copy of $\mathbb{R}$. The map $w$ of @ex:tmap-wrap is injective and continuous, but the set $[0, \tfrac14)$ is open in $[0, 1)$ and is not $w^{-1}(V)$ for any open $V$ of the plane.

::: check chk:spq-subspaces
1. Find the subspace topology on $A = \{ 0 \} \cup \{ 1/n : n \ge 1 \}$ as a subset of $\mathbb{R}$. Which points are open?
2. Let $X$ have the indiscrete topology. What is the topology of a subspace $A$?
3. Let $A = (0, 2) \cap \mathbb{Q}$, a subspace of $\mathbb{R}$. Is $(0, 1] \cap \mathbb{Q}$ open in $A$? Is it closed in $A$?
:::
