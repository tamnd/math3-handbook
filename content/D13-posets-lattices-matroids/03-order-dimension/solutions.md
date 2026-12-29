---
title: Solutions
---

## Check yourself

::: answer chk:odm-opening

1. The flats C, E and F. Each of them has a lower rent than G and a larger area.
2. For example A, C and F. Their rents increase and their areas also increase, so no one of them is cheaper and larger than another.
3. K is better than E, G and J, the flats with a higher rent and a smaller area. No flat is better than K: the flats with a lower rent all have an area less than $60$.
:::

::: answer chk:odm-realizers

1. The lists $a \, b \, c$ and $b \, a \, c$ form a realizer, since they put $a$ and $b$ in both orders. The poset is not a chain, so $\dim P = 2$.
2. The divisors of $18$ are $2^a 3^b$ with $0 \le a \le 1$ and $0 \le b \le 2$. The map $2^a 3^b \mapsto (a, b)$ is an order embedding into the product of the chains $0 < 1$ and $0 < 1 < 2$. Sorting by $a$ and then by $b$, and by $b$ and then by $a$, gives the realizer $1 \, 3 \, 9 \, 2 \, 6 \, 18$ and $1 \, 2 \, 3 \, 6 \, 9 \, 18$.
3. If each list is the same list $L$, then $x \le y$ holds exactly when $x = y$ or $x <_L y$. So any two elements are comparable, and the poset is a chain.
:::

::: answer chk:odm-standard

1. The relations of $S_3$ are $a_j < b_i$ for $i \ne j$. The list $a_2 \, a_3 \, b_1 \, a_1 \, b_2 \, b_3$ puts $a_2$ and $a_3$ before $b_1$, and $a_1$ and $a_3$ before $b_2$, and $a_1$ and $a_2$ before $b_3$.
2. If $m = 1$ or $k = 1$, the product is a chain, with dimension $1$. Otherwise the elements $(2, 1)$ and $(1, 2)$ are incomparable, so the dimension is at least $2$. The identity map embeds the product into a product of two chains, so by @prop:odm-embedding the dimension is $2$.
3. For example $a_1, a_2, a_3, b_1, b_2, b_3$. The relations among them are $a_j < b_i$ for $i \ne j$ with $i, j \le 3$, as in $S_3$. Any three indices work in the same way.
:::

::: answer chk:odm-critical

1. The incomparable ordered pairs are $(a, c)$, $(c, a)$, $(b, c)$ and $(c, b)$. The pair $(a, c)$ is critical, since nothing is below $a$ or above $c$. So is $(c, b)$. The pair $(c, a)$ is not critical, since $b$ is above $a$ but not above $c$. The pair $(b, c)$ is not critical, since $a$ is below $b$ but not below $c$. The two critical pairs form an alternating cycle, since $a \le b$ and $c \le c$. So by @lem:odm-alternating they are not reversible.
2. In a chain no two elements are incomparable, so no pair is critical. In an antichain no element is strictly below or above another, so each ordered pair of different elements satisfies the two conditions.
3. The elements $z \le a_1$ with $z \parallel a_2$ form the set $\{a_1\}$, so $a = a_1$. The elements $z \ge a_2$ are $a_2$, $b_1$ and $b_3$. Of these, $a_2$ and $b_1$ are incomparable to $a_1$, and $b_1$ is maximal. So the proof gives the critical pair $(a_1, b_1)$.
:::

::: answer chk:odm-width

1. The element $c$ is incomparable to $a$ and to $b$, so it must come first: $L = c \, a \, b$.
2. The set $\{4, 5, 6\}$ is an antichain, and the chains $\{1, 2, 4\}$, $\{3, 6\}$ and $\{5\}$ cover $P$. So $w(P) = 3$, and @prop:odm-width gives $\dim P \le 3$. In fact $\dim P = 2$, by @exr:odm-one-to-six.
3. The proof needs $c_{j+1} \le c_j$, so that $c_j \le y_{j+1}$ gives $c_{j+1} \le y_{j+1}$. For another element $c_i$, the next element $c_{i+1}$ can be larger than $c_i$, and then no contradiction follows.
:::

::: answer chk:odm-hiraguchi

1. Three elements lie outside $A$, so the lemma gives $\dim S_3 \le \max(2, 3) = 3$. Since $\dim S_3 = 3$, the bound is exact.
2. Here $x < y$, $k = 0$ and $D_x = U_y = \varnothing$, so case 1c applies with $r = 0$. It gives $g_x = g_y = 0$ and $h_x = h_y = 1$, and both lists are $x \, y$. A chain needs only one list, and the two lists are equal.
3. With two elements outside $A$, induction gives $\dim (P - x) \le 2$, and @lem:odm-remove gives only $\dim P \le 3$. The claim is $\dim P \le 2$, so Step 2 is needed.
:::

::: answer chk:odm-two

1. The chain $a < b < c$. Any two different elements are comparable in it, and they are incomparable in the antichain.
2. The element at place $1$ of $L_1$ is $a$, at place $2$ of $L_2$. Then $b$ is at place $3$ of $L_2$, and $c$ at place $1$. So $\pi = 2, 3, 1$.
3. Since $\dim S_3 = 3 > 2$, @thm:odm-two shows that $S_3$ has no conjugate.
:::

::: answer chk:odm-interval

1. For example $a : [1, 1]$, $b : [2, 2]$ and $c : [1, 2]$. Then $r(a) = 1 < 2 = \ell(b)$, and the interval of $c$ meets the other two. The proof of @thm:odm-fishburn gives the same intervals.
2. The first part of the proof of @thm:odm-fishburn: the four intervals would give $r(a) < \ell(b) \le r(c) < \ell(d) \le r(a)$.
3. The sets $D(x) = \varnothing$, $D(y) = \{x\}$ and $D(z) = \{x, y\}$ are $D_1, D_2, D_3$. The proof gives $[1, 1]$, $[2, 2]$ and $[3, 3]$.
:::

## Exercises

::: solution exr:odm-two-plus-two
Take $L_1 = a \, b \, c \, d$ and $L_2 = c \, d \, a \, b$. Both are linear extensions. The incomparable pairs are $\{a, c\}$, $\{a, d\}$, $\{b, c\}$ and $\{b, d\}$. The list $L_1$ puts $a$ and $b$ first, and $L_2$ puts $c$ and $d$ first. So each incomparable pair appears in both orders, and $L_1, L_2$ is a realizer. Since $2 + 2$ is not a chain, $\dim (2 + 2) = 2$.
:::

::: solution exr:odm-thirty
Each divisor of $30 = 2 \cdot 3 \cdot 5$ is the product of a unique set of the primes $2, 3, 5$. Also, $d$ divides $e$ exactly when the set of $d$ is contained in the set of $e$. So the map from a divisor to its set of primes is an isomorphism onto the subsets of $\{2, 3, 5\}$, ordered by inclusion, which is a copy of $B_3$. By @cor:odm-cube, the dimension is $3$.
:::

::: solution exr:odm-dual
If $L$ is a linear extension of $P$, the reversed list is a linear extension of $P^*$. Let $L_1, \dots, L_t$ be a realizer of $P$. Then $x \le y$ in $P^*$ exactly when $y \le x$ in $P$, that is, when $x = y$ or each $L_i$ puts $y$ before $x$. This holds exactly when $x = y$ or each reversed list puts $x$ before $y$. So the reversed lists form a realizer of $P^*$, and $\dim P^* \le \dim P$. Since $P^{**} = P$, also $\dim P \le \dim P^*$.
:::

::: solution exr:odm-one-to-six
Both lists put $1$ first, $2$ before $4$ and $6$, and $3$ before $6$, so they are linear extensions. The incomparable pairs are $\{2, 3\}$, $\{2, 5\}$, $\{3, 4\}$, $\{3, 5\}$, $\{4, 5\}$, $\{4, 6\}$ and $\{5, 6\}$. The first list has them in the orders $3, 2$; $5, 2$; $3, 4$; $5, 3$; $5, 4$; $6, 4$; $5, 6$, and the second list has the opposite orders. So the lists form a realizer. Since $2 \parallel 3$, $\dim P = 2$.
:::

::: solution exr:odm-s3-remove
The poset $S_3 - x$ has $5 \ge 4$ elements, so @thm:odm-hiraguchi gives $\dim (S_3 - x) \le \lfloor 5/2 \rfloor = 2$. At least two of $a_1, a_2, a_3$ remain, and they are incomparable. So $S_3 - x$ is not a chain, and $\dim (S_3 - x) = 2$ for each $x$.
:::

::: solution exr:odm-disjoint-union
Let $t = \max(2, \dim P, \dim Q)$. Since a realizer may repeat a list, $P$ has a realizer $M_1, \dots, M_t$ and $Q$ has a realizer $N_1, \dots, N_t$. Let $L_1$ be $M_1$ followed by $N_1$, let $L_2$ be $N_2$ followed by $M_2$, and for $i \ge 3$ let $L_i$ be $M_i$ followed by $N_i$. These are linear extensions of $P + Q$. An incomparable pair inside $P$ is reversed by some $M_i$, so by $L_i$, and the same holds inside $Q$. For $x \in P$ and $y \in Q$, the list $L_1$ puts $x$ first and $L_2$ puts $y$ first. So $\dim (P + Q) \le t$.

Conversely, $P$ and $Q$ are subposets of $P + Q$, so $\dim (P + Q) \ge \max(\dim P, \dim Q)$. Also $P + Q$ is not a chain, since an element of $P$ and an element of $Q$ are incomparable. So $\dim (P + Q) \ge 2$.
:::

::: solution exr:odm-ordinal-sum
Let $t = \max(\dim P, \dim Q)$, and take realizers $M_1, \dots, M_t$ of $P$ and $N_1, \dots, N_t$ of $Q$. Let $L_i$ be $M_i$ followed by $N_i$. Each $L_i$ puts each element of $P$ before each element of $Q$, so it is a linear extension of $P \oplus Q$. The incomparable pairs of $P \oplus Q$ lie inside $P$ or inside $Q$, and some $M_i$ or $N_i$ reverses each of them. So $\dim (P \oplus Q) \le t$. Since $P$ and $Q$ are subposets, $\dim (P \oplus Q) \ge t$.
:::

::: solution exr:odm-forest
Each element $x$ of a forest $P$ is the top of a *branch*, the set of the elements $y \le x$. The elements that $x$ covers are the tops of smaller branches. These branches are disjoint, and together with $x$ they make up the branch of $x$. The reason is that a chain of covers from $y < x$ up to $x$ passes through exactly one element covered by $x$. Two different branches are disjoint or one contains the other, since the elements above an element form a chain (@lem:lnx-forest-up).

Build $L_1$ as follows. For an element $x$, list the branches of the elements that $x$ covers one after the other, each in this way, and then $x$. For $P$, list the branches of the maximal elements one after the other. Build $L_2$ in the same way, with the branches in the opposite order at each step. In both lists each branch is a block of consecutive places that ends with its top. So $y < x$ puts $y$ before $x$, and both lists are linear extensions.

Let $x \parallel y$. Then their branches are disjoint. If $x$ and $y$ lie below different maximal elements, these two branches appear in opposite orders in $L_1$ and $L_2$. Otherwise let $z$ be the least common element above both; it exists, since the elements above $x$ form a chain. The elements $x'$ and $y'$ covered by $z$ with $x \le x'$ and $y \le y'$ are different, by the choice of $z$. Their branches appear in opposite orders in $L_1$ and $L_2$, and so do $x$ and $y$. So $L_1, L_2$ is a realizer, and $\dim P \le 2$.
:::

::: solution exr:odm-semiorder
Suppose that a semiorder contains $a < b < c$ and $d$, with $d$ incomparable to $a$, $b$ and $c$. From $a < b$ and $b < c$ we get $\ell(a) + 1 < \ell(b)$ and $\ell(b) + 1 < \ell(c)$, so $\ell(c) > \ell(a) + 2$. The interval of $d$ meets the interval of $a$, so $\ell(d) \le r(a) = \ell(a) + 1$. It meets the interval of $c$, so $\ell(c) \le r(d) = \ell(d) + 1 \le \ell(a) + 2$. This is a contradiction.
:::

::: solution exr:odm-six-compute
The program in `examples/D13/posetdim` lists the posets with $n$ elements on $0, \dots, n - 1$ in which $i < j$ in the poset implies $i < j$ as numbers. Each poset has such a labeling, by a linear extension. It keeps one poset from each isomorphism class by a canonical form, and computes the dimension by a search for a realizer with $1, 2, 3, \dots$ lists. For $n = 6$ there are $318$ posets up to isomorphism: one of dimension $1$, $314$ of dimension $2$, and $3$ of dimension $3$. The three are the following.

- The standard example $S_3$.
- The poset with the covering relations $0 \lessdot 2$, $0 \lessdot 3$, $1 \lessdot 4$, $1 \lessdot 5$, $2 \lessdot 4$ and $3 \lessdot 5$.
- Its dual, with the covering relations $0 \lessdot 2$, $0 \lessdot 4$, $1 \lessdot 3$, $1 \lessdot 4$, $2 \lessdot 5$ and $3 \lessdot 5$.

The second poset is not isomorphic to $S_3$, since it has a chain $0 < 2 < 4$ with three elements. It is not isomorphic to its dual. In the second poset the two maximal elements $4$ and $5$ cover the common element $1$. In the dual the maximal elements $4$ and $5$ cover $0, 1$ and $2, 3$, with no common element.
:::

::: solution exr:odm-graph-two-plus-two
The graph $G(2 + 2)$ has the two edges $ab$ and $cd$. Its complement has the edges $ac$, $ad$, $bc$ and $bd$, a cycle $a, c, b, d$ of length $4$. It is $G(Q)$ for the order $Q$ with $a, b <_Q c, d$ and no other relations. The proof of @thm:odm-two gives $L_1$ from $P$ and $Q$: here $a < b$, $c < d$ and $a, b <_Q c, d$, so $L_1 = a \, b \, c \, d$. It gives $L_2$ from $P$ and $Q^*$, so $L_2 = c \, d \, a \, b$. This is the realizer of @exr:odm-two-plus-two.
:::

::: solution exr:odm-sequences
(a) Two different elements are comparable exactly when both lists put them in the same order. So a set is a chain exactly when both lists put each pair of it in the same order. This holds exactly when both lists put the whole set in the same order.

(b) Two different elements are incomparable exactly when the lists put them in different orders. So a set is an antichain exactly when $L_2$ lists it in the reversed order of $L_1$.

(c) The lists are $1 \, 3 \, 2 \, 6 \, 4 \, 12$ and $1 \, 2 \, 4 \, 3 \, 6 \, 12$. Both contain $1, 2, 4, 12$ in this order, so the height is at least $4$. The sequence $\pi = 1, 4, 2, 5, 3, 6$ has no increasing subsequence with $5$ terms, since at most two of the middle terms $4, 2, 5, 3$ increase. So the height is $4$. The longest decreasing subsequences of $\pi$, such as $4, 2$, have two terms, so the width is $2$.
:::

::: solution exr:odm-chain-remove
Let $Q = P \setminus C$, let $t = \dim Q$, and let $L_1, \dots, L_t$ be a realizer of $Q$.

*Each $L_i$ extends to $P$.* Make a directed graph on $P$ with an arc $x \to y$ when $x < y$ in $P$, and an arc $x \to y$ when $x, y \in Q$ and $x <_{L_i} y$. Suppose it has a directed cycle. A cycle of arcs of the first kind only would give $x < x$. So the cycle has an arc of the second kind, and it passes through elements of $Q$. Between two consecutive visits to $Q$, the arcs of the first kind give a relation $q < q'$ of $P$ with $q, q' \in Q$, so $q <_{L_i} q'$. So the cycle gives a cycle of strict relations of $L_i$, which is impossible. By @thm:dig-topological-order, the graph has a topological order $M_i$. It is a linear extension of $P$, and it lists $Q$ in the order of $L_i$.

*Two more lists.* By @lem:odm-chain-up, some linear extension $U$ of $P$ puts each $c \in C$ after each element incomparable to $c$. The same lemma for $P^*$, with the list reversed, gives a linear extension $D$ of $P$ that puts each $c \in C$ before each element incomparable to $c$.

*A realizer.* Let $x \parallel y$. If $x, y \in Q$, some $L_i$ puts $y$ before $x$, and so does $M_i$. Otherwise one of them is in $C$, and the other is not, since $C$ is a chain. If $x \in C$, then $U$ puts $y$ before $x$. If $y \in C$, then $D$ puts $y$ before $x$. So $U, D, M_1, \dots, M_t$ is a realizer, and $\dim P \le t + 2$.

The program in `examples/D13/posetdim` builds these lists for each chain of each poset with at most $6$ elements, and checks that they form a realizer.
:::

::: solution exr:odm-interval-four
1. Some list reverses the pair $([i, j], [j, k])$, so $c(i, j, k)$ exists. Suppose that $c = c(i, j, k) = c(j, k, l)$. Then $L_c$ puts $[k, l]$ before $[j, k]$ and $[j, k]$ before $[i, j]$. But $[i, j] < [k, l]$, since $j < k$, so $L_c$ puts $[i, j]$ before $[k, l]$. This is a contradiction.
2. Suppose that $S(i, j) = S(j, k)$. Then $c(i, j, k) \in S(i, j) = S(j, k)$, so $c(i, j, k) = c(j, k, l)$ for some $l$ with $k < l \le n$. This contradicts step 1.
3. Let $i < j \le n - 2$ with $T(i) = T(j)$. Since $j < n$, the set $S(i, j)$ is in $T(i) = T(j)$. So $S(i, j) = S(j, k)$ for some $k$ with $j < k < n$, against step 2.
4. For $j < n$, the set $S(i, j)$ contains $c(i, j, n)$, so it is a nonempty subset of $\{1, 2, 3\}$. There are $7$ such sets. For $i \le n - 2$, the family $T(i)$ contains $S(i, i + 1)$, so it is a nonempty family of such sets. There are $2^7 - 1 = 127$ such families. By step 3 and the pigeonhole principle (@thm:pigeonhole), $n - 2 \le 127$, so $n \le 129$. Hence $I_{130}$ has no realizer with three lists, and $\dim I_{130} \ge 4$.

Bogart, Rabinovitch and Trotter showed more: $\dim I_n$ tends to infinity with $n$, as Biró, Hamburger, Pór and Trotter report [@birohamburgerportrotter2016].
:::

::: solution exr:odm-planar-lattice
1. If $x \lessdot y$, then $x < y$, so each list puts $x$ before $y$, and $r_1(x) < r_1(y)$ and $r_2(x) < r_2(y)$.
2. Each point $q$ of the segment from $p(x)$ to $p(y)$ satisfies $p(x) \le q \le p(y)$ in both coordinates. If $q = p(z)$ with $z \ne x, y$, then $r_i(x) < r_i(z) < r_i(y)$ for $i = 1, 2$, since different elements have different places. So $x < z < y$, since $L_1, L_2$ is a realizer. This contradicts $x \lessdot y$.
3. Suppose that the two segments meet at a point $q$. Then $p(x) \le q \le p(v)$ in both coordinates. Since $x \ne v$, both lists put $x$ before $v$, so $x < v$. In the same way $u < y$. So $y$ and $v$ are both upper bounds of $x$ and $u$, and the join satisfies $x \vee u \le y$ and $x \vee u \le v$. From $x \le x \vee u \le y$ and $x \lessdot y$, we get $x \vee u \in \{x, y\}$. From $u \le x \vee u \le v$, we get $x \vee u \in \{u, v\}$. The four elements are different, so this is impossible. Two segments with a common end meet only at that end. Otherwise they lie on one line, and the other end of the shorter one lies inside the longer one, against step 2.
4. Both lists put $a$ and $b$ before $c$ and $d$, and they put $a, b$ and $c, d$ in both orders. So they form a realizer. The points are $p(a) = (1, 2)$, $p(b) = (2, 1)$, $p(c) = (3, 4)$ and $p(d) = (4, 3)$. The segments from $p(a)$ to $p(d)$ and from $p(b)$ to $p(c)$ meet at $(2.5, 2.5)$. Step 3 fails, since $a$ and $b$ have the two upper bounds $c$ and $d$ and no least one. So the bowtie is not a lattice.

So the drawing at the points $p(x)$ shows the lattice with each element below the elements above it and with no two segments crossing; the lattice is *planar*. Kelly and Rival [@kellyrival1975, Proposition 5.2] state that a finite lattice is planar if and only if its dimension is at most $2$. They credit the observation to Baker, Fishburn and Roberts [@bakerfishburnroberts1972], as a combination of results of Zilber and of Dushnik and Miller.
:::

::: solution exr:odm-lean-intersection
The three properties follow from those of $r$ and $s$, one part at a time. Reflexivity and transitivity hold in each part. Antisymmetry needs only the part from $r$. The lemmas `refl_of`, `trans_of` and `antisymm_of` of Mathlib [@mathlib2026] give these properties for a named relation.

```lean
import Mathlib

example {α : Type*} (r s : α → α → Prop) [IsLinearOrder α r] [IsLinearOrder α s] :
    IsPartialOrder α (fun a b => r a b ∧ s a b) := by
  refine { refl := ?_, trans := ?_, antisymm := ?_ }
  · intro a
    exact ⟨refl_of r a, refl_of s a⟩
  · rintro a b c ⟨h1, h2⟩ ⟨h3, h4⟩
    exact ⟨trans_of r h1 h3, trans_of s h2 h4⟩
  · rintro a b ⟨h1, -⟩ ⟨h3, -⟩
    exact antisymm_of r h1 h3
```
:::
