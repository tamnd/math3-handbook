---
title: Summary
---

- A lattice is modular when $x \le z$ gives $x \vee (y \wedge z) = (x \vee y) \wedge z$, and distributive when $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$. Each distributive lattice is modular, and the distributive law implies its dual (@prop:mdi-distributive-dual).
- Normal subgroups, ideals of a ring and submodules form modular lattices (@prop:mdi-modular-examples). The subgroups of $D_8$ do not form a modular lattice: five of them form a pentagon (@ex:mdi-dihedral).
- A lattice is modular exactly when it has no sublattice isomorphic to $N_5$ (@thm:mdi-dedekind). It is distributive exactly when it has no sublattice isomorphic to $N_5$ or $M_3$ (@thm:mdi-birkhoff-criterion).
- In a modular lattice the intervals $[a \wedge b, b]$ and $[a, a \vee b]$ are isomorphic (@thm:mdi-transposition). In finite length all maximal chains between two elements have the same length, and the height satisfies $h(a) + h(b) = h(a \vee b) + h(a \wedge b)$ (@prop:mdi-jordan-dedekind).
- A lattice is distributive exactly when $x \wedge y = x \wedge z$ and $x \vee y = x \vee z$ give $y = z$; so complements in a bounded distributive lattice are unique (@prop:mdi-cancellation).
- In a distributive lattice, let an ideal and a filter be disjoint. Then a prime ideal contains the ideal and misses the filter (@thm:mdi-prime-ideal). The proof uses Zorn's lemma.
- Prime filters are the same as homomorphisms onto $\mathbf{2}$ (@prop:mdi-two-element), and $a \mapsto \{F : a \in F\}$ embeds each distributive lattice into a power set (@thm:mdi-representation).
- A finite distributive lattice is isomorphic to the lattice of the down-sets of its join-irreducible elements (@prop:mdi-finite-birkhoff).
- The free distributive lattice on $n$ generators is the lattice of the nonconstant monotone Boolean functions of $n$ variables (@prop:mdi-free-distributive). For $n = 1, \dots, 4$ it has $1, 4, 18, 166$ elements. The Dedekind numbers $2, 3, 6, 20, 168$ for $n = 0, \dots, 4$ count the constants too.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N_5$ | the pentagon, a lattice with five elements | @sec:mdi-modular-law |
| $M_3$ | the diamond, a lattice with five elements | @sec:mdi-modular-law |
| $[u, v]$ | the interval of the $x$ with $u \le x \le v$ | @sec:mdi-transposition |
| $h(a)$ | the height of an element $a$ | @sec:mdi-transposition |
| $\chi_F$ | the indicator function of a prime filter $F$, with the value $1$ on $F$ and $0$ off it | @sec:mdi-representation |
| $\operatorname{PF}(L)$ | the set of the prime filters of a lattice $L$ | @sec:mdi-representation |
| $\sigma(a)$ | the set of the prime filters that contain an element $a$ | @sec:mdi-representation |
| $J(L)$ | the set of the join-irreducible elements of a lattice $L$ | @sec:mdi-representation |
| $\mathcal{O}(P)$ | the lattice of the down-sets of a partially ordered set $P$ | @sec:mdi-representation |
| $\operatorname{FD}(n)$ | the free distributive lattice on $n$ generators | @sec:mdi-free-distributive |
| $A_n$ | the lattice of the monotone Boolean functions of $n$ variables that are not constant | @sec:mdi-free-distributive |
| $U(f)$ | the family of the nonempty sets $S$ with $f(1_S) = 1$ | @sec:mdi-free-distributive |
| $d(n)$ | the Dedekind number, the number of monotone Boolean functions of $n$ variables | @sec:mdi-free-distributive |
