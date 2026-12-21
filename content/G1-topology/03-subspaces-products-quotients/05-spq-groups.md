---
title: Topological groups and orbit spaces
---

Many spaces carry a group operation, and the operation is continuous. The line adds numbers, the circle of unit complex numbers multiplies them, and the invertible $n \times n$ matrices multiply. Products let us say what continuity of the operation means.

::: definition def:spq-topological-group (Topological group)
A **topological group** is a group $G$ with a topology such that the multiplication $G \times G \to G$, $(g, h) \mapsto g h$, is continuous for the product topology, and the inverse $G \to G$, $g \mapsto g^{-1}$, is continuous.
:::

::: lean def:spq-topological-group
:::

Examples are $(\mathbb{R}^n, +)$, the nonzero reals under multiplication, the circle $S^1 = \{ z \in \mathbb{C} : |z| = 1 \}$ under multiplication, and the group $GL_n(\mathbb{R})$ of invertible matrices as a subspace of $\mathbb{R}^{n^2}$. In $GL_n(\mathbb{R})$ the entries of a product are polynomials in the entries of the factors, and the entries of the inverse are quotients of polynomials by the determinant, which is not zero. Each group is a topological group with the discrete topology. A subgroup of a topological group, with the subspace topology, is again one, by @thm:spq-subspace-universal.

For $g \in G$ the left translation $x \mapsto g x$ is continuous, as the composite of $x \mapsto (g, x)$ and the multiplication. Its inverse is the translation by $g^{-1}$, so it is a homeomorphism of $G$. It sends the identity $e$ to $g$. So a topological group looks the same near each point: the neighbourhoods of $g$ are the sets $g N$ with $N$ a neighbourhood of $e$.

A group $G$ acts on a space $X$ by homeomorphisms when each $g \in G$ gives a homeomorphism $x \mapsto g \cdot x$ of $X$, with $e \cdot x = x$ and $(g h) \cdot x = g \cdot (h \cdot x)$. The orbits $G \cdot x = \{ g \cdot x : g \in G \}$ are the classes of the relation $x \sim g \cdot x$.

::: definition def:spq-orbit-space (Orbit space)
Let a group $G$ act on a space $X$ by homeomorphisms. The **orbit space** $X/G$ is the set of the orbits with the quotient topology.
:::

::: lean def:spq-orbit-space
:::

The quotient map of an orbit space has a property that general quotient maps lack.

::: proposition prop:spq-orbit-open (The orbit map is open)
Let $G$ act on $X$ by homeomorphisms. The quotient map $q \colon X \to X/G$ is open.
:::

::: proof
Let $U$ be open in $X$. The union of the orbits that meet $U$ is $q^{-1}(q(U)) = \bigcup_{g \in G} g \cdot U$, a union of open sets, since each $x \mapsto g \cdot x$ is a homeomorphism. So $q(U)$ is open in $X/G$.
:::

::: lean prop:spq-orbit-open
:::

The first example is the circle again. The group $\mathbb{Z}$ acts on $\mathbb{R}$ by the translations $x \mapsto x + n$, and the orbit space is $\mathbb{R}/\mathbb{Z}$.

::: example ex:spq-r-mod-z (The circle as R/Z)
The map $e(t) = (\cos 2\pi t, \sin 2\pi t)$ from $\mathbb{R}$ onto $S^1$ is continuous, and $e(t) = e(t')$ exactly when $t - t' \in \mathbb{Z}$. It is open: it maps each open interval shorter than $1$ onto an open arc, and each open set of $\mathbb{R}$ is a union of such intervals. So $e$ is a quotient map by @prop:spq-closed-surjection, and $\mathbb{R}/\mathbb{Z} \cong S^1$ by @thm:spq-quotient-universal. The group $\mathbb{Z}^2$ acts on $\mathbb{R}^2$ by translations, and in the same way $\mathbb{R}^2/\mathbb{Z}^2 \cong S^1 \times S^1$, the torus.
:::

The projective spaces come from the group $\{ 1, -1 \}$, which acts on the sphere $S^n \subseteq \mathbb{R}^{n+1}$ by $x \mapsto -x$. The orbit space $\mathbb{R}P^n = S^n/\{ \pm 1 \}$ is the real projective space of dimension $n$. Each orbit $\{ x, -x \}$ is the pair of points where a line through the origin meets the sphere, so $\mathbb{R}P^n$ is the space of lines through the origin of $\mathbb{R}^{n+1}$. For $n = 1$, the map $z \mapsto z^2$ of the unit complex numbers glues exactly $z$ and $-z$, and it gives $\mathbb{R}P^1 \cong S^1$. For $n = 2$ we get the projective plane of @fig:spq-gluing-words, by @exr:spq-projective-plane.

A subgroup $H$ of a topological group $G$ acts on $G$ by $h \cdot x = x h^{-1}$, a right translation. The orbits are the cosets $x H$, and the orbit space is the coset space $G/H$. Its quotient map is open by @prop:spq-orbit-open. The space $G/H$ can be poor: $\mathbb{R}/\mathbb{Q}$ has the indiscrete topology (@exr:spq-r-mod-q). When $H$ is closed, two points of $G/H$ have disjoint neighbourhoods (@exr:spq-closed-subgroup).

::: check chk:spq-groups
1. Show that $(\mathbb{Z}, +)$ with the cofinite topology is not a topological group. Use the map $(m, n) \mapsto m + n$ and the open set $\mathbb{Z} \setminus \{ 0 \}$.
2. The group $\{ 1, -1 \}$ acts on $\mathbb{R}$ by $x \mapsto -x$. Show that $\mathbb{R}/\{ \pm 1 \}$ is homeomorphic to $[0, \infty)$.
3. Let $G$ be a topological group and $U$ open in $G$. Show that $U A = \{ u a : u \in U, a \in A \}$ is open for each $A \subseteq G$.
:::
