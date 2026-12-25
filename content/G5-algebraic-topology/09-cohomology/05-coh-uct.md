---
title: The universal coefficient theorem
---

For a chain complex of free abelian groups, this section proves that the integral homology determines the cohomology through $\operatorname{Hom}$ and $\operatorname{Ext}$, and the homology with coefficients through $\otimes$ and $\operatorname{Tor}$.

## The statement

Let $C$ be a chain complex and $G$ an abelian group. For a cocycle $\varphi \in \operatorname{Hom}(C_n, G)$ and a cycle $z \in C_n$, the value $\varphi(z)$ depends only on the classes of $\varphi$ and $z$, by the computation of Section 9.1. So there is a homomorphism
$$ \operatorname{ev} \colon H^n(C; G) \to \operatorname{Hom}(H_n(C), G) , \qquad \operatorname{ev}[\varphi]([z]) = \varphi(z) . $$ {#eq:coh-evaluation}
It is natural: for a chain map $f \colon C \to C'$ and a cocycle $\varphi$ of $C'$, $\operatorname{ev}(f^* [\varphi]) = \operatorname{ev}[\varphi] \circ f_*$.

::: theorem thm:coh-uct (The universal coefficient theorem for cohomology) {lean="none: Mathlib has no universal coefficient theorem"}
Let $C$ be a chain complex of free abelian groups, and let $G$ be an abelian group. For each $n$ there is a short exact sequence
$$ 0 \to \operatorname{Ext}(H_{n-1}(C), G) \to H^n(C; G) \xrightarrow{\operatorname{ev}} \operatorname{Hom}(H_n(C), G) \to 0 . $$ {#eq:coh-uct}
It is natural in chain maps $C \to C'$ of free chain complexes. It splits, so
$$ H^n(C; G) \cong \operatorname{Hom}(H_n(C), G) \oplus \operatorname{Ext}(H_{n-1}(C), G) , $$
but the splitting is not natural.
:::

This is the **universal coefficient theorem** (@fig:coh-uct-diagram). It applies to the singular, simplicial and cellular chains, which are free. For a space $X$ it reads
$$ H^n(X; G) \cong \operatorname{Hom}(H_n(X), G) \oplus \operatorname{Ext}(H_{n-1}(X), G) . $$ {#eq:coh-uct-space}

::: figure fig:coh-uct-diagram {fig=g5-coh-uct-diagram width=0.9}
The universal coefficient theorem as a short exact sequence of three groups. The left group comes from the torsion of $H_{n-1}$, and the right group from $H_n$. The dashed arrow back is a splitting. It exists, but it depends on a choice.
:::

## The proof

::: proof
Write $Z_n$ and $B_n$ for the cycles and the boundaries of $C$ in degree $n$, and $i_n \colon B_n \to Z_n$ for the inclusion.

1. *A split sequence.* The groups $Z_n$ and $B_{n-1}$ are subgroups of the free groups $C_n$ and $C_{n-1}$, so they are free (@prop:coh-subgroup-free). The sequence
$$ 0 \to Z_n \to C_n \xrightarrow{\partial} B_{n-1} \to 0 $$ {#eq:coh-uct-split}
is exact, and it splits since $B_{n-1}$ is free (@prop:modh-free-splits). Regard $Z$ and $B$ as chain complexes with zero boundary maps. Then @eq:coh-uct-split is a short exact sequence of chain complexes $0 \to Z \to C \to B' \to 0$, with $B'_n = B_{n-1}$, since $\partial \partial = 0$.
2. *The dual sequence.* By part 2 of @lem:coh-dual the dual sequence $0 \to \operatorname{Hom}(B', G) \to \operatorname{Hom}(C, G) \to \operatorname{Hom}(Z, G) \to 0$ is exact. The two outer cochain complexes have zero coboundaries, so they are their own cohomology. The long exact sequence @eq:coh-long-exact reads
$$ \cdots \to \operatorname{Hom}(Z_{n-1}, G) \xrightarrow{\delta} \operatorname{Hom}(B_{n-1}, G) \to H^n(C; G) \to \operatorname{Hom}(Z_n, G) \xrightarrow{\delta} \operatorname{Hom}(B_n, G) \to \cdots . $$
3. *The connecting map.* We show that $\delta$ is the restriction $i_n^*$, with $i_n^* \varphi = \varphi \circ i_n$. Let $\varphi \colon Z_n \to G$. Extend it to $\tilde{\varphi} \colon C_n \to G$ by the splitting. Then $\delta \tilde{\varphi} = \tilde{\varphi} \circ \partial_{n+1}$, and $\partial_{n+1}$ takes values in $B_n \subseteq Z_n$. So $\delta \tilde{\varphi}$ is the pull back of $\varphi \circ i_n$ along $\partial \colon C_{n+1} \to B_n$. By the definition of the connecting map, $\delta \varphi = \varphi \circ i_n$.
4. *Kernels and cokernels.* The long exact sequence gives the short exact sequence
$$ 0 \to \operatorname{coker} i_{n-1}^* \to H^n(C; G) \to \ker i_n^* \to 0 . $$
A map $Z_n \to G$ that kills $B_n$ is a map $H_n(C) \to G$, so $\ker i_n^* = \operatorname{Hom}(H_n(C), G)$. The map $H^n(C; G) \to \ker i_n^*$ restricts a cocycle to the cycles, so it is $\operatorname{ev}$. The sequence $0 \to B_{n-1} \xrightarrow{i_{n-1}} Z_{n-1} \to H_{n-1}(C) \to 0$ is a free resolution of $H_{n-1}(C)$. So $\operatorname{coker} i_{n-1}^* = \operatorname{Ext}(H_{n-1}(C), G)$ by @def:coh-ext. This gives @eq:coh-uct.
5. *Naturality and the splitting.* A chain map $f$ sends cycles to cycles and boundaries to boundaries. So it maps the sequences of steps 1 and 4 to the ones of $C'$, and the naturality of @eq:coh-long-exact gives the naturality of @eq:coh-uct. On the $\operatorname{Ext}$ term, $f$ maps one free resolution to the other, and @thm:coh-ext-well-defined shows that the map is the map induced by $f_*$. For the splitting, let $\psi \in \operatorname{Hom}(H_n(C), G)$, regard $\psi$ as a map $Z_n \to G$ that kills $B_n$, and extend it to $\tilde{\psi} \colon C_n \to G$ by the splitting of step 1. Then $\delta \tilde{\psi} = \tilde{\psi} \circ \partial = \psi \circ \partial = 0$, since $\partial$ takes values in $B_n$. So $\tilde{\psi}$ is a cocycle, and $\operatorname{ev}[\tilde{\psi}] = \psi$. The map $\psi \mapsto [\tilde{\psi}]$ is a right inverse of $\operatorname{ev}$, and the sequence splits by @thm:modh-split.
:::

The splitting of step 5 depends on the splitting of step 1. The next example shows that no choice of splittings can make them natural. Let $q \colon \mathbb{R}P^2 \to S^2$ collapse the $1$-skeleton $\mathbb{R}P^1$ of the CW structure of @prop:cw-projective to a point. Take $G = \mathbb{Z}/2$.

* In $S^2$, $H_1(S^2) = 0$, so $H^2(S^2; \mathbb{Z}/2) \cong \operatorname{Hom}(H_2(S^2), \mathbb{Z}/2) \cong \mathbb{Z}/2$, with no $\operatorname{Ext}$ part.
* In $\mathbb{R}P^2$, $H_2(\mathbb{R}P^2) = 0$, so $H^2(\mathbb{R}P^2; \mathbb{Z}/2) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, with no $\operatorname{Hom}$ part.
* The map $q^*$ on $H^2(\cdot; \mathbb{Z}/2)$ is an isomorphism. The chain map $q_\sharp \colon C_\bullet(\mathbb{R}P^2, \mathbb{R}P^1) \to C_\bullet(S^2, \mathrm{pt})$ of free complexes is an isomorphism on homology (@prop:exc-good-pair-quotient), so it is one on $H^2(\cdot; \mathbb{Z}/2)$ by @cor:coh-quasi-iso below. By the sequences of the pairs, $H^2(S^2, \mathrm{pt}; \mathbb{Z}/2) \to H^2(S^2; \mathbb{Z}/2)$ is an isomorphism, and $H^2(\mathbb{R}P^2, \mathbb{R}P^1; \mathbb{Z}/2) \to H^2(\mathbb{R}P^2; \mathbb{Z}/2)$ is onto, since $H^2(\mathbb{R}P^1; \mathbb{Z}/2) = 0$. An onto map between groups of order $2$ is an isomorphism.

A natural splitting would make $q^*$ map the $\operatorname{Hom}$ part of $H^2(S^2; \mathbb{Z}/2)$ into the $\operatorname{Hom}$ part of $H^2(\mathbb{R}P^2; \mathbb{Z}/2)$, which is $0$. Then $q^* = 0$, a contradiction. The sequence @eq:coh-uct is natural, and only the direct sum is not.

If all $H_n(C)$ are free, the $\operatorname{Ext}$ terms vanish and $H^n(C; G) \cong \operatorname{Hom}(H_n(C), G)$. If $G$ is a field of characteristic $0$, such as $\mathbb{Q}$ or $\mathbb{R}$, then $\operatorname{Ext}(A, G) = 0$ for finitely generated $A$, since $G = n G$, and $H^n(C; G)$ is the dual vector space of $H_n(C; G)$. For finitely generated groups $H_n(C) \cong \mathbb{Z}^{b_n} \oplus T_n$ with $T_n$ finite, and $G = \mathbb{Z}$,
$$ H^n(C) \cong \mathbb{Z}^{b_n} \oplus T_{n-1} . $$ {#eq:coh-uct-z}
The free part stays in degree $n$, and the torsion moves up from degree $n - 1$ to degree $n$. For $\mathbb{R}P^2$ this gives $\mathbb{Z}$, $0$, $\mathbb{Z}/2$, the result of Section 9.4.

## Homology with coefficients

The same proof, with $\cdot \otimes G$ in place of $\operatorname{Hom}(\cdot, G)$, gives the homology with coefficients.

::: theorem thm:coh-uct-homology (The universal coefficient theorem for homology) {lean="none: Mathlib has no universal coefficient theorem"}
Let $C$ be a chain complex of free abelian groups, and let $G$ be an abelian group. For each $n$ there is a natural short exact sequence
$$ 0 \to H_n(C) \otimes G \to H_n(C; G) \to \operatorname{Tor}(H_{n-1}(C), G) \to 0 . $$ {#eq:coh-uct-homology}
It splits, but the splitting is not natural.
:::

::: proof
Tensor the split sequence @eq:coh-uct-split with $G$. By @lem:coh-right-exact the result $0 \to Z \otimes G \to C \otimes G \to B' \otimes G \to 0$ is exact. The outer complexes have zero boundaries, and the long exact sequence of homology (@thm:exc-long-exact) reads
$$ \cdots \to B_n \otimes G \xrightarrow{i_n \otimes 1} Z_n \otimes G \to H_n(C; G) \to B_{n-1} \otimes G \xrightarrow{i_{n-1} \otimes 1} Z_{n-1} \otimes G \to \cdots . $$
As in step 3 of the proof of @thm:coh-uct, the connecting map is $i \otimes 1$. So we get a short exact sequence $0 \to \operatorname{coker}(i_n \otimes 1) \to H_n(C; G) \to \ker(i_{n-1} \otimes 1) \to 0$. By @lem:coh-right-exact applied to $B_n \to Z_n \to H_n(C) \to 0$, the cokernel is $H_n(C) \otimes G$. The kernel is $\operatorname{Tor}(H_{n-1}(C), G)$ by @def:coh-tor. Naturality follows as before. The projection $C_n \to Z_n$ of the splitting of step 1, tensored with $G$, gives a map $H_n(C; G) \to H_n(C) \otimes G$ that splits the sequence.
:::

For $\mathbb{R}P^2$ and $G = \mathbb{Z}/2$ the theorem gives $H_2(\mathbb{R}P^2; \mathbb{Z}/2) \cong 0 \oplus \operatorname{Tor}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, as in @prop:coh-rp2. The class $\sigma + \tau$ found there is the $\operatorname{Tor}$ part.

::: corollary cor:coh-quasi-iso (Chain maps that are isomorphisms on homology) {lean="none: the proof needs the universal coefficient theorem, which Mathlib does not have"}
Let $f \colon C \to C'$ be a chain map of chain complexes of free abelian groups such that $f_* \colon H_n(C) \to H_n(C')$ is an isomorphism for each $n$. Then for each abelian group $G$ and each $n$, the maps $f^* \colon H^n(C'; G) \to H^n(C; G)$ and $f_* \colon H_n(C; G) \to H_n(C'; G)$ are isomorphisms.
:::

::: proof
By naturality, $f$ maps the sequence @eq:coh-uct for $C'$ to the one for $C$. The maps on the outer terms are induced by the isomorphisms $f_*$ on $H_n$ and $H_{n-1}$, so they are isomorphisms. By the five lemma (@prop:exc-five-lemma), applied with zeros at the ends, the middle map $f^*$ is an isomorphism. The same argument works for @eq:coh-uct-homology.
:::

With the chain map of @thm:shom-simplicial-singular, simplicial and singular homology and cohomology with coefficients agree, and the proof of part 1 of @prop:coh-cellular is complete. Chapter 8 gives no chain map between the cellular and the singular chains. So for cellular homology with coefficients the split sequences give only an abstract isomorphism with the singular groups, as in part 2 of @prop:coh-cellular.

## Two algorithms

::: algorithm alg:coh-coboundary (Cohomology from the coboundary matrices)
1. input: the boundary matrices $\partial_n$ of a finite free chain complex, with $c_n$ the number of $n$-cells
2. for each $n$, let $\delta^n$ be the transpose of $\partial_{n+1}$, a matrix with $c_{n+1}$ rows and $c_n$ columns
3. compute the Smith normal form of each $\delta^n$, with rank $r_n$ and invariant factors $d_1, \dots, d_{r_n}$
4. return $H^n = \mathbb{Z}^{c_n - r_n - r_{n-1}} \oplus \bigoplus_{d_i > 1} \mathbb{Z}/d_i$, where the $d_i$ are those of $\delta^{n-1}$
:::

The rank of the cocycles $\ker \delta^n$ is $c_n - r_n$, and the coboundaries $\operatorname{im} \delta^{n-1}$ have rank $r_{n-1}$. The Smith form of $\delta^{n-1}$ shows that the quotient has the torsion $\mathbb{Z}/d_i$, as in @thm:shom-snf-homology. Over $\mathbb{Z}/p$ the same steps work with ranks over the field $\mathbb{Z}/p$.

::: algorithm alg:coh-uct (Cohomology from homology)
1. input: the homology groups $H_n = \mathbb{Z}^{b_n} \oplus \bigoplus_i \mathbb{Z}/t_{n,i}$ of a free chain complex, and a group $G$ that is $\mathbb{Z}$ or $\mathbb{Z}/m$
2. for each $n$, compute $\operatorname{Hom}(H_n, G)$ as $G^{b_n}$ plus $\operatorname{Hom}(\mathbb{Z}/t_{n,i}, G)$ for each $i$, by @prop:modh-hom-cyclic
3. compute $\operatorname{Ext}(H_{n-1}, G)$ as the sum of $\operatorname{Ext}(\mathbb{Z}/t_{n-1,i}, G)$, by @prop:coh-ext-cyclic
4. return $H^n(G) = \operatorname{Hom}(H_n, G) \oplus \operatorname{Ext}(H_{n-1}, G)$, by @thm:coh-uct
:::

The package `examples/G5/cohomology` follows both algorithms, with the method `Cohomology` and the function `UCT`. For the running spaces of Chapter 6 they agree, with coefficients $\mathbb{Z}$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ and $\mathbb{Z}/5$:

| Space | $H_0, H_1, H_2$ | $H^0, H^1, H^2$ | $H^0, H^1, H^2$ with $\mathbb{Z}/2$ |
| --- | --- | --- | --- |
| torus | $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$ | $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$ | $\mathbb{Z}/2, (\mathbb{Z}/2)^2, \mathbb{Z}/2$ |
| $\mathbb{R}P^2$ | $\mathbb{Z}, \mathbb{Z}/2, 0$ | $\mathbb{Z}, 0, \mathbb{Z}/2$ | $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/2$ |
| Klein bottle | $\mathbb{Z}, \mathbb{Z} \oplus \mathbb{Z}/2, 0$ | $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}/2$ | $\mathbb{Z}/2, (\mathbb{Z}/2)^2, \mathbb{Z}/2$ |
| $S^1 \vee S^1$ | $\mathbb{Z}, \mathbb{Z}^2, 0$ | $\mathbb{Z}, \mathbb{Z}^2, 0$ | $\mathbb{Z}/2, (\mathbb{Z}/2)^2, 0$ |

The program also checks $\delta \delta = 0$ on these complexes, on the triangulations of the torus with $7$ vertices and of $\mathbb{R}P^2$ with $6$ vertices, and on the projective spaces and lens spaces of Section 9.6.

::: check chk:coh-uct
1. A space has $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}^2 \oplus \mathbb{Z}/3$, $H_2 = \mathbb{Z}/4$ and $H_n = 0$ for $n \ge 3$. Find $H^n$ for all $n$.
2. For the same space, find $H^n(\cdot; \mathbb{Z}/2)$ and $H_n(\cdot; \mathbb{Z}/2)$.
3. Why does the theorem need the groups $C_n$ to be free? Look at step 1 of the proof.
:::
