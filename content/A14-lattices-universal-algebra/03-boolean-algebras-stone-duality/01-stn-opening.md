---
title: An algebra without enough joins
---

F2 proved that a finite Boolean algebra $B$ is isomorphic to the power set of its set of atoms (@thm:bool-finite-representation). The isomorphism sends $b$ to the set of the atoms below $b$. This section gives an infinite Boolean algebra that is no power set, and asks which object it describes.

Let $\operatorname{FC}(\mathbb{N})$ be the set of the subsets $a \subseteq \mathbb{N}$ such that $a$ is finite or $\mathbb{N} \setminus a$ is finite. A union of two such sets is again such a set: if one of them is cofinite, the union is cofinite. The complement of a finite set is cofinite, and conversely. So $\operatorname{FC}(\mathbb{N})$ is closed under union, intersection and complement, and it contains $\varnothing$ and $\mathbb{N}$. Thus it is a Boolean algebra of sets, the *finite-cofinite algebra* of $\mathbb{N}$.

Its atoms are the sets $\{n\}$. Each nonzero element contains an atom, as in a power set. But the algebra is countable, since $\mathbb{N}$ has countably many finite subsets. An infinite power set is uncountable. A finite one has finitely many elements. So $\operatorname{FC}(\mathbb{N})$ is not isomorphic to any power set.

The defect is a missing join. Let $E = \{\{0\}, \{2\}, \{4\}, \dots\}$ be the set of the atoms with an even element. An upper bound of $E$ in $\operatorname{FC}(\mathbb{N})$ contains all even numbers, so it is cofinite. If $u$ is such a bound and $m$ is an odd number in $u$, then $u \setminus \{m\}$ is a smaller bound. So $E$ has no least upper bound. In a power set each family has a join, its union.

Now look at the space $\mathbb{N}^* = \mathbb{N} \cup \{\infty\}$, the [[one-point-compactification|one-point compactification]] of the discrete space $\mathbb{N}$ (@def:tcpt-one-point). A set is open in $\mathbb{N}^*$ when it is a subset of $\mathbb{N}$, or when it contains $\infty$ and misses only finitely many numbers. A finite subset of $\mathbb{N}$ is then open and closed. A cofinite subset of $\mathbb{N}$ together with $\infty$ is also open and closed. @ex:stn-finite-cofinite and @thm:stn-stone-space show that these are all the sets that are open and closed, so they form a copy of $\operatorname{FC}(\mathbb{N})$. The even numbers form an open set whose closure adds the point $\infty$, and this is the space's form of the missing join.

So a Boolean algebra that is no power set can still be an algebra of sets that are open and closed in a compact space. This chapter shows that this is always the case, and that the space is unique up to homeomorphism. @fig:stn-dictionary at the end of @sec:stn-maps shows the full dictionary.

::: check chk:stn-opening

1. Is the set of the prime numbers an element of $\operatorname{FC}(\mathbb{N})$?
2. Let $Z$ be the set of all atoms of $\operatorname{FC}(\mathbb{N})$. Does $Z$ have a least upper bound?
:::
