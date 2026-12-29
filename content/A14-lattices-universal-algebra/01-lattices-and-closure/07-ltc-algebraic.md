---
title: Algebraic lattices
---

The lattices of @sec:ltc-closure-operators are all complete, but they are not all alike. Take a family of subgroups $H_i$ of a group $G$. An element of the join $\bigvee H_i$ is a product of finitely many elements of the $H_i$, so it lies in the join of finitely many of them. The closed sets of the real line do not behave like this: the point $0$ is in the closure of $(0, 1)$, but it is not in the closure of any finite subset of $(0, 1)$. This section turns that difference into a property of lattices.

## Compact elements

::: definition def:ltc-compact (Compact element, algebraic lattice) {lean="none: Mathlib has IsCompactElement and IsCompactlyGenerated at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $L$ be a complete lattice. An element $k \in L$ is a **compact element** when for each $S \subseteq L$ with $k \le \bigvee S$ there is a finite $T \subseteq S$ with $k \le \bigvee T$. We write $K(L)$ for the set of the compact elements of $L$. The lattice $L$ is an **algebraic lattice** when each element of $L$ is the join of a set of compact elements.
:::

The name comes from topology. A subset of a space is compact when each cover by open sets has a finite subcover (@def:tcpt-compact), and the definition above has the same shape. Mathlib states compactness with directed sets in place of finite subsets, and it proves the two forms equivalent in the lemma `isCompactElement_iff_exists_le_sSup_of_le_sSup`.

Some facts follow at once from the definition.

1. The least element $0$ is compact: take $T = \varnothing$, since $0 \le \bigvee \varnothing$.
2. If $k_1$ and $k_2$ are compact, then $k_1 \vee k_2$ is compact. If $k_1 \vee k_2 \le \bigvee S$, take finite sets $T_1, T_2 \subseteq S$ with $k_1 \le \bigvee T_1$ and $k_2 \le \bigvee T_2$. Then $k_1 \vee k_2 \le \bigvee (T_1 \cup T_2)$.
3. In a finite lattice each subset $S$ is finite, so each element is compact, and each finite lattice is algebraic.

In an algebraic lattice, each element $a$ is the join of the set $K(L) \cap \mathord{\downarrow} a$ of the compact elements below it. If $a = \bigvee A$ with $A \subseteq K(L)$, then $A \subseteq K(L) \cap \mathord{\downarrow} a$, so $a \le \bigvee (K(L) \cap \mathord{\downarrow} a) \le a$.

::: example ex:ltc-compact-examples (Compact elements in three lattices)
1. *Power sets.* In $\mathcal{P}(X)$ the compact elements are the finite subsets. Let $A$ be finite, and let $A \subseteq \bigcup \mathcal{S}$. Each point of $A$ lies in some member of $\mathcal{S}$. Choose one member for each point; these finitely many members cover $A$. Now let $A$ be infinite. Then $A$ is the union of its one-point subsets, and the union of finitely many of them is finite, so it does not contain $A$. Each set is the union of its finite subsets, so $\mathcal{P}(X)$ is algebraic.
2. *The unit interval.* In $[0, 1]$ the only compact element is $0$. For $0 < a \le 1$, the number $a$ is the join of the set $\{a - a/n : n \ge 1\}$, and the join of each finite part of this set is less than $a$. So $[0, 1]$ is not algebraic. @exr:ltc-unit-interval asks for the details.
3. *Subgroups of $\mathbb{Q}$.* Let $H_n = \langle \{1/2^n\} \rangle$ in the group $\mathbb{Q}$. Then $H_0 \subseteq H_1 \subseteq H_2 \subseteq \cdots$, and the union $D$ of this chain is a subgroup. So $D = \bigvee_n H_n$ in $\operatorname{Sub}(\mathbb{Q})$. The join of finitely many $H_n$ is the one with the largest index $m$, and $1/2^{m+1} \notin H_m$. So $D$ is not compact.
:::

## Algebraic closure operators

The subgroup example of the opening paragraph has a version for closure operators.

::: definition def:ltc-algebraic-closure (Algebraic closure operator) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
A closure operator $C$ on a set $X$ is an **algebraic closure operator** when for each $A \subseteq X$
$$ C(A) = \bigcup \{C(F) : F \subseteq A, \ F \text{ finite}\} . $$ {#eq:ltc-algebraic}
:::

The inclusion $\supseteq$ holds for each closure operator, since $F \subseteq A$ gives $C(F) \subseteq C(A)$. So the condition says that each element of $C(A)$ comes from a finite part of $A$.

The subgroup operator $A \mapsto \langle A \rangle$ on a group $G$ is algebraic. The subgroup $\langle A \rangle$ is the set of the finite products $a_1^{\pm 1} a_2^{\pm 1} \cdots a_r^{\pm 1}$ with $a_i \in A$, together with $e$. Each such product lies in $\langle F \rangle$ for the finite set $F = \{a_1, \dots, a_r\}$. The closure operator of a topological space is in general not algebraic. In $\mathbb{R}$, the closure of $(0, 1)$ contains $0$, but each finite subset $F$ of $(0, 1)$ is closed, so $0 \notin \overline{F}$.

::: theorem thm:ltc-algebraic-lattice (Algebraic lattices are lattices of closed sets) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
1. Let $C$ be an algebraic closure operator on a set $X$. Then the lattice $L_C$ of the closed sets of $C$ is algebraic, and its compact elements are exactly the sets $C(F)$ with $F$ finite.
2. Let $L$ be an algebraic lattice, and let $K = K(L)$. For $A \subseteq K$ let $C(A) = \{k \in K : k \le \bigvee A\}$. Then $C$ is an algebraic closure operator on $K$, and the map $\varphi(a) = K \cap \mathord{\downarrow} a$ is an isomorphism from $L$ onto $L_C$.
:::

The proof has four steps.

1. Show that $C(F)$ is compact in $L_C$ when $F$ is finite.
2. Show that each closed set is a join of such sets, and that each compact closed set is one of them.
3. For an algebraic lattice $L$, check that the map $C$ of part 2 is an algebraic closure operator.
4. Show that $\varphi$ and the map $Z \mapsto \bigvee Z$ are inverse order-preserving maps.

::: proof
In $L_C$, the join of a family $\mathcal{S}$ of closed sets is $C(\bigcup \mathcal{S})$, by part 4 of @thm:ltc-closure-correspondence.

*Step 1.* Let $F$ be finite, and let $\mathcal{S}$ be a family of closed sets with $C(F) \subseteq C(\bigcup \mathcal{S})$. Each $x \in F$ lies in $C(F)$, so it lies in $C(\bigcup \mathcal{S})$. By @eq:ltc-algebraic there is a finite set $G_x \subseteq \bigcup \mathcal{S}$ with $x \in C(G_x)$. The set $G = \bigcup_{x \in F} G_x$ is finite, and $G \subseteq \bigcup \mathcal{S}$. Each point of $G$ lies in a member of $\mathcal{S}$, so there is a finite $\mathcal{T} \subseteq \mathcal{S}$ with $G \subseteq \bigcup \mathcal{T}$. Then each $x \in F$ lies in $C(G_x) \subseteq C(\bigcup \mathcal{T})$. So $F \subseteq C(\bigcup \mathcal{T})$, and $C(F) \subseteq C(\bigcup \mathcal{T}) = \bigvee \mathcal{T}$. So $C(F)$ is compact.

*Step 2.* Let $Z$ be closed, and let $\mathcal{F}$ be the family of the sets $C(F)$ with $F \subseteq Z$ finite. Each member of $\mathcal{F}$ lies inside $Z$, so $\bigvee \mathcal{F} \subseteq Z$. By @eq:ltc-algebraic, $Z = C(Z) = \bigcup \mathcal{F} \subseteq \bigvee \mathcal{F}$. So $Z = \bigvee \mathcal{F}$, and with step 1 this shows that $L_C$ is algebraic.

Now let $Z$ be compact. Then $Z \le \bigvee \mathcal{F}$ gives finitely many sets $F_1, \dots, F_m \subseteq Z$, all finite, with $Z \subseteq C(C(F_1) \cup \dots \cup C(F_m))$. Let $F = F_1 \cup \dots \cup F_m$. Then $C(F_1) \cup \dots \cup C(F_m) \subseteq C(F)$, so $Z \subseteq C(C(F)) = C(F)$. Also $F \subseteq Z$ gives $C(F) \subseteq Z$. So $Z = C(F)$ with $F$ finite.

*Step 3.* Let $L$ be algebraic. For each $A \subseteq K$, each $k \in A$ satisfies $k \le \bigvee A$, so $A \subseteq C(A)$. If $A \subseteq B$, then $\bigvee A \le \bigvee B$, so $C(A) \subseteq C(B)$. Each element of $C(A)$ is below $\bigvee A$, and $A \subseteq C(A)$. So $\bigvee C(A) = \bigvee A$, and then $C(C(A)) = C(A)$. So $C$ is a closure operator. Let $k \in C(A)$. Then $k \le \bigvee A$, and $k$ is compact. So $k \le \bigvee F$ for some finite $F \subseteq A$, that is, $k \in C(F)$. This gives the inclusion $\subseteq$ of @eq:ltc-algebraic, so $C$ is algebraic.

*Step 4.* For $a \in L$, the set $\varphi(a)$ has join $a$, since $L$ is algebraic. So $C(\varphi(a)) = K \cap \mathord{\downarrow} a = \varphi(a)$, and $\varphi(a)$ is closed. Let $\psi(Z) = \bigvee Z$ for each closed set $Z$. Then $\psi(\varphi(a)) = a$. For a closed set $Z$, $\varphi(\psi(Z)) = \{k \in K : k \le \bigvee Z\} = C(Z) = Z$. So $\varphi$ is a bijection from $L$ onto $L_C$, with inverse $\psi$. If $a \le b$, then $\varphi(a) \subseteq \varphi(b)$. If $Z \subseteq Z'$, then $\bigvee Z \le \bigvee Z'$. So $\varphi$ and its inverse both preserve order, and $\varphi$ is a lattice isomorphism by @prop:ltc-order-iso.
:::

Burris and Sankappanavar give both parts with short proofs [@burrissankappanavar1981, Theorems I.5.5 and I.5.8]. The proof above follows their route and writes out the steps that they leave to the reader. By part 1, the lattice $\operatorname{Sub}(G)$ of the subgroups of each group $G$ is algebraic, since the subgroup operator is algebraic. @exr:ltc-compact-subgroups asks you to show that its compact elements are the finitely generated subgroups. The subgroup $D$ of $\mathbb{Q}$ in @ex:ltc-compact-examples is not finitely generated, and it is not compact.

## The subgroups of the integers

::: example ex:ltc-sub-z (The lattice of the subgroups of the integers)
By @thm:cos-subgroups-of-z, the subgroups of $\mathbb{Z}$ are the sets $n\mathbb{Z}$ with $n \ge 0$, and different $n$ give different subgroups. For $m, n \ge 0$ we have
$$ m\mathbb{Z} \subseteq n\mathbb{Z} \iff n \mid m . $$ {#eq:ltc-divides}
So the lattice $\operatorname{Sub}(\mathbb{Z})$ is the set $\{0, 1, 2, \dots\}$ ordered by divisibility, turned upside down. Its least element is $0\mathbb{Z} = \{0\}$, and its largest element is $1\mathbb{Z} = \mathbb{Z}$. The join $m\mathbb{Z} \vee n\mathbb{Z} = m\mathbb{Z} + n\mathbb{Z}$ is $d\mathbb{Z}$ with $d = \gcd(m, n)$, and the meet $m\mathbb{Z} \cap n\mathbb{Z}$ is $l\mathbb{Z}$ with $l$ the least common multiple of $m$ and $n$. Each subgroup $n\mathbb{Z} = \langle \{n\} \rangle$ is generated by one element, so each element of $\operatorname{Sub}(\mathbb{Z})$ is compact.

@fig:ltc-compact shows a finite part of $\operatorname{Sub}(\mathbb{Z})$ beside the unit interval. In $\operatorname{Sub}(\mathbb{Z})$ each element is compact. In $[0, 1]$ an increasing sequence reaches $1/2$ only in the limit, so $1/2$ is not compact.
:::

::: figure fig:ltc-compact {fig=a14-ltc-compact width=0.8}
Left: the subgroups $n\mathbb{Z}$ of $\mathbb{Z}$ for the divisors $n$ of $12$, with $\{0\}$ below them, ordered by inclusion. All of them are compact. Right: the unit interval as a chain, with the points $1/2 - 1/(2n)$ that rise to $1/2$. No finite set of these points has join $1/2$, so $1/2$ is not compact.
:::

::: check chk:ltc-algebraic

1. In $\mathcal{P}(\mathbb{N})$, is $\{0, 1, 2\}$ compact? Is the set of the even numbers compact?
2. In $\operatorname{Sub}(\mathbb{Z})$, find $12\mathbb{Z} \vee 18\mathbb{Z}$ and $12\mathbb{Z} \wedge 18\mathbb{Z}$.
3. Let $L$ be the chain $\{0, 1, 2, \dots\} \cup \{\infty\}$ with its usual order. Which elements of $L$ are compact? Is $L$ algebraic?
:::
