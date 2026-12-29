---
title: Bases
---

In practice a topology is given by families of arrows, as the open covers of a space are. The families are not sieves, and different families can give the same sieves. This section says which families of families give a topology. The definition follows SGA 4 [@artingrothendieckverdier1972], with one change: it does not ask for pullbacks.

## Covering families

::: definition def:gtop-pretopology (Basis for a Grothendieck topology) {lean="none: Mathlib has the version with pullbacks as CategoryTheory.Pretopology, and this chapter has no Lean ties"}
Let $\mathcal{C}$ be small. A **basis for a Grothendieck topology** on $\mathcal{C}$ assigns to each object $c$ a set $K(c)$ of families $(f_i \colon c_i \to c)_{i \in I}$, the *covering families*, with three properties.

1. *Isomorphisms.* For each isomorphism $f \colon d \to c$, the family $(f)$ with one member is in $K(c)$.
2. *Stability.* For each $(f_i \colon c_i \to c)_i \in K(c)$ and each arrow $g \colon d \to c$, there is a family $(h_j \colon d_j \to d)_j \in K(d)$ such that each $g h_j$ factors through some $f_i$.
3. *Transitivity.* If $(f_i \colon c_i \to c)_i \in K(c)$ and $(g_{ij} \colon c_{ij} \to c_i)_j \in K(c_i)$ for each $i$, then $(f_i g_{ij})_{i, j} \in K(c)$.
:::

If $\mathcal{C}$ has pullbacks (@def:lim-pullback), one often asks in axiom 2 that the pulled back family $(c_i \times_c d \to d)_i$ is in $K(d)$. This form implies axiom 2, with the projections $c_i \times_c d \to d$ as the $h_j$. The form above works in each category, and we need it. Two of our sites do not have all pullbacks: the category $\mathbb{G}$ of graphs, by @ex:gtop-atomic, and $\mathsf{FinInj}^{\mathrm{op}}$.

::: proposition prop:gtop-basis (The topology of a basis) {lean="none: Mathlib has the topology of a pretopology as CategoryTheory.Pretopology.toGrothendieck, for categories with pullbacks, and this chapter has no Lean ties"}
Let $K$ be a basis on $\mathcal{C}$. For each object $c$, let $J(c)$ be the set of the sieves on $c$ that contain some family of $K(c)$. Then $J$ is a Grothendieck topology, the topology *generated* by $K$. It is the smallest topology in which the sieve $\langle F \rangle$ covers for each $F \in K(c)$.
:::

::: proof
A sieve contains the family $F$ if and only if it contains $\langle F \rangle$, by @prop:gtop-sieve-pullback.

*Maximality.* The sieve $\top_c$ contains the family $(1_c)$, which is in $K(c)$ by axiom 1.

*Stability.* Let $S \supseteq F = (f_i)_i$ with $F \in K(c)$, and let $g \colon d \to c$. Axiom 2 gives $(h_j)_j \in K(d)$ with $g h_j = f_i u$ for some $i$ and $u$. Then $g h_j \in S$, so $h_j \in g^* S$ for each $j$, and $g^* S \in J(d)$.

*Transitivity.* Let $S \supseteq F = (f_i \colon c_i \to c)_i$ with $F \in K(c)$, and let $R$ be a sieve with $f^* R \in J$ for each $f \in S$. For each $i$ the sieve $f_i^* R$ contains a family $(g_{ij})_j \in K(c_i)$. So $f_i g_{ij} \in R$ for all $i$ and $j$. By axiom 3 the family $(f_i g_{ij})_{i,j}$ is in $K(c)$, and $R \in J(c)$.

A topology in which each $\langle F \rangle$ covers contains each sieve that contains some $\langle F \rangle$, by @prop:gtop-saturation. So it contains $J$.
:::

Axiom 3 is used only for transitivity. Without it, the sieves that contain a family of $K$ satisfy maximality and stability, but in general not transitivity. Section 2.9 shows how to generate a topology from any set of sieves.

## Examples

::: example ex:gtop-bases (Bases)
1. *Open covers.* On $\mathsf{Open}(X)$ let $K(U)$ be the families of open subsets of $U$ with union $U$. The three axioms are the three facts of Section 2.1. The generated topology is the open cover topology of @ex:gtop-open-cover.
2. *Finite covers.* On $\mathsf{Open}(X)$ let $K'(U)$ be the finite families with union $U$. The axioms hold, since a finite family of finite families is finite. In the generated topology, a sieve covers $U$ if it contains finitely many open sets with union $U$. For $X = \mathbb{R}$ this topology is smaller than the open cover topology. The sieve of the intervals $(-n, n)$ covers $\mathbb{R}$ in the open cover topology, and no finitely many of its members cover $\mathbb{R}$.
3. *Countable covers.* On $\mathsf{Open}(\mathbb{R}^n)$ let $K''(U)$ be the countable families with union $U$. They generate the open cover topology. Let $S$ be a sieve with $\bigcup S = U$. The open balls with rational center and rational radius that lie in some member of $S$ are in $S$, since $S$ is a sieve. Each point of $U$ lies in one of them, and there are countably many. So $S$ contains a family of $K''(U)$.
4. *One arrow.* Let $\mathcal{C}$ satisfy the condition on squares, and let $K(c)$ be the families $(f)$ with one member. Axiom 2 is the condition on squares, and axiom 3 holds since $(f g)$ again has one member. A sieve contains such a family if and only if it is nonempty. So the basis generates the atomic topology.
:::

Parts 1 and 3 show that one topology has many bases. The largest basis of a topology $J$ consists of all families $F$ with $\langle F \rangle \in J(c)$.

## A site without all pullbacks

Part 4 applies to $\mathsf{FinInj}^{\mathrm{op}}$, where the families with one arrow form a basis of the atomic topology. This site does not have all pullbacks, so the form of axiom 2 with pullbacks does not apply there.

::: example ex:gtop-no-pushouts (The injections have no pushouts)
A pullback in $\mathsf{FinInj}^{\mathrm{op}}$ is a pushout in $\mathsf{FinInj}$. Let $a$ be a name, let $\varnothing \to \{a\}$ be the empty map, and suppose that the pair $\{a\} \leftarrow \varnothing \to \{a\}$ has a pushout $p, q \colon \{a\} \to P$. The pair of identities of $\{a\}$ is a cocone, so there is an injection $u \colon P \to \{a\}$ with $u p = u q = 1$. Then $P$ has one element, and $p = q$. Let $b \ne a$ be a second name. The two maps $\{a\} \to \{a, b\}$ with the values $a$ and $b$ also form a cocone. They would both be equal to $v p = v q$ for the injection $v \colon P \to \{a, b\}$, which is false. So this pair of arrows of $\mathsf{FinInj}^{\mathrm{op}}$ has no pullback.
:::

The basis of one arrow is a basis in the sense of @def:gtop-pretopology, and @prop:gtop-basis applies without pullbacks. Section 2.6 tests sheaves on this basis.

::: check chk:gtop-bases
1. Is the set of all families $F$ with $\langle F \rangle = \top_c$ a basis? Which topology does it generate?
2. Let $K(c)$ be the set of all families of arrows into $c$. Is $K$ a basis, and which topology does it generate?
3. Give a sieve on $(0, 1)$ that covers in the open cover topology and contains no finite cover. Does the finite cover topology on $\mathsf{Open}([0, 1])$ equal the open cover topology?
:::
