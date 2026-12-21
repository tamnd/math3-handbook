---
title: The statement
---

Let $(X_i)_{i \in I}$ be a family of spaces, and give $\prod_{i \in I} X_i$ the product topology of @def:spq-product. A basic open set is a set $\prod_i U_i$ with each $U_i$ open in $X_i$ and $U_i = X_i$ for all but finitely many $i$. The index set $I$ can be finite, countable or uncountable.

::: theorem thm:tych-tychonoff (Tychonoff's theorem)
A product of compact spaces is compact.
:::

::: lean thm:tych-tychonoff
:::

Section 2 gives the proof. If some $X_i$ is empty, the product is empty and so compact. In the other case the product is not empty, but this already needs the axiom of choice: a point of $\prod_i X_i$ is a choice function for the family $(X_i)$.

## The finite case and its limits

For two factors, Chapter 5 proved the theorem with the tube lemma (@thm:tcpt-tube). Let $\mathcal{C}$ be an open cover of $X \times Y$. Each slice $\{ x \} \times Y$ is compact, so finitely many members of $\mathcal{C}$ cover it, and by the tube lemma their union contains a tube $W_x \times Y$. Finitely many of the open sets $W_x$ cover $X$, and so finitely many members of $\mathcal{C}$ cover $X \times Y$. Induction then gives @thm:tcpt-finite-product.

Induction does not reach an infinite product. It gives each finite product $X_1 \times \dots \times X_n$, but an infinite product is not the last step of a chain of finite products. We can write $[0, 1]^{\mathbb{N}}$ as $[0, 1] \times Y$, with $Y$ the product of the coordinates $n \ge 1$. The tube lemma then needs $Y$ to be compact, and $Y$ is again a product of infinitely many intervals, so the argument goes in a circle (@fig:tych-tube).

::: figure fig:tych-tube {fig=g1-tych-tube width=1.0}
(a) The tube lemma in $X \times Y$ with $Y$ compact: an open set that contains the slice $\{ x \} \times Y$ contains a tube $W \times Y$. (b) The cube $[0, 1]^{\mathbb{N}}$ as $[0, 1] \times Y$, with $Y$ the product of the other coordinates. The tube lemma needs $Y$ to be compact, and $Y$ is a cube of the same kind.
:::

The proof of Section 2 uses ultrafilters instead. It treats all coordinates at once, so the size of $I$ plays no role.

## The box topology

The box topology of @def:spq-box has more open sets than the product topology. With more open sets there are more open covers, and compactness can fail.

::: proposition prop:tych-box (The box topology is too fine)
With the box topology, the product $\{ 0, 1 \}^{\mathbb{N}}$ of copies of the discrete space $\{ 0, 1 \}$ is discrete, and $[0, 1]^{\mathbb{N}}$ is not compact.
:::

::: proof
For $x \in \{ 0, 1 \}^{\mathbb{N}}$ the box $\prod_n \{ x_n \}$ is open and equals $\{ x \}$. So each point is open, and the space is discrete. It is infinite, so the cover by its points has no finite subcover. A product of closed sets is closed in the box topology, since its complement is a union of boxes. So $\{ 0, 1 \}^{\mathbb{N}}$ is a closed subspace of $[0, 1]^{\mathbb{N}}$ with the box topology, and this subspace has the box topology of $\{ 0, 1 \}^{\mathbb{N}}$. If $[0, 1]^{\mathbb{N}}$ were compact, then this closed subspace would be compact by @thm:tcpt-closed-subset. It is not, so $[0, 1]^{\mathbb{N}}$ is not compact.
:::

So the product topology is the right choice twice. It makes the maps into a product continuous when their coordinates are continuous (@thm:spq-product-universal), and it makes products of compact spaces compact. In a product of finitely many spaces the two topologies are the same.

::: check chk:tych-statement
1. Is the set $\prod_n (0, 1)$ open in $[0, 1]^{\mathbb{N}}$ with the product topology? With the box topology?
2. Why does induction on $n$ fail to prove that $[0, 1]^{\mathbb{N}}$ is compact?
3. Is $\{ 0, 1 \}^{\mathbb{N}}$ with the product topology discrete?
:::
