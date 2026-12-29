---
title: Posets of dimension two
---

The posets of dimension at most $2$ have two descriptions without linear extensions. The first uses a second order on the same set. The second uses points in the plane, as in the point posets of @sec:dlw-sequences.

Let $P$ be a finite poset. A *conjugate* of $P$ is a partial order $Q$ on the same set in which two different elements are comparable exactly when they are incomparable in $P$. For example, a chain is a conjugate of an antichain, and an antichain is a conjugate of a chain.

::: theorem thm:odm-two (Dimension two and conjugates) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
A finite poset $P$ has $\dim P \le 2$ if and only if $P$ has a conjugate.
:::

The plan of the proof is as follows. From a realizer $L_1, L_2$ we get a conjugate: the pairs that the two lists put in different orders, ordered by $L_1$. From a conjugate $Q$ we get two linear extensions: $P$ together with $Q$, and $P$ together with the reverse of $Q$.

::: proof
*A realizer gives a conjugate.* If $P$ is empty or a chain, the antichain on the same set is a conjugate. Otherwise let $L_1, L_2$ be a realizer of $P$. Define $x <_Q y$ when $x <_{L_1} y$ and $y <_{L_2} x$. This relation is irreflexive, and it is transitive, since each of its two conditions is transitive. So it is a strict order. Let $x \ne y$. By the definition of a realizer, $x$ and $y$ are comparable in $P$ exactly when $L_1$ and $L_2$ put them in the same order. This holds exactly when they are incomparable in $Q$. So $Q$ is a conjugate.

*A conjugate gives a realizer.* Let $Q$ be a conjugate of $P$. Define $x <_1 y$ when $x < y$ in $P$ or $x <_Q y$. We show that $<_1$ is a strict linear order.

- It is irreflexive, and any two different elements are related, since they are comparable in $P$ or in $Q$.
- It is asymmetric. If $x <_1 y$ and $y <_1 x$, then both relations come from $P$, or both come from $Q$, or $x$ and $y$ are comparable in both $P$ and $Q$. Each case is impossible.
- It is transitive. Let $x <_1 y <_1 z$. If both relations come from $P$, or both from $Q$, then $x <_1 z$. Suppose that $x < y$ in $P$ and $y <_Q z$. Then $x \ne z$, since $x$ and $y$ are not comparable in both orders. If $z < x$ in $P$, then $z < y$ in $P$, which is impossible, since $y$ and $z$ are comparable in $Q$. If $z <_Q x$, then $y <_Q x$, which is impossible, since $x$ and $y$ are comparable in $P$. So $x$ and $z$ are related in $P$ or in $Q$ with $x$ first, and $x <_1 z$. The case $x <_Q y$ and $y < z$ in $P$ is the same with the roles of $P$ and $Q$ exchanged.

So $<_1$ gives a linear extension $L_1$ of $P$. The reverse order $Q^{*}$, with $x <_{Q^*} y$ when $y <_Q x$, is also a conjugate of $P$. So the same argument gives a linear extension $L_2$ from $P$ and $Q^{*}$. If $x$ comes before $y$ in both lists and $x \parallel y$ in $P$, then $x <_Q y$ and $y <_Q x$, which is impossible. So the pairs in the same order in both lists are the relations of $P$, and $L_1, L_2$ is a realizer.
:::

In graph language, $Q$ is a conjugate of $P$ exactly when the comparability graph $G(Q)$ (@def:dlw-comparability-graph) is the complement of $G(P)$. So $\dim P \le 2$ if and only if the complement of $G(P)$ is a comparability graph. Trotter and Moore [@trottermoore1977] give this theorem as a known result of Dushnik and Miller [@dushnikmiller1941].

Now the points. Let $L_1, L_2$ be a realizer of $P$, with $n$ elements. Put each element $x$ at the point $(r_1(x), r_2(x))$, where $r_i(x)$ is the place of $x$ in $L_i$. Then $x < y$ in $P$ exactly when the point of $y$ lies to the right of the point of $x$ and above it. Let $\pi(i)$ be the place in $L_2$ of the element at place $i$ of $L_1$. Then $P$ is isomorphic to the point poset of the sequence $\pi(1), \dots, \pi(n)$. Conversely, the point poset of a sequence $a_1, \dots, a_n$ of different numbers has the realizer $1, 2, \dots, n$ and the list of the indices in the order of increasing $a_i$. So the posets of dimension at most $2$ are exactly the point posets of permutations.

::: example ex:odm-permutation (The divisors of $12$ as points)
The divisors of $12$ have the realizer
$$ L_1 = 1 \, 3 \, 2 \, 6 \, 4 \, 12, \qquad L_2 = 1 \, 2 \, 4 \, 3 \, 6 \, 12 $$
from @ex:odm-twelve. The points are $1 \mapsto (1, 1)$, $3 \mapsto (2, 4)$, $2 \mapsto (3, 2)$, $6 \mapsto (4, 5)$, $4 \mapsto (5, 3)$ and $12 \mapsto (6, 6)$, so $\pi = 1, 4, 2, 5, 3, 6$. The incomparable pairs are $\{2, 3\}$, $\{3, 4\}$ and $\{4, 6\}$. The conjugate from the proof has $3 <_Q 2$, $3 <_Q 4$ and $6 <_Q 4$, since $L_1$ puts $3$ before $2$ and $4$, and $6$ before $4$, and $L_2$ reverses these pairs. @fig:odm-permutation shows the points.
:::

::: figure fig:odm-permutation {fig=d13-odm-permutation width=0.5}
The divisors of $12$ at the points $(r_1(x), r_2(x))$ for the realizer of @ex:odm-permutation. The lines are the covering relations. Each line goes up and to the right, and two divisors are comparable exactly when one point lies above and to the right of the other.
:::

::: check chk:odm-two

1. Give a conjugate of the antichain $\{a, b, c\}$.
2. Let $P = 2 + 1$ with the realizer $L_1 = a \, b \, c$ and $L_2 = c \, a \, b$. Find the sequence $\pi$.
3. Why does the standard example $S_3$ have no conjugate?
:::
