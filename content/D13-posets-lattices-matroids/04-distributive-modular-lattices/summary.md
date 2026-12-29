---
title: Summary
---

- A lattice is a poset in which each two elements have a join $x \vee y$ and a meet $x \wedge y$. The two operations obey four laws, and conversely a set with two operations that obey these laws is a lattice (@prop:dml-laws). A sublattice is a subset closed under both operations, and a lattice homomorphism keeps both operations.
- The closed sets of a closure system form a lattice, with the intersection as the meet and the closure of the union as the join (@prop:dml-closure-operator). Each finite lattice arises in this way, from the down-sets $\mathord{\downarrow} x$ (@prop:dml-representation).
- A lattice is modular if $x \vee (y \wedge z) = (x \vee y) \wedge z$ whenever $x \le z$. The subspaces of a vector space and the normal subgroups of a group form modular lattices (@prop:dml-subspaces). A lattice is modular if and only if it has no sublattice isomorphic to the pentagon $N_5$ (@thm:dml-pentagon). In a modular lattice the intervals $[a \wedge b, a]$ and $[b, a \vee b]$ are isomorphic (@thm:dml-transposition).
- A lattice is distributive if $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$ for all $x, y, z$, and then the dual law holds too (@prop:dml-two-laws). A lattice is distributive if and only if it has no sublattice isomorphic to $N_5$ or to the diamond $M_3$ (@thm:dml-diamond). In a distributive lattice, $x \wedge a = x \wedge b$ and $x \vee a = x \vee b$ give $a = b$ (@cor:dml-cancellation).
- A lattice is semimodular if $x \wedge y \lessdot x$ implies $y \lessdot x \vee y$. A finite lattice is semimodular if and only if it is graded and $\rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y)$ (@thm:dml-semimodular). It is modular if and only if this holds with equality (@cor:dml-both-sides). The partition lattice $\Pi_n$ is semimodular, and it is not modular for $n \ge 4$ (@prop:dml-partitions).
- In a finite modular lattice, all irredundant decompositions of an element into join-irreducible elements have the same number of terms (@thm:dml-kurosh-ore). In a distributive lattice the decomposition is unique.
- A finite modular lattice is complemented if and only if it is atomistic, and then it is relatively complemented (@prop:dml-atomistic). A finite distributive lattice that is complemented is a Boolean lattice $B_n$ (@cor:dml-boolean).
- Three elements of a distributive lattice generate a sublattice with at most 18 elements, each a join of meets, and the bound 18 is reached (@prop:dml-free-distributive).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M_3$ | the diamond, the lattice with $\hat{0}$, $\hat{1}$ and three incomparable elements between them | @sec:dml-opening |
| $N_5$ | the pentagon, the lattice with the elements $\hat{0} < a < c < \hat{1}$ and $\hat{0} < b < \hat{1}$, with $b$ incomparable to $a$ and $c$ | @sec:dml-operations |
| $\mathord{\downarrow} x$ | the set of all $y$ with $y \le x$ | @sec:dml-closure |
| $x \lessdot y$ | $y$ covers $x$ | @sec:dml-modular |
| $\overline{X}$ | the closure of a set $X$, the smallest closed set that contains $X$ | @sec:dml-closure |
| $\rho(x)$ | the rank of an element $x$ of a graded lattice, the length of each maximal chain of $[\hat{0}, x]$ | @sec:dml-semimodular |
| $\operatorname{Irr}(L)$ | the set of the join-irreducible elements of a lattice $L$ | @sec:dml-decompositions |
