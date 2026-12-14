---
title: Summary
---

- A set is a collection of objects, its elements; $x \in A$ says that $x$ is an element of $A$ (@def:set). We give a set by a list of its elements or by a property, as $\{x \in A \mid P(x)\}$. The empty set $\varnothing$ has no elements.
- $A \subseteq B$ when each element of $A$ is in $B$ (@def:subset). To prove it, take an arbitrary $x \in A$ and show $x \in B$. One element of $A$ outside $B$ disproves it. The empty set is a subset of every set.
- Two sets are equal when they have the same elements. So $A = B$ exactly when $A \subseteq B$ and $B \subseteq A$ (@prop:extensionality), and order and repetition do not change a set.
- The union $A \cup B$, the intersection $A \cap B$ and the difference $A \setminus B$ match "or", "and" and "and not". The complement $A^{c}$ is $U \setminus A$ for a universal set $U$. Venn diagrams draw them as regions.
- The laws of sets come from the laws of logic: commutative, associative and distributive laws (@prop:distributive-sets) and De Morgan's laws (@thm:de-morgan-sets). We prove them by element chasing or by a chain of biconditionals. A counterexample disproves a false law.
- The union of a family $(A_i)_{i \in I}$ holds the elements of some $A_i$, and its intersection those of all $A_i$. For intervals, $\bigcup_{n \geq 2} (\tfrac1n, 1] = (0, 1]$ and $\bigcap_{n \geq 1} (0, \tfrac1n) = \varnothing$.
- The power set $\mathcal{P}(A)$ is the set of the subsets of $A$; a set with $n$ elements has $2^n$ subsets. The Cartesian product $A \times B$ is the set of the ordered pairs $(a, b)$, and $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$.
- Not every property gives a set: no set holds exactly the sets $x$ with $x \notin x$ (@thm:russell). We form $\{x \in A \mid P(x)\}$ only inside a set $A$ that we have, as in Zermelo's axioms, or we give each object a type, as Lean does.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\in$ | is an element of, as in $x \in A$ | @sec:sets-and-elements |
| $\notin$ | is not an element of, as in $x \notin A$ | @sec:sets-and-elements |
| $\{x \in A \mid P(x)\}$ | the set of the elements $x$ of $A$ with the property $P$ | @sec:sets-and-elements |
| $\varnothing$ | the empty set, the set with no elements | @sec:sets-and-elements |
| $\lvert A \rvert$ | the number of elements of a finite set $A$ | @sec:sets-and-elements |
| $\subseteq$ | is a subset of, as in $A \subseteq B$ when each element of $A$ is in $B$ | @sec:subsets-and-equality |
| $\subsetneq$ | is a proper subset of, as in $A \subsetneq B$ | @sec:subsets-and-equality |
| $A \cup B$ | the union of $A$ and $B$ | @sec:set-operations |
| $A \cap B$ | the intersection of $A$ and $B$ | @sec:set-operations |
| $A \setminus B$ | the difference of $A$ and $B$, the elements of $A$ not in $B$ | @sec:set-operations |
| $A^{c}$ | the complement of $A$ in the universal set | @sec:set-operations |
| $\bigcup_{i} A_i$ | the union of an indexed family of sets | @sec:indexed-families |
| $\bigcap_{i} A_i$ | the intersection of an indexed family of sets | @sec:indexed-families |
| $\mathcal{P}(A)$ | the power set of $A$, the set of its subsets | @sec:power-sets-and-products |
| $A \times B$ | the Cartesian product of $A$ and $B$, the set of the ordered pairs | @sec:power-sets-and-products |
