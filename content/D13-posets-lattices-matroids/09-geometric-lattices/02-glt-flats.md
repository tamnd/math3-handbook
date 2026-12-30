---
title: The lattice of flats
---

This section puts the flats of a matroid into one lattice and finds the two laws that this lattice obeys. Then it proves the converse: each finite lattice with the two laws comes from a matroid, and from only one simple matroid.

## Flats as a lattice

::: definition def:glt-lattice-of-flats (Lattice of flats) {lean="none: Mathlib has `Matroid.IsFlat` and `Matroid.closure`; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $M$ be a matroid on a finite set $E$. The **lattice of flats** $L(M)$ is the set of the flats of $M$, ordered by inclusion.
:::

By @prop:mtd-flats, part 1, the flats form a closure system on $E$ in the sense of @def:dml-closure-system. So $L(M)$ is a lattice. The meet of two flats $F$ and $G$ is $F \wedge G = F \cap G$, and their join is the smallest flat that contains both:
$$ F \vee G = \operatorname{cl}(F \cup G) . $$ {#eq:glt-join}
The least element is $\hat{0} = \operatorname{cl}(\emptyset)$, the set of the loops of $M$, and the greatest element is $\hat{1} = E$. The join is usually larger than the union (@pit:mtd-flat-union). In $M(K_4)$ the join of the flats $\{12\}$ and $\{23\}$ is the triangle $\{12, 13, 23\}$.

By @prop:mtd-flats, part 4, all maximal chains of flats from $\operatorname{cl}(\emptyset)$ to a flat $F$ have the length $r(F)$. So $L(M)$ is graded, and its rank function $\rho$ is the rank of the matroid: $\rho(F) = r(F)$ for each flat $F$. We use both letters for it. A flat covers another flat exactly when it contains it and has rank one more.

::: definition def:glt-geometric (Geometric lattice) {lean="none: Mathlib has `IsAtomistic` and `IsUpperModularLattice`, but no geometric lattices; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
A **geometric lattice** is a finite lattice that is semimodular (@def:dml-semimodular) and atomistic (@def:dml-complement).
:::

The Boolean lattice $B_n$ is geometric: it is distributive, so it is semimodular, and each set is the union of its one-element subsets. The partition lattice $\Pi_n$ is geometric by @prop:dml-partitions and @sec:dml-decompositions. The lattice with one element is geometric, since its only element $\hat{0}$ is the join of no atoms.

::: pitfall pit:glt-two-laws (Both laws are needed)
Neither law implies the other. The divisor lattice $D_{12}$ is distributive, so it is semimodular, but $4$ is not a join of the atoms $2$ and $3$. Now take the lattice with the six elements $\hat{0}$, $a$, $b$, $c$, $x$, $\hat{1}$ and the covers $\hat{0} \lessdot a, b, c$, then $a, b \lessdot x$, then $x, c \lessdot \hat{1}$. So $a \vee b = x$, and $a \vee c = b \vee c = x \vee c = \hat{1}$. It is atomistic: $x = a \vee b$ and $\hat{1} = a \vee c$. It is not semimodular. Here $a \wedge c = \hat{0} \lessdot c$, but $a \vee c = \hat{1}$ does not cover $a$, since $a < x < \hat{1}$.
:::

## The correspondence

For a lattice $L$ we write $\operatorname{At}(L)$ for its set of atoms, and for $x \in L$ we write $\operatorname{At}_x = \{ a \in \operatorname{At}(L) : a \le x \}$. In a geometric lattice $x = \bigvee \operatorname{At}_x$ for each $x$. Indeed, $x$ is a join of some atoms, all of them in $\operatorname{At}_x$, and $\bigvee \operatorname{At}_x \le x$.

::: theorem thm:glt-correspondence (Lattices of flats are the geometric lattices) {lean="none: Mathlib has `Matroid.IsFlat` and `IsAtomistic`, but not this theorem; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}

1. For each matroid $M$, the lattice $L(M)$ is geometric, with the rank function $\rho(F) = r(F)$. Its atoms are the flats $\operatorname{cl}(\{e\})$ for the elements $e$ that are not loops.
2. Let $L$ be a geometric lattice with the rank function $\rho$. For $S \subseteq \operatorname{At}(L)$ put $r_L(S) = \rho(\bigvee S)$. Then $r_L$ is the rank function of a simple matroid $M_L$ on $\operatorname{At}(L)$, and $x \mapsto \operatorname{At}_x$ is an isomorphism from $L$ onto $L(M_L)$.
3. If $M$ is simple, then $e \mapsto \{e\}$ is an isomorphism from $M$ onto $M_{L(M)}$.

So $M \mapsto L(M)$ is a bijection from the simple matroids, up to isomorphism, onto the geometric lattices, up to isomorphism.
:::

::: proof
Plan: the rank inequality of a lattice and law (R3) of a matroid are the same inequality, so @thm:dml-semimodular turns one into the other. The atoms of $L$ play the part of the elements.

Part 1. The lattice $L(M)$ is graded with the rank $r$, as we saw above. For flats $F$ and $G$, @eq:glt-join and $r(\operatorname{cl}(A)) = r(A)$ give $\rho(F \vee G) = r(F \cup G)$, and $\rho(F \wedge G) = r(F \cap G)$. So law (R3) of @thm:mtd-rank says
$$ \rho(F \vee G) + \rho(F \wedge G) \le \rho(F) + \rho(G) , $$
and $L(M)$ is semimodular by @thm:dml-semimodular. The atoms are the flats of rank 1. If $e$ is not a loop, then $r(\operatorname{cl}(\{e\})) = r(\{e\}) = 1$, so $\operatorname{cl}(\{e\})$ is an atom. Conversely, an atom $F$ has rank 1, so it contains an independent set $\{e\}$. Then $\operatorname{cl}(\{e\}) \subseteq F$, both are flats of rank 1, and they are equal by @prop:mtd-flats, part 2.

Let $F$ be a flat, and let $X$ be the set of the elements of $F$ that are not loops. The join of the atoms $\operatorname{cl}(\{e\})$ for $e \in X$ is the closure of their union, which is $\operatorname{cl}(X)$, since $X$ lies in the union and the union lies in $\operatorname{cl}(X)$. The loops lie in $\operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(X)$, so $F \subseteq \operatorname{cl}(X) \subseteq \operatorname{cl}(F) = F$. So $F$ is a join of atoms. For $F = \operatorname{cl}(\emptyset)$ the set $X$ is empty, and $F$ is the join of no atoms.

Part 2. By @thm:dml-semimodular, $L$ is graded and $\rho$ has the rank inequality. In a graded lattice, $x < y$ implies $\rho(x) < \rho(y)$. We check the laws of @thm:mtd-rank for $r = r_L$, with $\bigvee \emptyset = \hat{0}$. First, for $x \in L$ and an atom $a$, the rank inequality gives
$$ \rho(x \vee a) \le \rho(x) + \rho(a) - \rho(x \wedge a) \le \rho(x) + 1 . $$ {#eq:glt-atom-step}
(R1): $r(S) \ge 0$, and $r(S) \le \lvert S \rvert$ follows from @eq:glt-atom-step by induction on $\lvert S \rvert$, adding one atom at a time. (R2): if $S \subseteq T$, then $\bigvee S \le \bigvee T$, so $r(S) \le r(T)$. (R3): $\bigvee (S \cup T) = \bigvee S \vee \bigvee T$, and $\bigvee (S \cap T) \le \bigvee S \wedge \bigvee T$. So
$$ \begin{aligned} r(S \cup T) + r(S \cap T) &\le \rho\bigl(\textstyle\bigvee S \vee \bigvee T\bigr) + \rho\bigl(\textstyle\bigvee S \wedge \bigvee T\bigr) \\ &\le \rho\bigl(\textstyle\bigvee S\bigr) + \rho\bigl(\textstyle\bigvee T\bigr) = r(S) + r(T) . \end{aligned} $$
By @thm:mtd-rank, part 2, $r_L$ is the rank function of a matroid $M_L$ on $\operatorname{At}(L)$. Each atom $a$ has $r(\{a\}) = \rho(a) = 1$. For two different atoms $a$ and $b$, $b \not\le a$, since $\hat{0}$ is the only element strictly below $a$. So $a < a \vee b$ and $r(\{a, b\}) \ge 2$. Hence each set of at most two atoms is independent, and $M_L$ is simple.

Next we find the closure of $M_L$. Let $S \subseteq \operatorname{At}(L)$ and $a \in \operatorname{At}(L)$. If $a \le \bigvee S$, then $\bigvee (S \cup \{a\}) = \bigvee S$, so $a \in \operatorname{cl}(S)$. If $a \not\le \bigvee S$, then $\bigvee S < \bigvee S \vee a$, the rank goes up, and $a \notin \operatorname{cl}(S)$. So $\operatorname{cl}(S) = \operatorname{At}_{\bigvee S}$. Each flat $F$ of $M_L$ is therefore $F = \operatorname{cl}(F) = \operatorname{At}_x$ with $x = \bigvee F$. Each set $\operatorname{At}_x$ is a flat, since $\operatorname{cl}(\operatorname{At}_x) = \operatorname{At}_{\bigvee \operatorname{At}_x} = \operatorname{At}_x$. The map $x \mapsto \operatorname{At}_x$ is one to one, since $x = \bigvee \operatorname{At}_x$. It keeps the order in both directions: $x \le y$ gives $\operatorname{At}_x \subseteq \operatorname{At}_y$, and $\operatorname{At}_x \subseteq \operatorname{At}_y$ gives $x = \bigvee \operatorname{At}_x \le \bigvee \operatorname{At}_y = y$. So it is an isomorphism of posets, and hence of lattices.

Part 3. Let $M$ be simple. For each $e$, $\operatorname{cl}(\{e\}) = \{e\}$. Indeed, an element $f \neq e$ in $\operatorname{cl}(\{e\})$ would give $r(\{e, f\}) = 1$, and $\{e, f\}$ would be dependent. So by part 1, $e \mapsto \{e\}$ is a bijection from $E$ onto $\operatorname{At}(L(M))$. For $S \subseteq E$, the join of the atoms $\{e\}$ with $e \in S$ is $\operatorname{cl}(S)$, so it has the rank $r(\operatorname{cl}(S)) = r(S)$. The two matroids have the same rank function under the bijection.

Last, the bijection. By part 1, $L(M)$ is geometric. By part 3, two simple matroids with isomorphic lattices are isomorphic, since an isomorphism of lattices maps atoms to atoms and keeps the rank of joins. By part 2, each geometric lattice $L$ is $L(M_L)$ up to isomorphism, with $M_L$ simple.
:::

For a matroid that is not simple, part 2 still applies to $L = L(M)$. The matroid $M_L$ has the flats $\operatorname{cl}(\{e\})$ of rank 1 as its elements. So loops and parallel elements do not change the lattice of flats: one may delete the loops and keep one element of each class of parallel elements.

::: example ex:glt-fano (The lattice of flats of the Fano matroid)
The Fano matroid $F_7$ of @def:mtd-fano is simple of rank 3. Number its points $1, \dots, 7$ in the order of the columns of the matrix. Three points $u, v, w$ lie on a line exactly when $w = u + v$ over $\mathbb{F}_2$. This gives the seven lines $124$, $135$, $167$, $236$, $257$, $347$, $456$. The flats are $\emptyset$, the seven points, the seven lines and $E$, so the numbers of flats by rank are $1, 7, 7, 1$ (@fig:glt-fano). Each point lies on three lines, and each line holds three points. Two different lines meet in one point, so for lines $\ell \neq \ell'$
$$ \rho(\ell) + \rho(\ell') = 4 = \rho(\ell \vee \ell') + \rho(\ell \wedge \ell') . $$
For two points $p \neq q$ the join is a line, and $1 + 1 = 2 + 0$. For a point $p$ that is not on a line $\ell$, the join is $E$, and $1 + 2 = 3 + 0$. For two comparable flats equality is clear. So in $L(F_7)$ the rank inequality is an equality for every pair, and $L(F_7)$ is modular. In $\Pi_4$ this fails (@prop:dml-partitions).
:::

::: figure fig:glt-fano {fig=d13-glt-fano width=0.8}
The lattice of flats of the Fano matroid. The points $1, \dots, 7$ are the columns $100, 010, 001, 110, 101, 011, 111$ of the matrix of @def:mtd-fano, and a line is written as its three points. Each point lies on three lines.
:::

::: check chk:glt-flats

1. In $L(M(K_4))$, find the join and the meet of $\{12, 34\}$ and $\{13, 24\}$. Check the rank inequality for them.
2. Let $M$ be the matroid of @sec:mtd-opening, with the lines $abc$ and $cde$. Draw $L(M)$ and count its elements of each rank.
3. In the proof of part 2, why is $r(\{a\}) = 1$ for an atom $a$, and why is $\rho(\hat{0}) = 0$?
:::
