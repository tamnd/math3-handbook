---
title: Isotypic components
---

By Maschke's theorem a representation $V$ over $\mathbb{C}$ is a direct sum of irreducible ones. The summands are not unique, but the way they group is. We recall it from A6.

For an irreducible $W$, the isotypic component $V_W$ is the sum of all subrepresentations of $V$ equivalent to $W$ (A6, @def:ssm-isotypic). If $V = \bigoplus_i W_i$ with irreducible $W_i$, then $V_W$ is the sum of the $W_i$ equivalent to $W$, and $V$ is the direct sum of its isotypic components (A6, @prop:ssm-isotypic). The number $m_W(V)$ of $W_i$ equivalent to $W$ does not depend on the splitting (A6, @prop:ssm-multiplicity). It is the multiplicity of $W$ in $V$.

::: proposition prop:msk-multiplicity-hom (Multiplicity by intertwiners) {lean="none: the proof needs the decomposition of a representation into isotypic components, which is long and left to a later pass"}
Let $V$ be a representation of $G$ over $\mathbb{C}$ and $W$ an irreducible one. Then
$$ m_W(V) = \dim \operatorname{Hom}_G(W, V) = \dim \operatorname{Hom}_G(V, W) . $$
:::

::: proof
Write $V = W_1 \oplus \dots \oplus W_s$ with irreducible $W_i$. Then $\operatorname{Hom}_G(W, V) = \bigoplus_i \operatorname{Hom}_G(W, W_i)$ and $\operatorname{Hom}_G(V, W) = \bigoplus_i \operatorname{Hom}_G(W_i, W)$. By Schur's lemma (A6, @thm:ssm-schur) a summand is $0$ when $W_i \not\cong W$. When $W_i \cong W$ it is a copy of $\operatorname{End}_G(W) = \mathbb{C}$, by A6, @prop:ssm-schur-closed. So both dimensions count the $i$ with $W_i \cong W$.
:::

With @eq:msk-hom-dim, the multiplicity is an average of traces. If $W_1, \dots, W_r$ are the distinct irreducible summands of $V$ with multiplicities $m_1, \dots, m_r$, then A6, @thm:ssm-end-isotypic gives
$$ \operatorname{End}_G(V) \cong M_{m_1}(\mathbb{C}) \times \dots \times M_{m_r}(\mathbb{C}), \qquad \dim \operatorname{End}_G(V) = m_1^2 + \dots + m_r^2 . $$
So $V$ is irreducible exactly when $\dim \operatorname{End}_G(V) = 1$.

For a permutation representation $\mathbb{C}^X$, the trace of $g$ on $\operatorname{End}(\mathbb{C}^X)$ is $|X^g|^2$, the number of points of $X \times X$ that $g$ fixes. So by @eq:msk-hom-dim and Burnside's lemma, $\dim \operatorname{End}_G(\mathbb{C}^X)$ is the number of orbits of $G$ on $X \times X$.

::: example ex:msk-edges (The edges of the tetrahedron)
Let $S_4$ act on the set $E$ of the $6$ edges of a tetrahedron. The pairs of edges fall into $3$ orbits: equal edges, edges with one common vertex, and opposite edges. So $\dim \operatorname{End}_G(\mathbb{C}^E) = 3$, and the only way to write $3$ as a sum of squares is $1 + 1 + 1$. Thus $\mathbb{C}^E$ is a sum of three inequivalent irreducible representations, each once. The map $\varphi(e_{ij}) = e_i + e_j$ to $\mathbb{C}^4$ is an onto intertwining map, so $\mathbb{C}^4 = \mathbb{C} \oplus V_0$ gives two of the summands. The third is $\ker\varphi$, of dimension $2$, spanned by $e_{12} + e_{34} - e_{13} - e_{24}$ and its images. The double transpositions act on it as the identity, so it is the representation of $S_4$ lifted from the plane of $S_3$ (@exr:rgal-lift-s4).
:::

The projection of $V$ onto $V_W$ along the other isotypic components is an intertwining map, and it does not depend on any choice. Section 3.6 gives it by a formula in the traces, of the same shape as $\rho(e)$.

The largest example is the regular representation of $S_4$ in @fig:msk-isotypic, with one block for each irreducible $W$, holding $\dim W$ copies of $W$. @sec:msk-group-algebra proves this pattern for every group.

::: figure fig:msk-isotypic {fig=a8-msk-isotypic width=0.95}
The regular representation of $S_4$ as a $24 \times 24$ block diagonal matrix. The isotypic components have dimensions $1, 1, 4, 9, 9$: the trivial and sign representations once, the representation $W$ of degree $2$ twice, and $V_0$ and $V_0 \otimes \operatorname{sgn}$ three times each.
:::

::: check chk:msk-isotypic
1. Let $V$ be irreducible. What is $\dim \operatorname{End}_G(V \oplus V)$?
2. $S_3$ has $2$ orbits on $\{1, 2, 3\}^2$. What does this say about $\mathbb{C}^3$?
3. If $\dim \operatorname{End}_G(V) = 2$, how does $V$ split?
:::
