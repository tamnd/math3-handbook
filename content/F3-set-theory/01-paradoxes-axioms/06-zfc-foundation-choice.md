---
title: Foundation and choice
---

Two axioms are left. Foundation says that the membership relation has no infinite descending chains, in a form that a single formula can state. Choice says that a family of nonempty sets has a function that picks one element from each set. With them the list of axioms of ZFC is complete.

## Foundation

Let $x$ be a nonempty set. An element $y \in x$ is *$\in$-minimal* in $x$ if no element of $x$ is an element of $y$, that is, if $y \cap x = \emptyset$. For example, $\emptyset$ is $\in$-minimal in each set that contains it, and $\{\emptyset\}$ is $\in$-minimal in $\{\{\emptyset\}, \{\{\emptyset\}\}\}$.

::: definition def:zfc-foundation (Axiom of foundation)
The **axiom of foundation** states that each nonempty set has an $\in$-minimal element:
$$ \forall x \, \bigl( x \ne \emptyset \to \exists y \, (y \in x \wedge y \cap x = \emptyset) \bigr) . $$
It is also called the axiom of regularity.
:::

::: lean def:zfc-foundation
:::

This is the same as the well-ordering principle of F1 (@thm:well-ordering), with $\in$ in place of $<$: each nonempty set has an element with nothing below it in the set. @fig:zfc-foundation shows a set and its $\in$-minimal elements. Foundation does not say that the $\in$-minimal element is unique. A set can have several.

::: figure fig:zfc-foundation {fig=f3-zfc-foundation width=0.9}
Foundation. On the left, the set $x = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ with an arrow from $a$ to $b$ when $a \in b$. The element $\emptyset$ has no arrow into it from $x$, so it is $\in$-minimal. On the right, a loop $a \in b \in a$, which foundation forbids: the set $\{a, b\}$ has no $\in$-minimal element.
:::

::: theorem thm:zfc-no-self-member (No set is a member of itself)
Assume foundation. Then:

1. no set $a$ satisfies $a \in a$;
2. no sets $a, b$ satisfy $a \in b$ and $b \in a$.
:::

::: proof
1. Let $a$ be a set with $a \in a$. The set $\{a\}$ is nonempty, so by foundation it has an element $y$ with $y \cap \{a\} = \emptyset$. The only element is $y = a$. But $a \in a \cap \{a\}$, so $a \cap \{a\} \ne \emptyset$, a contradiction.
2. Let $a \in b$ and $b \in a$. Apply foundation to $\{a, b\}$, and let $y$ be an $\in$-minimal element. If $y = a$, then $b \in a \cap \{a, b\}$. If $y = b$, then $a \in b \cap \{a, b\}$. Both are contradictions.
:::

::: lean thm:zfc-no-self-member
:::

The same argument forbids each finite loop $a_1 \in a_2 \in \dots \in a_n \in a_1$ (@exr:zfc-no-loops). It also forbids an infinite descending chain $\dots \in a_2 \in a_1 \in a_0$: the set $\{a_0, a_1, a_2, \dots\}$ is a set by replacement on $\omega$, and it has no $\in$-minimal element. In the other direction, with the axiom of choice, a set with no infinite descending chain has an $\in$-minimal element. So foundation says that each descent along $\in$ ends after finitely many steps. Chapter 4 makes this exact as a theorem about well-founded relations, and Chapter 10 proves that each set is in some level $V_\alpha$ of the cumulative hierarchy.

::: pitfall
Foundation does not help to prove that sets exist. Its use is the other way: it rules out sets such as $a = \{a\}$. No theorem of ordinary mathematics outside set theory needs it. We keep it because it makes the universe of sets easy to describe: each set is built in stages from $\emptyset$. Without foundation, the other axioms are also consistent with sets $a = \{a\}$; the study of such sets is a part of set theory of its own.
:::

## Choice

::: definition def:zfc-choice (Axiom of choice)
The **axiom of choice** states that for each set $\mathcal{F}$ of nonempty sets there is a function $f$ with domain $\mathcal{F}$ such that $f(X) \in X$ for each $X \in \mathcal{F}$. Such an $f$ is a *choice function* for $\mathcal{F}$.
:::

::: lean def:zfc-choice
:::

If $\mathcal{F}$ is finite, we do not need an axiom: one choice for each set, by induction on the number of sets, gives the function. If each set in $\mathcal{F}$ is a set of natural numbers, we do not need the axiom either: let $f(X)$ be the least element of $X$. The axiom is necessary for infinite families with no rule to pick an element. A standard example is a choice of one sock from each pair in an infinite set of pairs of socks, where the two socks of a pair are the same.

Choice is different from the other axioms in one way. The other axioms that give sets say what the set is: separation gives $\{x \in A : \varphi(x)\}$, union gives $\bigcup A$, and so on. Choice says that a function exists, but not which one. This made it a subject of debate after Zermelo used it in 1904 to prove that each set can be well-ordered [@zermelo1904]. Chapter 7 proves that choice is equivalent to the well-ordering theorem and to Zorn's lemma, and gives the results in algebra and analysis that depend on it.

## The axioms of ZFC

::: definition def:zfc-zfc (ZFC)
**ZFC** is the theory in the language $\{\in\}$ with these axioms: extensionality, separation (a schema), pairing, union, power set, infinity, replacement (a schema), foundation and choice. The theory ZF is ZFC without choice.
:::

::: lean def:zfc-zfc
:::

The letters are for Zermelo, Fraenkel and choice. The table lists the axioms and what each one gives.

| Axiom | Gives |
| --- | --- |
| Extensionality | Sets with the same elements are equal |
| Separation | $\{x \in A : \varphi(x)\}$ |
| Pairing | $\{a, b\}$ |
| Union | $\bigcup A$ |
| Power set | $\mathcal{P}(A)$ |
| Infinity | An inductive set, and so $\omega$ |
| Replacement | $F[A]$ for a class function $F$ |
| Foundation | Each nonempty set has an $\in$-minimal element |
| Choice | A choice function for each set of nonempty sets |

ZFC is the usual foundation for mathematics. The rest of this volume builds the number systems, ordinals and cardinals inside it. By the second incompleteness theorem of Gödel, if ZFC is consistent, then ZFC cannot prove that it is consistent. So we cannot prove in ZFC that ZFC has no contradiction. What we can do is show that the paradoxes of Section 1.1 do not occur in it, and that its parts are consistent relative to each other. Section 1.7 gives an example: the axioms without infinity have a model made of finite sets.

::: check chk:zfc-foundation-choice
1. Find all $\in$-minimal elements of $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$.
2. Why is $\{a, \{a\}\}$ never equal to $a$ under foundation?
3. Give a choice function for the set of all nonempty subsets of $\omega$ that does not use the axiom of choice.
:::
