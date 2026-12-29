---
title: Surjection, then embedding
---

A map of sets $h \colon Y \to X$ is a surjection onto its image $h(Y)$, followed by the inclusion of $h(Y)$ in $X$. A continuous map of spaces factors in the same way, with the subspace topology on $h(Y)$. This section proves the same for each geometric morphism, with the subtopos of its operator as the image. @fig:lawt-factorization shows both cases.

::: figure fig:lawt-factorization {fig=f10-lawt-factorization width=0.9}
Top: a map $h$ from a space $Y$ of two points to a space $X$ of three points, as a surjection onto $h(Y)$ followed by an inclusion. Bottom: the same for the toposes of sheaves, with the subtopos of the operator of $h$ in the middle. The program computes the closure of each open set of $X$ for the operator of $h$. It checks that the open sets that are closed for this operator correspond to the open sets of $h(Y)$ with the subspace topology.
:::

## Surjections

::: definition def:lawt-surjection (Geometric surjection) {lean="none: this chapter has no Lean ties"}
A geometric morphism $f \colon \mathcal{F} \to \mathcal{E}$ is a **geometric surjection** if $f^\ast$ is faithful.
:::

::: proposition prop:lawt-surjection (Forms of a surjection) {lean="none: this chapter has no Lean ties"}
For a geometric morphism $f \colon \mathcal{F} \to \mathcal{E}$ with the unit $\eta$, these conditions are equivalent.

1. $f^\ast$ is faithful.
2. Each $\eta_X$ is a mono.
3. $f^\ast$ reflects isomorphisms.
4. $f^\ast \colon \operatorname{Sub}(X) \to \operatorname{Sub}(f^\ast X)$ is injective for each $X$.
5. The operator $j_f$ is $1_\Omega$.
:::

::: proof
(1) $\Leftrightarrow$ (2). For $x \colon T \to X$, the map $\eta_X x$ corresponds to $f^\ast x$ under the adjunction, by the triangle identity. So $\eta_X x = \eta_X y$ exactly when $f^\ast x = f^\ast y$.

(1) $\Rightarrow$ (3). A faithful functor reflects monos: if $f^\ast m$ is a mono and $m x = m y$, then $f^\ast x = f^\ast y$, so $x = y$. In the same way it reflects epis. A topos is balanced (@prop:etop-balanced), so a map that $f^\ast$ sends to an isomorphism is an isomorphism.

(3) $\Rightarrow$ (4). Let $A, B \le X$ with $f^\ast A = f^\ast B$. Since $f^\ast$ keeps pullbacks, $f^\ast (A \wedge B) = f^\ast A$. So $f^\ast$ sends $A \wedge B \rightarrowtail A$ to an isomorphism, and $A \wedge B = A$. In the same way $A \wedge B = B$.

(4) $\Rightarrow$ (1). Let $f^\ast x = f^\ast y$ for $x, y \colon T \to X$, and let $E \rightarrowtail T$ be their equalizer. Then $f^\ast E$ is the equalizer of $f^\ast x$ and $f^\ast y$, so $f^\ast E = f^\ast T$. By (4), $E = T$, and $x = y$.

(4) $\Leftrightarrow$ (5). By @lem:lawt-operator-of-morphism, $f^\ast \overline{A} = f^\ast A$. So (4) gives $\overline{A} = A$ for each $A$. Conversely, if $f^\ast A = f^\ast B$, then $\overline{A} = \eta_X^{-1}(f_\ast f^\ast A) = \overline{B}$, and (5) gives $A = B$.
:::

Points give examples. Let $\mathcal{E}$ be a Grothendieck topos and $P$ a set of points of $\mathcal{E}$. The functor $X \mapsto (p^\ast X)_{p \in P}$ into $\mathsf{Set}^P$ preserves finite limits, and it has the right adjoint $(S_p)_p \mapsto \prod_p p_\ast S_p$. So it is the inverse image of a geometric morphism $\mathsf{Set}^P \to \mathcal{E}$. This morphism is a surjection exactly when $P$ separates maps in the sense of @def:gmor-enough-points.

## The factorization

::: theorem thm:lawt-factorization (Surjection, then embedding) {lean="none: this chapter has no Lean ties"}
Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric morphism with the operator $j = j_f$. Then $f \cong i g$, where $i \colon \mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$ is the inclusion and $g \colon \mathcal{F} \to \mathsf{Sh}_j(\mathcal{E})$ is a surjection with $i g_\ast = f_\ast$. If also $f \cong e p$ with a surjection $p \colon \mathcal{F} \to \mathcal{G}$ and an embedding $e \colon \mathcal{G} \to \mathcal{E}$, then there is an equivalence $\varphi \colon \mathcal{G} \to \mathsf{Sh}_j(\mathcal{E})$ with $i \varphi \cong e$ and $\varphi p \cong g$.
:::

::: proof
*Existence.* By @lem:lawt-operator-of-morphism, $f_\ast$ takes values in $\mathsf{Sh}_j(\mathcal{E})$. Let $g_\ast$ be $f_\ast$ with this codomain and $g^\ast = f^\ast i$. For a sheaf $S$ and an object $G$ of $\mathcal{F}$,
$$ \mathcal{F}(f^\ast i S, G) \cong \mathcal{E}(i S, f_\ast G) = \mathsf{Sh}_j(\mathcal{E})(S, g_\ast G) , $$
so $g^\ast \dashv g_\ast$. The functor $g^\ast$ preserves finite limits, since $i$ and $f^\ast$ do. Then $(i g)_\ast = f_\ast$, so $(i g)^\ast \cong f^\ast$ by @thm:adj-unique, and $i g \cong f$.

*Surjection.* Let $A, B$ be subobjects of a sheaf $S$ in $\mathsf{Sh}_j(\mathcal{E})$, that is, subobjects in $\mathcal{E}$ that are sheaves, since the inclusion is a right adjoint and keeps monos. They are closed in $S$ by @prop:lawt-sheaf-facts. If $g^\ast A = g^\ast B$, then $f^\ast A = f^\ast B$, so $\overline{A} = \eta_S^{-1}(f_\ast f^\ast A) = \overline{B}$, and $A = B$ since both are closed. By @prop:lawt-surjection, $g$ is a surjection.

*Uniqueness.* An isomorphism of geometric morphisms carries the unit of one to the unit of the other, so it does not change the operator. The unit of $e p$ at $X$ is $e_\ast (\eta^p_{e^\ast X}) \, \eta^e_X$ (@prop:adj-compose). The surjection $p$ has the operator $1_\Omega$, so $(\eta^p_{e^\ast X})^{-1} (p_\ast p^\ast B) = B$ for each $B \le e^\ast X$. The functor $e_\ast$ keeps pullbacks, so for $A \le X$
$$ \bigl( e_\ast \eta^p_{e^\ast X} \bigr)^{-1} \bigl( e_\ast p_\ast p^\ast e^\ast A \bigr) = e_\ast \bigl( (\eta^p_{e^\ast X})^{-1} (p_\ast p^\ast e^\ast A) \bigr) = e_\ast e^\ast A . $$
So the closure of $A$ for $e p$ is $(\eta^e_X)^{-1} (e_\ast e^\ast A)$, the closure for $e$, and $j_e = j_f = j$. By @thm:lawt-embedding, $e_\ast$ is an equivalence $\varphi$ of $\mathcal{G}$ with $\mathsf{Sh}_j(\mathcal{E})$, with $i \varphi = e_\ast$. Then $i \varphi p_\ast = e_\ast p_\ast \cong f_\ast = i g_\ast$, and $i$ is full and faithful, so $\varphi p_\ast \cong g_\ast$.
:::

For $f = 1_{\mathcal{E}}$ the operator is $1_\Omega$, and both factors are identities. For the geometric morphism from the trivial topos, $f_\ast$ sends the one object to $1$. So $f_\ast f^\ast A = 1$, each subobject is dense, and the image is the trivial subtopos of $\top \, !_\Omega$.

## The image of a map of spaces

Let $h \colon Y \to X$ be continuous, with $h^\ast \dashv h_\ast$ between $\mathsf{Sh}(X)$ and $\mathsf{Sh}(Y)$. The subobjects of $1$ in $\mathsf{Sh}(X)$ are the open sets of $X$ (@ex:shfs-closed-spaces). The direct image of an open $W$ of $Y$ is $h_\ast W (V) = W(h^{-1} V)$, which is one point when $h^{-1} V \subseteq W$ and empty otherwise. So $h_\ast W$ is the union of the open $V$ with $h^{-1} V \subseteq W$. By the adjunction, $h^\ast U \le W$ exactly when $U \le h_\ast W$, that is, when $h^{-1} U \subseteq W$. So $h^\ast U = h^{-1} U$. The closure of $U$ in $1$ for the operator of $h$ is
$$ \overline{U} = h_\ast h^\ast U = \bigcup \{ V \text{ open} : h^{-1} V \subseteq h^{-1} U \} , $$
the largest open set $V$ with $h^{-1} V = h^{-1} U$. The open sets $U$ that are closed for the operator of $h$ correspond to the open sets $h^{-1} U$ of $Y$ that have the form $h^{-1} V$. So they correspond to the open sets of $h(Y)$ with the subspace topology.

::: example ex:lawt-rationals (The rationals in the line)
Let $h \colon \mathbb{Q} \to \mathbb{R}$ be the inclusion. Then $h^{-1} V = V \cap \mathbb{Q}$, and $\overline{U}$ is the largest open set $V$ with $V \cap \mathbb{Q} = U \cap \mathbb{Q}$. This is the interior of $U \cup (\mathbb{R} \setminus \mathbb{Q})$. For $U = \mathbb{R} \setminus \{ \sqrt{2} \}$ we get $\overline{U} = \mathbb{R}$: the irrational point $\sqrt{2}$ is filled in, and $U$ is dense. For $U = \mathbb{R} \setminus \{0\}$, each open set that contains $0$ meets $\mathbb{Q}$ at $0$, so $\overline{U} = U$ and $U$ is closed. The operator fills in irrational holes and keeps rational ones. The open sets that are closed for this operator match the open sets of $\mathbb{Q}$ by $U \mapsto U \cap \mathbb{Q}$.
:::

::: check chk:lawt-factorization
Let $h \colon \mathbb{Z} \to \mathbb{R}$ be the inclusion, with the discrete topology on $\mathbb{Z}$. Compute the closure of an open set $U$ for the operator of $h$. Which open sets are closed, and is $\mathbb{R} \setminus \{\tfrac12\}$ dense?
:::
