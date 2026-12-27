---
title: The center of the group algebra
---

The class functions on $G$ have a twin inside the group algebra: the elements $\sum_g a_g g$ whose coefficients are constant on classes. This section shows that they form the center of $\mathbb{C}[G]$, and that the irreducible characters give a basis of the center made of idempotents.

::: proposition prop:chor-class-sums (Class sums) {lean="none: the proof needs the centre of the group algebra and its basis of class sums, which Mathlib does not describe, and is left to a later pass"}
For a class $C$ of $G$, the **class sum** is $z_C = \sum_{g \in C}g \in \mathbb{C}[G]$. The class sums form a basis of the center $Z(\mathbb{C}[G])$. A product $z_Cz_D$ is a sum $\sum_E a_{CDE}z_E$ with integers $a_{CDE} \ge 0$.
:::

::: proof
The first claim is part of A6, @thm:artw-sum-of-squares. We recall the proof. An element $x = \sum_g a_g g$ is central exactly when $hxh^{-1} = x$ for all $h \in G$, since $G$ spans $\mathbb{C}[G]$. Now $hxh^{-1} = \sum_g a_g\,hgh^{-1}$, so $x$ is central exactly when $a_{hgh^{-1}} = a_g$ for all $g, h$. These $x$ are the combinations of the class sums, and the class sums are independent, since the classes are disjoint. For the second claim, $z_Cz_D = \sum_{x \in C, y \in D}xy$ is central and has coefficients in $\mathbb{Z}_{\ge 0}$. So its coefficient $a_{CDE}$ is constant on each class $E$.
:::

So $Z(\mathbb{C}[G])$ has the dimension $r$, the number of classes, as $\mathcal{C}(G)$ has. In $S_3$, with $z_1 = 1$, $z_2$ the sum of the three reflections and $z_3 = r + r^2$, we get $z_3^2 = 2z_1 + z_3$, since $r^2 \cdot r^2 = r$ and $r \cdot r = r^2$.

## Central idempotents

::: theorem thm:chor-central-idempotents (Central idempotents) {lean="none: the proof needs the centre of the group algebra and its basis of class sums, which Mathlib does not describe, and is left to a later pass"}
For $\chi \in \operatorname{Irr}(G)$ put
$$ e_\chi = \frac{\chi(1)}{|G|}\sum_{g \in G}\overline{\chi(g)}\,g. $$

1. $e_\chi$ is central in $\mathbb{C}[G]$.
2. On every representation $V$, $e_\chi$ acts as the projection onto the isotypic component $V_\chi$, the sum of the irreducible subrepresentations with the character $\chi$, along the sum of the other isotypic components.
3. $e_\chi e_\psi = 0$ for $\chi \ne \psi$, $e_\chi^2 = e_\chi$, and $\sum_{\chi \in \operatorname{Irr}(G)}e_\chi = 1$.
:::

::: proof
1. The coefficient $\overline{\chi(g)}$ is constant on classes, so $e_\chi$ is a combination of class sums, and it is central by @prop:chor-class-sums.
2. Let $W$ be irreducible with the character $\psi$ and the matrices $\sigma$. The element $e_\chi$ commutes with each $h \in G$, so $\sigma(e_\chi)$ commutes with each $\sigma(h)$. By A6, @prop:ssm-schur-closed, $\sigma(e_\chi) = cI$. Its trace is $c\psi(1) = \frac{\chi(1)}{|G|}\sum_g \overline{\chi(g)}\psi(g) = \chi(1)\langle \psi, \chi \rangle$. By @thm:chor-orthogonality, $c = 1$ when $\psi = \chi$ and $c = 0$ otherwise. By Maschke's theorem (Chapter 2), $V$ is a direct sum of irreducible subrepresentations, and $e_\chi$ is the identity on those with the character $\chi$ and $0$ on the others. Their sum is $V_\chi$, and by A6, @prop:ssm-isotypic, it does not depend on the decomposition.
3. By part 2, on each irreducible representation the elements $e_\chi e_\psi$, $e_\chi^2 - e_\chi$ and $\sum_\chi e_\chi - 1$ act as $0$. So they act as $0$ on the regular representation $\mathbb{C}[G]$, a direct sum of irreducible ones. An element $x$ acts on $\mathbb{C}[G]$ as left multiplication, and $x \cdot 1 = x$. So an element that acts as $0$ is $0$.
:::

So $\mathbb{C}[G] = \bigoplus_\chi e_\chi\mathbb{C}[G]$, a direct sum of two-sided ideals. These are the factors $M_{n_i}(\mathbb{C})$ of A6, @thm:artw-sum-of-squares, and the $e_\chi$ are their identity elements. By @cor:chor-regular, the isotypic component of $\chi$ in $\mathbb{C}[G]$ has the dimension $\chi(1)^2$. The trace of $e_\chi$ on $\mathbb{C}[G]$ confirms this: only the coefficient of $1$ contributes, and it gives $\frac{\chi(1)}{|G|}\chi(1) \cdot |G| = \chi(1)^2$.

For $S_3$,
$$ e_1 = \tfrac{1}{6}\textstyle\sum_g g, \qquad e_{\operatorname{sgn}} = \tfrac{1}{6}\textstyle\sum_g \operatorname{sgn}(g)\,g, \qquad e_\chi = \tfrac{1}{3}(2 - r - r^2). $$
Since $r^3 = 1$, $(2 - r - r^2)^2 = 6 - 3r - 3r^2$, so $e_\chi^2 = e_\chi$. On the plane, $I + \rho(r) + \rho(r)^2 = 0$, since the eigenvalues of $\rho(r)$ are $\omega$ and $\bar\omega$, roots of $x^2 + x + 1$. So $e_\chi$ acts there as $\frac{1}{3}(2I + I) = I$. On the trivial representation it acts as $\frac{1}{3}(2 - 1 - 1) = 0$. @fig:chor-idempotent shows the three elements on the regular representation.

::: figure fig:chor-idempotent {fig=a8-chor-idempotent width=0.95}
The three central idempotents of $\mathbb{C}[S_3]$ as $6 \times 6$ matrices on the regular representation, in a basis that follows the isotypic components of dimensions $1$, $1$ and $4$. Each acts as the identity on one block and as $0$ on the others, so the ranks are $1$, $1$ and $4$, and the three matrices add up to $I$.
:::

## Central characters

Let $\chi \in \operatorname{Irr}(G)$ have the representation $\rho$ on $V$. By the argument of part 2, each central element $z$ acts on $V$ as a scalar.

::: definition def:chor-central-character (Central character)
The **central character** of $\chi \in \operatorname{Irr}(G)$ is the map $\omega_\chi: Z(\mathbb{C}[G]) \to \mathbb{C}$ with $\rho(z) = \omega_\chi(z)I$.
:::

::: lean def:chor-central-character
:::

It is a homomorphism of algebras, since $\rho$ is. Taking traces in $\rho(z_C) = \omega_\chi(z_C)I$ gives $|C|\chi(g) = \chi(1)\omega_\chi(z_C)$ for $g \in C$, so
$$ \omega_\chi(z_C) = \frac{|C|\,\chi(g)}{\chi(1)}. $$
For $S_3$, on $z_1, z_2, z_3$, the trivial character gives $1, 3, 2$, the sign gives $1, -3, 2$, and the plane gives $1, 0, -1$. Each list satisfies $z_3^2 = 2z_1 + z_3$: for the plane, $(-1)^2 = 2 - 1$. Chapter 7 shows that these values are algebraic integers, and that $\chi(1)$ divides $|G|$.

::: check chk:chor-centre
1. Compute $e_\chi$ for a linear character $\chi$ of $C_n$, and the scalar by which it acts on the character $\psi$.
2. What is the trace of $e_\chi$ on the regular representation of $S_4$ for $\chi = \chi_3$?
3. Find the central character of $\chi_2$ of $S_4$ on the class sum of the transpositions.
:::
