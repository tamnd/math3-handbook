---
title: Maps between worlds
---

A continuous map $h \colon X \to Y$ moves sheaves in two directions. F6 built the direct image $h_\ast \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ and the inverse image $h^{-1} \colon \mathsf{Sh}(Y) \to \mathsf{Sh}(X)$, and it proved $h^{-1} \dashv h_\ast$ (@def:shv-images, @thm:shv-image-adjunction). This chapter takes the pair $h^{-1} \dashv h_\ast$ as the model of a map between two toposes. The map goes in the direction of $h$, which is the direction of the direct image.

## A point and its stalk

A point $x$ of $X$ is a continuous map $x \colon 1 \to X$ from the space with one point. A sheaf on $1$ is a set, so $\mathsf{Sh}(1) \simeq \mathsf{Set}$. The inverse image of a sheaf $F$ along $x$ is the sheafification of the presheaf $U \mapsto \operatorname{colim}_{V \supseteq x(U)} F(V)$ on $1$. On the open set $1$ this colimit is the stalk $F_x$ (@def:shv-stalk). On the open set $\varnothing$ the smallest $V$ is $\varnothing$, so the colimit is $F(\varnothing) = 1$. This presheaf is already a sheaf. So $x^{-1} F = F_x$. The direct image of a set $A$ is the sheaf $U \mapsto A$ for $x \in U$ and $U \mapsto 1$ for $x \notin U$. This is the skyscraper sheaf $x_\ast A$ of @def:shv-skyscraper. So the stalk functor has a right adjoint, and a point of $X$ gives a map of toposes $\mathsf{Set} \to \mathsf{Sh}(X)$.

This suggests a definition. A point of a topos $\mathcal{E}$ should be a map $\mathsf{Set} \to \mathcal{E}$, that is, a functor $\mathcal{E} \to \mathsf{Set}$ with a right adjoint, that keeps finite limits. Section 7.6 shows that for a sober space the isomorphism classes of points in this sense are the points of the space. For other toposes the new definition finds points that no space has.

## Two points of the topos of graphs

Recall the category $\mathbb{G}$ with the objects $V$ and $E$ and the arrows $s, t \colon V \to E$. A presheaf $X$ on $\mathbb{G}$ is a graph. It has two natural ways to be seen from a single point: by its set $X(V)$ of vertices, and by its set $X(E)$ of edges.

Let $i \colon 1 \to \mathbb{G}$ pick $V$. Then $i^\ast X = X(V)$, and @thm:pshf-change-of-base gives the right adjoint $i_\ast$. By @ex:pshf-vertices, $i_\ast S$ is the graph $K(S)$ with the vertices $S$ and one edge from $a$ to $b$ for each pair $(a, b)$. So $\operatorname{ev}_V = i^\ast$ is the inverse image of a map $\mathsf{Set} \to \mathsf{PSh}(\mathbb{G})$. It keeps all limits and colimits, since these are computed at each stage.

Now let $j \colon 1 \to \mathbb{G}$ pick $E$. Then $j^\ast X = X(E)$. The formula of @thm:pshf-change-of-base gives $j_\ast S(V) = \operatorname{Hom}(j^\ast \mathsf{y}(V), S)$, and $j^\ast \mathsf{y}(V) = \mathbb{G}(E, V)$ is empty. So $j_\ast S$ has one vertex. Its edges are the maps from $j^\ast \mathsf{y}(E) = \{1_E\}$ to $S$, so $j_\ast S$ is one vertex with one loop for each element of $S$.

The source of an edge gives a map $\sigma_X \colon X(E) \to X(V)$, $e \mapsto e \cdot s$, and a map of graphs keeps sources. So $\sigma$ is a natural transformation $\operatorname{ev}_E \Rightarrow \operatorname{ev}_V$ between the inverse images. The target gives a second one. @fig:gmor-opening draws both. Section 7.6 proves that the topos of graphs has no other point, up to isomorphism. It also proves that $\sigma$, the map of the targets and the identities are the only transformations between these two.

Section 7.2 defines geometric morphisms and their transformations. Sections 7.3 and 7.4 describe the geometric morphisms into a presheaf topos by flat functors and by three filtering conditions. Section 7.5 adds a topology and treats frames. Sections 7.6 to 7.8 study points: their computation, toposes with enough points and without points, and the theorem of Deligne. Section 7.9 treats torsors and étale morphisms.

::: check chk:gmor-opening
Let $X = \mathsf{y}(E)$, the graph with two vertices and one edge between them. Compute $\operatorname{ev}_V X$, $\operatorname{ev}_E X$ and the two maps $\sigma_X$ and $\tau_X$. Then describe the graph $i_\ast \{a, b\}$.
:::
