---
title: Solutions
---

## Check yourself

::: answer chk:glt-opening

1. The flat $\{13, 24\}$ has the components $\{1, 3\}$ and $\{2, 4\}$, so it goes with $13|24$. The partition $14|2|3$ goes with the flat $\{14\}$.
2. The edges $12$, $13$ and $24$ connect all four vertices. So the closure is the set of all six edges, and the partition is $1234$.
3. The sets are $\{12, 13\}$, $\{12, 23\}$, $\{13, 23\}$ and $\{12, 13, 23\}$. Only the triangle $\{12, 13, 23\}$ is a flat.
:::

::: answer chk:glt-flats

1. The join is the closure of $\{12, 34, 13, 24\}$, which is $E$, and the meet is $\{12, 34\} \cap \{13, 24\} = \emptyset$. The rank inequality reads $2 + 2 \ge 3 + 0$.
2. The flats are $\emptyset$, the five points, the lines $abc$, $cde$, $ad$, $ae$, $bd$, $be$, and $E$. So there are $1, 5, 6, 1$ flats of the ranks $0, 1, 2, 3$.
3. An atom covers $\hat{0}$, so $\rho(a) = 1$ and $r(\{a\}) = \rho(a) = 1$. The rank of $\hat{0}$ is the length of the longest chain from $\hat{0}$ to $\hat{0}$, which is $0$.
:::

::: answer chk:glt-examples

1. The path has no cycle, so each set of edges is a flat. The bond lattice has the partitions $1|2|3$, $12|3$, $1|23$ and $123$, and it is $B_2$.
2. $L_2(3)$ has $(9 - 1)/(3 - 1) = 4$ subspaces of dimension 1. The matroid $N$ has the $8$ nonzero vectors, two in each of these flats.
3. The atoms of $[x, \hat{1}]$ are $123|4$, $124|3$ and $12|34$. Treat the block $12$ as one point: then the partitions above $x$ are the partitions of the three points $12$, $3$, $4$, so $[x, \hat{1}] \cong \Pi_3$.
:::

::: answer chk:glt-characteristic

1. Each set is a flat of $U_{n,n}$, and $\mu(\emptyset, S) = (-1)^{\lvert S \rvert}$. So $\chi(B_n, t) = \sum_{S} (-1)^{\lvert S \rvert} t^{n - \lvert S \rvert} = (t - 1)^n$.
2. The four subsets give $t - 1 - 1 + 1 = t - 1$. The flats are $\emptyset$ and $E$, with $\mu(E) = -1$, and again $\chi = t - 1$.
3. A tree has no cycle, so $M(T) = U_{m,m}$, and $\chi(M(T), t) = (t - 1)^m$ by question 1.
:::

::: answer chk:glt-broken-circuits

1. The only circuit is $\{a, b, c\}$, so the only broken circuit is $\{b, c\}$. The NBC sets are $\emptyset$, the three points, $\{a, b\}$ and $\{a, c\}$, so $N = (1, 3, 2)$. This matches $\chi = (t - 1)(t - 2) = t^2 - 3t + 2$.
2. The triangle $\{23, 24, 34\}$ has the least element $23$, so $\{24, 34\}$ is a broken circuit. The NBC sets with this closure are $\{23, 24\}$ and $\{23, 34\}$.
3. Each circuit contains a broken circuit, so an NBC set is independent and has at most $r$ elements.
:::

::: answer chk:glt-modular-flats

1. $L_3(3)$ is modular, so a maximal chain of subspaces is a modular chain, and $e_i = 3^{i-1}$. So $\chi = (t - 1)(t - 3)(t - 9)$. The sum $1 + 3 + 9 = 13$ is $W_1$, the number of points.
2. No. The line $\{12, 34\}$ meets $\{13, 24\}$ in $\emptyset$, and the criterion for rank 3 fails.
3. The order $1, 2, 3$ is a perfect elimination order with $d = (1, 1, 0)$. So $P = (t - 1)(t - 1) t = t (t - 1)^2$.
:::

::: answer chk:glt-levels

1. The proof of @thm:glt-levels gives $\tau(\emptyset) = E$. For a point $x$, $\rho(\tau(x)) \ge 3 - 1 = 2$, and $\tau(x) \ne E$ since $\tau$ is a bijection. So $\rho(\tau(x)) = 2$.
2. Take $\tau(x) = E \setminus x$. It is a bijection, and $x \cup (E \setminus x) = E$.
3. No. The only $y$ with $\hat{0} \vee y = \hat{1}$ is $\hat{1}$, and the only $y$ with $a \vee y = \hat{1}$ is $\hat{1}$ too. A permutation cannot send both $\hat{0}$ and $a$ to $\hat{1}$.
:::

::: answer chk:glt-coefficients

1. $8^2 = 64 \ge 1 \cdot 24$, $24^2 = 576 \ge 8 \cdot 31 = 248$ and $31^2 = 961 \ge 24 \cdot 14 = 336$.
2. Here $r = 5$. The case $k = 2$, $W_2 = 36 \le 57 = W_3$, is new. @thm:glt-levels gives only $W_1 + W_2 = 45 \le 81 = W_3 + W_4$.
3. The ratio $\binom{n}{k+1} / \binom{n}{k} = (n - k)/(k + 1)$ decreases with $k$. The lattice $B_n$ has $\lvert w_k \rvert = \binom{n}{k}$, since $\chi(B_n, t) = (t - 1)^n$.
:::

## Exercises

::: solution exr:glt-uniform
The flats are the sets with fewer than $k$ elements and $E$. So $W_i = \binom{n}{i}$ for $0 \le i \le k - 1$, and $W_k = 1$. For $U_{3,6}$ this gives $W = (1, 6, 15, 1)$, and $W_1 = 6 \le 15 = W_2$.
:::

::: solution exr:glt-line
The flats are $\emptyset$, the $n$ points $\{e\}$ and $E$. So $\mu(\emptyset) = 1$, $\mu(\{e\}) = -1$ and $\mu(E) = -(1 - n) = n - 1$. Hence $\chi = t^2 - n t + n - 1 = (t - 1)(t - n + 1)$.
:::

::: solution exr:glt-diamond
The flats are listed in the answer to @chk:glt-flats. We get $\mu(\emptyset) = 1$ and $\mu = -1$ on the five points. A line with three points has $\mu = -(1 - 3) = 2$, and a line with two points has $\mu = 1$. So $\mu(E) = -(1 - 5 + 2 \cdot 2 + 4 \cdot 1) = -4$, and
$$ \chi(M, t) = t^3 - 5t^2 + 8t - 4 = (t - 1)(t - 2)^2 . $$
The graph is connected, so its chromatic polynomial is $t (t - 1)(t - 2)^2$. This agrees with a direct count: color the triangle on $1, 2, 3$, and then the vertex $4$ with a color different from those of $2$ and $3$.
:::

::: solution exr:glt-non-fano
Over $\mathbb{Q}$ the six lines of $F_7$ other than the circle stay dependent, since their relations have the coefficients $\pm 1$. A triple that is independent over $\mathbb{F}_2$ has an odd determinant, so it stays independent. The three pairs of the circle become lines with two points. Each of the 21 pairs of points lies in one line, and $21 = 6 \cdot 3 + 3 \cdot 1$. So $W = (1, 7, 9, 1)$. A line with three points has $\mu = 2$ and a line with two points has $\mu = 1$, so $w_2 = 15$ and $\mu(E) = -(1 - 7 + 15) = -9$. Hence $\chi(F_7^-, t) = t^3 - 7t^2 + 15t - 9 = (t - 1)(t - 3)^2$. The Fano matroid has $W = (1, 7, 7, 1)$ and $\chi = (t - 1)(t - 2)(t - 4)$. The roots of both are positive integers.
:::

::: solution exr:glt-chain
In the chain no two different elements cover the same element, so the cover condition @eq:dml-cover-condition holds. The only atom is $a$, and $\hat{1}$ is not a join of atoms. In the second lattice let $c = a \vee b$ be the top of $B_2$ and $d > c$ the new element. Only $a$ and $b$ cover a common element, and $a \vee b = c$ covers both. So the lattice is semimodular. The join of all atoms is $c$, so $d$ is not a join of atoms.
:::

::: solution exr:glt-value-one
Since $E$ is not empty and has no loops, $r \ge 1$ and $\hat{0} \ne \hat{1}$. Then $\chi(M, 1) = \sum_{F} \mu(\hat{0}, F) = 0$ by the first form of @eq:mob-recursion. By @prop:glt-subsets, $\chi(M, 1) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} = (1 - 1)^{\lvert E \rvert} = 0$. A polynomial with the root $1$ has the factor $t - 1$.
:::

::: solution exr:glt-nbc-pure
If $B \subseteq A$ and $B$ contains a broken circuit, then so does $A$. This proves the first claim. Let $A$ be an NBC set with $\lvert A \rvert < r$. It is independent, so $r(\operatorname{cl}(A)) = \lvert A \rvert < r$ and $\operatorname{cl}(A) \ne E$. Let $e$ be the least element of $E \setminus \operatorname{cl}(A)$.

Suppose that $A \cup \{e\}$ contains a broken circuit $C \setminus \{c\}$, where $c$ is the least element of the circuit $C$. Since $A$ contains none, $e \in C \setminus \{c\}$, so $c < e$. By the choice of $e$, $c \in \operatorname{cl}(A)$. Then $C \setminus \{e\} \subseteq A \cup \{c\} \subseteq \operatorname{cl}(A)$. By the fact of @sec:mtd-closure, $e \in \operatorname{cl}(C \setminus \{e\}) \subseteq \operatorname{cl}(A)$. This is a contradiction, so $A \cup \{e\}$ is an NBC set.
:::

::: solution exr:glt-rank-one
Let $S$ be the set of elements that are not loops. Then $S \ne \emptyset$, since $r(E) = 1$, and $r(A) = 1$ exactly when $A$ meets $S$. So the matroid is given by $S$, and up to isomorphism by $\lvert S \rvert \in \{1, 2, 3\}$. There are three classes. In each, the flats are $\operatorname{cl}(\emptyset) = E \setminus S$ and $E$, so the lattice is the chain with two elements. There is no contradiction: @thm:glt-correspondence is about simple matroids, and none of the three is simple. Each has a loop or two parallel elements.
:::

::: solution exr:glt-complete-nbc
The circuits are the cycles. Let $C$ be a cycle, and let $m$ be its largest vertex. The two edges of $C$ at $m$ go down from $m$, and come after all other edges of $C$. A cycle has at least three edges, so its least edge is not at $m$, and $C$ minus its least edge contains two edges down from $m$. So a set with at most one edge down from each vertex contains no broken circuit. Conversely, let $A$ contain $im$ and $jm$ with $i < j < m$. The triangle $\{ij, im, jm\}$ has the least edge $ij$, so $\{im, jm\}$ is a broken circuit in $A$.

An NBC set with $k$ edges chooses $k$ vertices $j \in \{2, \dots, n\}$ and one of the $j - 1$ edges down from each. So their number is $e_k(1, \dots, n - 1)$. By @thm:glt-broken-circuits, with $r = n - 1$,
$$ \chi(M(K_n), t) = \sum_{k} (-1)^k e_k(1, \dots, n - 1) \, t^{n-1-k} = (t - 1)(t - 2) \cdots (t - n + 1) . $$
:::

::: solution exr:glt-affine-plane
Three points $x, y, z$ are dependent when the vectors $(1, x)$, $(1, y)$, $(1, z)$ are dependent, that is, when $z = x + s(y - x)$ for some $s \in \mathbb{F}_3$. So the line through two points $x \ne y$ is $\{x + s(y - x) : s \in \mathbb{F}_3\}$, with three points. There are $\binom{9}{2} / \binom{3}{2} = 12$ lines, so $W = (1, 9, 12, 1)$. Each line has $\mu = 2$, so $w_2 = 24$ and $\mu(E) = -(1 - 9 + 24) = -16$. Hence $\chi = t^3 - 9t^2 + 24t - 16 = (t - 1)(t - 4)^2$.
:::

::: solution exr:glt-atoms
Let $a$ be an atom and $y \in L$. If $a \le y$, then @eq:glt-modular holds, as in @sec:glt-modular-flats. If $a \not\le y$, then $a \wedge y = \hat{0}$ and $y < a \vee y$. By @eq:glt-atom-step, $\rho(a \vee y) = \rho(y) + 1$, and @eq:glt-modular reads $1 + \rho(y) = (\rho(y) + 1) + 0$. In rank 2 each element is $\hat{0}$, an atom or $\hat{1}$.
:::

::: solution exr:glt-chordal
Take the order $2, 1, 3, 4, 5$. The vertex $2$ has the neighbours $1$ and $3$, and $13$ is an edge. In $G - 2$ the vertex $1$ has the neighbours $3$ and $4$, and $34$ is an edge. Then $3$ has the later neighbours $4$ and $5$, and $45$ is an edge. So the order is a perfect elimination order, and $G$ is chordal by @thm:vcol-chordal-peo. The numbers of later neighbours are $d = (2, 2, 2, 1, 0)$. So $P(G, t) = t (t - 1)(t - 2)^3$, and $\chi(M(G), t) = (t - 1)(t - 2)^3$, since $G$ is connected.

For the 4-cycle, $\chi = t^3 - 4t^2 + 6t - 3 = (t - 1)(t^2 - 3t + 3)$. The factor $t^2 - 3t + 3$ has the discriminant $9 - 12 = -3 < 0$, so it has no real root. By @cor:glt-supersolvable, a supersolvable lattice has only roots that are positive integers.
:::

::: solution exr:glt-projective-space
The program gives $W = (1, 15, 35, 15, 1)$ and $\lvert w \rvert = (1, 15, 70, 120, 64)$. By @prop:glt-examples, part 3, $W_k$ is the number of subspaces of dimension $k$ of $\mathbb{F}_2^4$. There are $15$ of dimension 1, $15 \cdot 14 / (3 \cdot 2) = 35$ of dimension 2, and $15$ of dimension 3, the kernels of the nonzero linear forms. The lattice is modular, so a maximal chain of subspaces is a modular chain, with $e_i = 2^{i-1}$. So $\chi = (t - 1)(t - 2)(t - 4)(t - 8)$, and the coefficients of the product are $1, 15, 70, 120, 64$ up to sign.
:::

::: solution exr:glt-near-pencil
Let $q_1, \dots, q_{n-1}$ be the points on $\ell$. The lines with two or more of the points are $\ell$ and the lines $p q_i$. A line through $p$ contains at most one $q_i$, since a line through two of them is $\ell$, and $p \notin \ell$. So the lines $p q_i$ are $n - 1$ different lines, and a line without $p$ that contains two points is $\ell$. In total there are $n$ lines for $n$ points.
:::

::: solution exr:glt-modular-symmetric
1. Let $y$ be the meet of the coatoms above $x$, with $y = \hat{1}$ if $x = \hat{1}$. Then $x \le y$. Suppose $x < y$. Since $y$ is a join of atoms, some atom $a \le y$ has $a \not\le x$. Let $c$ be a maximal element with $c \ge x$ and $a \not\le c$. By @eq:glt-atom-step, $c \vee a$ covers $c$, and by the choice of $c$ each $d > c$ is above $c \vee a$. If $c \vee a < \hat{1}$, some atom $b$ has $b \not\le c \vee a$. Then $c \vee b$ covers $c$, so $c \vee b \ge c \vee a$, and the two elements of rank $\rho(c) + 1$ are equal. This contradicts $b \not\le c \vee a$. So $c$ is a coatom above $x$, and $a \le y \le c$, a contradiction.
2. By @cor:dml-both-sides, the dual of a modular lattice is semimodular. The atoms of $L^{*}$ are the coatoms of $L$, and joins in $L^{*}$ are meets in $L$. So $L^{*}$ is atomistic by part 1. Its rank function is $r - \rho$, so it has $W_{r-k}$ elements of rank $k$.
3. For $1 \le k \le r - 1$, @thm:glt-levels for $L$ gives $W_1 + \dots + W_k \le W_{r-k} + \dots + W_{r-1}$. For $L^{*}$ it gives the reverse inequality. So the two sums are equal for each $k$. The difference of the equations for $k$ and $k - 1$ is $W_k = W_{r-k}$.
:::

::: solution exr:glt-greene
Write $m = W_1 = W_{r-1}$, and let $P$ be the set of pairs $(a, h)$ of an atom and a coatom with $a \not\le h$.

1. Since $b \le h$ and $a \not\le h$, each $a \vee b$ is a line. Let $b \ne b'$ be atoms below $h$ with $a \vee b = a \vee b'$. The line $b \vee b'$ lies below this line, so it is equal to it, and $a \le b \vee b' \le h$. This is impossible. So there are at least $p(h)$ lines above $a$. By @prop:glt-intervals, $[a, \hat{1}]$ is geometric of rank $r - 1 \ge 2$. Its atoms are the lines above $a$, and its coatoms are the coatoms of $L$ above $a$. The case $k = 1$ of @thm:glt-levels gives $c(a) \ge p(h)$.
2. For a fixed $a$ there are $m - c(a)$ coatoms $h$ with $a \not\le h$. This number is positive, by part 1 of @exr:glt-modular-symmetric for $x = \hat{0}$. For a fixed $h$ there are $m - p(h) > 0$ atoms $a \not\le h$, since $\hat{1}$ is a join of atoms. So
$$ \sum_{(a, h) \in P} \frac{1}{m - c(a)} = m = \sum_{(a, h) \in P} \frac{1}{m - p(h)} . $$
By part 1, each term on the left is at least the term on the right. The sums are equal, so $c(a) = p(h)$ for each pair in $P$.
3. Let $\ell \not\le h$. Since $\ell$ is a join of atoms, some atom $a \le \ell$ has $a \not\le h$. In part 1, equality now holds at each place. So the lines above $a$ are the lines $a \vee b$ with $b \le h$, and $\ell = a \vee b$ for such a $b$. Then $\hat{0} < b \le \ell \wedge h < \ell$, so $\ell \wedge h$ is an atom.
4. Use induction on $k = \rho(x)$. For $k = 1$, $x \wedge h = \hat{0}$. Let $k \ge 2$. Since $x \wedge h < x$, $\rho(x \wedge h) \le k - 1$. Each atom below $x$ lies below a coatom of $[\hat{0}, x]$, so $x$ is the join of these coatoms, and one of them, $y$, has $y \not\le h$. By induction $\rho(y \wedge h) = k - 2$. Take an atom $b \le y$ with $b \not\le h$, and an atom $a \le x$ with $a \not\le y$. The line $\ell = a \vee b$ lies below $x$, and $\ell \not\le h$. By part 3, $\ell \wedge h$ is an atom $c$. If $c \le y$, then $\ell = b \vee c \le y$ and $a \le y$, which is false. So $c \le x \wedge h$ and $c \not\le y \wedge h$, and $\rho(x \wedge h) \ge \rho((y \wedge h) \vee c) = k - 1$. For $x \not\le h$ we get $x \vee h = \hat{1}$, and @eq:glt-modular for $h$ reads $\rho(x) + r - 1 = r + \rho(x) - 1$.
5. Let $h$ be a coatom, $\ell \le h$ a line and $g < h$ of rank $r - 2$ with $\ell \not\le g$. By part 1 of @exr:glt-modular-symmetric, some coatom $h' \ge g$ has $\ell \not\le h'$, and $h' \ne h$. By part 4, $\rho(h \wedge h') = r - 2$, so $g = h \wedge h'$, and $\ell \wedge g = \ell \wedge h'$ is an atom. So part 3 holds in $[\hat{0}, h]$. Parts 4 and 5 use only part 3, so induction on $r$ shows that $[\hat{0}, h]$ is modular. For $r = 2$ use @exr:glt-atoms. Each $y \le h$ is modular in $[\hat{0}, h]$, and $h$ is modular in $L$, so $y$ is modular in $L$ by @lem:glt-transitive. Each element lies below a coatom or is $\hat{1}$. So all elements are modular, and $L$ is modular by @cor:dml-both-sides.

The other direction, modular implies $W_1 = W_{r-1}$, is @exr:glt-modular-symmetric. Exercise 3.96(e) of [@stanley2012] states more: equality in @eq:glt-levels for one $k \le r/2$ implies that $L$ is modular. Stanley credits this to T. A. Dowling and R. M. Wilson.
:::

::: solution exr:glt-lean
For $F = \emptyset$ or $F = E$ the conditions are direct. Let $F$ be a nonempty flat. For each $e \in E$ the sets $F$ and $\{e\} \cup F$ are nonempty, so both have rank 1, and the flat condition puts $e$ in $F$. So $F = E$. The proof unfolds `IsFlat1` first, so that the anonymous constructor sees the conjunction. The lemma `min_eq_right` evaluates the two minima, and `simp` decides the case $F = \emptyset$.

```lean
import Mathlib

open Finset

/-- The rank function of the uniform matroid of rank 1: a finite set has rank 0 if it is empty and 1 otherwise. -/
def rk1 {α : Type*} (A : Finset α) : ℕ := min A.card 1

/-- A set `F ⊆ E` is a flat when each element of `E` whose addition keeps the rank is already in `F`. -/
def IsFlat1 {α : Type*} [DecidableEq α] (E F : Finset α) : Prop :=
  F ⊆ E ∧ ∀ e ∈ E, rk1 (insert e F) = rk1 F → e ∈ F

theorem isFlat1_iff {α : Type*} [DecidableEq α] (E F : Finset α) :
    IsFlat1 E F ↔ F = ∅ ∨ F = E := by
  unfold IsFlat1
  constructor
  · rintro ⟨hFE, hF⟩
    rcases F.eq_empty_or_nonempty with h | ⟨x, hx⟩
    · exact Or.inl h
    · refine Or.inr (Subset.antisymm hFE fun e he => hF e he ?_)
      have h1 : 1 ≤ (insert e F).card := card_pos.2 (insert_nonempty e F)
      have h2 : 1 ≤ F.card := card_pos.2 ⟨x, hx⟩
      show min (insert e F).card 1 = min F.card 1
      rw [min_eq_right h1, min_eq_right h2]
  · rintro (rfl | rfl)
    · refine ⟨empty_subset _, fun e _ h => ?_⟩
      simp [rk1] at h
    · exact ⟨Subset.refl _, fun e he _ => he⟩
```
:::
