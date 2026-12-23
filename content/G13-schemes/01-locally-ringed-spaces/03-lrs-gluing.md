---
title: Gluing sheaves
---

## Morphisms glue

For an open set $U \subseteq X$ the restriction $\mathcal{F}|_U$ is the sheaf on $U$ with the same sections, $\mathcal{F}|_U(W) = \mathcal{F}(W)$ for $W \subseteq U$ (@ex:shv-images).

::: lemma lem:lrs-glue-maps (Morphisms of sheaves glue) {lean="none: the proof is long and is left to a later pass"}
Let $X = \bigcup_i U_i$ be an open cover, and let $\mathcal{F}$ and $\mathcal{G}$ be sheaves on $X$. Let $\varphi_i : \mathcal{F}|_{U_i} \to \mathcal{G}|_{U_i}$ be morphisms that agree on all $U_i \cap U_j$. Then there is exactly one morphism $\varphi : \mathcal{F} \to \mathcal{G}$ with $\varphi|_{U_i} = \varphi_i$ for all $i$. If all $\varphi_i$ are isomorphisms, then so is $\varphi$.
:::

::: proof
Let $s \in \mathcal{F}(W)$. The sections $\varphi_i(s|_{W \cap U_i})$ agree on overlaps. So there is exactly one section $\varphi_W(s) \in \mathcal{G}(W)$ that restricts to all of them, and no other choice is possible. Sections with equal restrictions to a cover are equal, so the maps $\varphi_W$ commute with restrictions, and for groups and rings they are homomorphisms. If the $\varphi_i$ are isomorphisms, their inverses glue to an inverse of $\varphi$.
:::

## Gluing data

Let $X = \bigcup_{i \in I} U_i$ be an open cover. We write $U_{ij} = U_i \cap U_j$ and $U_{ijl} = U_i \cap U_j \cap U_l$.

::: definition def:lrs-gluing-data (Gluing data for sheaves) {lean="none: the definition is left to a later pass, with the results that use it"}
**Gluing data for sheaves** on the cover $(U_i)$ are a sheaf $\mathcal{F}_i$ on $U_i$ for each $i$, and an isomorphism $\varphi_{ij} : \mathcal{F}_i|_{U_{ij}} \to \mathcal{F}_j|_{U_{ij}}$ for each pair $(i, j)$, such that
$$ \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \quad \text{on } U_{ijl} $$ {#eq:lrs-cocycle}
for all $i, j, l \in I$, also when some of the indices are equal. This is the *cocycle condition* (@fig:lrs-cocycle).
:::

For $i = j = l$ the condition reads $\varphi_{ii} = \varphi_{ii} \circ \varphi_{ii}$. Since $\varphi_{ii}$ is an isomorphism, it is the identity. For $l = i$ the condition then says $\varphi_{ji} = \varphi_{ij}^{-1}$. So for a cover by two sets the data are one isomorphism $\varphi_{12}$, with no condition. The condition holds where $U_{ijl}$ is empty.

::: figure fig:lrs-cocycle {fig=g13-lrs-cocycle width=0.95}
The cocycle condition. Left: three open sets with a triple overlap $U_{123}$. Right: over $U_{123}$ the way from $\mathcal{F}_1$ to $\mathcal{F}_3$ through $\mathcal{F}_2$ must give the same as the direct way.
:::

::: theorem thm:lrs-glue-sheaves (Gluing of sheaves) {lean="none: the statement uses the gluing of sheaves, which this library has not stated yet"}
Let $(\mathcal{F}_i, \varphi_{ij})$ be gluing data for sheaves of sets, of abelian groups or of rings on the cover $X = \bigcup_i U_i$.

1. There are a sheaf $\mathcal{F}$ on $X$ and isomorphisms $\psi_i : \mathcal{F}|_{U_i} \to \mathcal{F}_i$ with $\psi_j = \varphi_{ij} \circ \psi_i$ on $U_{ij}$ for all $i, j$.
2. If $(\mathcal{F}', \psi_i')$ is another such pair, then there is exactly one isomorphism $\theta : \mathcal{F} \to \mathcal{F}'$ with $\psi_i' \circ \theta = \psi_i$ on $U_i$ for all $i$.
:::

::: proof
*The construction.* For an open set $W$ let
$$ \mathcal{F}(W) = \Bigl\{ (s_i) \in \prod_i \mathcal{F}_i(W \cap U_i) : \varphi_{ij}(s_i|_{W \cap U_{ij}}) = s_j|_{W \cap U_{ij}} \text{ for all } i, j \Bigr\} , $$ {#eq:lrs-glued}
with restriction in each entry. For groups or rings this is a subgroup or a subring of the product.

*It is a sheaf.* Let $W = \bigcup_a W_a$, and let $s^a = (s^a_i)_i \in \mathcal{F}(W_a)$ agree on all $W_a \cap W_b$. For a fixed $i$ there is exactly one $s_i \in \mathcal{F}_i(W \cap U_i)$ that restricts to all $s^a_i$, since $\mathcal{F}_i$ is a sheaf. The two sections $\varphi_{ij}(s_i)$ and $s_j$ over $W \cap U_{ij}$ have the same restrictions to the sets $W_a \cap U_{ij}$, so they are equal. Hence $(s_i)$ is in $\mathcal{F}(W)$, and it is the only element with the restrictions $s^a$.

*The isomorphisms $\psi_i$.* Fix $i$, let $W \subseteq U_i$, and let $\psi_i$ send $(s_j)_j$ to $s_i$. It is injective, since $W \cap U_j = W \cap U_{ij}$ and so $s_j = \varphi_{ij}(s_i|_{W \cap U_j})$ for each $j$. To see that it is onto, take $t \in \mathcal{F}_i(W)$ and define $s_j = \varphi_{ij}(t|_{W \cap U_j})$ for each $j$. Then $s_i = t$, since $\varphi_{ii}$ is the identity. On $W \cap U_{jl}$, which lies in $U_{ijl}$, we have by @eq:lrs-cocycle
$$ \varphi_{jl}(s_j) = \varphi_{jl}(\varphi_{ij}(t)) = \varphi_{il}(t) = s_l . $$
So $(s_j)$ is in $\mathcal{F}(W)$, and $\psi_i$ is an isomorphism. The equation $\psi_j = \varphi_{ij} \circ \psi_i$ is the condition in @eq:lrs-glued.

*Uniqueness.* On $U_i$ the morphism $\theta$ must be $\theta_i = (\psi_i')^{-1} \circ \psi_i$. On $U_{ij}$ we have $\theta_j = (\varphi_{ij} \circ \psi_i')^{-1} \circ (\varphi_{ij} \circ \psi_i) = \theta_i$. By @lem:lrs-glue-maps the $\theta_i$ glue to exactly one $\theta$, which is an isomorphism.
:::

Without the cocycle condition the set in @eq:lrs-glued is still a sheaf, but the maps $\psi_i$ can fail to be onto. For the smallest case let $X$ be one point, $U_1 = U_2 = U_3 = X$ and $\mathcal{F}_i = \mathbb{Z}$, with $\varphi_{12} = \varphi_{23} = 1$ and $\varphi_{13} = -1$. A family has $s_1 = s_2 = s_3$ and $s_3 = -s_1$, so only $0$ is left.

## Two sheaves on a circle

::: example ex:lrs-twisted (The constant sheaf and its twisted form)
Cover a circle $X$ by two open arcs $U_1$ and $U_2$. Their intersection has two components $P$ and $Q$. On each arc take the constant sheaf $\underline{\mathbb{Z}}$. An isomorphism $\varphi_{12}$ on $P \cup Q$ is a sign on $P$ and a sign on $Q$, since $P$ and $Q$ are connected and $1$ and $-1$ are the automorphisms of the group $\mathbb{Z}$. The two cases are in @fig:lrs-twisted.

1. The signs $+1$ and $+1$ give the constant sheaf $\underline{\mathbb{Z}}$ on the circle. A global section is a pair $(m, n)$ of integers, $m$ on $U_1$ and $n$ on $U_2$, with $n = m$. So $\Gamma(X, \underline{\mathbb{Z}}) \cong \mathbb{Z}$.
2. The signs $+1$ on $P$ and $-1$ on $Q$ give a sheaf $\mathcal{T}$. A global section is a pair $(m, n)$ with $n = m$ from $P$ and $n = -m$ from $Q$. So $2m = 0$, and the only global section of $\mathcal{T}$ is $0$.

The two sheaves are isomorphic on $U_1$ and on $U_2$, and all their stalks are $\mathbb{Z}$. But they are not isomorphic, since their global sections differ. This does not contradict @thm:shv-stalks-iso: no morphism $\underline{\mathbb{Z}} \to \mathcal{T}$ is bijective on all stalks.
:::

::: figure fig:lrs-twisted {fig=g13-lrs-twisted width=0.95}
The sheets $-1$, $0$ and $1$ of the two sheaves over a circle. Left: in $\underline{\mathbb{Z}}$ each sheet closes up after one turn and is a global section. Right: in $\mathcal{T}$ the sheet $1$ continues to the sheet $-1$, and the two close up after two turns. Only the sheet $0$ is a global section. The green curve never meets the sheet $0$. The crossings come from drawing it in the plane.
:::

## The support of a section

::: definition def:lrs-support (Support of a section) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $\mathcal{F}$ be a sheaf of abelian groups and $s \in \mathcal{F}(U)$. The **support of a section** $s$ is the set $\operatorname{supp} s = \{ x \in U : s_x \ne 0 \}$.
:::

::: proposition prop:lrs-support (The support is closed) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{F}$ be a sheaf of abelian groups on $X$ and $s \in \mathcal{F}(U)$. Then $\operatorname{supp} s$ is closed in $U$, and $U \setminus \operatorname{supp} s$ is the largest open subset of $U$ on which $s$ is $0$. In particular $s = 0$ exactly when $\operatorname{supp} s = \varnothing$.
:::

::: proof
If $s_x = 0$, then $s|_W = 0$ for some open $W$ with $x \in W \subseteq U$, by the definition of a germ. Then $s_y = 0$ for all $y \in W$, so $U \setminus \operatorname{supp} s$ is open. All germs of $s$ on it are $0$, so $s$ is $0$ there by @prop:shv-germs-equal. If $s$ is $0$ on an open set $V \subseteq U$, then its germs at the points of $V$ are $0$, so $V$ does not meet the support.
:::

The support is not the set where a function has nonzero values. The function $x$ on $\mathbb{R}$ is $0$ at the origin, but it is not $0$ on any interval around it. So $\operatorname{supp} x = \mathbb{R}$.

::: check chk:lrs-gluing
1. Cover the circle by three arcs such that any two of them meet in one arc and no point is in all three. How many conditions does @eq:lrs-cocycle give for three different indices? When does a choice of three signs give a sheaf that is isomorphic to $\underline{\mathbb{Z}}$?
2. In @ex:lrs-twisted replace $\mathbb{Z}$ by a field $k$ with $1 + 1 \ne 0$. What are the global sections of the twisted sheaf?
3. Let $\mathcal{F}$ be the skyscraper sheaf at the point $0$ of $\mathbb{R}$ with the value $\mathbb{Z}$, and let $s \in \mathcal{F}(\mathbb{R})$ be $1$. What is $\operatorname{supp} s$?
:::
