---
title: Orbits
---

An *action* of an algebraic group $G$ on a variety $X$ is an action of the group $G$ on the set $X$ such that the map $a \colon G \times X \to X$, $(g, x) \mapsto gx$, is a morphism. For $g \in G$ the map $x \mapsto gx$ is then an isomorphism of the variety $X$, with the inverse $x \mapsto g^{-1}x$. The [[stabilizer]] $G_x$ is closed, since it is the preimage of the point $x$ under the morphism $g \mapsto gx$. The dimension of an [[orbit]] $Gx$ is the dimension of its closure $\overline{Gx}$.

## Orbits are open in their closures

::: proposition prop:lnag-orbit (Orbits and their closures) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Let $G$ act on $X$, and let $x \in X$.

1. The orbit $Gx$ is open in $\overline{Gx}$.
2. The set $\overline{Gx} \setminus Gx$ is closed and stable under $G$, so it is a union of orbits. Each of its components has dimension less than $\dim Gx$, so each orbit in it has dimension less than $\dim Gx$.
:::

Together with @cor:lnag-closed-orbit below, this is the **closed orbit lemma**.

*Plan of the proof.*

- The orbit map $G^\circ \to X$ is a morphism from an irreducible variety, so $G^\circ x$ contains a nonempty open subset $U$ of its closure (@prop:vdim-image).
- The translates of $U$ by $G^\circ$ cover $G^\circ x$, and after we remove the other components of $\overline{Gx}$ from $U$, the translates by $G$ cover $Gx$ by open subsets of $\overline{Gx}$.
- $\overline{Gx}$ is a finite union of translates of $\overline{G^\circ x}$, all of the same dimension.
- The rest $\overline{Gx} \setminus Gx$ is closed, and it contains no component of $\overline{Gx}$, so it has a smaller dimension.

::: proof
*The orbit of $G^\circ$.* The map $G^\circ \to X$, $g \mapsto gx$, is a morphism. Its image $G^\circ x$ is irreducible, and so is $Y = \overline{G^\circ x}$. The morphism $G^\circ \to Y$ is dominant, so by @prop:vdim-image there is a nonempty open subset $U$ of $Y$ with $U \subseteq G^\circ x$.

*The closure of $Gx$.* Write $G = g_1G^\circ \cup \dots \cup g_tG^\circ$ with $g_1 = e$ (@thm:lnag-identity-component). Then $Gx = \bigcup_i g_iG^\circ x$, and $g_iY$ is the closure of $g_iG^\circ x$, since $y \mapsto g_iy$ is an isomorphism of $X$. So
$$ \overline{Gx} = g_1Y \cup \dots \cup g_tY , $$
a finite union of irreducible closed sets of the same dimension $d = \dim Y$. If $g_iY \subseteq g_jY$, then the two sets are equal, since a proper irreducible closed subset has a smaller dimension (@def:vdim-dimension). So the components of $\overline{Gx}$ are the distinct sets $g_iY$, and $\dim Gx = d$.

*Part 1.* Let $Y'$ be the union of the components of $\overline{Gx}$ other than $Y$, and let $U' = U \setminus Y'$. The set $\overline{Gx} \setminus Y'$ is open in $\overline{Gx}$ and lies in $Y$. Since $U = Y \cap W$ for an open set $W$ of $X$, we get $U' = (\overline{Gx} \setminus Y') \cap W$, so $U'$ is open in $\overline{Gx}$. The sets $U$ and $Y \setminus Y'$ are nonempty and open in the irreducible space $Y$, since $Y \not\subseteq Y'$. So they meet (@prop:avar-dense), and $U' \neq \emptyset$. Each $g \in G$ maps $\overline{Gx}$ onto itself, so $gU'$ is open in $\overline{Gx}$, and $gU' \subseteq Gx$. Let $y = hx \in Gx$ and choose $h_0x \in U'$. Then $y = (hh_0^{-1})h_0x$ lies in $hh_0^{-1}U'$. So $Gx$ is a union of open subsets of $\overline{Gx}$.

*Part 2.* By part 1, $C = \overline{Gx} \setminus Gx$ is closed in $\overline{Gx}$, so it is closed in $X$. Each $g \in G$ maps $\overline{Gx}$ and $Gx$ onto themselves, so it maps $C$ onto $C$. Let $Z$ be a component of $C$. It is irreducible, so it lies in some component $g_iY$ of $\overline{Gx}$. It is not equal to $g_iY$, since $g_ix \in g_iY$ and $Z \cap Gx = \emptyset$. So $\dim Z < d$. An orbit $Gy \subseteq C$ has $\overline{Gy} \subseteq C$, so $\dim Gy < d$.
:::

::: corollary cor:lnag-closed-orbit (Closed orbits exist) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Let $G$ act on a nonempty variety $X$. Each orbit of the least dimension is closed. In particular $X$ has a closed orbit.
:::

::: proof
The dimensions of the orbits are integers between $0$ and $\dim X$, so there is an orbit $Gx$ of the least dimension. By @prop:lnag-orbit the set $\overline{Gx} \setminus Gx$ is a union of orbits of smaller dimension, so it is empty. Hence $Gx = \overline{Gx}$.
:::

In Section 2.1 the closed orbits are the point $0$ of $k^2$ and the point $0$ of $\mathcal{N}$. An orbit can be closed without the least dimension: for the action of $\mathbb{G}_m$ on $k^2$ by $t \cdot (x, y) = (tx, t^{-1}y)$ each hyperbola $xy = c$ with $c \neq 0$ is a closed orbit of dimension $1$.

::: example ex:lnag-nilpotent-orbits (Nilpotent orbits of $\mathrm{GL}_n$)
Let $\mathrm{GL}_n$ act on the nilpotent $n \times n$ matrices by conjugation. By the Jordan normal form of A2, the orbits are the Jordan types, one for each partition $\lambda$ of $n$. The orbit of $0$ is the only closed one (@exr:lnag-nilpotent-orbits). For $n = 3$ the partitions $(3)$, $(2, 1)$ and $(1, 1, 1)$ give orbits of dimensions $6$, $4$ and $0$; Section 2.7 computes them as $9$ minus the dimension of a centralizer. The closure of each orbit is the orbit together with orbits of smaller dimension, as @prop:lnag-orbit says.
:::

## Images of homomorphisms

::: proposition prop:lnag-image (Images are closed) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $\varphi \colon G \to H$ be a homomorphism of algebraic groups. Then $\varphi(G)$ is a closed subgroup of $H$.
:::

::: proof
The image $\varphi(G)$ is a subgroup, so $K = \overline{\varphi(G)}$ is a closed subgroup by @prop:lnag-subgroup. First let $G$ be connected. Then $\varphi(G)$ is irreducible, so $K$ is connected, and $\varphi \colon G \to K$ is dominant. By @prop:vdim-image, $\varphi(G)$ contains a nonempty open subset of $K$. So $\varphi(G)\varphi(G) = K$ by @lem:lnag-uv, and $\varphi(G) = K$ is closed. For any $G$, write $G = \bigcup_i g_iG^\circ$. Then $\varphi(G) = \bigcup_i \varphi(g_i)\varphi(G^\circ)$ is a finite union of translates of the closed set $\varphi(G^\circ)$, so it is closed.
:::

::: check chk:lnag-orbits
1. Find the orbits of $\mathbb{G}_m$ on $k^2$ for $t \cdot (x, y) = (tx, t^{-1}y)$, and say which are closed.
2. Let $\mathbb{G}_m$ act on $k^2$ by $t \cdot v = tv$. Find the closed orbits.
3. Let $\varphi \colon \mathbb{G}_m \to \mathrm{GL}_2$ be $t \mapsto \operatorname{diag}(t, t^2)$. Show that $\varphi(\mathbb{G}_m)$ is the set of the diagonal matrices $\operatorname{diag}(a, b)$ with $b = a^2$, $a \neq 0$.
:::
