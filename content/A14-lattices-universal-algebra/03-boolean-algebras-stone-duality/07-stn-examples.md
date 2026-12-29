---
title: Three examples
---

This section computes Stone spaces: of the finite-cofinite algebra, of free Boolean algebras, and of the countable atomless algebras.

## The finite-cofinite algebra

::: example ex:stn-finite-cofinite (The Stone space of the finite-cofinite algebra)
Let $A = \operatorname{FC}(\mathbb{N})$. For $n \in \mathbb{N}$ let $U_n$ be the principal ultrafilter of the sets that contain $n$. Let $U_\infty$ be the set of the cofinite sets. It is a proper filter, and for each $a \in A$ the set $a$ or the set $\mathbb{N} \setminus a$ is cofinite. So $U_\infty$ is an ultrafilter by @prop:stn-prime-ultrafilter.

There are no other ultrafilters. Let $U$ be one. Suppose that $U$ contains a finite set $a$. Then $a$ is the union of finitely many sets $\{n\}$, and $U$ contains one of them, since $U$ is prime. Then $U \supseteq U_n$, so $U = U_n$. If $U$ contains no finite set, then it contains the complement of each finite set, so $U \supseteq U_\infty$ and $U = U_\infty$.

So $S(A) = \{U_n : n \in \mathbb{N}\} \cup \{U_\infty\}$. For a finite set $a$, the set $\widehat{a}$ is the finite set of the $U_n$ with $n \in a$. For a cofinite set $a$, it is the set of the $U_n$ with $n \in a$, together with $U_\infty$. Under $n \mapsto U_n$ and $\infty \mapsto U_\infty$, these sets become the finite subsets of $\mathbb{N}$ and the sets that contain $\infty$ and miss finitely many numbers. They form a basis of $\mathbb{N}^*$, so the bijection is a homeomorphism. So $S(\operatorname{FC}(\mathbb{N}))$ is the space $\mathbb{N}^*$ of @sec:stn-opening, with the non-principal ultrafilter as the point at infinity.
:::

::: example ex:stn-inclusion-dual (The dual of an inclusion)
Let $\iota \colon \operatorname{FC}(\mathbb{N}) \to \mathcal{P}(\mathbb{N})$ be the inclusion. By @ex:stn-beta-n and @ex:stn-finite-cofinite, its dual map goes from $\beta \mathbb{N}$ to $\mathbb{N}^*$, and $\iota^*(U) = U \cap \operatorname{FC}(\mathbb{N})$. The principal ultrafilter of $n$ goes to $U_n$. A non-principal ultrafilter $U$ on $\mathbb{N}$ contains no finite set, as above, so it contains all cofinite sets, and it goes to $U_\infty$. So $\iota^*$ keeps the points of $\mathbb{N}$ and sends all of $\beta \mathbb{N} \setminus \mathbb{N}$ to $\infty$. It is onto, as @thm:stn-maps (4) predicts for an injective homomorphism.
:::

## Free Boolean algebras

::: definition def:stn-free (Free Boolean algebra) {lean="none: Mathlib has BooleanAlgebra at commit fc4f59e577f and no free Boolean algebra on a set; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $G$ be a set. A **free Boolean algebra** on $G$ is a Boolean algebra $F$ with a map $e \colon G \to F$ that has this property. For each Boolean algebra $B$ and each map $g \colon G \to B$, there is exactly one homomorphism $h \colon F \to B$ with $h \circ e = g$.
:::

Two free Boolean algebras on $G$ are isomorphic, by an isomorphism that matches the maps $e$. The usual proof applies the definition to each of them and to the identity. Stone duality finds a concrete one.

::: proposition prop:stn-free (Free Boolean algebras) {lean="none: Mathlib has TopologicalSpace.Clopens at commit fc4f59e577f and no free Boolean algebra; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $G$ be a set, and for $x \in G$ let $e(x)$ be the clopen set of the points $s$ of the Cantor cube $2^G$ with $s(x) = 1$. Then $\operatorname{Clop} 2^G$ with the map $e$ is a free Boolean algebra on $G$. If $G$ has $n$ elements, it has $2^{2^n}$ elements.
:::

::: proof
Let $g \colon G \to B$ be a map to a Boolean algebra. For an ultrafilter $V$ of $B$ define $\varphi(V) \in 2^G$ by $\varphi(V)(x) = 1$ when $g(x) \in V$, and $0$ otherwise. The inverse image under $\varphi$ of the set $\{s : s(x) = 1\}$ is $\widehat{g(x)}$, and that of its complement is $\widehat{g(x)'}$. So each coordinate of $\varphi$ is continuous, and $\varphi \colon S(B) \to 2^G$ is continuous (@thm:spq-product-universal). Let $\alpha(b) = \widehat{b}$, an isomorphism of $B$ onto $\operatorname{Clop} S(B)$ by @thm:stn-stone-space, which rests on @thm:bool-ultrafilter-lemma. Put $h(K) = \alpha^{-1}(\varphi^{-1}(K))$ for $K \in \operatorname{Clop} 2^G$. Then $h$ is a homomorphism, and $h(e(x)) = \alpha^{-1}(\widehat{g(x)}) = g(x)$.

For uniqueness, let $H \subseteq G$ be finite and $s \colon H \to \{0, 1\}$. The cylinder $[s]$ is the intersection of the sets $e(x)$ with $s(x) = 1$ and the complements of the sets $e(x)$ with $s(x) = 0$, for $x \in H$. A clopen set is a union of cylinders, and it is compact, so it is a finite union of cylinders. So finitely many operations build each element of $\operatorname{Clop} 2^G$ from the sets $e(x)$. Two homomorphisms that agree on the sets $e(x)$ agree on all of them.

If $G$ has $n$ elements, then $2^G$ is a finite discrete space with $2^n$ points, and its clopen sets are all its $2^{2^n}$ subsets.
:::

@fig:stn-free shows the case of two generators. For an infinite set $G$ the algebra is atomless. Indeed, a nonempty cylinder $[s]$ with $s \colon H \to \{0, 1\}$ contains a smaller nonempty cylinder that also fixes a coordinate outside $H$.

::: figure fig:stn-free {fig=a14-stn-free width=0.8}
The space $2^{\{x, y\}}$ has four points. The generators $e(x)$ and $e(y)$ are the right column and the top row. Each of the $16$ subsets is clopen and is a union of the four atoms $e(x) \cap e(y)$, $e(x) \cap e(y)'$, $e(x)' \cap e(y)$ and $e(x)' \cap e(y)'$.
:::

## Countable atomless algebras

A Boolean algebra is *atomless* when it has no atom. The algebra $\operatorname{Clop} C$ of the Cantor set is countable by @ex:stn-cantor-clopen and atomless, since each piece of level $n$ contains two pieces of level $n + 1$. The free algebra $\operatorname{Clop} 2^{\mathbb{N}}$ is another example, since there are countably many cylinders. The next theorem shows that these two are isomorphic.

::: theorem thm:stn-cantor (Countable atomless Boolean algebras) {lean="none: Mathlib has BooleanAlgebra and IsAtom at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
1. Any two countable atomless Boolean algebras with $0 \ne 1$ are isomorphic.
2. Each nonempty compact metrizable space that is zero-dimensional and has no isolated points is homeomorphic to the Cantor set.
:::

Here is the plan of the proof of (1).

- An atomless algebra with $0 \ne 1$ is infinite, since a minimal nonzero element of a finite one is an atom. So list the elements of the algebras $A$ and $B$ as $a_0, a_1, \dots$ and $b_0, b_1, \dots$.
- Build finite subalgebras $A_0 \subseteq A_1 \subseteq \dots$ of $A$ and isomorphisms $h_k$ of $A_k$ onto subalgebras of $B$, each $h_{k+1}$ an extension of $h_k$.
- At step $2k$ put $a_k$ into the domain. At step $2k + 1$ put $b_k$ into the image. One lemma does both steps.
- The union of the maps $h_k$ is the isomorphism.

::: proof
*The lemma.* Let $D \subseteq A$ be a finite subalgebra, let $h$ be an isomorphism of $D$ onto a subalgebra of $B$, and let $a \in A$. We extend $h$ to a finite subalgebra $E$ that contains $D$ and $a$. Let $p_1, \dots, p_m$ be the atoms of $D$, so that each element of $D$ is the join of a unique set of them (@thm:bool-finite-representation). For each $i$, if $p_i \wedge a$ and $p_i \wedge a'$ are both nonzero, then $h(p_i) \ne 0$ is no atom of $B$. So there is a $c_i$ with $0 < c_i < h(p_i)$. We send $p_i \wedge a$ to $c_i$ and $p_i \wedge a'$ to $h(p_i) \wedge c_i'$. The second image is not $0$, since otherwise $h(p_i) \le c_i$. If one of $p_i \wedge a$ and $p_i \wedge a'$ is $0$, the other is $p_i$, and we send it to $h(p_i)$.

Call the nonzero elements $p_i \wedge a$ and $p_i \wedge a'$ the new atoms. They are pairwise disjoint, and their join is $1$. So the joins of sets of new atoms form a subalgebra $E$. The complement of such a join is the join of the other new atoms. It has at most $2^{2m}$ elements. It contains $p_i = (p_i \wedge a) \vee (p_i \wedge a')$ and $a = \bigvee_i (p_i \wedge a)$, and its atoms are the new atoms. Their images are nonzero. The images of $p_i \wedge a$ and $p_i \wedge a'$ are disjoint, and their join is $h(p_i)$, since $c_i \le h(p_i)$. For $i \ne j$ they lie below $h(p_i)$ and $h(p_j)$, and $h(p_i) \wedge h(p_j) = h(0) = 0$. So all images are pairwise disjoint, and their join is $h(p_1) \vee \dots \vee h(p_m) = h(1) = 1$. Send each join of new atoms to the join of their images. This map is an isomorphism of $E$ onto a subalgebra of $B$. Indeed, on both sides each element is the join of a unique set of these elements, and its complement is the join of the others. The map extends $h$.

*The construction.* Let $A_0 = \{0, 1\}$ and $h_0(0) = 0$, $h_0(1) = 1$, and let $A_k$ be the domain of $h_k$. Given $h_{2k}$, the lemma for $h_{2k}$ and $a_k$ gives $h_{2k+1}$. Given $h_{2k+1}$, its inverse $g$ is an isomorphism of a finite subalgebra of $B$ onto $A_{2k+1}$. The lemma for $g$ and $b_k$, with the roles of $A$ and $B$ exchanged, gives an extension $g_1$ of $g$ whose domain contains $b_k$. Let $h_{2k+2}$ be the inverse of $g_1$. It extends $h_{2k+1}$, and its image contains $b_k$. Each choice of an element $c_i$ can take the one of least index in the list, so the proof makes no free choices. Let $h$ be the union of all maps $h_k$. Its domain is $A$, and its image is $B$. Any two elements lie in one $A_k$, so $h$ keeps the operations and is injective. This proves (1).

For (2), let $X$ be such a space. It is compact, so it is a Lindelöf space, and it is second countable by @prop:metz-necessary. Let $\mathcal{B}$ be a countable basis. A clopen set is a union of members of $\mathcal{B}$, and it is compact, so it is a finite union of them. So $\operatorname{Clop} X$ is countable. Let $K$ be a nonempty clopen set and $x \in K$. Since $x$ is not isolated, $K$ has a point $y \ne x$. Some clopen $L$ contains $x$ and not $y$, so $\varnothing \ne K \cap L \ne K$, and $K$ is no atom. So $\operatorname{Clop} X$ is countable and atomless, with $\varnothing \ne X$. The Cantor set is such a space, by @thm:cpt-cantor-set and @ex:stn-cantor-clopen. By (1), $\operatorname{Clop} X \cong \operatorname{Clop} C$. By @thm:stn-recover and @thm:stn-maps, $X \cong S(\operatorname{Clop} X) \cong S(\operatorname{Clop} C) \cong C$.
:::

By @prop:stn-boolean-space, part (2) is Brouwer's theorem, which N3 states without proof (@sec:mcon-components). Part (2) for $2^{\mathbb{N}}$ gives the homeomorphism of @thm:tych-cantor-cube again, by another map.

::: example ex:stn-back-and-forth (The first steps of the back-and-forth)
Let $A = \operatorname{Clop} C$ and $B = \operatorname{Clop} 2^{\mathbb{N}}$. Write $[t]$ for the cylinder of the sequences that begin with the word $t$, and $C[u, v]$ for $C \cap [u, v]$. Suppose that $a_0 = C[0, \frac{1}{3}]$ and $b_0 = [01] \cup [11]$, the set of the sequences with second term $1$.

Step 0: the atom $C$ of $A_0$ meets $a_0$ and its complement. Choose $c = [0]$ below $h_0(C) = 2^{\mathbb{N}}$. Then $h_1$ sends $C[0, \frac{1}{3}]$ to $[0]$ and $C[\frac{2}{3}, 1]$ to $[1]$.

Step 1: the element $b_0$ splits both atoms $[0]$ and $[1]$ of the image. On the side of $A$ choose $C[0, \frac{1}{9}]$ below $C[0, \frac{1}{3}]$, and $C[\frac{2}{3}, \frac{7}{9}]$ below $C[\frac{2}{3}, 1]$. Then $h_2$ sends $C[0, \frac{1}{9}]$, $C[\frac{2}{9}, \frac{1}{3}]$, $C[\frac{2}{3}, \frac{7}{9}]$ and $C[\frac{8}{9}, 1]$ to $[01]$, $[00]$, $[11]$ and $[10]$.

@fig:stn-back-and-forth shows the maps $h_0$, $h_1$ and $h_2$. Here the choices are ours. These choices already differ from the map of @thm:tych-cantor-cube. That map goes from $2^{\mathbb{N}}$ to $C$, and its inverse sends $C[0, \frac{1}{9}]$ to $[00]$.
:::

::: figure fig:stn-back-and-forth {fig=a14-stn-back-and-forth width=0.9}
The maps $h_0$, $h_1$ and $h_2$ of the back-and-forth. The upper line of each row shows clopen sets of the Cantor set, and the lower line those of $2^{\mathbb{N}}$. The lower line draws the cylinder $[t]$ as the interval of the binary fractions that begin with $t$. At each step the map matches the atoms of the finite subalgebras on the two sides. The new element splits some atoms on both sides.
:::

::: check chk:stn-examples

1. How many elements has the free Boolean algebra on three generators, and how many atoms?
2. Is $\operatorname{FC}(\mathbb{N})$ atomless?
:::
