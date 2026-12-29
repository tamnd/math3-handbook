---
title: The lattice of maximum antichains
---

The numbers 1 to 10 have four antichains with five elements, not one. This section shows that the maximum antichains of a finite poset are never a loose collection. They form a lattice, with a join and a meet that are easy to compute. Its greatest element is fixed by every symmetry of the poset, and this gives a short proof of the theorem of Sperner.

Let $P$ be a finite poset. For a subset $S$, let $\operatorname{Max}(S)$ be the set of the maximal elements of $S$, and $\operatorname{Min}(S)$ the set of its minimal elements. Both are antichains: if $x < y$ in $S$, then $x$ is not maximal and $y$ is not minimal. For two antichains $A$ and $B$, write $A \preceq B$ when each element of $A$ is below or equal to some element of $B$.

The relation $\preceq$ is a partial order on the antichains of $P$. It is reflexive and transitive, since $\le$ is. For antisymmetry, let $A \preceq B$ and $B \preceq A$, and let $a \in A$. Then $a \le b \le a'$ for some $b \in B$ and $a' \in A$. Since $A$ is an antichain, $a = a'$, so $a = b \in B$. So $A \subseteq B$, and in the same way $B \subseteq A$.

We write $\mathfrak{A}(P)$ for the set of the maximum antichains of $P$, with the order $\preceq$. The next theorem shows that it is a lattice, and we call it the **lattice of maximum antichains** of $P$. The proofs use one fact about a maximum antichain $A$: each element $x$ of $P$ is comparable with some element of $A$. Otherwise $A \cup \{x\}$ would be a larger antichain.

::: theorem thm:dlw-maximum-antichains (The maximum antichains form a lattice) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a finite poset, and let $A, B \in \mathfrak{A}(P)$. Then $\operatorname{Max}(A \cup B)$ and $\operatorname{Min}(A \cup B)$ lie in $\mathfrak{A}(P)$. In the order $\preceq$ on $\mathfrak{A}(P)$, the first is the join $A \vee B$ and the second is the meet $A \wedge B$. So $\mathfrak{A}(P)$ is a lattice.
:::

::: proof
Put $w = w(P)$, $U = \operatorname{Max}(A \cup B)$ and $D = \operatorname{Min}(A \cup B)$.

*Each element of $A \cup B$ lies in $U$ or in $D$.* Let $x \in A$, and suppose that $x \notin U$ and $x \notin D$. Then $x < y$ and $z < x$ for some $y, z \in A \cup B$. Neither $y$ nor $z$ is in $A$, since $A$ is an antichain, so both are in $B$. But $z < y$, and $B$ is an antichain. This is a contradiction. The same holds for $x \in B$.

*Each element of $A \cap B$ lies in both $U$ and $D$.* An element $x \in A \cap B$ is incomparable with each other element of $A \cup B$. Such an element lies in $A$ or in $B$, and $x$ lies in both. So $x$ is maximal and minimal in $A \cup B$.

*The sizes.* So $U \cup D \supseteq A \cup B$ and $U \cap D \supseteq A \cap B$. The second inclusion is needed: an element of $A \cap B$ counts in both $\lvert A \rvert$ and $\lvert B \rvert$, so it must count in both $\lvert U \rvert$ and $\lvert D \rvert$. So
$$ \lvert U \rvert + \lvert D \rvert = \lvert U \cup D \rvert + \lvert U \cap D \rvert \ge \lvert A \cup B \rvert + \lvert A \cap B \rvert . $$
The right side is $\lvert A \rvert + \lvert B \rvert = 2w$. Both $U$ and $D$ are antichains, so each has at most $w$ elements. So $\lvert U \rvert = \lvert D \rvert = w$, and $U, D \in \mathfrak{A}(P)$.

*The join.* Each element of $A \cup B$ is below or equal to a maximal element of the finite set $A \cup B$. So $A \preceq U$ and $B \preceq U$. Let $C \in \mathfrak{A}(P)$ with $A \preceq C$ and $B \preceq C$. Each element of $U$ lies in $A$ or in $B$, so it is below or equal to some element of $C$. So $U \preceq C$, and $U$ is the least upper bound.

*The meet.* We show $D \preceq A$. Let $d \in D$. If $d \in A$, then $d \le d$. Otherwise $d$ is comparable with some $a \in A$, since $A$ is a maximum antichain. Here $a < d$ is impossible, since $d$ is minimal in $A \cup B$. So $d < a$. In the same way $D \preceq B$. Now let $C \in \mathfrak{A}(P)$ with $C \preceq A$ and $C \preceq B$, and let $c \in C$. Since $D$ is a maximum antichain, $c$ is comparable with some $d \in D$. Suppose that $d < c$. Say $d \in A$; then $c \le a$ for some $a \in A$, so $d < a$, and both lie in the antichain $A$. This is impossible, and the case $d \in B$ is the same. So $c \le d$, and $C \preceq D$. So $D$ is the greatest lower bound.
:::

The proof of the meet uses that each element of $P$ is comparable with some element of $A$, and the proof of the join does not. The order $\preceq$ asks for an element above each element. The join $U$ finds such elements inside $A \cup B$, but the meet $D$ needs an element of $A$ above each element of $D$, and only this property of $A$ provides one.

A finite poset has a maximum antichain, so $\mathfrak{A}(P)$ is a finite nonempty lattice. So it has a greatest element, the join of all maximum antichains, and a least element. For the empty poset, $\mathfrak{A}(P)$ has the one element $\emptyset$.

::: example ex:dlw-swap (Two maximum antichains of the numbers 1 to 10)
A program finds the four maximum antichains of the numbers 1 to 10:
$$ \{6, 7, 8, 9, 10\}, \quad \{5, 6, 7, 8, 9\}, \quad \{4, 6, 7, 9, 10\}, \quad \{4, 5, 6, 7, 9\} . $$
Take $A = \{5, 6, 7, 8, 9\}$ and $B = \{4, 6, 7, 9, 10\}$. Then $A \cap B = \{6, 7, 9\}$ and $A \cup B = \{4, 5, \dots, 10\}$. Since $4 < 8$ and $5 < 10$, the maximal elements are $\{6, 7, 8, 9, 10\}$ and the minimal elements are $\{4, 5, 6, 7, 9\}$. The count of the proof is $5 + 5 = 7 + 3$. Neither $A \preceq B$ nor $B \preceq A$ holds, since $8$ divides no element of $B$ and $10$ divides no element of $A$. So $\mathfrak{A}(P)$ is the square of @fig:dlw-swap, with the top $\{6, \dots, 10\}$ and the bottom $\{4, 5, 6, 7, 9\}$.
:::

::: figure fig:dlw-swap {fig=d13-dlw-swap width=0.8}
Left: the numbers 1 to 10 with the antichains $A = \{5, 6, 7, 8, 9\}$ and $B = \{4, 6, 7, 9, 10\}$ marked. Right: the four maximum antichains in the order $\preceq$. The join of $A$ and $B$ is at the top, and the meet is at the bottom.
:::

::: example ex:dlw-three-three (Two chains with three elements)
Let $P$ be the disjoint union of the chains $a_1 < a_2 < a_3$ and $b_1 < b_2 < b_3$. The width is $2$, and the maximum antichains are the nine sets $\{a_i, b_j\}$. One has $\{a_i, b_j\} \preceq \{a_k, b_l\}$ exactly when $i \le k$ and $j \le l$. So $\mathfrak{A}(P)$ is the grid of @fig:dlw-maximum, the product of two chains with three elements. The join of $\{a_1, b_3\}$ and $\{a_3, b_1\}$ is $\{a_3, b_3\}$.
:::

::: figure fig:dlw-maximum {fig=d13-dlw-maximum width=0.6}
The nine maximum antichains $\{a_i, b_j\}$ of two disjoint chains with three elements, in the order $\preceq$. They form a $3 \times 3$ grid.
:::

::: pitfall pit:dlw-maximal-maximum (Maximal is not maximum)
An antichain is *maximal* if no element can be added to it, and *maximum* if it has $w(P)$ elements. A maximum antichain is maximal, but not conversely. In the numbers 1 to 10, the set $\{1\}$ is a maximal antichain, since $1$ divides each number, and so is $\{2, 3, 5, 7\}$. Neither has five elements, and the lattice $\mathfrak{A}(P)$ does not contain them.
:::

The lattices of the examples are distributive. This holds for each finite poset, and Chapter 5 proves it. A program confirms it for all posets with at most 6 elements. The title of a paper of R. Freese from 1974 speaks of "Dilworth's lattice of maximal antichains" [@freese1974]. @pit:dlw-maximal-maximum shows why this chapter keeps the words maximal and maximum apart.

An *automorphism* of $P$ is a bijection $\varphi$ of $P$ onto itself with $x \le y$ exactly when $\varphi(x) \le \varphi(y)$. It maps antichains to antichains of the same size, and it keeps the order $\preceq$. So it maps $\mathfrak{A}(P)$ onto itself and keeps its order. So it maps the greatest element of $\mathfrak{A}(P)$ to itself.

Now let $B_n$ be the [[boolean-lattice|Boolean lattice]] of the subsets of $\{1, \dots, n\}$, ordered by inclusion. For $0 \le k \le n$, its level $k$ is the set of the subsets with $k$ elements. A level is an antichain, since two different sets of the same size do not contain each other.

::: corollary cor:dlw-sperner (Sperner's theorem) {lean="none: Mathlib has the bound as IsAntichain.sperner, but not the lattice of maximum antichains or its greatest element"}
Let $n \ge 0$. The width of $B_n$ is $\binom{n}{\lfloor n/2 \rfloor}$, and the greatest maximum antichain of $B_n$ is the level $\lceil n/2 \rceil$.
:::

::: proof
Let $T$ be the greatest element of $\mathfrak{A}(B_n)$. Each permutation $\pi$ of $\{1, \dots, n\}$ gives an automorphism $S \mapsto \pi(S)$ of $B_n$, so $\pi(T) = T$. Let $S \in T$ have $k$ elements. Each set with $k$ elements is $\pi(S)$ for some $\pi$, so the whole level $k$ lies in $T$. So $T$ is a union of full levels.

Two different levels cannot both lie in $T$. If $k < l \le n$, then a set with $k$ elements lies in some set with $l$ elements, and these two sets are comparable. So $T$ is one level, and $\lvert T \rvert = \binom{n}{k}$ for some $k$. Each level is an antichain, so $\binom{n}{k} = w(B_n) \ge \binom{n}{j}$ for each $j$. By @prop:bin-unimodal, the largest binomial coefficients $\binom{n}{j}$ are those with $j = \lfloor n/2 \rfloor$ and $j = \lceil n/2 \rceil$, so $w(B_n) = \binom{n}{\lfloor n/2 \rfloor}$, and $k$ is one of these two numbers. For $n = 0$ the only level is $\{\emptyset\}$, and the claim holds.

For even $n$ the two numbers are equal. Let $n$ be odd. Each set with $\lfloor n/2 \rfloor$ elements lies in a set with $\lceil n/2 \rceil$ elements, so the level $\lfloor n/2 \rfloor$ is $\preceq$ the level $\lceil n/2 \rceil$. Since $T$ is the greatest element, the level $\lceil n/2 \rceil$ is $\preceq T$. If $T$ were the level $\lfloor n/2 \rfloor$, then the two middle levels would be $\preceq$ each other, and they would be equal, but they are disjoint. So $T$ is the level $\lceil n/2 \rceil$.
:::

This is the theorem of Sperner of 1928 [@sperner1928]. Sperner also proved that the middle levels are the only maximum antichains. For $n = 0, 1, \dots, 5$ a program finds $1, 2, 1, 2, 1, 2$ maximum antichains, which agrees with this. D7 proves both statements in another way, with chains of subsets.

::: check chk:dlw-maximum

1. List the maximum antichains of the divisors of $12$, and draw them in the order $\preceq$.
2. Is $\{2, 3, 5, 7\}$ a maximum antichain of the numbers 1 to 10? Is it a maximal antichain?
3. For $A = \{6, 7, 8, 9, 10\}$ and $B = \{4, 5, 6, 7, 9\}$ in the numbers 1 to 10, compute $\operatorname{Max}(A \cup B)$ and $\operatorname{Min}(A \cup B)$.
:::
