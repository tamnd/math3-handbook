---
title: Exercises
---

::: exercise exr:odm-two-plus-two {level=1}
Let $2 + 2$ have the elements $a < b$ and $c < d$ and no other relations. Find a realizer with two linear extensions, and show that $\dim (2 + 2) = 2$.
:::

::: exercise exr:odm-thirty {level=1}
Show that the divisors of $30$ under divisibility form a poset isomorphic to $B_3$. Deduce its dimension from @cor:odm-cube.
:::

::: exercise exr:odm-dual {level=1}
Recall from @exr:lnx-dual that the dual $P^*$ of a poset $P$ has the same elements, with $x \le y$ in $P^*$ exactly when $y \le x$ in $P$. Show that $\dim P^* = \dim P$.
:::

::: exercise exr:odm-one-to-six {level=1}
Let $P$ be the numbers $1, \dots, 6$ under divisibility. Show that the lists $1 \, 5 \, 3 \, 2 \, 6 \, 4$ and $1 \, 2 \, 4 \, 3 \, 6 \, 5$ form a realizer, and find $\dim P$.
:::

::: exercise exr:odm-s3-remove {level=1}
Let $x$ be an element of the standard example $S_3$. Find $\dim (S_3 - x)$ with @thm:odm-hiraguchi, without a realizer.
:::

::: exercise exr:odm-disjoint-union {level=2}
Let $P$ and $Q$ be nonempty finite posets, and let $P + Q$ be their disjoint union, as in @def:lnx-ordinal-sum. Show that $\dim (P + Q) = \max(2, \dim P, \dim Q)$.
:::

::: exercise exr:odm-ordinal-sum {level=2}
Let $P$ and $Q$ be nonempty finite posets, and let $P \oplus Q$ be their ordinal sum, as in @def:lnx-ordinal-sum. Show that $\dim (P \oplus Q) = \max(\dim P, \dim Q)$.
:::

::: exercise exr:odm-forest {level=2}
Recall from @sec:lnx-forests that a forest is a finite poset in which each element is covered by at most one element. Show that a forest has dimension at most $2$. For an element $x$, call the set of the elements $y \le x$ the *branch* of $x$. Use two lists in which each element comes directly after the other elements of its branch. Put the branches that have no common element in one order in the first list and in the opposite order in the second list.
:::

::: exercise exr:odm-semiorder {level=2}
A *semiorder* is an interval order with a representation in which each interval has length $1$, so $r(x) = \ell(x) + 1$. Let $3 + 1$ be a chain $a < b < c$ together with an element $d$ that is incomparable to $a$, $b$ and $c$. Show that a semiorder has no subposet isomorphic to $3 + 1$.
:::

::: exercise exr:odm-six-compute {level=2}
Write a program that lists the posets with $6$ elements, up to isomorphism, and computes the dimension of each. Use @thm:odm-two, or a search over pairs of linear extensions, to test $\dim P \le 2$. Show that exactly three of these posets have dimension $3$, and describe them by their covering relations.
:::

::: exercise exr:odm-graph-two-plus-two {level=2}
Draw the comparability graph $G(2 + 2)$ and its complement. Find a poset $Q$ on the same four elements with $G(Q)$ equal to the complement. Then follow the proof of @thm:odm-two to get a realizer of $2 + 2$ from $Q$.
:::

::: exercise exr:odm-sequences {level=2}
Let $L_1, L_2$ be a realizer of $P$. (a) Show that the chains of $P$ are the sets that both lists put in the same order. (b) Show that the antichains of $P$ are the sets that $L_2$ puts in the reversed order of $L_1$. (c) For the divisors of $12$ and the realizer of @ex:odm-permutation, read the height and the width from the two lists, or from the sequence $\pi$.
:::

::: exercise exr:odm-chain-remove {level=3}
Let $C$ be a chain of a finite poset $P$ such that $P \setminus C$ is not empty. Show that $\dim P \le 2 + \dim (P \setminus C)$, where $P \setminus C$ has the order of $P$. Use @lem:odm-chain-up, the same lemma for the dual, and a linear extension of $P$ for each list of a realizer of $P \setminus C$.
:::

::: exercise exr:odm-interval-four {level=3}
Let $I_n$ be the interval order of the intervals $[i, j]$ with integers $1 \le i < j \le n$, where $[i, j] < [k, l]$ when $j < k$. Suppose that $L_1, L_2, L_3$ is a realizer of $I_n$. Follow these steps.

1. For $i < j < k$, the elements $[i, j]$ and $[j, k]$ are incomparable. Let $c(i, j, k)$ be the least index $c$ such that $L_c$ puts $[j, k]$ before $[i, j]$. Show that $c(i, j, k) \ne c(j, k, l)$ for $i < j < k < l$.
2. For $i < j$, let $S(i, j)$ be the set of the values $c(i, j, k)$ with $j < k \le n$. Show that $S(i, j) \ne S(j, k)$ for $i < j < k$.
3. For $i \le n - 2$, let $T(i)$ be the family of the sets $S(i, j)$ with $i < j < n$. Show that $T$ is injective on $1, \dots, n - 2$.
4. Deduce that $n \le 129$, and that $\dim I_{130} \ge 4$.
:::

::: exercise exr:odm-planar-lattice {level=4 source=kellyrival1975}
A finite lattice is a finite poset in which each pair $x, y$ has a least upper bound, written $x \vee y$, and a greatest lower bound. Let $L$ be a finite lattice with a realizer $L_1, L_2$, and let $r_i(x)$ be the place of $x$ in $L_i$. Put each $x$ at the point $p(x) = (r_1(x), r_2(x))$, and draw a straight segment from $p(x)$ to $p(y)$ for each covering pair $x \lessdot y$. Kelly and Rival [@kellyrival1975, Proposition 5.2] state the result to which the four steps lead; the steps are written for this book.

1. Show that each segment goes up and to the right.
2. Show that no point $p(z)$ lies inside a segment from $p(x)$ to $p(y)$ with $z \ne x, y$.
3. Let $x \lessdot y$ and $u \lessdot v$ be two covering pairs with four different elements. Show that their segments do not cross. Suppose that they meet, and show that $x < v$ and $u < y$. Then look at $x \vee u$.
4. The bowtie has $a < c$, $a < d$, $b < c$ and $b < d$ only. Show that it has the realizer $a \, b \, c \, d$ and $b \, a \, d \, c$, and that two of its segments cross. Which step fails?
:::

::: exercise exr:odm-lean-intersection {level=2 lean=true}
In Lean, show that the intersection of two linear orders on a type is a partial order. The relation `fun a b => r a b ∧ s a b` holds when both orders put $a$ below or at $b$. The name `IsLinearOrder α r` means that $r$ is a total order, and `IsPartialOrder α q` means that $q$ is reflexive, transitive and antisymmetric.

```lean
import Mathlib

example {α : Type*} (r s : α → α → Prop) [IsLinearOrder α r] [IsLinearOrder α s] :
    IsPartialOrder α (fun a b => r a b ∧ s a b) := by
  sorry
```
:::

## Talk about it

- In @sec:odm-opening, two rankings describe ten flats. Ask a friend for a poset from daily life, and count how many rankings it needs.
- The standard example has $2n$ elements and dimension $n$, but its height is only $2$. Discuss why a low height does not give a low dimension.
- @thm:odm-two turns a question about lists into a question about graphs. Which question is easier to test by hand, and why?
- *Teach it.* Explain the two lists in the proof of @lem:odm-antichain with @ex:odm-two-outside. Ask your listener why one list of the antichain must be the reverse of the other.
- Project: Compute the dimension of each poset with $7$ elements, up to isomorphism. Find the posets of dimension $3$ that do not contain one with $6$ elements and dimension $3$.
