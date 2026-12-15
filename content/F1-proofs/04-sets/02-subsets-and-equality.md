---
title: Subsets and equality
---

Each divisor of 6 is a divisor of 12. So the set $\{1, 2, 3, 6\}$ lies inside the set $\{1, 2, 3, 4, 6, 12\}$. This relation between two sets is the most common one in mathematics, and it has its own name.

::: definition def:subset (Subset)
Let $A$ and $B$ be sets. The set $A$ is a **subset** of $B$, written $A \subseteq B$, when each element of $A$ is an element of $B$:
$$ \text{for all } x, \quad x \in A \implies x \in B . $$
The set $A$ is a **proper subset** of $B$, written $A \subsetneq B$, when $A \subseteq B$ and $A \neq B$.
:::

We also say that $A$ is contained in $B$, or that $B$ contains $A$. When $A$ is not a subset of $B$ we write $A \not\subseteq B$. Here are some subsets. $\{1, 2\} \subseteq \{1, 2, 3\}$, and the inclusion is proper. The even integers form a subset of $\mathbb{Z}$. The interval $[1, 2]$ is a subset of $[0, 3]$. The number sets of @sec:sets-and-elements form a chain,
$$ \mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R} , $$
and each inclusion is proper: $-2 \in \mathbb{Z}$ but $-2 \notin \mathbb{N}$, and so on. @fig:subset-chain draws the chain.

::: figure fig:subset-chain {fig=f1-subset-chain width=0.8}
The number sets $\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R}$. Each number sits in the smallest of the four sets that contains it. So $-2$ is an integer but not a natural number, and $\tfrac12$ is rational but not an integer. The numbers $\sqrt{2}$ and $\pi$ are real but not rational.
:::

## How to prove an inclusion

The definition of $A \subseteq B$ is a statement "for all $x$, if $x \in A$ then $x \in B$". Chapter 3 tells you how to prove such a statement. You take an arbitrary $x$, assume $x \in A$, and deduce $x \in B$. So a proof of $A \subseteq B$ starts with the words "Let $x \in A$." Then it uses the definition of $A$ to learn something about $x$, and the definition of $B$ to show $x \in B$. It ends with the words "Since $x$ was an arbitrary element of $A$, $A \subseteq B$."

::: example ex:sets-six-even (Multiples of 6 are even)
Let $S = \{n \in \mathbb{Z} \mid n = 6k \text{ for some } k \in \mathbb{Z}\}$, the multiples of 6, and let $E = \{n \in \mathbb{Z} \mid n = 2m \text{ for some } m \in \mathbb{Z}\}$, the even integers. We prove $S \subseteq E$.

Let $n \in S$. Then $n = 6k$ for some integer $k$. So $n = 2(3k)$, and $3k$ is an integer. Take $m = 3k$: then $n = 2m$, so $n \in E$. Since $n$ was an arbitrary element of $S$, $S \subseteq E$.
:::

To show that $A \not\subseteq B$, you negate the "for all" as in Chapter 2: there is an $x$ with $x \in A$ and $x \notin B$. One such element is enough. It is a counterexample. For instance $E \not\subseteq S$, because $2 \in E$ and $2 \notin S$: no integer $k$ has $6k = 2$.

::: proposition prop:sets-subset-basics (First facts on subsets)
Let $A$, $B$ and $C$ be sets.

1. $\varnothing \subseteq A$.
2. $A \subseteq A$.
3. If $A \subseteq B$ and $B \subseteq C$, then $A \subseteq C$.
:::

::: proof
1. We must show: for all $x$, if $x \in \varnothing$ then $x \in A$. The hypothesis $x \in \varnothing$ is false for each $x$. An implication with a false hypothesis is true (Chapter 1). So the statement holds. We say that it holds vacuously.
2. If $x \in A$, then $x \in A$.
3. Let $x \in A$. Since $A \subseteq B$, $x \in B$. Since $B \subseteq C$, $x \in C$. So $A \subseteq C$.
:::

::: pitfall pit:sets-in-versus-subset
The symbols $\in$ and $\subseteq$ are different, and confusing them is the most common error with sets. On the left of $\in$ stands an object, and on the left of $\subseteq$ stands a set. For $A = \{1, 2\}$: $1 \in A$ and $\{1\} \subseteq A$ are true, but $\{1\} \in A$ is false, since the elements of $A$ are the numbers 1 and 2, not the set $\{1\}$. For $B = \{1, \{1\}\}$, both $\{1\} \in B$ and $\{1\} \subseteq B$ are true, for two different reasons.
:::

## Equality of sets

A set is fixed by its elements and by nothing else. This is the first rule of the theory of sets, and we take it as the meaning of equality. Two sets $A$ and $B$ are equal when they have the same elements, that is, when $x \in A \iff x \in B$ for all $x$. The rule is the axiom of extensionality. It says that a set depends only on its extension, the objects that it holds, and not on the words that describe it. So $\{x \in \mathbb{R} \mid x^2 - 5x + 6 = 0\}$ and $\{2, 3\}$ are the same set, although we described them in different ways.

::: proposition prop:extensionality (Equality by two inclusions)
For sets $A$ and $B$, $A = B$ if and only if $A \subseteq B$ and $B \subseteq A$.
:::

::: proof
By the rule of equality, $A = B$ means that $x \in A \iff x \in B$ for all $x$. A biconditional $P \iff Q$ is true exactly when both $P \implies Q$ and $Q \implies P$ are true (Chapter 1). So $A = B$ means: for all $x$, $x \in A \implies x \in B$, and for all $x$, $x \in B \implies x \in A$. These two statements are $A \subseteq B$ and $B \subseteq A$.
:::

::: lean prop:extensionality
:::

The proposition is the main method of the chapter. To prove $A = B$, prove two inclusions: take an element of $A$ and show that it lies in $B$, then take an element of $B$ and show that it lies in $A$. Mathematicians call this method double inclusion, or element chasing.

Two consequences follow at once. First, order and repetition do not change a set: $\{1, 2, 3\} = \{3, 1, 1, 2\}$, since each set is a subset of the other. Second, there is only one empty set. If $E$ and $E'$ are both sets with no elements, then $E \subseteq E'$ and $E' \subseteq E$ by part 1 of @prop:sets-subset-basics, so $E = E'$. Also, $A \subsetneq B$ holds exactly when $A \subseteq B$ and some element of $B$ is not in $A$.

::: example ex:sets-interval-equality (A set equal to an interval)
We prove $\{x \in \mathbb{R} \mid x^2 - 3x + 2 < 0\} = (1, 2)$. Call the left side $L$. Note that $x^2 - 3x + 2 = (x - 1)(x - 2)$.

First $L \subseteq (1, 2)$. Let $x \in L$, so $(x - 1)(x - 2) < 0$. A product of two real numbers is negative only when one factor is positive and the other is negative. Since $x - 1 > x - 2$, the positive factor is $x - 1$ and the negative factor is $x - 2$. So $x > 1$ and $x < 2$, that is, $x \in (1, 2)$.

Next $(1, 2) \subseteq L$. Let $x \in (1, 2)$. Then $x - 1 > 0$ and $x - 2 < 0$, so $(x - 1)(x - 2) < 0$, and $x \in L$. By @prop:extensionality, $L = (1, 2)$.
:::

Each half of the example needed its own argument. A proof of an equality of sets that checks only one inclusion is not complete, and the missing half can be false. The set $\{x \in \mathbb{R} \mid x^2 < 4\}$ is a subset of $(-3, 3)$, but the two sets are not equal.

::: check chk:sets-subsets
1. Which of these are true? $\varnothing \subseteq \{1\}$; $\varnothing \in \{1\}$; $\{2\} \subseteq \{1, \{2\}\}$; $\{2\} \in \{1, \{2\}\}$; $[0, 1] \subseteq (0, 2)$.
2. Prove that $\{n \in \mathbb{Z} \mid n = 4k \text{ for some } k \in \mathbb{Z}\} \subseteq \{n \in \mathbb{Z} \mid n \text{ is even}\}$, and show that the inclusion is proper.
3. List all the subsets of $\{a, b\}$.
:::
