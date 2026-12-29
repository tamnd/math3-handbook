---
title: Decompositions and complements
---

A positive integer is a product of powers of different primes in exactly one way. In the divisor lattice $D_n$, the powers $p^k$ of primes with $k \ge 1$ are the elements other than 1 that are not the join of two smaller elements. Each element is the join of such elements. This section asks the same question in each finite lattice. In a modular lattice the number of terms is fixed, and in a distributive lattice the terms are fixed. Then we ask when an element has a complement, as a subset has in $B_n$. All lattices in this section are finite.

## Join-irreducible elements

::: definition def:dml-join-irreducible (Join-irreducible element) {lean="none: Mathlib has this definition as `SupIrred`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a finite lattice. An element $j \in L$ is a **join-irreducible element** if $j \ne \hat{0}$, and $j = x \vee y$ implies $j = x$ or $j = y$. We write $\operatorname{Irr}(L)$ for the set of the join-irreducible elements. Dually, $m \ne \hat{1}$ is *meet-irreducible* if $m = x \wedge y$ implies $m = x$ or $m = y$.
:::

In $D_{12}$ the join-irreducible elements are $2$, $3$ and $4$. The number 6 is not, since $6 = 2 \vee 3$. In $B_n$ they are the sets with one element. In $M_3$ and in $\Pi_3$ they are the three middle elements. In $N_5$, with the names of @ex:dml-five-lattices, they are $a$, $b$ and $c$.

::: proposition prop:dml-irreducible-join (Joins of irreducible elements) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a finite lattice.

1. An element $j$ is join-irreducible if and only if it covers exactly one element $j_*$. Then each $y < j$ satisfies $y \le j_*$.
2. Each $x \in L$ is the join of the join-irreducible elements below it.
:::

::: proof
Part 1. Since $L$ is finite, each $y < j$ lies below an element that $j$ covers: take a maximal element of the set $\{w : y \le w < j\}$. The element $\hat{0}$ covers nothing. Let $j \ne \hat{0}$. If $j$ covers two different elements $p$ and $q$, then $p < p \vee q \le j$, so $p \vee q = j$, and $j$ is not join-irreducible. If $j$ covers exactly one element $j_*$, then each $y < j$ satisfies $y \le j_*$. So $x, y < j$ give $x \vee y \le j_* < j$, and $j$ is join-irreducible.

Part 2. For $x \in L$ let $s(x)$ be the join of the elements of $\operatorname{Irr}(L)$ below $x$, with $s(x) = \hat{0}$ if there are none. Then $s(x) \le x$. Suppose that some $x$ has $s(x) \ne x$, and take a minimal such $x$. Then $x \ne \hat{0}$, and $x \notin \operatorname{Irr}(L)$, since otherwise $x$ is one of the terms of $s(x)$. So $x = y \vee z$ with $y, z < x$. By minimality, $y = s(y) \le s(x)$ and $z = s(z) \le s(x)$. So $x \le s(x)$, and $x = s(x)$, which is false.
:::

So the join-irreducible elements are enough as points of a closure system. Send $x$ to $J_x = \{ j \in \operatorname{Irr}(L) : j \le x \}$. By part 2, $x = \bigvee J_x$, so $x \le y$ exactly when $J_x \subseteq J_y$. Also $J_x \cap J_y = J_{x \wedge y}$ and $J_{\hat{1}} = \operatorname{Irr}(L)$. So the sets $J_x$ form a closure system on $\operatorname{Irr}(L)$, and its lattice of closed sets is isomorphic to $L$.

A *decomposition* of $x$ is a set $P \subseteq \operatorname{Irr}(L)$ with $x = \bigvee P$. It is *irredundant* if no proper subset of $P$ has the join $x$, that is, if $\bigvee (P \setminus \{p\}) < x$ for each $p \in P$. By @prop:dml-irreducible-join each $x$ has a decomposition, and we get an irredundant one when we remove terms, one at a time, while the join stays $x$.

::: pitfall pit:dml-sizes (The number of terms can change)
In a lattice that is not modular, two irredundant decompositions of the same element can have different sizes. Take $B_3$ with the atoms $c$, $d$, $e$, and add two new elements $a$ and $b$ with $\hat{0} < a, b < \hat{1}$, comparable to nothing else. The result is a lattice with 10 elements, and $a$, $b$, $c$, $d$, $e$ are join-irreducible. Here $\hat{1} = a \vee b = c \vee d \vee e$, and both decompositions are irredundant. Its sublattice $\{\hat{0}, c, c \vee d, a, \hat{1}\}$ is a pentagon $N_5$.
:::

## The theorem of Kurosh and Ore

The next theorem is for finite modular lattices. The equality of the two sizes also holds for finite decompositions in any modular lattice [@eommodular2026] (the page states the dual theorem, for meets). Our proof does not cover that case, since it uses that $L$ is finite in Part 1 of @prop:dml-irreducible-join.

::: theorem thm:dml-kurosh-ore (Kurosh and Ore) {lean="none: Mathlib has no theorem of Kurosh and Ore at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a finite modular lattice, and let $P$ and $Q$ be two irredundant decompositions of the same element $x$. Then $|P| = |Q|$. If $L$ is distributive, then $P = Q$.
:::

::: proof
Plan: a join-irreducible element $j$ is the only element of its interval $[b \wedge j, j]$ that is not below $j_*$. The transposition moves this fact up to $[b, b \vee j]$. Then we exchange the terms of $P$ for terms of $Q$, one at a time.

Step 1. Let $j \in \operatorname{Irr}(L)$ and $b \in L$ with $j \not\le b$. We show that each $y$ with $b \le y < b \vee j$ satisfies $y \le b \vee j_*$, and that $b \vee j_* < b \vee j$. By @thm:dml-transposition, $y \mapsto y \wedge j$ is an isomorphism from $[b, b \vee j]$ onto $[b \wedge j, j]$, with the inverse $w \mapsto w \vee b$. Since $y \ne b \vee j$, we get $y \wedge j \ne j$, so $y \wedge j \le j_*$ by @prop:dml-irreducible-join. Hence $y = (y \wedge j) \vee b \le j_* \vee b$. Also $b \wedge j < j$, so $b \wedge j \le j_*$, and $j_*$ is in $[b \wedge j, j]$ and different from $j$. So $j_* \vee b \ne j \vee b$. In particular, the join of two elements of $[b, b \vee j]$ that are both strictly below $b \vee j$ is again strictly below $b \vee j$.

Step 2 (exchange). Let $p \in P$ and $\hat{p} = \bigvee (P \setminus \{p\})$. Then $\hat{p} < x$, and $\hat{p} \vee p = x$. We show that some $q \in Q$ has $q \vee \hat{p} = x$. If not, then each $q \vee \hat{p}$ lies in $[\hat{p}, x]$ and is strictly below $x$, so $q \le \hat{p} \vee p_*$ by Step 1 with $j = p$ and $b = \hat{p}$. Then $x = \bigvee Q \le \hat{p} \vee p_* < x$, which is false. So $R = (P \setminus \{p\}) \cup \{q\}$ is a decomposition of $x$. Since $\hat{p} < x$, the element $q$ is not in $P \setminus \{p\}$, and $|R| = |P|$.

Step 3. The decomposition $R$ is irredundant. The term $q$ is needed, since the other terms have the join $\hat{p} < x$. Suppose that a term $p' \in P \setminus \{p\}$ is not needed, so $x = q \vee r$ with $r = \bigvee (P \setminus \{p, p'\})$. Then $q \not\le r$, since $r < x$. The two elements $p \vee r$ and $p' \vee r$ lie in $[r, q \vee r]$. Both are strictly below $x$, since $P$ is irredundant. Step 1 with $j = q$ and $b = r$ says that their join is strictly below $x$. But their join is $\bigvee P = x$. This is false, so $R$ is irredundant.

Step 4. We prove $|P| = |Q|$ by induction on $|P \setminus Q|$. If $P \subseteq Q$, then $P = Q$, since $\bigvee P = x$ and $Q$ is irredundant. Otherwise take $p \in P \setminus Q$, and let $R$ be as in Steps 2 and 3. Then $R$ is irredundant, $|R| = |P|$, and $R \setminus Q = (P \setminus Q) \setminus \{p\}$ is smaller. By induction $|R| = |Q|$, so $|P| = |Q|$.

Step 5. Let $L$ be distributive. Each $j \in \operatorname{Irr}(L)$ is join-prime: if $j \le y \vee z$, then $j = j \wedge (y \vee z) = (j \wedge y) \vee (j \wedge z)$, so $j = j \wedge y$ or $j = j \wedge z$, that is $j \le y$ or $j \le z$. By induction on the number of terms, $j \le \bigvee Q$ gives $j \le q$ for some $q \in Q$. Let $p \in P$. Then $p \le x = \bigvee Q$, so $p \le q$ for some $q \in Q$, and in the same way $q \le p'$ for some $p' \in P$. If $p \ne p'$, then $p < p'$, and $p$ is not needed in $P$. So $p = p' = q \in Q$. Hence $P \subseteq Q$, and by symmetry $P = Q$.
:::

In a distributive lattice, Step 5 also says which decomposition it is: $P$ is the set of the maximal elements of $\operatorname{Irr}(L)$ below $x$. In $D_{12}$ the only irredundant decomposition of 12 is $\{4, 3\}$. In the diamond $M_3$, the element $\hat{1}$ has three irredundant decompositions, $\{p, q\}$, $\{p, r\}$ and $\{q, r\}$, all of size 2.

## Complements

::: definition def:dml-complement (Complement, atomistic lattice) {lean="none: Mathlib has `IsCompl`, `ComplementedLattice` and `IsAtomistic`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a finite lattice. A **complement** of $x \in L$ is an element $y$ with $x \wedge y = \hat{0}$ and $x \vee y = \hat{1}$. The lattice is *complemented* if each element has a complement. It is *relatively complemented* if each interval $[u, v]$ of $L$ is complemented. An *atom* is an element that covers $\hat{0}$. The lattice $L$ is an **atomistic lattice** if each element is a join of atoms, where $\hat{0}$ is the join of no atoms.
:::

In $B_n$ the complement of a set $X$ is the set $\{1, \dots, n\} \setminus X$, and it is the only one. In $M_3$ each middle element has the other two as complements. A chain with at least three elements is not complemented: a middle element $x$ has $x \wedge y = \hat{0}$ only for $y = \hat{0}$, and then $x \vee y = x$. In a distributive lattice an element has at most one complement: two complements $y$ and $y'$ of $x$ have $x \wedge y = x \wedge y'$ and $x \vee y = x \vee y'$, so $y = y'$ by @cor:dml-cancellation.

The atoms are join-irreducible, since they cover only $\hat{0}$. In an atomistic lattice a join-irreducible element is a join of atoms, so it is one of them. So there $\operatorname{Irr}(L)$ is the set of the atoms. The lattices $B_n$, $M_3$ and $\Pi_n$ are atomistic. The divisor lattice $D_{12}$ is not, since 4 is not a join of the atoms 2 and 3.

::: proposition prop:dml-atomistic (Complements and atoms) {lean="none: Mathlib has `ComplementedLattice` and `IsAtomistic`; the equivalence is planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A finite modular lattice is complemented if and only if it is atomistic. Then it is also relatively complemented.
:::

::: proof
Let $L$ be complemented. First we show that it is relatively complemented. Let $u \le z \le v$, and let $z'$ be a complement of $z$ in $L$. Put $w = (z' \vee u) \wedge v$, an element of $[u, v]$. Since $u \le z \le v$, the modular law gives

$$ \begin{aligned} z \wedge w &= z \wedge (z' \vee u) = u \vee (z' \wedge z) = u \vee \hat{0} = u , \\ z \vee w &= (z \vee z' \vee u) \wedge v = \hat{1} \wedge v = v . \end{aligned} $$

So $w$ is a complement of $z$ in $[u, v]$. Now let $x \in L$, and let $s$ be the join of the atoms below $x$. Then $s \le x$. Let $w$ be a complement of $s$ in $[\hat{0}, x]$. If $w \ne \hat{0}$, then some atom $p$ is below $w$, since $L$ is finite. Then $p \le w \le x$, so $p \le s$ and $p \le s \wedge w = \hat{0}$, which is false. So $w = \hat{0}$, and $x = s \vee w = s$. So $L$ is atomistic.

Conversely, let $L$ be atomistic, and let $x \in L$. Among the sets $A$ of atoms with $(\bigvee A) \wedge x = \hat{0}$, take a maximal one. The empty set is such a set, so one exists. Let $y = \bigvee A$, so $x \wedge y = \hat{0}$. Suppose $x \vee y < \hat{1}$. Since $\hat{1}$ is a join of atoms, some atom $p$ is not below $x \vee y$, and so $p \wedge (x \vee y) = \hat{0}$. Since $y \le x \vee y$, the modular law gives

$$ (y \vee p) \wedge x \le (y \vee p) \wedge (x \vee y) = y \vee \bigl( p \wedge (x \vee y) \bigr) = y . $$

So $(y \vee p) \wedge x \le y \wedge x = \hat{0}$. The atom $p$ is not in $A$, since $p \not\le y$. So $A \cup \{p\}$ contradicts the choice of $A$. Hence $x \vee y = \hat{1}$, and $y$ is a complement of $x$.
:::

Modularity is needed in both directions. The pentagon $N_5$ is complemented: $b$ has the complements $a$ and $c$, and $a$ and $c$ have the complement $b$. But $N_5$ is not atomistic, since its atoms are $a$ and $b$, and $c$ is not a join of them. In the other direction, the convex subsets of three points on a line form an atomistic lattice that is not complemented (@exr:dml-convex). For semimodular lattices, @exr:dml-relative shows that atomistic still gives relative complements.

::: corollary cor:dml-boolean (Boolean lattices) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a finite distributive lattice that is complemented, and let $A$ be its set of atoms. Then the map $f(x) = \{ p \in A : p \le x \}$ is an isomorphism from $L$ onto the lattice of all subsets of $A$. So $L \cong B_n$ with $n = |A|$, and $|L| = 2^n$.
:::

::: proof
By @prop:dml-two-laws, $L$ is modular, so it is atomistic by @prop:dml-atomistic. So $x = \bigvee f(x)$ for each $x$: the element $x$ is a join of some atoms, all of them in $f(x)$, and $\bigvee f(x) \le x$. If $x \le y$, then $f(x) \subseteq f(y)$. If $f(x) \subseteq f(y)$, then $x = \bigvee f(x) \le \bigvee f(y) = y$. So $f$ keeps the order both ways, and it is injective.

It is onto. Let $S \subseteq A$ and $x = \bigvee S$. Then $S \subseteq f(x)$. Let $p \in f(x)$. By Step 5 of the proof of @thm:dml-kurosh-ore, the atom $p$ is join-prime, so $p \le s$ for some $s \in S$. Both are atoms, so $p = s \in S$. Hence $f(x) = S$. A bijection that keeps the order both ways is an isomorphism, by @sec:dml-operations.
:::

So among the finite lattices, the Boolean lattices are exactly the distributive lattices with complements. The lattice $D_n$ is a product of chains, one for each prime that divides $n$, and a product is complemented exactly when each factor is. So $D_n$ is complemented exactly when $n$ has no square factor greater than 1, and then $D_n \cong B_k$, where $k$ is the number of primes that divide $n$.

::: check chk:dml-decompositions

1. List the join-irreducible elements of $D_{36}$, and the irredundant decomposition of 36.
2. In $\Pi_4$, give two irredundant decompositions of $\hat{1}$ into atoms. How many terms do they have?
3. Which elements of $D_{30}$ have a complement? Which elements of $D_{12}$?
:::
