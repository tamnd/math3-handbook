---
title: "The structure theorem"
---

A graph of groups gives a group and a tree. Now we start with a group on a tree and read off the graph of groups.

## From the tree back to the group

Let $G$ act without inversions on a tree $T$, with directions that $G$ keeps. Let $Y = G \backslash T$. We choose three things.

- *Vertices.* Let $T_0$ be a subtree as in @lem:bsth-lift. Its image $Y_0$ is a maximal tree of $Y$. For a vertex $v$ of $Y$ let $\tilde{v}$ be the vertex of $T_0$ over it, and $G_v$ the stabilizer of $\tilde{v}$.
- *Edges.* For an edge $e$ of $Y$ let $\tilde{e}$ be an edge of $T$ over it that starts in $T_0$. For $e$ in $Y_0$ we take the edge in $T_0$. Let $G_e$ be the stabilizer of $\tilde{e}$.
- *Elements.* The end of $\tilde{e}$ lies in the orbit of $\tilde{w}$ for $w = e_+$. Choose $t_e \in G$ such that it is $t_e\tilde{w}$, with $t_e = 1$ for $e$ in $Y_0$.

Now $G_e$ fixes the start of $\tilde{e}$, so $\alpha_e \colon G_e \to G_{e_-}$ can be the inclusion. It also fixes $t_e\tilde{w}$, so $\omega_e(c) = t_e^{-1}ct_e$ lies in $G_{e_+}$. This is a graph of groups $(\mathcal{G}, Y)$, and the relations @eq:bsth-relations hold in $G$. So there is a homomorphism $\Phi \colon \pi_1(\mathcal{G}, Y_0) \to G$ that is the inclusion on each $G_v$ and sends the letter $t_e$ to the element $t_e$.

::: theorem thm:bsth-structure (Structure theorem) {lean="none: Mathlib has no graphs of groups"}
$\Phi$ is an isomorphism, and $T$ is isomorphic to the Bass-Serre tree $T(\mathcal{G})$. In particular, if $G \backslash T$ is an edge $e$ with two different ends, then $G = G_{e_-} *_{G_e} G_{e_+}$. If it is a loop, then $G$ is an HNN extension of $G_v$.
:::

::: proof
We write $\pi$ for $\pi_1(\mathcal{G}, Y_0)$, and define a map $f \colon T(\mathcal{G}) \to T$ by
$$ xG_v \mapsto \Phi(x)\tilde{v} , \qquad x\alpha_e(G_e) \mapsto \Phi(x)\tilde{e} . $$
It is well defined and keeps starts. It keeps ends, since $xt_eG_{e_+}$ goes to $\Phi(x)t_e\tilde{w}$, the end of $\Phi(x)\tilde{e}$. Also $f(xy) = \Phi(x)f(y)$ for $x \in \pi$.

*$f$ is injective.* By @lem:bsth-local it is enough to look at the edges at one vertex, and we may take the vertex $G_v$. Two edges that start there are $g\alpha_e(G_e)$ and $g'\alpha_{e'}(G_{e'})$ with $g, g' \in G_v$. If $g\tilde{e} = g'\tilde{e}'$, then $e = e'$ and $g^{-1}g' \in G_e$, so the edges are equal. Two edges that end there are $gt_e^{-1}\alpha_e(G_e)$ and $g't_{e'}^{-1}\alpha_{e'}(G_{e'})$ with $g, g' \in G_v$. If they have the same image, then $e = e'$ and $t_eg^{-1}g't_e^{-1} \in G_e$. So $g^{-1}g' \in \omega_e(G_e)$, and again the edges are equal.

*$f$ is surjective.* Suppose not. The image contains $T_0$, so some edge $d$ of $T$ is not in the image, but one of its ends is. After a translation by an element of $\Phi(\pi)$ this end is $\tilde{v} \in T_0$. Let $d = g\tilde{e}$ with $g \in G$. If $d$ starts at $\tilde{v}$, then $\tilde{e}$ starts at $\tilde{v}$ too, and $g \in G_v \subseteq \Phi(\pi)$. If $d$ ends at $\tilde{v} = gt_e\tilde{w}$, then $\tilde{w} = \tilde{v}$ and $gt_e \in G_v$. So again $g \in \Phi(\pi)$. In both cases $d$ is in the image, a contradiction.

*$\Phi$ is an isomorphism.* For $g \in G$ the vertex $g\tilde{v}$ is $f(xG_v) = \Phi(x)\tilde{v}$ for some $x \in \pi$. So $g \in \Phi(x)G_v \subseteq \Phi(\pi)$. If $\Phi(x) = 1$, then $f(xG_v) = \tilde{v} = f(G_v)$, so $x \in G_v$. On $G_v$ the map $\Phi$ is injective, so $x = 1$.
:::

If all stabilizers are trivial, this is @thm:bsth-free. The theorem also describes subgroups.

::: corollary cor:bsth-subgroups (Subgroups) {lean="none: Mathlib has no graphs of groups"}
Let $G = \pi_1(\mathcal{G})$, and let $H \leq G$. Then $H$ is the fundamental group of a graph of groups whose vertex groups have the form $H \cap gG_vg^{-1}$ and whose edge groups have the form $H \cap g\alpha_e(G_e)g^{-1}$. If $H \cap gG_vg^{-1} = 1$ for all $g$ and $v$, then $H$ is free.
:::

::: proof
$H$ acts on $T(\mathcal{G})$, and these are the stabilizers. The last claim is @thm:bsth-free.
:::

## Finite groups

::: proposition prop:bsth-finite (Finite groups fix a vertex) {lean="none: Mathlib has no actions on trees"}
A finite group that acts without inversions on a tree fixes a vertex. So each finite subgroup of $\pi_1(\mathcal{G})$ lies in a conjugate of a vertex group.
:::

::: proof
Take a vertex $v$. The reduced paths between the points of its orbit form a finite subtree that the group keeps. Remove all vertices of valence $1$ with their edges, and repeat this as long as at least three vertices remain. The group keeps each of these trees. At the end there is one vertex or one edge. Without inversions a vertex is fixed.
:::

For example, an element of finite order in $\mathbb{Z}/2 * \mathbb{Z}/3$ is conjugate to a power of $s$ or $u$. And a graph of torsion-free groups has a torsion-free fundamental group.

## Free products

::: theorem thm:bsth-kurosh (Kurosh subgroup theorem) {lean="none: Mathlib has no theorem on the subgroups of a free product"}
Let $G$ be the free product of groups $G_i$, $i \in I$, and let $H \leq G$. For each $i$ let $R_i$ be a set of representatives of the double cosets $HgG_i$, with $1 \in R_i$. Then there is a free subgroup $F_0 \leq H$ such that $H$ is the free product of $F_0$ and of conjugates in $H$ of the groups $H \cap gG_ig^{-1}$ with $i \in I$ and $g \in R_i$. We can arrange that the groups $H \cap G_i$ themselves are among the factors.
:::

::: proof
$G$ is the fundamental group of the following graph of groups. A centre with the trivial group is joined to one vertex for each $i$, with the group $G_i$. All edge groups are trivial. Let $T$ be its tree, and let $c$ be the vertex over the centre that is joined to all vertices $G_i$.

We apply @thm:bsth-structure to the action of $H$ on $T$. All edge groups are trivial, so the only relations are $t_e = 1$ for the edges of the maximal tree. So $H$ is the free product of the vertex groups and of the free group $F_0$ on the other letters $t_e$. The vertex groups are the stabilizers of the vertices of $T_0$. For translates of $c$ they are trivial. The vertex $gG_i$ has the stabilizer $H \cap gG_ig^{-1}$. Two vertices $gG_i$ and $g'G_i$ lie in the same orbit of $H$ exactly if $HgG_i = Hg'G_i$, and then their stabilizers are conjugate in $H$.

The vertices $G_i$ lie in different orbits, and $c$ joins them. So these vertices and $c$ form a subtree with at most one vertex of each orbit, and we can choose $T_0$ so that it contains them.
:::

This is the **Kurosh subgroup theorem**. For example, let $H$ be the kernel of the map $\mathbb{Z}/2 * \mathbb{Z}/3 \to \mathbb{Z}/2 \times \mathbb{Z}/3$. The map is injective on both factors, so $H$ meets all their conjugates only in $1$. So $H$ is free.

::: check chk:bsth-structure
1. Let $G$ act on a tree with one orbit of vertices and two orbits of edges, and let the stabilizers of the edges be trivial. Which form has $G$?
2. Let $H$ be the kernel of the map $\mathbb{Z}/2 * \mathbb{Z}/2 * \mathbb{Z}/2 \to \mathbb{Z}/2$ that is injective on each factor. Which group is $H$?
3. Is $\mathbb{Z}^2$ a subgroup of a free product of finite groups?
:::
