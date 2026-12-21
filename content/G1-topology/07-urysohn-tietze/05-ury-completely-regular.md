---
title: Completely regular spaces
---

The Urysohn lemma separates two closed sets by a function in a normal space. Normality is a strong condition, and it fails for subspaces and products, as Chapter 6 showed. A weaker condition asks for a function only between a point and a closed set. It passes to subspaces and products, and it is the condition that the next chapters use.

::: definition def:ury-completely-regular (Completely regular space)
A $T_1$ space $X$ is **completely regular** when for each closed set $F$ and each point $x \notin F$ there is a continuous $f \colon X \to [0, 1]$ with $f(x) = 0$ and $f = 1$ on $F$.
:::

::: lean def:ury-completely-regular
:::

Completely regular spaces are also called Tychonoff spaces, after Tychonoff, who studied them in 1930 [@tychonoff1930], and $T_{3\frac12}$ spaces, since they lie between the regular and the normal spaces.

::: proposition prop:ury-hierarchy (Completely regular spaces)
1. A normal space is completely regular.
2. A completely regular space is regular.
3. A subspace of a completely regular space is completely regular, and a product of completely regular spaces is completely regular.
:::

::: proof
1. In a $T_1$ space the point set $\{ x \}$ is closed, so @thm:ury-urysohn applies to $\{ x \}$ and $F$.

2. This is @exr:ury-cr-regular.

3. The $T_1$ property passes to subspaces and products by @prop:sax-products. Let $A$ be a subspace of $X$, let $F$ be closed in $A$ and $x \in A \setminus F$. Then $F = C \cap A$ with $C$ closed in $X$ and $x \notin C$. A function for $x$ and $C$ on $X$, restricted to $A$, is a function for $x$ and $F$.

For a product $X = \prod_i X_i$, let $F$ be closed and $x \notin F$. The open set $X \setminus F$ contains a basic open set $\prod_i U_i$ that holds $x$, with $U_i = X_i$ for $i$ outside a finite set $K$. If $K$ is empty, then $F$ is empty and $f = 0$ will do. Otherwise, for each $k \in K$ choose a continuous $f_k \colon X_k \to [0, 1]$ with $f_k(x_k) = 0$ and $f_k = 1$ on $X_k \setminus U_k$, and put $f(y) = \max_{k \in K} f_k(y_k)$. It is continuous by @exr:tmap-subbasis-order, and $f(x) = 0$. A point $y \in F$ is not in $\prod_i U_i$, so $y_k \notin U_k$ for some $k \in K$, and $f(y) = 1$.
:::

::: lean prop:ury-hierarchy
:::

So a subspace of a normal space is completely regular, even when it is not normal. All four inclusions in @fig:ury-hierarchy are strict.

- The Sorgenfrey line $\mathbb{R}_{\ell}$ is normal, so its square $\mathbb{R}_{\ell}^2$ is completely regular by part 3. It is not normal by @prop:sax-sorgenfrey-plane. @exr:ury-sorgenfrey-cr gives a direct proof that $\mathbb{R}_{\ell}$ is completely regular.
- The Moore plane is completely regular, by @exr:ury-moore-cr, and it is not normal by @prop:sax-moore-plane.
- There are regular spaces that are not completely regular. Hewitt gave in 1946 a regular space with more than one point on which each continuous function to $\mathbb{R}$ is constant [@hewitt1946]. Such a space has too few functions to separate its points from its closed sets. The construction is long, and we do not give it.

::: figure fig:ury-hierarchy {fig=g1-ury-hierarchy width=0.85}
The classes of spaces as nested boxes, from the Hausdorff spaces outside to the metrizable spaces inside. Each band holds spaces of the outer class that are not in the inner one. From the outside in, they are $\mathbb{R}$ with the $K$-topology of @ex:sax-k-line, Hewitt's space, the Sorgenfrey plane and the Moore plane, the space $[0, \omega_1)$ and the Sorgenfrey line, and the line $\mathbb{R}$.
:::

Completely regular spaces have a description that uses no functions at all. A cube $[0, 1]^J$, the product of copies of $[0, 1]$ indexed by a set $J$, is completely regular by @prop:ury-hierarchy, and so is each of its subspaces. The converse also holds.

::: theorem thm:ury-cube-embedding (Embedding in a cube)
A space $X$ is completely regular exactly when it is homeomorphic to a subspace of a cube $[0, 1]^J$ for some set $J$.
:::

For the hard direction, let $J$ be the set of all continuous functions $f \colon X \to [0, 1]$, and map $X$ to $[0, 1]^J$ by $e(x) = (f(x))_{f \in J}$. The map $e$ is continuous by @thm:spq-product-universal, since each coordinate is continuous. Complete regularity makes $e$ injective and an embedding. @exr:ury-cube-proof asks for the details.

Chapter 9 proves that $[0, 1]^J$ is compact. Then the theorem says that the completely regular spaces are the subspaces of the compact Hausdorff spaces. Chapter 10 uses the same map with a countable family of functions and the cube $[0, 1]^{\mathbb{N}}$, the Hilbert cube, which is a metric space. This is the idea of the Urysohn metrization theorem.

::: check chk:ury-completely-regular
1. Why does part 1 of @prop:ury-hierarchy need the $T_1$ property?
2. Is $\mathbb{R}$ with the $K$-topology of @ex:sax-k-line completely regular?
3. In the map $e$ of @thm:ury-cube-embedding, which coordinate of $e(x)$ differs from that of $e(y)$ when $x \ne y$?
:::
