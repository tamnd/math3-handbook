---
title: Sheaves on projective space
---

## The sheaf of a graded module

On $\operatorname{Spec} A$ a module gives a sheaf. On projective space a graded module does. Let $A$ be any ring, $n \ge 0$, and $S = A[x_0, \dots, x_n]$ with the grading by the degree. We write $\mathbb{P} = \mathbb{P}^n_A$. By @def:schm-projective-space it is glued from the affine schemes $U_i = \operatorname{Spec} A_i$, where $A_i = A[x_0/x_i, \dots, x_n/x_i]$ is the ring of the elements of degree $0$ in $S_{x_i}$.

In A7 a graded module has degrees $n \ge 0$ (@def:hsam-graded-module). Here we allow negative degrees. A *graded $S$-module* is an $S$-module with a decomposition $M = \bigoplus_{d \in \mathbb{Z}} M_d$ into subgroups such that $S_e M_d \subseteq M_{d + e}$. The modules of A7 are those with $M_d = 0$ for $d < 0$. For $e \in \mathbb{Z}$ the *shifted module* $M(e)$ is $M$ with the new degrees $M(e)_d = M_{d + e}$.

For a homogeneous element $f \in S$ of degree $e \geq 1$ the module $M_f$ is graded over $S_f$: the fraction $m/f^r$ with $m \in M_d$ has the degree $d - re$. We write $M_{(f)}$ for its part of degree $0$. So $S_{(x_i)} = A_i$, and $M_{(x_i)}$ is a module over $A_i$.

::: lemma lem:qcoh-graded-pieces (The overlap) {lean="none: the proof is long and is left to a later pass"}
Let $M$ be a graded $S$-module. The module $M_{(x_ix_j)}$ is the localization of the $A_i$-module $M_{(x_i)}$ at the element $x_j/x_i$ of $A_i$.
:::

::: proof
In $S_{x_i}$ the elements $x_j$ and $x_j/x_i$ differ by a unit. So $M_{x_ix_j}$ is the localization of $M_{x_i}$ at $x_j/x_i$. This element has degree $0$. So the localization can be done in each degree, and in degree $0$ it is the claim.
:::

On the overlap $U_i \cap U_j$, the open set $D(x_j/x_i)$ of $U_i$, the sheaf of $M_{(x_i)}$ is the sheaf of $M_{(x_ix_j)}$. The sheaf of $M_{(x_j)}$ restricts to the same sheaf. So the sheaves on the $U_i$ glue, with the identity of $M_{(x_ix_j)}$ as gluing maps. The cocycle condition on $U_i \cap U_j \cap U_l$ holds, since all maps there are the identity of $M_{(x_ix_jx_l)}$. By @thm:lrs-glue-sheaves we get one sheaf.

::: definition def:qcoh-graded (Sheaf of a graded module) {lean="none: the definition is left to a later pass, with the results that use it"}
The *sheaf of a graded module* $M$ is the quasi-coherent sheaf $\widetilde{M}$ on $\mathbb{P}^n_A$ with $\Gamma(U_i, \widetilde{M}) = M_{(x_i)}$ and the gluing above. The **twisting sheaf** is $\mathcal{O}(1) = \widetilde{S(1)}$, and we put $\mathcal{O}(d) = \widetilde{S(d)}$ for each $d \in \mathbb{Z}$. For an $\mathcal{O}_{\mathbb{P}}$-module $\mathcal{F}$ we write $\mathcal{F}(d) = \mathcal{F} \otimes \mathcal{O}(d)$.
:::

The functor $M \mapsto \widetilde{M}$ is exact, because on each $U_i$ it is a localization and the part of degree $0$. It commutes with direct sums.

What is $\mathcal{O}(d)$ on $U_i$? An element of degree $d$ in $S_{x_i}$ is $x_i^d$ times an element of degree $0$. So
$$ \Gamma(U_i, \mathcal{O}(d)) = x_i^d A_i , $$ {#eq:qcoh-twist-basis}
and $\mathcal{O}(d)$ is locally free of rank $1$ with the basis $x_i^d$ on $U_i$.

If a section is $s_i x_i^d$ on $U_i$ and $s_j x_j^d$ on $U_j$, then $s_i = (x_j/x_i)^d s_j$. Over a field these are the transition functions of the line bundle $\mathcal{O}(d)$ of G7 (@def:vspc-twist, @eq:vspc-section).

::: proposition prop:qcoh-twist (Twists) {lean="none: the statement uses the sheaf on Proj of a graded module, which this library has not stated yet"}
For a graded $S$-module $M$ and $d \in \mathbb{Z}$ we have $\widetilde{M} \otimes \mathcal{O}(d) \cong \widetilde{M(d)}$. In particular $\mathcal{O}(d) \otimes \mathcal{O}(e) \cong \mathcal{O}(d + e)$, and $\mathcal{F}(d)(e) \cong \mathcal{F}(d + e)$ for each $\mathcal{O}_{\mathbb{P}}$-module $\mathcal{F}$.
:::

::: proof
On $U_i$ the map $M_{(x_i)} \otimes_{A_i} x_i^d A_i \to M(d)_{(x_i)}$, $m \otimes x_i^d \mapsto x_i^d m$, is an isomorphism, because $x_i$ is a unit in $S_{x_i}$. It is multiplication in $M_{x_i}$, so these maps agree on the overlaps. The second claim is the case $M = S(d)$, with $e$ in place of $d$. The third claim follows from the second.
:::

## The sections are the forms

::: theorem thm:qcoh-sections (Sections of $\mathcal{O}(d)$) {lean="none: the statement uses the twisting sheaves on Proj, which this library has not stated yet"}
Let $A$ be a ring, $n \ge 1$ and $d \in \mathbb{Z}$. The map
$$ S_d \to \Gamma(\mathbb{P}^n_A, \mathcal{O}(d)) , $$ {#eq:qcoh-sections}
that sends a form $F$ to the section with the value $F \in x_i^d A_i$ on each $U_i$, is an isomorphism of $A$-modules. For $d < 0$ both sides are $0$.
:::

::: proof
Let $L = S_{x_0 \cdots x_n} = A[x_0^{\pm 1}, \dots, x_n^{\pm 1}]$. It has the $A$-basis of all monomials $x^a = x_0^{a_0} \cdots x_n^{a_n}$ with $a \in \mathbb{Z}^{n + 1}$. All modules $x_i^dA_i$ and all sections over the overlaps are submodules of $L$, and restriction is the inclusion. So a section over $\mathbb{P}^n_A$ is one element $s$ of $L$ that lies in each $x_i^d A_i$.

The module $x_i^d A_i$ is spanned by the monomials $x^a$ with $a_0 + \dots + a_n = d$ and $a_j \ge 0$ for all $j \ne i$. Since $n \ge 1$ there are two different indices $i$. Together they give $a_j \ge 0$ for all $j$. So the intersection is spanned by the monomials of degree $d$ in $S$, that is, it is $S_d$.
:::

The case $n = 0$ is different. Then there is one piece and one condition, and no second index forbids a negative exponent of $x_0$. So $\Gamma(\mathbb{P}^0_A, \mathcal{O}(d)) = A x_0^d$ for each $d \in \mathbb{Z}$, also for negative $d$. The theorem fails there for $A \ne 0$ and $d < 0$.

Over a field the theorem is @prop:vspc-sections, and now it holds over $\mathbb{Z}$ and over each ring. For $d = 0$ it is @prop:schm-projective-functions.

::: example ex:qcoh-quadrics (Forms of degree 2)
On $\mathbb{P}^2_A$ the sections of $\mathcal{O}(2)$ are a free $A$-module with the basis $x_0^2$, $x_0x_1$, $x_0x_2$, $x_1^2$, $x_1x_2$, $x_2^2$. The rank is $6$. In general $S_d$ for $d \ge 0$ is free of rank $\binom{n + d}{n}$. @fig:qcoh-twist shows the bases on $\mathbb{P}^1$.
:::

::: figure fig:qcoh-twist {fig=g13-qcoh-twist width=0.95}
The sections of $\mathcal{O}(d)$ on $\mathbb{P}^1$ for $d$ from $-2$ to $3$. In the row of $d$ the column $a$ stands for the monomial $x_0^{d - a}x_1^a$. Over $U_0$ the exponent of $x_1$ must be at least $0$: the marks to the right of the first line. Over $U_1$ the exponent of $x_0$ must be at least $0$: the marks to the left of the second line. The filled marks satisfy both conditions, and the faint mark satisfies neither.
:::

::: example ex:qcoh-minus-one (No sections, but enough after a twist)
Let $A \ne 0$. On $\mathbb{P}^1_A$ the sheaf $\mathcal{O}(-1)$ has only the section $0$. It is not $0$, since it is free of rank $1$ on each piece. So the global sections do not see it. But $\mathcal{O}(-1) \otimes \mathcal{O}(1) = \mathcal{O}$ has the section $1$, which generates it. This also shows that the presheaf $U \mapsto \mathcal{F}(U) \otimes \mathcal{G}(U)$ need not be a sheaf: at $U = \mathbb{P}^1_A$ its value for $\mathcal{O}(-1)$ and $\mathcal{O}(1)$ is $0$.
:::

## From a sheaf to a graded module

One module of global sections is not enough to know a sheaf. All twists together are enough. For an $\mathcal{O}_{\mathbb{P}}$-module $\mathcal{F}$ let
$$ \Gamma_\ast(\mathcal{F}) = \bigoplus_{d \in \mathbb{Z}} \Gamma(\mathbb{P}^n_A, \mathcal{F}(d)) . $$ {#eq:qcoh-gamma-star}
A form $F \in S_e$ is a section of $\mathcal{O}(e)$, and $s \mapsto s \otimes F$ maps $\Gamma(\mathbb{P}, \mathcal{F}(d))$ to $\Gamma(\mathbb{P}, \mathcal{F}(d + e))$. So $\Gamma_\ast(\mathcal{F})$ is a graded $S$-module. By @thm:qcoh-sections $\Gamma_\ast(\mathcal{O}) = S$ for $n \ge 1$.

::: theorem thm:qcoh-gamma-star (Each quasi-coherent sheaf is graded) {lean="none: the statement uses the sheaf on Proj of a graded module, which this library has not stated yet"}
Let $\mathcal{F}$ be a quasi-coherent sheaf on $\mathbb{P}^n_A$, for any ring $A$ and $n \ge 0$. The sheaf of the graded module $\Gamma_\ast(\mathcal{F})$ is isomorphic to $\mathcal{F}$.
:::

::: proof
Let $M = \Gamma_\ast(\mathcal{F})$. On $U_i$ the section $x_i$ generates $\mathcal{O}(1)$. So for $s \in \Gamma(\mathbb{P}, \mathcal{F}(d))$ there is exactly one $t \in \Gamma(U_i, \mathcal{F})$ with $s|_{U_i} = t \otimes x_i^d$. We map $s/x_i^d \in M_{(x_i)}$ to $t$. This is defined, since $s \otimes x_i$ and $x_i^{d + 1}$ give the same $t$. The maps are linear, and they agree on the overlaps. So we have a morphism $\widetilde{M} \to \mathcal{F}$.

It is bijective over $U_i$ by @lem:qcoh-extend, applied to $\mathcal{L} = \mathcal{O}(1)$ and $f = x_i$. Here $\mathbb{P}_{x_i} = U_i$, and $\mathbb{P}$ is quasi-compact and quasi-separated. *Injective*: if $t = 0$, then $s|_{U_i} = 0$, so $s \otimes x_i^r = 0$ for some $r$, and $s/x_i^d = 0$. *Onto*: for each $t$ some $t \otimes x_i^r$ extends to $s \in \Gamma(\mathbb{P}, \mathcal{F}(r))$, and $s/x_i^r$ goes to $t$.
:::

For a closed subscheme $Z$ of $\mathbb{P}^n_A$ with $n \ge 1$ the module $I = \Gamma_\ast(\mathcal{I}_Z)$ is an ideal of $S$: it consists of sums of the forms that vanish on $Z$. The theorem gives $\widetilde{I} = \mathcal{I}_Z$. So each closed subscheme of $\mathbb{P}^n_A$ is given by homogeneous equations. Different homogeneous ideals can give the same subscheme (@exr:qcoh-large-degrees).

::: check chk:qcoh-proj
1. Find the sections of $\mathcal{O}(2)$ on $\mathbb{P}^3_{\mathbb{Z}}$, their rank, and the restriction of $x_0x_1$ to $U_0$ as a multiple of the basis.
2. Let $M = S/(x_0)$ on $\mathbb{P}^1_k$. Compute $M_{(x_0)}$ and $M_{(x_1)}$. Which sheaf is $\widetilde{M}$?
3. The point $Z = V(x_1)$ of $\mathbb{P}^1_k$ has $\mathcal{I}_Z \cong \mathcal{O}(-1)$. Tensor the sequence @eq:qcoh-ideal-sequence with $\mathcal{O}(-1)$, and show that the map on global sections is not onto.
4. Find a graded module that gives the structure sheaf of the point $(1 : 0)$ of $\mathbb{P}^1_k$ and is $0$ in all negative degrees. Which one is $\Gamma_\ast$ of it?
:::
