---
title: Two kinds of Peano axioms
---

F1 describes the natural numbers by a start $z$ and a successor function $s$. A Peano system (@def:peano-system) is a set $P$ with $z \in P$ and $s \colon P \to P$ such that $s$ is injective, $z$ is not a value of $s$, and the induction axiom holds:

$$ \text{for each } S \subseteq P \text{: if } z \in S \text{ and } s(n) \in S \text{ for each } n \in S \text{, then } S = P . $$

Any two Peano systems are isomorphic (@exr:nq-peano-unique). The isomorphism is built by recursion (@thm:recursion-theorem), and the induction axiom shows that it is onto. So these axioms leave no freedom: each structure that satisfies them is a copy of $(\mathbb{N}, 0, n \mapsto n + 1)$.

## Induction for definable sets

The induction axiom says "for each subset $S$ of $P$". A first-order sentence about a structure has variables for the elements, and no variables for the subsets. So a first-order language cannot state this axiom. The nearest it can come is one sentence for each formula. Let $\varphi(x)$ be a formula. The sentence

$$ \bigl( \varphi(0) \wedge \forall x \, (\varphi(x) \to \varphi(S(x))) \bigr) \to \forall x \, \varphi(x) $$

says that induction holds for the set that $\varphi$ defines. With all formulas together we get induction for each definable set. In @sec:pa-axioms the formulas may also have parameters.

This is much less than induction for all subsets. Let $\mathfrak{M}$ be an infinite structure for a countable language. There are countably many formulas, and each formula with each choice of parameters defines one set. When the universe is countable, so is the set of the parameter tuples, and only countably many subsets of $M$ are definable. But $\mathcal{P}(M)$ is uncountable (@cor:card-power-nat-uncountable). So the first-order axioms state induction for a countable part of the uncountably many subsets.

## A structure that tells them apart

Chapter 8 gave a model $\mathfrak{M}$ of $\operatorname{Th}(\mathfrak{N})$ with an element $c$ above all numerals (@prop:lsk-nonstandard-n). Each sentence of the form above is true in $\mathfrak{N}$, because $\mathbb{N}$ satisfies induction for all subsets. So each of them is true in $\mathfrak{M}$ as well.

Now let $S$ be the set of the values $\bar{n}^{\mathfrak{M}}$ of the numerals in $\mathfrak{M}$. It contains $0^{\mathfrak{M}}$, and with $\bar{n}^{\mathfrak{M}}$ it contains $S^{\mathfrak{M}}(\bar{n}^{\mathfrak{M}}) = \overline{n + 1}^{\mathfrak{M}}$. But $c \notin S$, so $S \neq M$. The induction axiom of F1 fails for $S$. So $(M, 0^{\mathfrak{M}}, S^{\mathfrak{M}})$ is not a Peano system, although each first-order induction sentence holds in it. Hence no formula defines $S$ in $\mathfrak{M}$. @fig:pa-two-peanos shows the two situations, and @sec:pa-overspill proves the same fact for each nonstandard model of Peano arithmetic.

::: figure fig:pa-two-peanos {fig=f2-pa-two-peanos width=0.95}
Left: in a Peano system, each set that contains the start and is closed under the successor is the whole set. Right: in a nonstandard model $\mathfrak{M}$, the set $S$ of the values of the numerals contains $0$ and is closed under $S$, but it misses $c$ and the elements near it. First-order induction does not apply to $S$, because no formula defines it.
:::

The two kinds of axioms serve different purposes. The axioms of F1 describe $\mathbb{N}$ exactly, but their language has variables for sets, and there is no complete proof system for that language. The first-order axioms have the proof system of Chapter 6, which is complete by Chapter 7. But by compactness they have models that are not isomorphic to $\mathbb{N}$. This chapter studies the first-order axioms and their models.

::: check chk:pa-two-kinds
1. Let $\mathfrak{A} = (\mathbb{N} \cup \{\infty\}, 0, s)$ with $s(n) = n + 1$ and $s(\infty) = \infty$. Which axioms of @def:peano-system fail?
2. Let $\varphi(x)$ be $x = 0 \vee \exists y \, (x = S(y))$. Write the induction sentence for $\varphi$, and check that it is true in $\mathfrak{N}$.
3. Why does the argument above show that the set of values of the numerals is not definable in $\mathfrak{M}$, even with parameters?
:::
