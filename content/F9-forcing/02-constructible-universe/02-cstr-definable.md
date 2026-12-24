---
title: The definable subsets
---

Let $A$ be the set $\{0, \{1\}\}$. The formula $y \in x$ is false for all $x, y \in A$, so $0$ and $\{1\}$ look the same in $(A, \in)$. A formula $\varphi(x)$ picks both or none of them. But if a formula may also speak of the element $0$, then $x = 0$ picks $\{0\}$, and its negation picks $\{\{1\}\}$. So we get two subsets without a parameter, and all four with one. F2 calls such subsets [[definable-set|definable]] (@def:dfn-definable). We now collect them in one set.

Let $A$ be a set, $\varphi$ the code of a formula, and $a$ an assignment with values in $A$ that is defined on all free variables of $\varphi$ except perhaps $x_0$. We write $a[0 \mapsto b]$ for the assignment $a$ with the value at $x_0$ changed to $b$. Let
$$ D(A, \varphi, a) = \{b \in A : (A, \in) \models \varphi[a[0 \mapsto b]]\} . $$ {#eq:cstr-d}

::: definition def:cstr-def (Definable power set)
Let $A$ be a set. The **definable power set** of $A$ is
$$ \operatorname{Def}(A) = \{D(A, \varphi, a) : \varphi \text{ is the code of a formula, and } a \text{ is an assignment as above}\} . $$
Its elements are the subsets of $A$ that are definable over $(A, \in)$ with parameters from $A$.
:::

This is one definition in ZF, and not a schema. The formulas in it are codes, that is, sets in $V_\omega$, and the truth in $(A, \in)$ is a relation between sets, as in Section 1.5. The variables of a formula range over $A$, and never over all sets. @fig:cstr-def-step shows one step.

::: figure fig:cstr-def-step {fig=f9-cstr-def-step width=0.95}
One step from $A$ to $\operatorname{Def}(A)$, for $A = V_3$. The formula $x \in y$ with the parameter $y = 2$ picks two elements of $A$. The subset that they form is one element of $\operatorname{Def}(A)$.
:::

For $A = \emptyset$ there is only one subset, and $x_0 = x_0$ defines it. So $\operatorname{Def}(\emptyset) = \{\emptyset\}$. The next proposition has the facts that we use all the time.

::: proposition prop:cstr-def-basic (First properties)
Let $A$ be a set.

1. $\operatorname{Def}(A) \subseteq \mathcal{P}(A)$, and $A \in \operatorname{Def}(A)$.
2. If $X, Y \in \operatorname{Def}(A)$, then $X \cup Y$, $X \cap Y$ and $A \setminus X$ are in $\operatorname{Def}(A)$.
3. Each finite subset of $A$ is in $\operatorname{Def}(A)$.
4. If $A$ is transitive, then $A \subseteq \operatorname{Def}(A)$, and $\operatorname{Def}(A)$ is transitive.
:::

::: proof
Part 1 is clear from @eq:cstr-d, with the formula $x_0 = x_0$ for $A$. In part 2 we first rename the free variables, so that the two formulas share only $x_0$. Then $\varphi \vee \psi$, $\varphi \wedge \psi$ and $\neg \varphi$ define the three sets. In part 3 the formula $x_0 = x_1 \vee \dots \vee x_0 = x_n$ with the parameters $a_1, \dots, a_n$ defines $\{a_1, \dots, a_n\}$, and $x_0 \ne x_0$ defines $\emptyset$.

For part 4 let $a \in A$. As $A$ is transitive, $a = \{b \in A : b \in a\}$, and the formula $x_0 \in x_1$ with the parameter $a$ defines this set. So $a \in \operatorname{Def}(A)$. If now $X \in \operatorname{Def}(A)$, then $X \subseteq A \subseteq \operatorname{Def}(A)$. So $\operatorname{Def}(A)$ is transitive.
:::

The union of infinitely many sets in $\operatorname{Def}(A)$ need not be in $\operatorname{Def}(A)$. Each subset of $V_\omega$ is a union of finite sets, and Section 2.1 found that most of them are not definable.

## Finite sets

::: proposition prop:cstr-def-finite (Finite sets)
Let $A$ be a finite set.

1. $\operatorname{Def}(A) = \mathcal{P}(A)$.
2. If $A$ is also transitive, then each subset of $A$ is definable over $(A, \in)$ without parameters.
:::

::: proof
Part 1 is part 3 of @prop:cstr-def-basic. For part 2 let $A$ be nonempty. By $\in$-recursion we find for each $a \in A$ a formula $\delta_a(v)$ without parameters that is true in $A$ for $a$ only. It says that the elements of $v$ are the sets with $\delta_b$ for some $b \in a$. As $A$ is transitive, such a $v$ has the same elements as $a$, so $v = a$. Section 1.9 uses the same formulas. For $X \subseteq A$ the disjunction of the formulas $\delta_a(x_0)$ with $a \in X$ defines $X$. For $X = \emptyset$ take $x_0 \ne x_0$.
:::

The set $\{0, \{1\}\}$ from the start of the section shows that part 2 needs a transitive set. In a transitive set two different elements have different elements in $A$, and the formulas $\delta_a$ use this. In $\{0, \{1\}\}$ the element $1$ of $\{1\}$ is missing.

::: example ex:cstr-delta (The formulas $\delta_a$ in $V_3$)
We get $\delta_0(v)$: $\forall u\ u \notin v$. Next, $\delta_1(v)$ is $\forall u\ (u \in v \leftrightarrow \delta_0(u))$, so $v$ contains the empty set and nothing else. In the same way $\delta_{\{1\}}(v)$ is $\forall u\ (u \in v \leftrightarrow \delta_1(u))$, and $\delta_2(v)$ is $\forall u\ (u \in v \leftrightarrow \delta_0(u) \vee \delta_1(u))$. With all parts written out, $\delta_2$ has four quantifiers. The formula for $2$ in Section 2.1 has two. The general method gives a formula in each case, but not the shortest one.
:::

## The operation is absolute

In Section 2.5 we compare the construction in two universes. For this we need that they agree on each step. The power set does not have this property: a countable transitive model $M$ has only countably many of the subsets of $\omega$. The definable power set has it.

::: proposition prop:cstr-def-absolute (The definable power set is absolute)
Let $M$ be a transitive class in which the axioms of ZF without the power set axiom are true. If $A \in M$, then $\operatorname{Def}(A) \in M$, and $\operatorname{Def}^M(A) = \operatorname{Def}(A)$.
:::

::: proof
Let $A \in M$, and let $S$ be the set of all pairs $(\varphi, a)$ of a code and an assignment as in @def:cstr-def. We use part 4 of @prop:absm-recursive-notions. The set of the codes and the set of the assignments are in $M$, and they are the same in $M$ and in $\mathbf{V}$. So is the relation $(A, \in) \models \varphi[a]$. The free variables of a code are given by a recursion on codes of the same kind. So $S \in M$, and $M$ reads the definition of $S$ correctly.

For $(\varphi, a) \in S$ the set $D(A, \varphi, a)$ is in $M$ by separation in $M$. The formula in @eq:cstr-d has the same truth value in $M$ and in $\mathbf{V}$ for each $b \in A$. So $M$ computes the same set $D(A, \varphi, a)$. By replacement in $M$, applied to the set $S$, the set
$$ \{D(A, \varphi, a) : (\varphi, a) \in S\} $$
is in $M$. It is $\operatorname{Def}(A)$, and it is also what $M$ calls $\operatorname{Def}(A)$.
:::

For $M = \mathbf{V}$ the proof says that $\operatorname{Def}(A)$ is a set, and that we do not need the power set axiom for it. The proof uses only finitely many axioms, as in @rem:absm-finite-list.

::: remark rem:cstr-true-omega (Which formulas?)
A model of set theory that is not well-founded can have wrong natural numbers (Section 1.7). Then it has also "formulas" with a wrong natural number of signs, and its $\operatorname{Def}(A)$ can contain sets that no true formula defines. A transitive $M$ as in the proposition contains the true $\omega$ and the true $V_\omega$. So its codes are the codes of the formulas that we can write.
:::

::: pitfall
"Definable" in $\operatorname{Def}(A)$ means definable over the set $A$. The set $D$ of Section 2.1 is described by a formula of set theory about $V_\omega$, and it is not in $\operatorname{Def}(V_\omega)$. Parameters do not help. The recursion for $\delta_a$ in the proof of @prop:cstr-def-finite works in $V_\omega$ too. Each $a \in V_\omega$ is the only set with $\delta_a$, so we can write $\delta_a$ in the place of the parameter $a$. When you read "definable", ask over which structure, and with which parameters.
:::

::: check chk:cstr-definable
1. Find $\operatorname{Def}(\{\emptyset\})$ and $\operatorname{Def}(\operatorname{Def}(\{\emptyset\}))$.
2. Write $\delta_{\{1\}}$ with all parts written out, for the set $\{0, 1, \{1\}\}$. How many quantifiers does it have?
3. Let $A$ be infinite. Is each subset of $A$ with a finite complement in $\operatorname{Def}(A)$?
4. Where does the proof of @prop:cstr-def-absolute use replacement in $M$?
:::
