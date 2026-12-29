---
title: Exercises
---

::: exercise exr:brk-chain-antichain {level=1}
1. Let $P$ be a chain with $n$ elements. Show that $J(P)$ is a chain with $n + 1$ elements.
2. Let $P$ be an antichain with $n$ elements. Show that $J(P)$ is the Boolean lattice $B_n$.
3. Let $L$ be a finite distributive lattice. Use @thm:brk-birkhoff to show that $L$ is a chain exactly when $\operatorname{Irr}(L)$ is a chain, and that $L$ is isomorphic to some $B_n$ exactly when $\operatorname{Irr}(L)$ is an antichain.
:::

::: exercise exr:brk-72 {level=1}
Find the join-irreducible elements of the divisor lattice $D_{72}$ and draw the poset that they form. Count its down-sets, and compare the count with the number of divisors of $72$. Which down-set is $\varphi(12)$?
:::

::: exercise exr:brk-dual {level=1}
The dual $P^*$ of a poset $P$ has the same elements, with $x \le y$ in $P^*$ exactly when $y \le x$ in $P$. Show that $D \mapsto P \setminus D$ is an isomorphism from $J(P^*)$ to the dual $J(P)^*$ of the lattice $J(P)$. Deduce that the dual of a finite distributive lattice $L$ is isomorphic to $J(\operatorname{Irr}(L)^*)$.
:::

::: exercise exr:brk-sum {level=1}
Let $P$ and $Q$ be finite posets on disjoint sets. Their disjoint union $P + Q$ has the elements of both, and $x \le y$ in $P + Q$ when $x \le y$ in $P$ or in $Q$. Show that $D \mapsto (D \cap P, D \cap Q)$ is an isomorphism from $J(P + Q)$ to the product $J(P) \times J(Q)$. Deduce again that $D_n$ is isomorphic to a product of chains, one for each prime that divides $n$.
:::

::: exercise exr:brk-new-top {level=1}
Let $L$ be the product of a chain with $2$ elements and a chain with $3$ elements, with one new element added above all others. Find $\operatorname{Irr}(L)$ and the poset $P$ with $L \cong J(P)$. Check that $J(P)$ has $7$ elements, and conclude that $L$ is distributive.
:::

::: exercise exr:brk-zeta-boolean {level=1}
Show that $Z(B_n, m) = m^n$ for $n \ge 0$ in two ways: with @prop:brk-zeta-order and the order polynomial of an antichain, and directly by a bijection between the multichains $X_1 \subseteq \dots \subseteq X_{m-1}$ in $B_n$ and the maps from $\{1, \dots, n\}$ to $[m]$. Deduce $\mu(\varnothing, \{1, \dots, n\}) = (-1)^n$ in $B_n$.
:::

::: exercise exr:brk-count {level=2}
By @thm:brk-birkhoff, the distributive lattices with $n$ elements, up to isomorphism, correspond to the finite posets $P$ with $\lvert J(P) \rvert = n$, up to isomorphism.

1. Show that $\lvert J(P) \rvert \ge \lvert P \rvert + 1$, so that only posets with at most $n - 1$ elements occur.
2. Find all posets with $\lvert J(P) \rvert = n$ for $n \le 6$, and show that the numbers of distributive lattices with $1, 2, \dots, 6$ elements are $1, 1, 1, 2, 3, 5$.
3. Draw the five distributive lattices with $6$ elements.
:::

::: exercise exr:brk-meet-irreducible {level=2}
An element of a lattice is *meet-irreducible* when it is covered by exactly one element. Let $P$ be a finite poset, and for $x \in P$ let ${\uparrow} x$ be the set of the elements $y \ge x$.

1. Show that the meet-irreducible elements of $J(P)$ are the sets $P \setminus {\uparrow} x$ for $x \in P$. Use @eq:brk-cover.
2. Show that $x \mapsto P \setminus {\uparrow} x$ is an isomorphism from $P$ to the poset of the meet-irreducible elements.
3. Deduce that in each finite distributive lattice, the join-irreducible elements and the meet-irreducible elements form isomorphic posets, and that there are as many of each.
:::

::: exercise exr:brk-zeta-chains {level=2}
Let $P$ be a finite poset with $n \ge 1$ elements.

1. Let $b_k$ be the number of chains of length $k$ from $\varnothing$ to $P$ in $J(P)$. Use @exr:lnx-strict-chains to show that $b_k = c_k$, the number of order-preserving maps from $P$ onto $[k]$.
2. Deduce @thm:lnx-order-polynomial from @prop:brk-zeta-values and @prop:brk-zeta-order.
3. Let $Z$ be the zigzag of @ex:brk-zigzag. Compute $b_1, \dots, b_4$ for $J(Z)$, and the values $\Omega(Z, m)$ for $m = 0, \dots, 6$. Then compute $\Omega(Z, -1)$ and $\Omega(Z, -2)$. Check that $\Omega(Z, -1)$ is the Möbius function $\mu(\varnothing, Z)$ of $J(Z)$, and that $\Omega(Z, -2)$ is the number of maps $f \colon Z \to [2]$ with $f(x) < f(y)$ whenever $x < y$.
:::

::: exercise exr:brk-dedekind-compute {level=2 compute=true}
1. Use `Boolean` and `CountDownSets` of `examples/D13/downsets` to compute $D(n)$ for $n = 0, \dots, 5$.
2. Find $D(3) = 20$ by hand. Count the antichains of $B_3$ by their number of elements, and use the bijection of @sec:brk-dedekind between antichains and down-sets.
3. How long does the program take for $n = 5$? Estimate how the time grows with $D(n)$, and explain why the method of the program cannot reach $D(9)$.
:::

::: exercise exr:brk-plane {level=2}
The set $\mathbb{Z}^2$ is a lattice with the order $(a, b) \le (c, d)$ when $a \le c$ and $b \le d$. Its join and meet take the larger and the smaller value in each coordinate.

1. Let $L$ be a finite nonempty sublattice of $\mathbb{Z}^2$. Show that $L$ is distributive and that $w(\operatorname{Irr}(L)) \le 2$. Use @thm:brk-dimension.
2. Show that $B_3$ is not isomorphic to a sublattice of $\mathbb{Z}^2$.
3. Conversely, let $L$ be a finite distributive lattice with $w(\operatorname{Irr}(L)) \le 2$. Show that $L$ is isomorphic to a sublattice of $\mathbb{Z}^2$.
:::

::: exercise exr:brk-interval {level=2}
Let $P$ be a finite poset, and let $D \subseteq E$ be down-sets of $P$.

1. Show that $F \mapsto F \setminus D$ is an isomorphism from the interval $[D, E]$ of $J(P)$ to $J(E \setminus D)$, where $E \setminus D$ has the order of $P$.
2. Deduce that each interval $[x, y]$ of a finite distributive lattice $L$ is a distributive lattice. Show that its length is the number of join-irreducible elements that are $\le y$ and not $\le x$.
3. Show that $[D, E]$ is isomorphic to a Boolean lattice exactly when $E \setminus D$ is an antichain.
4. Show that the Hasse diagram of $J(P)$ has $\sum_{D} \lvert \operatorname{Min}(P \setminus D) \rvert$ edges, with the sum over all down-sets $D$. Check this for $P = 2 + 1$ with @fig:brk-down-sets.
:::

::: exercise exr:brk-lean {level=2 lean=true}
In Lean, show that the chain $0 < 1$ on `Fin 2` has exactly three down-sets. A down-set is written as a finite set `s` such that `y ∈ s` and `x ≤ y` imply `x ∈ s`.

```lean
import Mathlib

example : (Finset.univ.filter (fun s : Finset (Fin 2) =>
    ∀ x y : Fin 2, x ≤ y → y ∈ s → x ∈ s)).card = 3 := by
  sorry
```
:::

::: exercise exr:brk-preorders {level=3}
A *preorder* on a set $X$ is a relation $\preccurlyeq$ that is reflexive and transitive; it need not be antisymmetric. Let $n \ge 0$, and let $\mathcal{F}$ be a family of subsets of $\{1, \dots, n\}$ that contains $\varnothing$ and $\{1, \dots, n\}$ and is closed under union and intersection.

1. Define $i \preccurlyeq j$ when each member of $\mathcal{F}$ that contains $j$ also contains $i$. Show that this is a preorder.
2. Show that $\mathcal{F}$ is the family of the sets $S$ such that $j \in S$ and $i \preccurlyeq j$ imply $i \in S$. For a set $S$ with this property, write $S$ as a union of intersections of members of $\mathcal{F}$.
3. Show that the map from preorders to families is a bijection between the preorders on $\{1, \dots, n\}$ and these families. The program `examples/D13/downsets` finds $1, 1, 4, 29, 355$ of each for $n = 0, \dots, 4$. Check the values for $n \le 2$ by hand.
4. Explain how part 2 contains @thm:brk-birkhoff for lattices of sets, and what the classes of elements $i$, $j$ with $i \preccurlyeq j$ and $j \preccurlyeq i$ mean.
:::

::: exercise exr:brk-box {level=3}
Let $a, b \ge 1$, and let $L(a, b)$ be the lattice of the partitions in the box $a \times b$ of @sec:brk-three.

1. Show that $\lambda \mapsto (b - \lambda_a, b - \lambda_{a-1}, \dots, b - \lambda_1)$ is an isomorphism from $L(a, b)$ to its dual. Draw the map on the diagrams.
2. Show that $L(a, b) \cong L(b, a)$. The *conjugate* of $\lambda$ has the diagram of $\lambda$ reflected in the line $i = j$.
3. Use @exr:brk-meet-irreducible to find the meet-irreducible elements of $L(a, b)$, and draw them for $L(2, 3)$.
4. Show that $L(2, b)$ has $C_b = \frac{1}{b + 1} \binom{2b}{b}$ maximal chains. Use @prop:lnx-catalan.
:::

::: exercise exr:brk-antichains {level=3}
This exercise shows that each finite distributive lattice is a lattice of maximum antichains. Let $P$ be a finite poset with $n$ elements. Let $Q$ be the poset on the $2n$ elements $x^-$ and $x^+$ for $x \in P$, whose only relations are $u^- < v^+$ for $u \le v$ in $P$.

1. Show that $Q$ is a poset and that $w(Q) = n$.
2. Show that each antichain of $Q$ with $n$ elements contains exactly one of $x^-$ and $x^+$ for each $x \in P$. For a set $S \subseteq P$, let $A_S$ hold $x^+$ for $x \in S$ and $x^-$ for $x \notin S$. Show that $A_S$ is an antichain exactly when $S$ is a down-set of $P$.
3. Show that $A_S \preceq A_T$ exactly when $S \subseteq T$. Deduce $\mathfrak{A}(Q) \cong J(P)$.
4. Conclude with @thm:brk-birkhoff that each finite distributive lattice is isomorphic to $\mathfrak{A}(Q)$ for some finite poset $Q$. What is $Q$ when the lattice has one element?
:::

::: exercise exr:brk-blair {level=4 source=blair1984}
This exercise shows that each finite distributive lattice is the lattice of the stable matchings of some problem. The title of a paper of C. Blair from 1984 states this result [@blair1984]. The construction below is ours, and the program `examples/D13/downsets` checks it for all posets with at most $5$ elements.

Let $P$ be a finite poset with $k \ge 1$ elements. For each $x \in P$ take two proposers $a_x$, $b_x$ and two receivers $c_x$, $d_x$. The lists, best first, are these. "The rest" means all other people of the other side. Where a line names several people at once, take them in any fixed order:

- $a_x$: $c_x$, then the $c_y$ with $y < x$, then $d_x$, then the rest;
- $b_x$: $d_x$, $c_x$, then the rest;
- $c_x$: $b_x$, then the $a_z$ with $z > x$, then $a_x$, then the rest;
- $d_x$: $a_x$, $b_x$, then the rest.

1. Show that $M_P = \{a_x c_x, b_x d_x : x \in P\}$ and $M_R = \{a_x d_x, b_x c_x : x \in P\}$ are stable. Show that $M_P$ is the greatest and $M_R$ the least stable matching in the order of the proposers.
2. Let $M$ be stable. Use part 1 and the remark after @prop:brk-stable to show that $M(b_x) \in \{c_x, d_x\}$, $M(d_x) \in \{a_x, b_x\}$, and that $M(a_x)$ is $c_x$, $d_x$ or some $c_y$ with $y < x$.
3. Show that $M$ matches $\{a_x, b_x\}$ with $\{c_x, d_x\}$ for each $x$. (Hint: if $M(a_x) = c_y$ with $y < x$, show that $M(a_y) = c_{y'}$ for some $y' < y$, and repeat.)
4. Say that $x$ is in state $1$ in $M$ when $M(a_x) = d_x$ and $M(b_x) = c_x$. Let $S$ be the set of the $x$ in state $1$. Find all blocking pairs of a matching of the form in part 3. Show that $M$ is stable exactly when $S$ is a down-set of $P$.
5. Show that $M \le M'$ in the order of the proposers exactly when $S' \subseteq S$. Deduce that the stable matchings form a lattice isomorphic to $J(P)^*$.
6. Use @exr:brk-dual and @thm:brk-birkhoff to show that each finite distributive lattice $L$ is the lattice of the stable matchings of a problem. How many proposers do you need? Treat the case $\lvert L \rvert = 1$ apart.
:::

## Talk about it

- Tell a friend how the divisors of $360$ become the down-sets of three chains. Which divisor goes with the down-set that holds $2$, $3$ and $5$?
- @thm:brk-birkhoff turns a lattice into a smaller poset. For which questions on a lattice is the poset the better place to work, and for which is the lattice better? Use the dimension, the number of elements and the maximal chains as examples.
- The stable matchings, the maximum antichains and the partitions in a box come from three different subjects. What do they have in common that makes them distributive lattices?
- *Teach it.* Explain the proof of @thm:brk-birkhoff at a blackboard with the lattice of @fig:brk-irreducible. First mark the join-irreducible elements, then write $\varphi(x)$ for each element, and let your listener check that $\varphi$ maps joins to unions.
- Project: Write a program that lists the distributive lattices with at most $12$ elements through the posets of @exr:brk-count. Count them. For at most $7$ elements, compare your counts with the counts of all lattices in @exr:dml-count.
