---
title: Boolean algebras
---

The laws of logic in F1 and the laws of sets in F1 are the same list with different symbols: $\wedge$ for $\cap$, $\vee$ for $\cup$, $\neg$ for the complement. G. Boole treated logic as an algebra of classes in 1854 [@boole1854], and the common structure of the two lists is now called a Boolean algebra. This section gives the axioms, four examples, and the laws that follow.

## The axioms

::: definition def:bool-algebra (Boolean algebra)
A **Boolean algebra** is a set $B$ with operations $\vee$ (join), $\wedge$ (meet) and $a \mapsto a'$ (complement), and with two elements $0 \neq 1$, such that for all $a, b, c \in B$:

1. $a \vee b = b \vee a$ and $a \wedge b = b \wedge a$;
2. $a \vee (b \wedge c) = (a \vee b) \wedge (a \vee c)$ and $a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c)$;
3. $a \vee 0 = a$ and $a \wedge 1 = a$;
4. $a \vee a' = 1$ and $a \wedge a' = 0$.
:::

::: lean def:bool-algebra
:::

These are close to the postulates that E. V. Huntington gave in 1904 [@huntington1904]. Associativity is not among them, since it follows from the others (@exr:bool-huntington). Each axiom comes in a pair, and the second half of each pair is the first half with $\vee$ and $\wedge$ swapped and $0$ and $1$ swapped. So the same swap turns each law that follows from the axioms into another law, with the swapped proof. This is the principle of duality.

## Examples

1. The power set $\mathcal{P}(X)$ of a nonempty set $X$, with $\cup$, $\cap$, the complement $A' = X \setminus A$, $0 = \varnothing$ and $1 = X$. The axioms are the laws of sets of F1.
2. The set $\mathbf{2} = \{0, 1\}$ with $a \vee b = \max(a, b)$, $a \wedge b = \min(a, b)$ and $a' = 1 - a$. It is $\mathcal{P}(X)$ for a set $X$ with one element, under the bijection that sends $\varnothing$ to 0 and $X$ to 1.
3. The subsets $A$ of $\mathbb{N}$ such that $A$ or $\mathbb{N} \setminus A$ is finite, with the operations of $\mathcal{P}(\mathbb{N})$. The union, intersection and complement of such sets are again such sets (@exr:bool-finite-cofinite).
4. The formulas modulo equivalence, which we build now.

Let $V$ be a set of variables and $F_V$ the set of formulas with variables in $V$. Logical equivalence is an equivalence relation on $F_V$; write $[\varphi]$ for the class of $\varphi$ and $\mathcal{L}_V$ for the quotient set (@def:quotient-set).

::: proposition prop:bool-lindenbaum (The Lindenbaum algebra)
The operations $[\varphi] \vee [\psi] = [\varphi \vee \psi]$, $[\varphi] \wedge [\psi] = [\varphi \wedge \psi]$ and $[\varphi]' = [\neg \varphi]$ are well defined on $\mathcal{L}_V$. With $0 = [\bot]$ and $1 = [\neg \bot]$ they make $\mathcal{L}_V$ a Boolean algebra.
:::

::: proof
If $\varphi \equiv \varphi_1$ and $\psi \equiv \psi_1$, then $\varphi \vee \psi \equiv \varphi_1 \vee \psi_1$, since the value of a disjunction depends only on the values of its parts; the same holds for $\wedge$ and $\neg$. So the class of the result does not depend on the chosen members. Each axiom is an equivalence of formulas, for example $\varphi \wedge \neg \varphi \equiv \bot$, and each follows from the truth tables. Finally $\bot \not\equiv \neg \bot$.
:::

::: lean prop:bool-lindenbaum
:::

This is the **Lindenbaum algebra** of $V$. For $V = \{p, q\}$ it has 16 elements, one for each Boolean function of two arguments (@fig:bool-lindenbaum).

::: figure fig:bool-lindenbaum {fig=f2-bool-lindenbaum width=0.8}
The 16 elements of $\mathcal{L}_{\{p, q\}}$, one formula for each class, in five levels by the number of rows of the table with value 1. A line joins $[\varphi]$ to $[\psi]$ above it when $\varphi \models \psi$ and the table of $\psi$ has exactly one more 1. The bottom is $[\bot]$ and the top is $[\neg \bot]$.
:::

## The order and the laws

::: proposition prop:bool-laws (Laws of Boolean algebra)
In each Boolean algebra, for all $a, b, c$:

1. $a \vee a = a$ and $a \wedge a = a$;
2. $a \vee 1 = 1$ and $a \wedge 0 = 0$;
3. $a \vee (a \wedge b) = a$ and $a \wedge (a \vee b) = a$;
4. if $a \vee b = 1$ and $a \wedge b = 0$, then $b = a'$; so $a'' = a$, $0' = 1$ and $1' = 0$;
5. $(a \vee b) \vee c = a \vee (b \vee c)$ and $(a \wedge b) \wedge c = a \wedge (b \wedge c)$;
6. $(a \vee b)' = a' \wedge b'$ and $(a \wedge b)' = a' \vee b'$.
:::

::: proof
By duality we prove the first half of each item. (1) $a = a \vee 0 = a \vee (a \wedge a') = (a \vee a) \wedge (a \vee a') = (a \vee a) \wedge 1 = a \vee a$. (2) $a \vee 1 = (a \vee 1) \wedge (a \vee a') = a \vee (1 \wedge a') = a \vee a' = 1$. (3) $a \vee (a \wedge b) = (a \wedge 1) \vee (a \wedge b) = a \wedge (1 \vee b) = a \wedge 1 = a$, by (2). (4) We have
$$ b = b \wedge (a \vee a') = (b \wedge a) \vee (b \wedge a') = (a \wedge a') \vee (b \wedge a') = (a \vee b) \wedge a' = 1 \wedge a' = a'. $$
The elements $a'$ and $a$ satisfy $a' \vee a = 1$ and $a' \wedge a = 0$, so $a = a''$. And $0 \vee 1 = 1$, $0 \wedge 1 = 0$ give $1 = 0'$. (5) is @exr:bool-huntington. (6) By (4) it is enough to show $(a \vee b) \vee (a' \wedge b') = 1$ and $(a \vee b) \wedge (a' \wedge b') = 0$. By (2), (5) and distributivity, the first is $(a \vee b \vee a') \wedge (a \vee b \vee b') = 1 \wedge 1$, and the second is $(a \wedge a' \wedge b') \vee (b \wedge a' \wedge b') = 0 \vee 0$.
:::

::: lean prop:bool-laws
:::

Define $a \leq b$ when $a \wedge b = a$. By (3), this holds exactly when $a \vee b = b$. It is a partial order: $a \leq a$ by (1), and antisymmetry and transitivity follow from commutativity and (5). In it, $a \vee b$ is the least upper bound of $a$ and $b$, $a \wedge b$ is the greatest lower bound, $0$ is the least element and $1$ is the greatest. In $\mathcal{P}(X)$ the order is $\subseteq$. In $\mathcal{L}_V$ we have $[\varphi] \leq [\psi]$ exactly when $\varphi \models \psi$, since both say that $\varphi \wedge \psi \equiv \varphi$. So the order of the Lindenbaum algebra is semantic consequence.

## Boolean rings

A Boolean algebra is also a ring in which each element is its own square. The sum is the analogue of the symmetric difference of sets, and of the connective $\oplus$, "exclusive or", of F1.

::: proposition prop:bool-ring (Boolean algebras are rings)
In a Boolean algebra $B$, let $a \oplus b = (a \wedge b') \vee (a' \wedge b)$ and $ab = a \wedge b$. Then $(B, \oplus, \cdot, 0, 1)$ is a commutative ring with $aa = a$ and $a \oplus a = 0$ for each $a$. Conversely, in a ring $R$ with $aa = a$ for each $a$, the operations $a \vee b = a + b + ab$, $a \wedge b = ab$ and $a' = 1 + a$ make $R$ a Boolean algebra when $0 \neq 1$.
:::

::: lean prop:bool-ring
:::

The proof is a list of computations (@exr:bool-ring). In $\mathcal{P}(X)$ the sum is the symmetric difference $(A \setminus C) \cup (C \setminus A)$, and in $\mathbf{2}$ it is addition modulo 2.

::: check chk:bool-algebras
1. In $\mathcal{P}(\{1, 2, 3\})$, compute $\{1, 2\} \wedge \{2, 3\}'$ and $\{1\} \oplus \{1, 2\}$.
2. Prove $a \wedge (a' \vee b) = a \wedge b$ in each Boolean algebra.
3. In $\mathcal{L}_{\{p, q\}}$, is $[p \wedge q] \leq [p \vee q]$? Is $[p] \leq [q]$?
:::
