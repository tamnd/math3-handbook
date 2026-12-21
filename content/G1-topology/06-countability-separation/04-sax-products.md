---
title: Subspaces and products
---

Most properties of this chapter pass to subspaces and to products, with care about the number of factors. Normality is the exception: it fails even for the product of two copies of the Sorgenfrey line.

::: proposition prop:sax-products (Subspaces and products)
1. The properties $T_0$, $T_1$, Hausdorff, regular, first countable and second countable pass to each subspace. Normality and the Lindelöf property pass to each closed subspace.
2. The properties $T_0$, $T_1$, Hausdorff and regular pass to each product. First countable, second countable and separable pass to each countable product.
:::

::: proof
We prove a few parts; the others are similar, and @exr:sax-subspace-regular and @exr:sax-closed-subspace-normal treat two of them. For a product $X = \prod_i X_i$ of regular spaces, let $x \in U$ with $U$ open. Then $U$ contains a basic set $\prod_i U_i$ about $x$ with $U_i = X_i$ for all $i$ outside a finite set $J$. For $i \in J$ choose an open $V_i$ with $x_i \in V_i \subseteq \overline{V_i} \subseteq U_i$, and put $V_i = X_i$ for $i \notin J$. By @prop:spq-product-closure the closure of $\prod_i V_i$ is $\prod_i \overline{V_i}$, which lies in $U$. So $X$ is regular by @prop:sax-regular-nbhd. For a countable product of second countable spaces with countable bases $\mathcal{B}_i$, the products $\prod_i B_i$ with $B_i \in \mathcal{B}_i$ for finitely many $i$ and $B_i = X_i$ for all other $i$ form a countable basis.
:::

::: lean prop:sax-products
:::

Separability does not pass to subspaces, and normality and the Lindelöf property do not pass to products. One counting argument shows all three. It compares the subsets of a closed discrete set with the subsets of a countable dense set.

::: theorem thm:sax-jones (Jones's lemma)
Let $X$ be a separable normal space, and let $D$ be a closed subset of $X$ whose subspace topology is discrete. Then $2^{|D|} \le 2^{\aleph_0}$. In particular, $|D| < \mathfrak{c}$.
:::

::: proof
Let $Q$ be a countable dense subset. Let $A \subseteq D$. Each subset of $D$ is closed in $D$, since $D$ is discrete, and so closed in $X$, since $D$ is closed. So $A$ and $D \setminus A$ are disjoint closed sets, and there are disjoint open sets $U_A \supseteq A$ and $V_A \supseteq D \setminus A$. We show that the map $A \mapsto U_A \cap Q$ is injective. Let $A \ne B$, say with a point $a \in A \setminus B$. Then $a \in U_A$, and $a \in D \setminus B \subseteq V_B$. So $U_A \cap V_B$ is a nonempty open set, and it holds a point $q \in Q$. Then $q \in U_A$, and $q \notin U_B$, since $U_B$ misses $V_B$. So $U_A \cap Q \ne U_B \cap Q$. This gives an injective map from the subsets of $D$ to the subsets of $Q$, and $|\mathcal{P}(Q)| = 2^{\aleph_0}$. If $|D| = \mathfrak{c}$, then $2^{|D|} = 2^{\mathfrak{c}} > \mathfrak{c} = 2^{\aleph_0}$ by @thm:cantor-power-set and @prop:crd-continuum, which is not possible.
:::

@fig:sax-jones shows the proof in the Moore plane below. The Sorgenfrey plane $\mathbb{R}_{\ell}^2$ is the product of two copies of the Sorgenfrey line. Its basic open sets are the squares $[a, b) \times [c, d)$.

::: proposition prop:sax-sorgenfrey-plane (The Sorgenfrey plane)
The Sorgenfrey plane is separable and regular, and it is not normal. So the product of two normal spaces need not be normal, and the product of two Lindelöf spaces need not be a Lindelöf space.
:::

::: proof
The Sorgenfrey line is separable and regular, so its square is too, by @prop:sax-products. Let $L = \{ (x, -x) : x \in \mathbb{R} \}$, the antidiagonal. It is closed in the usual plane, and the topology of $\mathbb{R}_{\ell}^2$ is finer, so $L$ is closed. The square $[x, x + 1) \times [-x, -x + 1)$ meets $L$ only in $(x, -x)$: a point $(y, -y)$ in it has $y \ge x$ and $-y \ge -x$, so $y = x$ (@fig:sax-sorgenfrey-plane). So $L$ is discrete, and $|L| = |\mathbb{R}| = \mathfrak{c}$. By @thm:sax-jones the space is not normal. The Sorgenfrey line is normal and Lindelöf by @sec:sax-normal. If the plane were a Lindelöf space, then @thm:sax-lindelof-normal would make it normal.
:::

::: figure fig:sax-sorgenfrey-plane {fig=g1-sax-sorgenfrey-plane width=0.7}
The antidiagonal $L$ of the Sorgenfrey plane. Each point $(x, -x)$ has a basic square $[x, x + 1) \times [-x, -x + 1)$ with its corner at the point, drawn small here. The square lies above and to the right of the point, and it meets $L$ only at its corner.
:::

The antidiagonal also shows that separability does not pass to subspaces: $L$ is an uncountable discrete subspace of a separable space. The second example of a regular space that is not normal lives in the closed upper half plane.

::: definition def:sax-moore-plane (Moore plane)
Let $\Gamma = \{ (x, y) \in \mathbb{R}^2 : y \ge 0 \}$. A point with $y > 0$ has as basic neighbourhoods the open discs about it that lie in $y > 0$. A point $(x, 0)$ has as basic neighbourhoods the sets $\{ (x, 0) \} \cup D$, where $D$ is the open disc of radius $r > 0$ about $(x, r)$. These sets form a basis of a topology on $\Gamma$. The space $\Gamma$ is the **Moore plane**, also called the Niemytzki plane.
:::

The disc $D$ touches the axis $y = 0$ at the point $(x, 0)$ only. So a basic neighbourhood of $(x, 0)$ holds no other point of the axis. @fig:sax-moore-plane shows these sets.

::: figure fig:sax-moore-plane {fig=g1-sax-moore-plane width=0.9}
The Moore plane. A point above the axis has small open discs about it. A point of the axis has the open discs that touch the axis at it, each with the point added. At the point $a$ two of them are drawn, with radii $r$ and $r/2$, and at the point $b$ one.
:::

::: proposition prop:sax-moore-plane (The Moore plane)
The Moore plane is separable, first countable and regular. It is not normal and not a Lindelöf space.
:::

::: proof
Each basic set contains an open disc in $y > 0$, so the points with rational coordinates and $y > 0$ form a countable dense set. The basic sets of radius $1/n$ give countable neighbourhood bases. Regularity is @exr:sax-moore-regular. The axis $L = \mathbb{R} \times \{ 0 \}$ is closed, since the half plane $y > 0$ is open, and it is discrete, since a basic neighbourhood of $(x, 0)$ meets $L$ only in $(x, 0)$. So $|L| = \mathfrak{c}$, and @thm:sax-jones shows that $\Gamma$ is not normal. By @thm:sax-lindelof-normal, $\Gamma$ is then not a Lindelöf space.
:::

::: figure fig:sax-jones {fig=g1-sax-jones width=0.9}
Jones's lemma in the Moore plane. The points of the axis are split into a set $A$ and its complement. The open set $U_A$ is the union of tangent discs at the points of $A$, and $V_A$ is the union of tangent discs at the other points. A rational point $q$ in $U_A$ records the split.
:::

The Baire category theorem (@thm:baire-category) gives more: the rational points of the axis and the other points of the axis are closed sets, and no disjoint open sets contain them [@steen1978]. Jones proved his lemma in a study of spaces like this one, with countable families of open covers that shrink to the points [@jones1937].

::: check chk:sax-products
1. Show that the subspace $\mathbb{Z} \times \{ 0 \}$ of the Moore plane is closed and discrete. Does Jones's lemma rule out disjoint open sets about $\{ (n, 0) : n \text{ even} \}$ and $\{ (n, 0) : n \text{ odd} \}$?
2. Is the Sorgenfrey plane first countable? Is it second countable?
3. Show that the closed set $L$ of @prop:sax-sorgenfrey-plane is not a Lindelöf space.
:::
