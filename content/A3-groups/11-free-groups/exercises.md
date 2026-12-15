---
title: Exercises
---

::: exercise exr:pres-reduce-words {level=1}
Find the reduced form of each word in $F_2$, and say which of them equal $1$.

1. $a b b^{-1} a^{-1} b$.
2. $a^{-1} b a b^{-1} b a^{-1} b^{-1} a$.
3. $a b a^{-1} b^{-1} b a b^{-1} a^{-1}$.
4. $(a b)^3 (b^{-1} a^{-1})^3$.
:::

::: exercise exr:pres-small-orders {level=1}
Find the order of each group, and name the group.

1. $\langle a \mid a^6 \rangle$.
2. $\langle a, b \mid a^2, b^2, a b a^{-1} b^{-1} \rangle$.
3. $\langle a, b \mid a, b^3 \rangle$.
4. $\langle a, b \mid a^2, b, (ab)^2 \rangle$.
:::

::: exercise exr:pres-dihedral-check {level=1}
In $D_5$, let $r$ be the rotation by $2\pi/5$ and $s$ a reflection. Check that $r^5 = e$, $s^2 = e$ and $(sr)^2 = e$, and write the element $r s r^2 s r$ in the form $r^m s^n$ with $0 \leq m < 5$ and $0 \leq n < 2$.
:::

::: exercise exr:pres-rank-count {level=1}
Use @eq:pres-schreier-rank. What is the rank of a subgroup of index 4 in $F_2$, and of index 2 in $F_5$? Show that $F_3$ has no subgroup of finite index that is free of rank 4.
:::

::: exercise exr:pres-torsion-free {level=2}
Show that every element $w \neq 1$ of a free group $F(S)$ has infinite order. Write the reduced word $w$ as $u v u^{-1}$, with $u$ as long as possible, and show that $v^m$ is reduced for every $m \geq 1$.
:::

::: exercise exr:pres-two-reflections {level=2}
Let $n \geq 2$. Show that $\langle a, b \mid a^2, b^2, (ab)^n \rangle \cong D_n$, where $D_2$ is the group of order 4 from @exr:pres-small-orders. Use the reflections $s$ and $s r$ of $D_n$ for the lower bound, and the element $ab$ for the upper bound.
:::

::: exercise exr:pres-quaternion {level=2}
Show that $Q_8 \cong \langle i, j \mid i^4, \ i^2 = j^2, \ j i j^{-1} = i^{-1} \rangle$. Use the relations to write every element in the form $i^m j^n$ with $0 \leq m < 4$ and $0 \leq n < 2$, and use von Dyck's theorem for the lower bound.
:::

::: exercise exr:pres-abelianize-free {level=2}
Show that the abelianization $F_n / F_n'$ of $F_n$ is isomorphic to $\mathbb{Z}^n$. Use the universal property for a homomorphism $F_n \to \mathbb{Z}^n$, and the universal property of the quotient for a homomorphism back.
:::

::: exercise exr:pres-tc-small {level=2}
Let $G = \langle a, b \mid a^3, b^2, abab \rangle$. Run the Todd-Coxeter method by hand over $H = \langle a \rangle$. Find $[G : H]$ and $|G|$, and name $G$.
:::

::: exercise exr:pres-braid-center {level=2}
In $B_3$, put $\Delta = \sigma_1 \sigma_2 \sigma_1$. Show that $\Delta \sigma_1 = \sigma_2 \Delta$ and $\Delta \sigma_2 = \sigma_1 \Delta$. Deduce that $\Delta^2 = (\sigma_1 \sigma_2)^3$ commutes with every element of $B_3$, and that $\Delta^2 \neq e$.
:::

::: exercise exr:pres-compute {level=2 compute=true}
Use the functions `Order` and `Enumerate` of the package `toddcoxeter`.

1. Find the order of $\langle a, b \mid a^n, b^2, (ab)^2 \rangle$ for $n = 2, \dots, 8$, and compare with @exr:pres-two-reflections.
2. Find the order of $\langle a, b \mid a^2, b^3, (ab)^7, (a b a^{-1} b^{-1})^4 \rangle$, and the index of the subgroup $\langle b \rangle$ in it.
3. Run `Order` on $\langle a, b \mid a^3, b^3, (ab)^3 \rangle$. What happens?
:::

::: exercise exr:pres-universal-unique {level=3}
Let $S$ be a set, $G$ a group and $\iota : S \to G$ a map with the property of @thm:pres-universal: for every group $K$ and every map $f : S \to K$ there is exactly one homomorphism $\varphi : G \to K$ with $\varphi \circ \iota = f$. Show that there is an isomorphism $F(S) \to G$ that sends each $x \in S$ to $\iota(x)$.
:::

::: exercise exr:pres-rank-abelianize {level=3}
Give the second proof of @prop:pres-rank in full: if $F(S) \cong F(T)$ with $S$ and $T$ finite, then $|S| = |T|$. Use @exr:pres-abelianize-free and @thm:fab-rank-invariant.
:::

::: exercise exr:pres-index-two {level=3}
Show that $F_2$ has exactly three subgroups of index 2. For each, draw the Schreier graph, choose a spanning tree and find a basis. Check that each has rank 3.
:::

::: exercise exr:pres-commutator-infinite {level=3}
Let $N = F_2'$ be the commutator subgroup of $F_2$.

1. Show that $N$ is the kernel of the homomorphism $F_2 \to \mathbb{Z}^2$ with $a \mapsto (1, 0)$ and $b \mapsto (0, 1)$.
2. Show that the Schreier graph of $N$ is the square grid of @fig:pres-z2-cells: its vertices are the points of $\mathbb{Z}^2$.
3. Use the proof of @prop:pres-schreier-index to show that $N$ is free with an infinite basis, and deduce that $N$ is not finitely generated.
:::

::: exercise exr:pres-von-dyck {level=4 source=dyck1882}
Let $G_n = \langle a, b \mid a^2, b^3, (ab)^n \rangle$.

1. Show that $G_2 \cong S_3$, $G_3 \cong A_4$, $G_4 \cong S_4$ and $G_5 \cong A_5$, with the orders 6, 12, 24 and 60. Use the Todd-Coxeter method over $\langle b \rangle$ for the upper bounds.
2. In the complex plane, let $\omega = e^{2\pi i/3}$, $\alpha(z) = 1 - z$ and $\beta(z) = \omega z$. Show that $a \mapsto \alpha$, $b \mapsto \beta$ defines a homomorphism from $G_6$ to the group of bijections of $\mathbb{C}$, and that $G_6$ is infinite.
:::

::: exercise exr:pres-schreier-transversal {level=4 source=schreier1927}
Let $H$ be a subgroup of finite index in $F_k$. A Schreier transversal is a set $T$ of reduced words, one in each right coset of $H$, such that every initial part of a word in $T$ is also in $T$.

1. Show that the words $t_v$ of a spanning tree, as in @prop:pres-schreier-index, form a Schreier transversal.
2. Show that every Schreier transversal comes from a spanning tree in this way.
3. For $t \in T$ and $x \in S$, let $\overline{tx}$ be the element of $T$ in the coset $H t x$. Show that the nontrivial elements $t x (\overline{tx})^{-1}$ form a basis of $H$.
:::

::: exercise exr:pres-tc-octahedral {level=4 source=toddcoxeter1936}
Let $G = \langle a, b \mid a^2, b^3, (ab)^4 \rangle$. Run the Todd-Coxeter method over $H = \langle b \rangle$ and show that $[G : H] = 8$. Deduce that $|G| = 24$. Show that $G$ is isomorphic to the rotation group of the cube, and that the 8 cosets of $H$ match the 8 vertices of the cube.
:::
