---
title: Open pieces and gluing of spaces
---

## Open subspaces

Let $X$ be a locally ringed space and $U \subseteq X$ an open set. Then $(U, \mathcal{O}_X|_U)$ is a locally ringed space with the same stalks at the points of $U$. We call it an *open subspace* of $X$. The inclusion $j : U \to X$ is a morphism: $j^\flat$ is the restriction $\mathcal{O}_X(V) \to \mathcal{O}_X(V \cap U)$, and on stalks it is the identity. We write $f|_U$ for the composite $f \circ j$ with a morphism $f : X \to Y$.

A morphism $f : X \to Y$ with $f(X)$ inside an open set $V \subseteq Y$ is the same as a morphism $X \to V$. Indeed $f^{-1}(W) = f^{-1}(W \cap V)$ for each open $W \subseteq Y$, so $f^\flat_W$ is the restriction to $W \cap V$ followed by $f^\flat_{W \cap V}$.

::: proposition prop:lrs-glue-morphisms (Morphisms of spaces glue) {lean="none: the proof is long and is left to a later pass"}
Let $X = \bigcup_i U_i$ be an open cover of a locally ringed space, and let $Y$ be a locally ringed space. Let $f_i : U_i \to Y$ be morphisms with $f_i = f_j$ on $U_i \cap U_j$ for all $i, j$. Then there is exactly one morphism $f : X \to Y$ with $f|_{U_i} = f_i$ for all $i$.
:::

::: proof
The maps $f_i$ give one map $f : X \to Y$. It is continuous, since $f^{-1}(V)$ is the union of the open sets $f_i^{-1}(V)$. Let $h \in \mathcal{O}_Y(V)$. The functions $f_i^\flat(h)$ on the sets $f^{-1}(V) \cap U_i$ agree on overlaps. So there is exactly one function $f^\flat(h)$ on $f^{-1}(V)$ that restricts to all of them. This is the only possible choice, and it gives ring homomorphisms that commute with restrictions. At $x \in U_i$ we have $f^\flat_x = (f_i^\flat)_x$, which is a local homomorphism.
:::

So for a fixed $Y$ the rule $U \mapsto \{\text{morphisms } U \to Y\}$ is a sheaf of sets on $X$.

## Gluing spaces

*Gluing data for locally ringed spaces* consist of

- a locally ringed space $X_i$ for each $i$ in an index set $I$,
- an open subset $U_{ij} \subseteq X_i$ for each pair $(i, j)$, with $U_{ii} = X_i$,
- an isomorphism $\varphi_{ij} : U_{ij} \to U_{ji}$ of locally ringed spaces for each pair,

such that for all $i, j, l \in I$
$$ \varphi_{ij}(U_{ij} \cap U_{il}) = U_{ji} \cap U_{jl} \quad \text{and} \quad \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \ \text{ on } U_{ij} \cap U_{il} . $$ {#eq:lrs-space-cocycle}
As for sheaves, the second condition gives $\varphi_{ii} = \mathrm{id}$ and $\varphi_{ji} = \varphi_{ij}^{-1}$. The first condition makes the composite on the right side defined.

::: theorem thm:lrs-glue-spaces (Gluing of locally ringed spaces) {lean="none: the statement uses the gluing of locally ringed spaces, which this library has not stated yet"}
Let gluing data $(X_i, U_{ij}, \varphi_{ij})$ with @eq:lrs-space-cocycle be given.

1. There are a locally ringed space $X$ and morphisms $\psi_i : X_i \to X$ such that $\psi_i$ is an isomorphism from $X_i$ to an open subspace of $X$, the sets $\psi_i(X_i)$ cover $X$, $\psi_i(U_{ij}) = \psi_i(X_i) \cap \psi_j(X_j)$, and $\psi_i = \psi_j \circ \varphi_{ij}$ on $U_{ij}$.
2. Let $Y$ be a locally ringed space, and let $f_i : X_i \to Y$ be morphisms with $f_i = f_j \circ \varphi_{ij}$ on $U_{ij}$ for all $i, j$. There is exactly one morphism $f : X \to Y$ with $f \circ \psi_i = f_i$ for all $i$.
3. The space $X$ with the $\psi_i$ is unique up to a unique isomorphism that respects the $\psi_i$.
:::

::: proof
*The set.* On the disjoint union of the $X_i$, let $x \in X_i$ be equivalent to $y \in X_j$ if $x \in U_{ij}$ and $y = \varphi_{ij}(x)$. This relation is reflexive and symmetric, since $\varphi_{ii} = \mathrm{id}$ and $\varphi_{ji} = \varphi_{ij}^{-1}$. For transitivity let $y = \varphi_{ij}(x)$ and $z = \varphi_{jl}(y)$. Then $y \in U_{ji} \cap U_{jl} = \varphi_{ij}(U_{ij} \cap U_{il})$. Since $\varphi_{ij}$ is injective, $x \in U_{il}$, and $\varphi_{il}(x) = \varphi_{jl}(\varphi_{ij}(x)) = z$. Let $X$ be the set of the classes, and let $\psi_i : X_i \to X$ send $x$ to its class.

The map $\psi_i$ is injective, since $\varphi_{ii}$ is the identity. The images cover $X$. A class is in $\psi_i(X_i)$ and in $\psi_j(X_j)$ exactly when it has a representative in $U_{ij}$, and $\psi_i = \psi_j \circ \varphi_{ij}$ on $U_{ij}$.

*The topology.* Call $W \subseteq X$ open if $\psi_i^{-1}(W)$ is open in $X_i$ for all $i$. This is a topology, and the $\psi_i$ are continuous. For an open set $V \subseteq X_i$, the set $\psi_j^{-1}(\psi_i(V)) = \varphi_{ij}(V \cap U_{ij})$ is open in $U_{ji}$, and so in $X_j$, for each $j$. So $\psi_i(V)$ is open in $X$. Hence $\psi_i$ is a homeomorphism from $X_i$ to the open set $X_i' = \psi_i(X_i)$.

*The sheaf.* On $X_i'$ we have the sheaf of rings $\mathcal{O}_i = (\psi_i)_\ast \mathcal{O}_{X_i}$. On $X_i' \cap X_j'$ the pullback of functions along $\varphi_{ij}$ is an isomorphism of sheaves of rings $\theta_{ji} : \mathcal{O}_j \to \mathcal{O}_i$. Pullback reverses the order of a composite. So $\varphi_{il} = \varphi_{jl} \circ \varphi_{ij}$ gives $\theta_{li} = \theta_{ji} \circ \theta_{lj}$ on $X_i' \cap X_j' \cap X_l'$. This is the cocycle condition @eq:lrs-cocycle for the sheaves $\mathcal{O}_i$. By @thm:lrs-glue-sheaves there is a sheaf of rings $\mathcal{O}_X$ on $X$ with isomorphisms $\mathcal{O}_X|_{X_i'} \cong \mathcal{O}_i$ that are compatible with the $\theta_{ji}$. So $\psi_i$ is an isomorphism of ringed spaces from $X_i$ to $X_i'$, and $\psi_i = \psi_j \circ \varphi_{ij}$ holds as an equation of morphisms. Each stalk of $\mathcal{O}_X$ is isomorphic to a stalk of some $\mathcal{O}_{X_i}$, so it is a local ring.

*Morphisms.* In part 2 the morphisms $f_i \circ \psi_i^{-1} : X_i' \to Y$ agree on overlaps, because $f_i = f_j \circ \varphi_{ij}$. By @prop:lrs-glue-morphisms they glue to exactly one $f$. This used only the properties in part 1. So for another space $X'$ with these properties there are unique morphisms $X \to X'$ and $X' \to X$ that respect the maps from the $X_i$. The composites respect these maps too, so they are the identities.
:::

@fig:lrs-glue shows the case of two pieces. There @eq:lrs-space-cocycle follows from $\varphi_{21} = \varphi_{12}^{-1}$.

::: figure fig:lrs-glue {fig=g13-lrs-glue width=0.95}
Two locally ringed spaces with isomorphic open pieces, and the glued space $X$. A function on $X$ is a pair of functions $a$ on $X_1$ and $b$ on $X_2$ with $a = \varphi_{12}^\flat(b)$ on $U_{12}$.
:::

## Two gluings along one open point

::: example ex:lrs-disjoint-union (Disjoint union)
If all $U_{ij}$ with $i \ne j$ are empty, then $X$ is the *disjoint union* of the $X_i$, with $\Gamma(X, \mathcal{O}_X) = \prod_i \Gamma(X_i, \mathcal{O}_{X_i})$. Two copies of the point $(\{\ast\}, k)$ give the finite set with two points and the ring $k \times k$.
:::

::: example ex:lrs-two-gluings (Three points, two spaces)
Let $X_1 = \{s_1, \eta_1\}$ be the space of @ex:lrs-two-point for the ring $R_1 \subseteq k(t)$ of the rational functions that are defined at $t = 0$. Let $X_2 = \{s_2, \eta_2\}$ be a second copy with $R_2 \subseteq k(u)$ and $u = 0$. The open pieces are $U_{12} = \{\eta_1\}$ and $U_{21} = \{\eta_2\}$. An isomorphism between them is an isomorphism of fields $k(u) \to k(t)$. In both cases below, the glued space has two closed points $s_1$, $s_2$ and one open point $\eta$.

1. *Take $u \mapsto t$.* A global function is a pair $(a, b)$ with $a = b$ in $k(t)$. So $\Gamma(X, \mathcal{O}_X) = R_1$, and every function has the same value at $s_1$ and at $s_2$.
2. *Take $u \mapsto 1/t$.* A global function is a rational function $a(t)$ that is defined at $t = 0$ and for which $a(1/u)$ is defined at $u = 0$. For example, $1/(1 + t)$ has the value $1$ at $s_1$ and $0$ at $s_2$.

The two spaces have homeomorphic topological spaces and isomorphic stalks. But they are not isomorphic, since only in the second one can a global function take the values $1$ and $0$ at the two closed points. Chapter 3 glues lines in the same two ways, to the line with two origins and to the projective line.
:::

::: check chk:lrs-open
1. In the proof of @thm:lrs-glue-spaces, where do we use that each $U_{ij}$ is open in $X_i$?
2. Let $X$ be glued from $X_1$ and $X_2$ along $U_{12} \cong U_{21}$. Write $\Gamma(X, \mathcal{O}_X)$ as the kernel of a homomorphism of abelian groups.
3. Take three pieces $X_1 = X_2 = X_3$, each a point with the ring $\mathbb{C}$, and $U_{ij} = X_i$ for all $i, j$. Let $\varphi_{12}^\flat$ and $\varphi_{23}^\flat$ be the complex conjugation. What must $\varphi_{13}^\flat$ be?
:::
