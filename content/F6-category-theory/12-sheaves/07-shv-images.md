---
title: Direct and inverse images
---

This section moves sheaves along a continuous map $f \colon X \to Y$. Sheaves on $X$ are pushed forward by preimages of open sets, sheaves on $Y$ are pulled back by germs, and the two functors are adjoint.

## The two functors

::: definition def:shv-images (Direct and inverse image)
Let $f \colon X \to Y$ be continuous. For a sheaf $F$ on $X$, the **direct image of a sheaf** $f_\ast F$ is the sheaf on $Y$ with $f_\ast F(V) = F(f^{-1}(V))$ and the restriction maps of $F$. For a sheaf $G$ on $Y$, the **inverse image of a sheaf** $f^{-1} G$ is the sheafification of the presheaf
$$ P(U) = \operatorname{colim}_{V \supseteq f(U)} G(V) , $$ {#eq:shv-inverse-image}
with the colimit over the open sets $V$ of $Y$ that contain $f(U)$, ordered by reversed inclusion.
:::

::: lean def:shv-images
:::

The sets $f^{-1}(V)$ are open since $f$ is continuous (@def:tmap-continuous), and the preimages of a cover of $V$ cover $f^{-1}(V)$, so $f_\ast F$ is a sheaf. The colimit in @eq:shv-inverse-image is filtered, as for a stalk. For each open $V \ni f(x)$, the open set $f^{-1}(V)$ contains $x$ and $f(f^{-1}(V)) \subseteq V$. So the double colimit for the stalk of $P$ at $x$ is the colimit over the $V \ni f(x)$, and the stalks of $P$, and by @thm:shv-sheafification those of $f^{-1} G$, are
$$ (f^{-1} G)_x \cong G_{f(x)} . $$ {#eq:shv-inverse-stalk}
In terms of étalé spaces, $f^{-1} G$ is the sheaf of the continuous sections of the map from $\{ (x, g) : g \in G_{f(x)} \} \subseteq X \times \operatorname{Et}(G)$ to $X$.

::: theorem thm:shv-image-adjunction (Inverse image is left adjoint to direct image)
For a continuous map $f \colon X \to Y$, the inverse image $f^{-1} \colon \mathsf{Sh}(Y) \to \mathsf{Sh}(X)$ is left adjoint to the direct image $f_\ast \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ (@def:adj-adjunction).
:::

::: proof
Let $G$ be a sheaf on $Y$ and $F$ a sheaf on $X$. By @def:shv-sheafification, morphisms $f^{-1} G \to F$ match morphisms of presheaves $P \to F$. By the universal property of the colimit, such a morphism is a family of maps $\alpha_{U, V} \colon G(V) \to F(U)$ for $f(U) \subseteq V$, compatible with the restrictions in $U$ and in $V$. A morphism $G \to f_\ast F$ is a family of maps $\beta_V \colon G(V) \to F(f^{-1}(V))$, natural in $V$. Now $f(U) \subseteq V$ holds exactly when $U \subseteq f^{-1}(V)$. So $\beta$ gives $\alpha_{U, V}(t) = \beta_V(t)|_U$, and $\alpha$ gives $\beta_V = \alpha_{f^{-1}(V), V}$. The two assignments are inverse, and natural in $F$ and $G$.
:::

::: lean thm:shv-image-adjunction
:::

@fig:shv-images draws the two functors and checks the adjunction in a small case.

::: figure fig:shv-images {fig=f6-shv-images width=0.95}
Direct and inverse image along a continuous map. Left: a continuous map $f \colon X \to Y$ gives the direct image $f_\ast \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ and the inverse image $f^{-1} \colon \mathsf{Sh}(Y) \to \mathsf{Sh}(X)$, with $f^{-1} \dashv f_\ast$. Right: for the map $f$ from the discrete space $\{p, q\}$ to a point, a sheaf $F$ on $\{p, q\}$ is a pair of sets, and $f_\ast F = F(p) \times F(q)$. For $|A| = 2$, $|F(p)| = 2$ and $|F(q)| = 3$, the program counts $2^2 \cdot 3^2 = 36$ morphisms $f^{-1} A \to F$ and $6^2 = 36$ maps $A \to f_\ast F$, and checks that the bijection of the adjunction matches them.
:::

::: example ex:shv-images (Three pairs of images)
1. *An open subset.* For the inclusion $j \colon U \to X$ of an open set, $j_\ast F(V) = F(V \cap U)$. For $W \subseteq U$ open, $W$ is the smallest open set of $X$ that contains $W$, so $j^{-1} G(W) = G(W)$, the restriction of $G$ to the open subsets of $U$.
2. *A map to a point.* For $f \colon X \to \{\ast\}$, $f_\ast F$ is the set $F(X)$ of the global sections. The presheaf of @eq:shv-inverse-image is the constant presheaf $P_A$, so $f^{-1} A = \underline{A}$ by @prop:shv-constant. The adjunction says that a morphism $\underline{A} \to F$ is a map $A \to F(X)$, as in @fig:shv-images.
3. *A point.* For the inclusion $i \colon \{x\} \to X$, $i_\ast A$ is the skyscraper sheaf $x_\ast A$ of @def:shv-skyscraper, which explains its notation. By @eq:shv-inverse-stalk, $i^{-1} G = G_x$. The adjunction gives $\operatorname{Hom}(G_x, A) \cong \operatorname{Hom}(G, x_\ast A)$.
:::

For $g \colon Y \to Z$, the equality $(g \circ f)^{-1}(W) = f^{-1}(g^{-1}(W))$ gives $(g \circ f)_\ast = g_\ast \circ f_\ast$. The left adjoints then agree up to isomorphism, $(g \circ f)^{-1} \cong f^{-1} \circ g^{-1}$, since adjoints are unique up to isomorphism.

## Holomorphic functions {#sec:shv-link-n5 link=N5}

This section links the chapter to N5, and the rest of the book does not depend on it. The holomorphic functions on the open sets of $\mathbb{C}$ form a sheaf $\mathcal{O}$, since being holomorphic is a local condition, as in @prop:shv-continuous. A germ at $z_0$ is a power series in $z - z_0$ with a positive radius of convergence. By the identity theorem, a section over a connected open set is determined by its germ at one point. So, unlike that of $C$, the étalé space of $\mathcal{O}$ is Hausdorff. Analytic continuation of a germ along paths traces out a connected component of $\operatorname{Et}(\mathcal{O})$. For the germ of a logarithm at $1$, this component is the Riemann surface of the logarithm, a space over $\mathbb{C} \setminus \{0\}$ like the helix of @fig:shv-covering. The complex exponential and the winding number of @prop:shv-exponential return in N5.

G13 builds schemes from sheaves of rings, and G7 studies the regular functions on varieties, which form a sheaf. G4 works with smooth functions on manifolds, which also form a sheaf, and G5 studies covering spaces and locally constant sheaves.

::: check chk:shv-images
1. For $f \colon \{p, q\} \to \{\ast\}$ and the sheaf $F$ of the figure, what is $f^{-1} f_\ast F$?
2. For the inclusion $j$ of $(0, 1)$ into $\mathbb{R}$, what is $j_\ast \underline{\mathbb{Z}}$ over $(-1, 2)$?
3. What is the stalk of $f^{-1} G$ at $x$ when $f$ is a constant map with the value $y$?
:::
