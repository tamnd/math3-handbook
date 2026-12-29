---
title: Exercises
---

::: exercise exr:stn-atoms {level=1}
Let $A$ be a Boolean algebra. Show that $p \in A$ is an atom exactly when $\widehat{p}$ has one point. Show that a point $U$ of $S(A)$ is isolated exactly when $U = \mathord{\uparrow} p$ for an atom $p$.
:::

::: exercise exr:stn-finite {level=1}
Let $A$ be a finite Boolean algebra with $n$ atoms. Show that $S(A)$ is a discrete space with $n$ points.
:::

::: exercise exr:stn-empty {level=1}
Show that the Stone space of the one-element algebra is empty and that $\operatorname{Clop} \varnothing$ is the one-element algebra. Check @thm:stn-recover for $X = \varnothing$.
:::

::: exercise exr:stn-cofinite-map {level=1}
Let $h \colon \operatorname{FC}(\mathbb{N}) \to \{0, 1\}$ send the cofinite sets to $1$ and the finite sets to $0$. Show that $h$ is a homomorphism. Find $h^*$, the filter $h^{-1}(1)$ and its closed set in $S(\operatorname{FC}(\mathbb{N}))$. Check part (4) of @thm:stn-maps for $h$.
:::

::: exercise exr:stn-metrizable {level=2}
Let $X$ be a Boolean space with $\operatorname{Clop} X$ countable. Show that $X$ is metrizable. Show the converse too.
:::

::: exercise exr:stn-cylinders {level=2}
Show that each clopen subset of $2^{\mathbb{N}}$ is the union of a set of cylinders $[t]$, where all words $t$ have the same length. Let $h \colon 2^{\mathbb{N}} \to C$ be the homeomorphism of @thm:tych-cantor-cube. Show that $h([t])$ is a piece of level $n$ of @ex:stn-cantor-clopen for each word $t$ of length $n$.
:::

::: exercise exr:stn-subalgebras {level=2}
Let $D$ be a subalgebra of a Boolean algebra $A$, and let $U \sim V$ mean $U \cap D = V \cap D$ for $U, V \in S(A)$.

1. Show that $\sim$ is a closed subset of $S(A) \times S(A)$, and that the quotient space $S(A) / {\sim}$ is homeomorphic to $S(D)$.
2. Let $X$ be a Boolean space and $E$ an equivalence relation on $X$ such that $X / E$ is a Boolean space. Show that the clopen sets that are unions of classes of $E$ form a subalgebra, and that this subalgebra gives $E$ back by part 1.
3. Find the relation $\sim$ for $\operatorname{FC}(\mathbb{N}) \subseteq \mathcal{P}(\mathbb{N})$.
:::

::: exercise exr:stn-generated {level=2}
Let elements $g_1, \dots, g_n$ generate a Boolean algebra $B$. For $\epsilon \in \{0, 1\}^n$ let $m_\epsilon = g_1^{\epsilon_1} \wedge \dots \wedge g_n^{\epsilon_n}$, where $g^1 = g$ and $g^0 = g'$. Show that the nonzero elements $m_\epsilon$ are the atoms of $B$, and that $B$ has at most $2^{2^n}$ elements. Show that equality holds exactly when $B$ is free on $g_1, \dots, g_n$.
:::

::: exercise exr:stn-intervals {level=2}
Let $Q = \mathbb{Q} \cap [0, 1)$. Show that the finite unions of sets $Q \cap [a, b)$ with $a, b \in \mathbb{Q}$ form a countable atomless subalgebra of $\mathcal{P}(Q)$. What is its Stone space?
:::

::: exercise exr:stn-compute {level=2 compute=true}
For each Boolean algebra $\mathcal{P}(\{1, \dots, n\})$ with $n = 1, 2, 3, 4$, list all ultrafilters by a search through all subsets of the algebra. Check that there are $n$ of them and that each is principal. Use the package `examples/A14/stone`.
:::

::: exercise exr:stn-nonprincipal {level=2}
Show that an infinite Boolean algebra has an ultrafilter that is not principal.
:::

::: exercise exr:stn-ro-reals {level=3}
Show that $\operatorname{RO}(\mathbb{R})$ is a complete atomless Boolean algebra with the cardinality of $\mathbb{R}$. Deduce that it is not isomorphic to a power set, and that its Stone space is extremally disconnected and has no isolated points.
:::

::: exercise exr:stn-ed-zero-dim {level=3}
1. Show that an extremally disconnected compact Hausdorff space $X$ is zero-dimensional, and deduce that $\operatorname{Clop} X$ is complete.
2. Deduce that the complete Boolean algebras are, up to isomorphism, the algebras $\operatorname{Clop} X$ of the extremally disconnected compact Hausdorff spaces.
3. In $\beta \mathbb{N} = S(\mathcal{P}(\mathbb{N}))$, let $O$ be open and $a = \{n : \mathord{\uparrow} \{n\} \in O\}$. Show that the closure of $O$ is $\widehat{a}$.
:::

::: exercise exr:stn-completion {level=3}
Let $A$ be a Boolean algebra. Show that $a \mapsto \widehat{a}$ is an injective homomorphism of $A$ into $\operatorname{RO}(S(A))$, and that each nonzero element of $\operatorname{RO}(S(A))$ contains a nonzero $\widehat{a}$. Show that the map is onto when $A$ is complete.
:::

::: exercise exr:stn-chains {level=4 source=burrissankappanavar1981}
Let $C$ be a chain with at least two elements and with the order topology (@def:tsp-order-topology). Show that $C$ is a Boolean space exactly when $C$ is an algebraic lattice (@def:ltc-compact). Write $p \prec q$ when $p < q$ and no element lies strictly between $p$ and $q$.

1. Show that $C$ is a Hausdorff space, and that it is compact exactly when it is a complete lattice.
2. Let $C$ be complete. Show that $k \in C$ is a compact element exactly when $k = 0$ or $p \prec k$ for some $p$.
3. Let $C$ be complete. Show that $C$ is algebraic exactly when for all $a < b$ there are $p \prec q$ with $a \le p < q \le b$. Show that this holds exactly when $C$ is zero-dimensional.
:::

::: exercise exr:stn-lean {level=2 lean=true}
In Lean, the subsets of a type form the Boolean algebra `Set α`. Show that its atoms are the singletons.

```lean
example {α : Type*} (s : Set α) : IsAtom s ↔ ∃ x, s = {x} := by
  sorry
```
:::

## Talk about it

- The proof of compactness in @thm:stn-stone-space uses the ultrafilter lemma, which rests on Zorn's lemma. For which algebras of this chapter can you list all ultrafilters without it?
- The dual map of @ex:stn-inclusion-dual crushes all of $\beta \mathbb{N} \setminus \mathbb{N}$ to one point. Discuss which subalgebras of $\mathcal{P}(\mathbb{N})$ would keep more of it.
- *Teach it.* Explain at a blackboard why each clopen subset of the Cantor set is a finite union of pieces. Then explain why the Cantor set is the space of each countable atomless Boolean algebra with $0 \ne 1$.
- Project: Extend the package to list the subalgebras of $\mathcal{P}(\{1, \dots, n\})$ for $n \le 5$. Check that their number is the number of partitions of an $n$-element set, as @exr:stn-subalgebras predicts.
