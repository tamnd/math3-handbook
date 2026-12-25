---
title: What forcing cannot change
---

Forcing changes the value of $2^{\aleph_0}$. Can it also change the answer to a question about numbers? Can it make a false equation true, or refute the Riemann hypothesis? This section shows that it cannot. It works in ZF, and it says so where it uses choice.

## One quantifier over reals

Let $M$ be a transitive class in which the axioms of ZF without the power set axiom are true, and let $a \in M$ be a real. Then $\omega \in M$. A computation of a program is a finite object, so a person in $M$ gets the same results as we do. Quantifiers over numbers range over the same set $\omega$. So an arithmetical statement about reals of $M$ is true in $M$ if and only if it is true in $\mathbf{V}$. This is absoluteness without any effort (@cor:absm-sigma-one).

A quantifier "there is a real $y$" is different. In $M$ it ranges only over $\mathcal{N} \cap M$, and this set can be countable. Is a witness $y$ perhaps outside of $M$?

::: theorem thm:dsdt-mostowski (Mostowski: one quantifier is absolute)
Let $M$ be a transitive class in which the axioms of ZF without the power set axiom are true, and let $a, x \in M$ be reals. Let $A$ be a $\Sigma^1_1(a)$ or a $\Pi^1_1(a)$ set, given by a program. Then "$x \in A$" is true in $M$ if and only if $x \in A$.
:::

::: proof
Let $T$ be the tree of $A$ (@lem:dsdt-tree-form). A program decides $T_x$ from $x$ and $a$, so $T_x \in M$, and $M$ computes the same tree. By @prop:absm-well-founded the statement "$T_x$ is well-founded" is true in $M$ exactly if it is true in $\mathbf{V}$. A tree on $\omega$ that is not well-founded has a branch: we always take the least possible next number. This is a proof in ZF without the power set axiom, so it holds also in $M$. So $T_x$ has a branch in $M$ exactly if it has one in $\mathbf{V}$.
:::

If there is a witness $y$ somewhere, then there is also one in $M$. It is perhaps another one. A *finite list* of the axioms is enough here, and also in the next theorem. For the list we need only the instances that the two proofs use (@rem:absm-finite-list).

## Two quantifiers

Let $A$ be $\Sigma^1_2(a)$. By the normal form for coanalytic sets there is a tree $T$ on $\omega \times \omega \times \omega$ that is decidable from $a$ with

$$ x \in A \iff \text{there is a } y \in \mathcal{N} \text{ such that } T_{x, y} \text{ is well-founded} , $$ {#eq:dsdt-sigma-two}

where $T_{x, y}$ is the set of the $t$ with $(x \restriction \operatorname{len}(t), y \restriction \operatorname{len}(t), t) \in T$. The set $T_{x, y}$ is a tree on $\omega$. To say that it is well-founded we need all reals again. The trick is to use a witness for this too: a map from the tree into the ordinals that gives smaller values to longer nodes. Such a map is a sequence of ordinals. So we can search for $y$ and the map *together* in one tree.

Let $t_0, t_1, t_2, \dots$ be a computable list of $\omega^{<\omega}$ without repetition and with $\operatorname{len}(t_i) \le i$ for all $i$. Let $\delta$ be an ordinal. The tree $S^\delta_x$ on $\omega \times \delta$ contains a pair $(u, h)$ of sequences of the same length $n$ if

$$ h(i) < h(j) \quad \text{for all } i, j < n \text{ such that } t_i, t_j \in T_{x, u} \text{ and } t_i \text{ properly extends } t_j . $$ {#eq:dsdt-shoenfield-tree}

Here "$t_i \in T_{x, u}$" means $(x \restriction \operatorname{len}(t_i), u \restriction \operatorname{len}(t_i), t_i) \in T$. This makes sense, since $\operatorname{len}(t_i) \le i < n$.

::: figure fig:dsdt-shoenfield {fig=f9-dsdt-shoenfield width=0.95}
The tree on the ordinals. Left: a finite part of a well-founded tree $T_{x, y}$, with the names $t_i$ of its nodes. Right: the same nodes at the height of their ordinals $h(i)$. A longer node gets a smaller ordinal. A branch of $S^\delta_x$ writes down $y$ and all these ordinals.
:::

::: lemma lem:dsdt-shoenfield-tree (Branches of the new tree)
1. If $(y, h)$ is a branch of $S^\delta_x$, then $T_{x, y}$ is well-founded.
2. If $T_{x, y}$ is well-founded and its ranks are all smaller than $\delta$, then there is an $h$ such that $(y, h)$ is a branch of $S^\delta_x$.
:::

::: proof
1. An infinite branch of $T_{x, y}$ would give an infinite decreasing sequence of ordinals $h(i)$.
2. Let $h(i)$ be the rank of $t_i$ in $T_{x, y}$, the least ordinal that is greater than the ranks of all proper extensions of $t_i$ in $T_{x, y}$. If $t_i \notin T_{x, y}$, let $h(i) = 0$. If $\delta = 0$, then $T_{x, y} = \emptyset$, and we can replace $\delta$ by $1$.
:::

::: theorem thm:dsdt-shoenfield (Shoenfield)
Let $M \subseteq N$ be transitive classes in which the axioms of ZF without the power set axiom are true. Assume that each ordinal that is countable in $N$ is an element of $M$. Let $a, x \in M$ be reals, and let $A$ be a $\Sigma^1_2(a)$ or a $\Pi^1_2(a)$ set, given by a program. Then "$x \in A$" is true in $M$ if and only if it is true in $N$.
:::

::: proof
It is enough to treat a $\Sigma^1_2(a)$ set $A$. Let $T$ be its tree in @eq:dsdt-sigma-two.

*From $M$ to $N$.* Let $y \in M$ be a witness in $M$. So "$T_{x, y}$ is well-founded" is true in $M$. By @prop:absm-well-founded it is true in $\mathbf{V}$, and so also in $N$. So $y$ is a witness in $N$.

*From $N$ to $M$.* Let $y \in N$ be such that $T_{x, y}$ is well-founded. We work in $N$. The ranks of the nodes of $T_{x, y}$ form an ordinal $\delta$: with each rank all smaller ordinals occur as ranks. (Again we take $\delta = 1$ if the tree is empty.) The tree is countable, so $\delta$ is countable in $N$. By @lem:dsdt-shoenfield-tree the tree $S^\delta_x$ has a branch.

By hypothesis $\delta \in M$. So $S^\delta_x \in M$, because $M$ can form this set of finite sequences from $x$, $a$ and $\delta$ with the same result. This tree has a branch in $N$, so it is not well-founded. By @prop:absm-well-founded this is also true in $M$. The nodes are finite sequences of elements of a well-ordered set. So in $M$ we find a branch if we always take the least possible next step that keeps the rest of the tree not well-founded. Let $(y', h')$ be this branch. Then $y' \in M$, and by @lem:dsdt-shoenfield-tree in $M$, the tree $T_{x, y'}$ is well-founded in $M$. So $y'$ is a witness in $M$.
:::

This fact is called **Shoenfield absoluteness**. In the proof the real $y$ is outside of $M$, but the ordinal $\delta$ is in $M$. The person in $M$ does not know $y$. But she can search the tree $S^\delta_x$, and she finds *another* witness $y'$.

The hypothesis on the ordinals is true in two cases that we meet all the time:

- $N = \mathbf{V}$ and $M$ is an inner model, for example $M = \mathbf{L}$;
- $M$ is a countable transitive model and $N = M[G]$, since $M$ and $M[G]$ have the same ordinals.

It is not true for a countable transitive model $M$ and $N = \mathbf{V}$. There the first half of the proof still works, so $\Sigma^1_2$ statements go up from $M$ to $\mathbf{V}$. They need not go down. Assume that ZFC has a countable transitive model, and let $M$ be one with the least possible ordinal $M \cap \mathbf{Ord}$. The sentence "there is a real that codes a well-founded model of ZFC with the domain $\omega$" is $\Sigma^1_2$ and true in $\mathbf{V}$. In $M$ it is false: the collapse of such a model would be a countable transitive model of ZFC in $M$, and its ordinal would be smaller.

## Consequences

::: corollary cor:dsdt-arithmetic (Proofs with extra axioms)
Let $\psi$ be an arithmetical sentence, or a $\Sigma^1_2$ sentence or a $\Pi^1_2$ sentence, without parameters.

1. If ZFC with $\mathbf{V} = \mathbf{L}$ proves $\psi$, then ZF proves $\psi$.
2. If ZFC with $\neg \mathrm{CH}$ proves $\psi$, then ZFC proves $\psi$.
:::

::: proof
1. The sentences of ZFC and $\mathbf{V} = \mathbf{L}$ are theorems of ZF about $\mathbf{L}$ (@thm:cstr-minimal, @thm:gchl-choice). So ZF proves that $\psi$ is true in $\mathbf{L}$. By @thm:dsdt-shoenfield for $\mathbf{L}$ and $\mathbf{V}$, it proves $\psi$. For an arithmetical $\psi$ we do not need the theorem: $\mathbf{L}$ and $\mathbf{V}$ have the same numbers.
2. A proof of $\psi$ uses a finite list $\Delta$ of axioms of ZFC, and $\neg \mathrm{CH}$. We work in ZFC and suppose that $\psi$ is false. For each finite list of axioms there is a countable transitive model $M$ in which these axioms are true and $\psi$ is false (@cor:absm-ctm-parameters). If the list is long enough, there is a generic extension $M[G]$ in which $\Delta$ and $\neg \mathrm{CH}$ are true (@thm:fnam-zfc, @thm:cnch-not-ch). So $\psi$ is true in $M[G]$. The models $M$ and $M[G]$ have the same ordinals. By @thm:dsdt-shoenfield $\psi$ is true in $M$, a contradiction.
:::

Part 2 works for every statement in place of $\neg \mathrm{CH}$ that we can force over each countable transitive model of a long enough finite list, for example for Martin's axiom. Since GCH is true in $\mathbf{L}$ (@thm:gchl-gch), part 1 also removes GCH from proofs. What Shoenfield's theorem adds to the easy case is a large class of statements of analysis and algebra: each statement of the form "for each real $x$ there is a real $y$ such that a formula with number quantifiers holds" is $\Pi^1_2$.

::: example ex:dsdt-riemann (Fermat and Riemann)
Fermat's theorem says that $x^n + y^n \ne z^n$ for all integers $x, y, z \ge 1$ and $n \ge 3$. So it says that a computable test never fails. It is an arithmetical statement with one quantifier "for all".

The Riemann hypothesis speaks about the complex zeros of a function. But it is also equivalent to such a statement. Let $d(n)$ be the sum of the divisors of $n$, let $H_n = 1 + \tfrac{1}{2} + \dots + \tfrac{1}{n}$, and let $R_n = H_n + e^{H_n} \log H_n$. By a theorem of Lagarias the Riemann hypothesis holds if and only if
$$ d(n) \le R_n \quad \text{for all } n \ge 1 $$ {#eq:dsdt-riemann}
[@lagarias2002]. A program computes for each $n$ and $k$ a rational number $r_{n, k}$ with $|r_{n, k} - R_n| \le 2^{-k}$. So @eq:dsdt-riemann says: for all $n$ and $k$ we have $d(n) \le r_{n, k} + 2^{-k}$. Again a computable test never fails.

*What follows.* If somebody proves the Riemann hypothesis with $\mathbf{V} = \mathbf{L}$, or with CH, or with a generic filter, then there is a proof in ZF. No forcing argument can show that ZFC does not decide it, since $M$ and $M[G]$ always agree about it. *What does not follow.* We learn nothing about the question whether it is provable at all. If it is false, then some $n$ and $k$ show this, and ZF proves that it is false.
:::

::: example ex:dsdt-changes (Three quantifiers are too many)
The sentence "each real is in $\mathbf{L}$" is $\Pi^1_3$ (@exr:dsdt-real-in-l). Let $M$ be a countable transitive model of ZFC and $\mathbf{V} = \mathbf{L}$. The sentence is true in $M$. Let $G$ be generic on $\operatorname{Fn}(\omega, 2)$ over $M$. Then $M[G]$ contains the new real of @ex:fnam-cohen-name, and $\mathbf{L}^{M[G]} = \mathbf{L}^M = M$, because $M$ and $M[G]$ have the same ordinals. So the sentence is false in $M[G]$. Forcing changes the truth value of a $\Pi^1_3$ sentence.
:::

::: check chk:dsdt-absoluteness
1. The statement "$x$ is a computable sequence" about a real $x$: is it absolute for transitive models of ZF?
2. Let $M$ be a countable transitive model, and let $B$ be a Borel set with a code in $M$. Which theorem says that $M$ and $M[G]$ agree on the statement "$B$ is empty"?
3. In the proof of @thm:dsdt-shoenfield, why do we not say that $S^{\omega_1}_x$ is the same tree in $M$ and in $N$?
4. Is CH equivalent in ZFC to a $\Pi^1_2$ sentence, if ZFC is consistent?
:::
