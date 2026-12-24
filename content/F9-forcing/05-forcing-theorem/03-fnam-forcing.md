---
title: The forcing relation
---

Let $\dot{c}$ be the name of the new set of numbers from Section 5.2, for the poset $\operatorname{Fn}(\omega, 2)$. You know that the condition $p = \{(0, 1), (3, 0)\}$ is in the filter $G$, and nothing else. What do you know about $c = \dot{c}_G$?

You know that $0 \in c$ and $3 \notin c$, since the function $g = \bigcup G$ extends $p$. You do not know if $5 \in c$. There are generic filters with $p$ and $\{(5, 1)\}$, and others with $p$ and $\{(5, 0)\}$. But you know that $c$ is infinite. For each $m$ the set
$$ D_m = \{q \in \mathbb{P} : q(n) = 1 \text{ for some } n \ge m \text{ in the domain of } q\} $$
is in $M$ and dense, so every generic filter meets it.

## Definition

::: definition def:fnam-forces (The forcing relation)
Let $M$ be a countable transitive model of ZFC and let $\mathbb{P} \in M$ be a forcing poset. Let $\varphi(x_1, \dots, x_n)$ be a formula of set theory, let $\tau_1, \dots, \tau_n \in M^{\mathbb{P}}$, and let $p \in \mathbb{P}$. We say that $p$ *forces* $\varphi(\tau_1, \dots, \tau_n)$, and write
$$ p \Vdash \varphi(\tau_1, \dots, \tau_n) , $$
if $\varphi((\tau_1)_G, \dots, (\tau_n)_G)$ is true in $M[G]$ for each generic filter $G$ on $\mathbb{P}$ over $M$ with $p \in G$. This relation between conditions and statements is the **forcing relation**. We say that $p$ *decides* a statement if $p$ forces it or forces its negation.
:::

We write $\bar{\tau}$ for a list of names and $\bar{\tau}_G$ for the list of their values. The formula $\varphi(\bar{\tau})$ with names in place of variables is a statement of the *forcing language*. If the model or the poset is not clear, we write $\Vdash_{M, \mathbb{P}}$.

The definition speaks about all generic filters that contain $p$. Since $M$ is countable, there is at least one (@cor:fpos-generic-exists). So a condition never forces a statement for the reason that no filter is there.

::: example ex:fnam-cohen-forces (What a condition of Fn(ω, 2) forces)
Let $p = \{(0, 1), (3, 0)\}$ as above. Then $p$ forces $\check{0} \in \dot{c}$ and $\check{3} \notin \dot{c}$, and it does not decide $\check{5} \in \dot{c}$. It forces "$\dot{c}$ is infinite". This last statement does not need $p$, so $\mathbb{1}$ forces it too.

*A statement that $\mathbb{1}$ does not decide.* The statement $\check{0} \in \dot{c}$ is true in $M[G]$ if $\{(0, 1)\} \in G$, and false if $\{(0, 0)\} \in G$. So $\mathbb{1}$ does not decide it. But each generic filter contains one of the two conditions, since the set of the conditions with $0$ in the domain is dense. So each generic filter decides the statement.

*A statement on old sets.* For each $x \in M$ the largest condition forces $\dot{c} \ne \check{x}$, since $c \notin M$.
:::

## First rules

Some rules follow at once from the definition and need no theorem.

::: lemma lem:fnam-forces-rules (First rules)
Let $p, q \in \mathbb{P}$, let $\varphi, \psi$ be formulas, and let the letters $\tau$, $\bar{\tau}$ stand for names in $M^{\mathbb{P}}$.

1. If $q \le p$ and $p \Vdash \varphi(\bar{\tau})$, then $q \Vdash \varphi(\bar{\tau})$.
2. No condition forces both $\varphi(\bar{\tau})$ and $\neg \varphi(\bar{\tau})$.
3. $p \Vdash \varphi(\bar{\tau}) \wedge \psi(\bar{\tau})$ if and only if $p \Vdash \varphi(\bar{\tau})$ and $p \Vdash \psi(\bar{\tau})$.
4. $p \Vdash \forall x\, \varphi(x, \bar{\tau})$ if and only if $p \Vdash \varphi(\tau, \bar{\tau})$ for each $\tau \in M^{\mathbb{P}}$.
5. If $p$ forces some statements and $\psi(\bar{\tau})$ follows from them by logic, then $p \Vdash \psi(\bar{\tau})$.
6. Let $\varphi(\bar{x})$ be a $\Delta_0$ formula and let $\bar{x}$ be sets in $M$. If $\varphi(\bar{x})$ is true, then $\mathbb{1} \Vdash \varphi(\check{\bar{x}})$. If it is false, then $\mathbb{1} \Vdash \neg \varphi(\check{\bar{x}})$.
:::

::: proof
*Part 1.* A filter that contains $q$ contains $p$. *Part 2.* There is a generic filter $G$ with $p \in G$, and in $M[G]$ only one of the two statements is true. *Parts 3 and 5.* A conjunction is true in $M[G]$ if and only if both parts are true, and logical consequences of true statements are true. *Part 4.* The elements of $M[G]$ are the values $\tau_G$ with $\tau \in M^{\mathbb{P}}$. So $\forall x\, \varphi(x, \bar{\tau}_G)$ is true in $M[G]$ if and only if all $\varphi(\tau_G, \bar{\tau}_G)$ are true there. *Part 6.* $M$ and $M[G]$ are transitive, and $\Delta_0$ formulas are absolute for both (@thm:absm-delta-zero). The names $\check{x}$ have the values $x$.
:::

In part 6, $\check{\bar{x}}$ is the list of the canonical names. For example, if $x \in y$ in $M$, then $\mathbb{1} \Vdash \check{x} \in \check{y}$.

The rules for $\wedge$ and $\forall$ are what one hopes for. The rule for $\vee$ is not.

::: pitfall
If $p$ forces $\varphi \vee \psi$, then $p$ need not force $\varphi$ or $\psi$. The condition $\mathbb{1}$ of $\operatorname{Fn}(\omega, 2)$ forces "$\check{0} \in \dot{c}$ or $\check{0} \notin \dot{c}$", and it forces neither part. In the same way, "$p$ does not force $\varphi$" is weaker than "$p$ forces $\neg \varphi$".
:::

## Two facts that the method needs

Suppose that we want to prove separation in $M[G]$. Let $A = \{n \in \omega : \varphi(n) \text{ is true in } M[G]\}$. We need a name for $A$ in $M$. A good try is
$$ \dot{A} = \{(\check{n}, p) : n \in \omega,\ p \in \mathbb{P},\ p \Vdash \varphi(\check{n})\} . $$
Two things must hold.

*Truth.* If $n \in A$, then some entry with $\check{n}$ must count. So there must be a condition $p \in G$ that forces $\varphi(\check{n})$. In words: what is true in $M[G]$ is forced by a condition of $G$.

*Definability.* The set $\dot{A}$ must be an element of $M$. So the person in $M$ must be able to define the relation $p \Vdash \varphi(\check{n})$.

@fig:fnam-truth shows the first fact. Neither fact is clear from the definition. Truth in $M[G]$ depends on all of $G$, which is infinite information, and $p$ is a single condition. The definition of $\Vdash$ speaks about all generic filters over $M$, and these filters are not in $M$.

::: figure fig:fnam-truth {fig=f9-fnam-truth width=0.72}
The first fact. The filter $G$ is the coloured path in the poset of the finite sequences of 0 and 1. The statement $\varphi$ is forced by the conditions in the shaded parts. It is true in $M[G]$, and the reason is one condition $p$ of $G$. Below $p$ the statement is true for each other generic filter too.
:::

The next section defines a second relation, $p \Vdash^* \varphi$. It speaks only about conditions and names, so it can be read in $M$. Section 5.5 proves that the two relations are the same.

::: check chk:fnam-forcing
1. Which of the statements does $\{(0, 1), (1, 1)\}$ decide: $\check{1} \in \dot{c}$; "$\dot{c}$ has at least two elements"; $\check{2} \in \dot{c}$; $\dot{c} = \check{\omega}$?
2. Let $\mathbb{P} = \{\mathbb{1}, a, b\}$ and $\tau = \{(\emptyset, a)\}$. Which conditions force $\tau = \check{0}$, and which force $\tau = \check{1}$?
3. Show with the definition: if $p \Vdash \varphi$ and $q \Vdash \neg \varphi$, then $p \perp q$.
:::
