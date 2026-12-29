---
title: Order comes back
---

Chapter 3 described a Boolean algebra by the ultrafilters on it, with a compact topology. A distributive lattice has prime filters in place of ultrafilters (@def:mdi-prime). Do its prime filters with a topology describe the lattice? Two lattices with three and four elements show that they do not.

Let $\mathbf{3}$ be the chain $0 < a < 1$. Let $\mathbf{2} \times \mathbf{2}$ be the lattice $\{0, b, c, 1\}$ with $b \wedge c = 0$ and $b \vee c = 1$. Both lattices are distributive. In a finite lattice each filter is $\mathord{\uparrow} m$ for an element $m$. The proof of @prop:mdi-finite-birkhoff shows that $\mathord{\uparrow} m$ is prime exactly when $m$ is join-irreducible.

- In $\mathbf{3}$ the join-irreducible elements are $a$ and $1$. So the prime filters are $\mathord{\uparrow} a = \{a, 1\}$ and $\mathord{\uparrow} 1 = \{1\}$, and $\mathord{\uparrow} 1 \subseteq \mathord{\uparrow} a$.
- In $\mathbf{2} \times \mathbf{2}$ they are $b$ and $c$. The prime filters $\mathord{\uparrow} b = \{b, 1\}$ and $\mathord{\uparrow} c = \{c, 1\}$ are not comparable.

Each lattice has two prime filters. With a Hausdorff topology as in Chapter 3, both give the discrete space with two points, since a finite Hausdorff space is discrete. Its clopen sets form a Boolean algebra with four elements. That is right for $\mathbf{2} \times \mathbf{2}$ and wrong for $\mathbf{3}$. So the topology by itself cannot tell the two lattices apart.

The inclusion of filters can. Order the prime filters by inclusion, and keep only the clopen sets that are up-sets. For $\mathbf{3}$ the points are $x = \mathord{\uparrow} 1$ and $y = \mathord{\uparrow} a$, with $x < y$. The up-sets are $\varnothing$, $\{y\}$ and $\{x, y\}$, a chain with three elements. The element $a$ goes to $\{y\}$, the set of the prime filters that contain $a$. For $\mathbf{2} \times \mathbf{2}$ the two points are not comparable. Each of the four subsets is an up-set, and they give $\mathbf{2} \times \mathbf{2}$ back. @fig:prd-opening shows both cases.

This chapter shows that the same works for each bounded distributive lattice. Its prime filters, with a compact topology and the order of inclusion, form a space. The clopen up-sets of this space give the lattice back.

::: check chk:prd-opening

1. Find the prime filters of the chain $0 < a < d < 1$, and the up-sets of their order.
2. Let $X = \{x, y\}$ with the discrete topology and the order $x < y$. Show that its clopen up-sets do not form a Boolean algebra.
:::
