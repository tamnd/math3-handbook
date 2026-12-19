---
title: Atoms and finite Boolean algebras
---

In $\mathcal{P}(X)$ each set is the union of the one-element sets inside it. This section finds the same building blocks in each finite Boolean algebra, and proves that a finite Boolean algebra is a power set in disguise.

## Atoms

::: definition def:bool-atom (Atom)
An **atom** of a Boolean algebra $B$ is an element $a \neq 0$ such that $b \leq a$ implies $b = 0$ or $b = a$. We write $\operatorname{At}(B)$ for the set of the atoms.
:::

::: lean def:bool-atom
:::

The atoms of $\mathcal{P}(X)$ are the sets $\{x\}$ with $x \in X$, and the atom of $\mathbf{2}$ is 1. In $\mathcal{L}_V$ with $V = \{p_1, \dots, p_n\}$, the atoms are the $2^n$ classes $[\mu_v]$ of the conjunctions of the proof of @thm:bool-normal-form. Each is satisfied by one assignment on $V$, and a formula below it is satisfied by that assignment or by none. @fig:bool-cube shows $\mathcal{P}(\{a, b, c\})$ with its three atoms.

::: figure fig:bool-cube {fig=f2-bool-cube width=0.55}
The Boolean algebra $\mathcal{P}(\{a, b, c\})$ drawn as a cube, with $\varnothing$ at the bottom and $\{a, b, c\}$ at the top. An edge goes up from $A$ to $A \cup \{x\}$. The three atoms $\{a\}$, $\{b\}$ and $\{c\}$ are on the first level, and each element is the join of the atoms below it.
:::

::: lemma lem:bool-atom-split (Atoms and complements)
Let $a$ be an atom and $b$ an element of $B$. Then exactly one of $a \leq b$ and $a \leq b'$ holds. Two different atoms $a$ and $c$ have $a \wedge c = 0$.
:::

::: proof
Since $a \wedge b \leq a$, either $a \wedge b = a$, and then $a \leq b$, or $a \wedge b = 0$. In the second case $a = a \wedge (b \vee b') = (a \wedge b) \vee (a \wedge b') = a \wedge b'$, so $a \leq b'$. Both cannot hold, since then $a \leq b \wedge b' = 0$. For two atoms, $a \wedge c \leq a$, so $a \wedge c$ is $0$ or $a$; if it is $a$, then $0 \neq a \leq c$ and so $a = c$.
:::

::: lean lem:bool-atom-split
:::

If $B$ is finite and $b \neq 0$, some atom lies below $b$: among the finitely many nonzero elements below $b$, take one with no other nonzero element below it.

## The representation of finite algebras

::: definition def:bool-homomorphism (Homomorphism of Boolean algebras)
A **homomorphism of Boolean algebras** is a function $h \colon B \to C$ with $h(a \vee b) = h(a) \vee h(b)$, $h(a \wedge b) = h(a) \wedge h(b)$, $h(a') = h(a)'$, $h(0) = 0$ and $h(1) = 1$. An isomorphism is a homomorphism that is a bijection.
:::

::: lean def:bool-homomorphism
:::

By De Morgan's laws, a function that keeps $\wedge$ and complement keeps $\vee$ too, since $a \vee b = (a' \wedge b')'$. It also keeps 0 and 1, since $0 = a \wedge a'$ and $1 = 0'$.

::: theorem thm:bool-finite-representation (Finite Boolean algebras)
Let $B$ be a finite Boolean algebra and $A = \operatorname{At}(B)$. The function $h(b) = \{a \in A : a \leq b\}$ is an isomorphism from $B$ onto $\mathcal{P}(A)$. So $B$ has $2^n$ elements, where $n$ is the number of atoms.
:::

::: proof
For each atom $a$, $a \leq b \wedge c$ exactly when $a \leq b$ and $a \leq c$, so $h(b \wedge c) = h(b) \cap h(c)$. By @lem:bool-atom-split, $h(b') = A \setminus h(b)$. So $h$ is a homomorphism.

We show that each $b$ is the join $c$ of the atoms in $h(b)$. Each atom of $h(b)$ is below $b$, so $c \leq b$. If $b \wedge c' \neq 0$, some atom $a$ lies below $b \wedge c'$. Then $a \leq b$, so $a \in h(b)$ and $a \leq c$; and $a \leq c'$. This contradicts @lem:bool-atom-split. So $b \wedge c' = 0$, and $b = b \wedge (c \vee c') = b \wedge c$, that is $b \leq c$. Hence $b = c$, and $h(b) = h(b_1)$ gives $b = b_1$: $h$ is injective.

For each $S \subseteq A$, let $b$ be the join of $S$. Each atom of $S$ is below $b$. If an atom $a \notin S$ were below $b$, then by distributivity $a = a \wedge b$ is the join of the elements $a \wedge s$ with $s \in S$, and each of them is 0 by @lem:bool-atom-split, a contradiction. So $h(b) = S$, and $h$ is surjective.
:::

::: lean thm:bool-finite-representation
:::

The infinite case is different. The Boolean algebra of the finite and cofinite subsets of $\mathbb{N}$ has the atoms $\{n\}$. The same $h$ maps it into $\mathcal{P}(\mathbb{N})$, but not onto, since the set of the even numbers is not a value (@exr:bool-finite-cofinite). And $\mathcal{L}_V$ for a countably infinite $V$ has no atoms at all (@exr:bool-atomless).

## Free Boolean algebras

For $V = \{p_1, \dots, p_n\}$ the algebra $\mathcal{L}_V$ has $2^n$ atoms, so by @thm:bool-finite-representation it has $2^{2^n}$ elements. They match the $2^{2^n}$ Boolean functions of @prop:plf-truth-function-count, and each element is the join of the atoms below it, which is the DNF of @thm:bool-normal-form. So the normal form theorem is the finite representation theorem for $\mathcal{L}_V$.

Each truth assignment $v$ gives a homomorphism $\mathcal{L}_V \to \mathbf{2}$, namely $[\varphi] \mapsto \overline{v}(\varphi)$. It is well defined, since equivalent formulas have the same value, and it keeps the operations by the truth tables. In the other direction, a homomorphism $g \colon \mathcal{L}_V \to \mathbf{2}$ gives the assignment $v(p) = g([p])$, and by induction on formulas $g([\varphi]) = \overline{v}(\varphi)$ for each $\varphi$. So the homomorphisms to $\mathbf{2}$ are the truth assignments. In general, each function from $V$ to a Boolean algebra $C$ extends to exactly one homomorphism $\mathcal{L}_V \to C$, and for this reason $\mathcal{L}_V$ is called the free Boolean algebra on $V$.

::: check chk:bool-atoms
1. Which numbers of elements can a finite Boolean algebra have: 6, 8, 16, 24?
2. Write $\{a, c\}$ as the join of atoms of $\mathcal{P}(\{a, b, c\})$.
3. Is the map $\mathcal{P}(\{a, b\}) \to \mathbf{2}$ with $h(A) = 1$ exactly when $a \in A$ a homomorphism?
:::
