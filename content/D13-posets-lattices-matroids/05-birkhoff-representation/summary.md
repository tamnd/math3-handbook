---
title: Summary
---

- The down-sets of a finite poset $P$, ordered by inclusion, form a distributive lattice $J(P)$, with the union as the join and the intersection as the meet (@def:brk-down-sets). It is graded of rank $\lvert P \rvert$, and each cover adds one element (@eq:brk-cover).
- The maximal chains of $J(P)$ are the linear extensions of $P$ (@prop:brk-maximal-chains). The join-irreducible elements of $J(P)$ are the principal down-sets ${\downarrow} x$, and they form a copy of $P$ (@prop:brk-principal).
- Birkhoff's theorem: a finite distributive lattice $L$ is isomorphic to $J(\operatorname{Irr}(L))$ through $\varphi(x) = \{j \in \operatorname{Irr}(L) : j \le x\}$, and the poset with this property is unique up to isomorphism (@thm:brk-birkhoff). The proof uses that a join-irreducible element of a distributive lattice is join-prime.
- So $L$ is graded of rank $\lvert \operatorname{Irr}(L) \rvert$, it has $e(\operatorname{Irr}(L))$ maximal chains, and it is a sublattice of a Boolean lattice (@cor:brk-length).
- An order-preserving map $f : P \to Q$ gives the bounded homomorphism $f^* : J(Q) \to J(P)$, and each bounded homomorphism arises from exactly one such map. The map $f$ is onto exactly when $f^*$ is injective, and an order embedding exactly when $f^*$ is onto (@thm:brk-maps).
- The dimension of $J(P)$ is the width of $P$ for $P \ne \varnothing$ (@thm:brk-dimension). So $\dim L = w(\operatorname{Irr}(L))$ for each finite distributive lattice with at least two elements.
- The zeta polynomial $Z(P, m)$ counts the multichains with $m - 1$ terms (@def:brk-zeta-polynomial). With a least and a greatest element, $Z(P, -1)$ is the Möbius function $\mu(\hat{0}, \hat{1})$ (@prop:brk-zeta-values). The zeta polynomial of $J(P)$ is the order polynomial $\Omega(P, m)$ (@prop:brk-zeta-order).
- The stable matchings of a problem form a distributive lattice in the order of the proposers (@prop:brk-stable). So do the maximum antichains of a finite poset (@prop:brk-maximum) and the partitions in a box (@sec:brk-three).
- The number of down-sets lies between $2^{w(P)}$ and $(h(P) + 1)^{w(P)}$ (@prop:brk-dedekind-bounds). For the Boolean lattice $B_n$ this number is the Dedekind number $D(n)$. Its exact value is known only up to $n = 9$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[m]$ | the chain $1 < 2 < \dots < m$, with $[0] = \varnothing$ | @sec:brk-opening |
| $2 + 1$ | the poset with a chain $a < b$ and a third element $c$ that is incomparable to both | @sec:brk-opening |
| $J(P)$ | the lattice of the down-sets of a finite poset $P$, ordered by inclusion | @sec:brk-down-sets |
| $\operatorname{Irr}(L)$ | the poset of the join-irreducible elements of a lattice $L$ | @sec:brk-down-sets |
| $\varphi(x)$ | the set of the join-irreducible elements below or equal to $x$ | @sec:brk-theorem |
| $f^*$ | the map $D \mapsto f^{-1}(D)$ from $J(Q)$ to $J(P)$ for an order-preserving map $f : P \to Q$ | @sec:brk-maps |
| $g(D)$ | the numbers of elements of a down-set $D$ in the chains of a chain partition | @sec:brk-dimension |
| $Z(P, m)$ | the zeta polynomial: the number of multichains $x_1 \le \dots \le x_{m-1}$ in $P$ | @sec:brk-zeta-polynomial |
| $a_i$ | the number of chains with $i$ elements in a poset | @sec:brk-zeta-polynomial |
| $b_i$ | the number of chains of length $i$ from $\hat{0}$ to $\hat{1}$ | @sec:brk-zeta-polynomial |
| $M(p)$, $M(r)$ | the partner of a proposer $p$ or of a receiver $r$ in a matching $M$ | @sec:brk-three |
| $M \le M'$ | each proposer likes $M'(p)$ at least as much as $M(p)$ | @sec:brk-three |
| $L(a, b)$ | the lattice of the partitions in the box $a \times b$ | @sec:brk-three |
| $D(n)$ | the Dedekind number, the number of down-sets of $B_n$ | @sec:brk-dedekind |
| ${\uparrow} x$ | the set of the elements $y \ge x$ | @exr:brk-meet-irreducible |
| $P^*$ | the dual of a poset $P$, with the order reversed | @exr:brk-dual |
| $P + Q$ | the disjoint union of two posets, with no relations between them | @exr:brk-sum |
| $i \preccurlyeq j$ | a preorder, a reflexive and transitive relation | @exr:brk-preorders |
