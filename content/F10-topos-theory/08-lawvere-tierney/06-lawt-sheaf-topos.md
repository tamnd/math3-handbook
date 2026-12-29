---
title: A topos of sheaves
---

The $j$-sheaves are closed under limits and exponentials, and $\Omega_j$ classifies their subobjects. So they form a topos, and the associated sheaf functor makes it a part of $\mathcal{E}$. This section shows that each part of $\mathcal{E}$ of this kind comes from exactly one operator.

## The topos

::: theorem thm:lawt-sheaf-topos (Sheaves for an operator form a topos) {lean="none: this chapter has no Lean ties"}
Let $j$ be an operator on a topos $\mathcal{E}$. Then $\mathsf{Sh}_j(\mathcal{E})$ is a topos. Its finite limits and exponentials are those of $\mathcal{E}$. The subobjects of a sheaf $F$ in $\mathsf{Sh}_j(\mathcal{E})$ are its closed subobjects in $\mathcal{E}$, and $\top_j \colon 1 \to \Omega_j$ is a subobject classifier. The pair $(\mathbf{a}, i)$, where $i$ is the inclusion, is a geometric morphism $\mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$.
:::

::: proof
By @prop:lawt-sheaf-facts, finite limits and exponentials $Y^X$ of sheaves are sheaves. They have their universal properties in the full subcategory $\mathsf{Sh}_j(\mathcal{E})$ too. A map $m \colon C \to F$ of sheaves is a mono exactly when its kernel pair is the diagonal, and kernel pairs of sheaves are the same in both categories. So the subobjects of $F$ in $\mathsf{Sh}_j(\mathcal{E})$ are its subobjects in $\mathcal{E}$ that are sheaves. By @prop:lawt-sheaf-facts, items 3 and 4, these are the closed subobjects, since a sheaf is separated.

By @prop:lawt-closed-classifier, the maps $F \to \Omega_j$ correspond to the closed subobjects of $F$. The subobject that $\varphi \colon F \to \Omega_j$ gives is the pullback of $\top$ along $F \to \Omega_j \rightarrowtail \Omega$, which is the pullback of $\top_j$ along $\varphi$. So $\top_j$ is a subobject classifier, and $\Omega_j$ is a sheaf. A category with finite limits, a subobject classifier and exponentials is a topos (@thm:etop-ccc). The functor $\mathbf{a}$ is a left adjoint of $i$ and preserves finite limits (@thm:lawt-associated-sheaf).
:::

The power object of a sheaf $X$ in $\mathsf{Sh}_j(\mathcal{E})$ is $\Omega_j^X$, by @lem:etop-power-exponential. Finite colimits in $\mathsf{Sh}_j(\mathcal{E})$ are $\mathbf{a}$ of the finite colimits in $\mathcal{E}$ (@cor:etop-finite-colimits), since $\mathbf{a}$ is a left adjoint and $\mathbf{a} i \cong 1$. The topos $\mathsf{Sh}_j(\mathcal{E})$ can be trivial: for $j = \top \, !_\Omega$, the sheaves are the terminal objects.

## Embeddings and subtoposes

::: definition def:lawt-embedding (Geometric embedding and subtopos) {lean="none: this chapter has no Lean ties"}
A geometric morphism $f \colon \mathcal{F} \to \mathcal{E}$ (@def:gmor-geometric-morphism) is a **geometric embedding** if $f_\ast$ is full and faithful. Two embeddings $e \colon \mathcal{F} \to \mathcal{E}$ and $e' \colon \mathcal{F}' \to \mathcal{E}$ are *equivalent* if there is an equivalence $\varphi \colon \mathcal{F} \to \mathcal{F}'$ with $e'_\ast \varphi \cong e_\ast$. A **subtopos** of $\mathcal{E}$ is an equivalence class of embeddings into $\mathcal{E}$.
:::

By @thm:adj-reflective, $f$ is an embedding exactly when the counit $f^\ast f_\ast \to 1$ is an isomorphism. The inclusion $i \colon \mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$ is an embedding.

Each geometric morphism gives an operator. Let $f \colon \mathcal{F} \to \mathcal{E}$ have the unit $\eta \colon 1 \to f_\ast f^\ast$. Both $f^\ast$ and $f_\ast$ keep monos and pullbacks, so $f_\ast f^\ast A$ is a subobject of $f_\ast f^\ast X$ for $A \le X$.

::: lemma lem:lawt-operator-of-morphism (The operator of a geometric morphism) {lean="none: this chapter has no Lean ties"}
Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric morphism. For a subobject $A$ of $X$ in $\mathcal{E}$, let
$$ \overline{A} = \eta_X^{-1} (f_\ast f^\ast A) . $$
This is a universal closure operator. We call its operator $j_f$ the operator of $f$. Moreover:

1. $f^\ast \overline{A} = f^\ast A$ as subobjects of $f^\ast X$;
2. $f^\ast$ sends each $j_f$-dense mono to an isomorphism;
3. $f_\ast G$ is a $j_f$-sheaf for each object $G$ of $\mathcal{F}$.
:::

::: proof
Let $m \colon A \rightarrowtail X$. By naturality, $\eta_X m = f_\ast f^\ast (m) \, \eta_A$, so $A \le \overline{A}$. For $g \colon Y \to X$, naturality gives $\eta_X g = f_\ast f^\ast (g) \, \eta_Y$, and $f_\ast f^\ast$ keeps pullbacks, so
$$ g^{-1} (\overline{A}) = \eta_Y^{-1} \bigl( (f_\ast f^\ast g)^{-1} (f_\ast f^\ast A) \bigr) = \eta_Y^{-1} \bigl( f_\ast f^\ast (g^{-1} A) \bigr) = \overline{g^{-1} A} . $$
Meets are pullbacks, and $f_\ast f^\ast$ and $\eta_X^{-1}$ keep them, so $\overline{A \wedge B} = \overline{A} \wedge \overline{B}$.

For item 1, $f^\ast$ keeps pullbacks, so $f^\ast \overline{A} = (f^\ast \eta_X)^{-1} (f^\ast f_\ast f^\ast A)$. Let $k \colon f^\ast \overline{A} \rightarrowtail f^\ast X$ be the mono, with $f^\ast \eta_X \, k = f^\ast f_\ast (f^\ast m) \, b$ for a map $b$. Let $\varepsilon$ be the counit. The triangle identity $\varepsilon_{f^\ast X} \, f^\ast \eta_X = 1$ and the naturality of $\varepsilon$ give
$$ k = \varepsilon_{f^\ast X} \, f^\ast \eta_X \, k = \varepsilon_{f^\ast X} \, f^\ast f_\ast (f^\ast m) \, b = f^\ast m \, \varepsilon_{f^\ast A} \, b . $$
So $f^\ast \overline{A} \le f^\ast A$, and $f^\ast A \le f^\ast \overline{A}$ since $A \le \overline{A}$. Item 1 gives $\overline{\overline{A}} = \eta_X^{-1} (f_\ast f^\ast \overline{A}) = \overline{A}$. So the closure is a universal closure operator.

For item 2, if $A$ is dense in $X$, then $f^\ast A = f^\ast \overline{A} = f^\ast X$. For item 3, let $m \colon A \rightarrowtail X$ be dense. The adjunction turns restriction along $m$, from $\mathcal{E}(X, f_\ast G)$ to $\mathcal{E}(A, f_\ast G)$, into restriction along $f^\ast m$, from $\mathcal{F}(f^\ast X, G)$ to $\mathcal{F}(f^\ast A, G)$. This is a bijection by item 2.
:::

Operators are ordered by their closures: $j \le k$ if $\overline{A}^j \le \overline{A}^k$ for all $A$, where $\overline{A}^j$ is the closure for $j$. By $(\ast)$ in the proof of @thm:lawt-closure, $\overline{A}^j = \chi_A^{-1}(J_j)$, where $J_j$ is the subobject that $j$ classifies. So $j \le k$ exactly when $J_j \le J_k$. For presheaves this is the order of @thm:lawt-grothendieck.

::: lemma lem:lawt-order (Larger operators have fewer sheaves) {lean="none: this chapter has no Lean ties"}
For operators $j$ and $k$ on $\mathcal{E}$, we have $j \le k$ exactly when each $k$-sheaf is a $j$-sheaf. In particular, $j = k$ exactly when $\mathsf{Sh}_j(\mathcal{E}) = \mathsf{Sh}_k(\mathcal{E})$.
:::

::: proof
If $j \le k$, then each $j$-dense mono is $k$-dense, so a $k$-sheaf has the extension property for each $j$-dense mono. Conversely, let each $k$-sheaf be a $j$-sheaf, and let $A \rightarrowtail X$ be $j$-dense. The $k$-closed subobjects $\overline{A}^k$ and $X$ of $X$ have classifying maps $X \to \Omega_k$. On $A$ both maps classify $A$ itself, since $A \wedge \overline{A}^k = A$. The object $\Omega_k$ is a $k$-sheaf, so a $j$-sheaf, and the two maps are equal. So $\overline{A}^k = X$, and each $j$-dense mono is $k$-dense. For any $A \le X$, the subobject $A$ is $j$-dense in $\overline{A}^j$, so it is $k$-dense there: $\overline{A}^j \wedge \overline{A}^k = \overline{A}^j$. So $j \le k$.
:::

::: theorem thm:lawt-embedding (Embeddings are inclusions of sheaves) {lean="none: this chapter has no Lean ties"}
Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric embedding with the operator $j = j_f$.

1. $f_\ast$ is an equivalence of $\mathcal{F}$ with $\mathsf{Sh}_j(\mathcal{E})$, and $j$ is the only operator for which $f_\ast$ is an equivalence onto its sheaves.
2. The operator of the inclusion $\mathsf{Sh}_k(\mathcal{E}) \to \mathcal{E}$ is $k$. Two embeddings give the same subtopos exactly when they have the same operator. So the subtoposes of $\mathcal{E}$ correspond to the operators on $\mathcal{E}$.
:::

::: proof
1. By @lem:lawt-operator-of-morphism, $f_\ast$ takes values in the $j$-sheaves, and it is full and faithful. Let $F$ be a $j$-sheaf. We show that $\eta_F \colon F \to Y = f_\ast f^\ast F$ is an isomorphism, so that $F$ lies in the image of $f_\ast$ up to isomorphism.

*Mono.* The functor $f_\ast f^\ast$ keeps products and the diagonal, and $\eta_{F \times F} = \eta_F \times \eta_F$. So the kernel pair of $\eta_F$ is $\eta_{F \times F}^{-1} (f_\ast f^\ast \Delta_F) = \overline{\Delta}_F$, the closure for $j$. A sheaf is separated, so $\overline{\Delta}_F = \Delta_F$ (@prop:lawt-separated), and $\eta_F$ is a mono.

*Dense.* The counit $\varepsilon$ is an isomorphism, and $\varepsilon_{f^\ast F} \, f^\ast \eta_F = 1$, so $f^\ast \eta_F$ is an isomorphism. So $f^\ast F = f^\ast Y$ as subobjects of $f^\ast Y$, and the closure of $F$ in $Y$ is $\eta_Y^{-1} (f_\ast f^\ast F) = \eta_Y^{-1} (f_\ast f^\ast Y) = Y$.

*Iso.* The identity of $F$ extends along the dense mono $\eta_F$ to $r \colon Y \to F$ with $r \eta_F = 1$. The maps $\eta_F r$ and $1_Y$ agree on $F$, and $Y$ is a sheaf, so $\eta_F r = 1$.

So the image of $f_\ast$, closed under isomorphism, is $\mathsf{Sh}_j(\mathcal{E})$. If $f_\ast$ is an equivalence onto $\mathsf{Sh}_k(\mathcal{E})$ too, then $\mathsf{Sh}_k(\mathcal{E}) = \mathsf{Sh}_j(\mathcal{E})$, and $k = j$ by @lem:lawt-order.

2. Item 1 for the inclusion of $\mathsf{Sh}_k(\mathcal{E})$ says that its operator $j$ has $\mathsf{Sh}_j(\mathcal{E}) = \mathsf{Sh}_k(\mathcal{E})$, so $j = k$. If $e'_\ast \varphi \cong e_\ast$ for an equivalence $\varphi$, then $e_\ast$ and $e'_\ast$ have the same image up to isomorphism, so by item 1 their operators have the same sheaves and are equal. Conversely, embeddings with the same operator $j$ are both equivalent to the inclusion of $\mathsf{Sh}_j(\mathcal{E})$, by item 1.
:::

::: corollary cor:lawt-subtoposes-presheaves (Grothendieck toposes are subtoposes of presheaves) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{C}$ be a small category. The subtoposes of $\mathsf{PSh}(\mathcal{C})$ correspond to the Grothendieck topologies on $\mathcal{C}$, and the subtopos of $J$ is $\mathsf{Sh}(\mathcal{C}, J)$. A topos is a Grothendieck topos exactly when it has a geometric embedding into $\mathsf{PSh}(\mathcal{C})$ for some small $\mathcal{C}$.
:::

::: proof
By @thm:lawt-embedding the subtoposes correspond to the operators, and by @thm:lawt-grothendieck the operators correspond to the topologies. For $j$ with the topology $J_j$, the $j$-sheaves are the $J_j$-sheaves (@prop:lawt-sheaves-presheaves). A Grothendieck topos is equivalent to some $\mathsf{Sh}(\mathcal{C}, J)$ (@def:shfs-grothendieck-topos), and this equivalence followed by the inclusion is an embedding. Conversely, a topos with an embedding into $\mathsf{PSh}(\mathcal{C})$ is equivalent to $\mathsf{Sh}_j(\mathsf{PSh}(\mathcal{C})) = \mathsf{Sh}(\mathcal{C}, J_j)$ by @thm:lawt-embedding.
:::

The proof uses no part of Giraud's theorem. A subtopos is more than a topos up to equivalence. The topos of graphs has four subtoposes. For $1_\Omega$ it is all graphs, for $\neg\neg$ the complete graphs, and for $v \vee {-}$ the graphs with one vertex. For $\top \, !_\Omega$ it is only the graphs with one vertex and one edge. The second and the third are both equivalent to $\mathsf{Set}$, by the vertices and by the edges. They are different parts of the topos of graphs.

::: check chk:lawt-sheaf-topos
For the operator $v \vee {-}$ on graphs, list the closed sieves on $V$ and on $E$, and draw $\Omega_j$ as a graph. Check that it is a graph with one vertex, as each sheaf for $v \vee {-}$ must be.
:::
