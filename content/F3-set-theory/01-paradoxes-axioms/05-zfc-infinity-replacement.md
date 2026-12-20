---
title: Infinity and replacement
---

Each set that the axioms of Sections 1.3 and 1.4 give from $\emptyset$ is finite. Pairing, union and power set take finite sets to finite sets, and separation makes sets smaller. So none of these axioms gives an infinite set, and Section 1.7 shows that they cannot. This section adds two axioms. The axiom of infinity gives one infinite set. The axiom of replacement gives the image of a set under any function that a formula defines.

## Inductive sets and infinity

For a set $x$, let $S(x) = x \cup \{x\}$, the *successor* of $x$. It is a set by pairing and union. From $\emptyset$ the successor gives
$$ \emptyset, \quad S(\emptyset) = \{\emptyset\}, \quad S(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}, \quad \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}, \quad \dots $$
These sets have $0, 1, 2, 3, \dots$ elements. Chapter 2 makes them the natural numbers $0, 1, 2, 3, \dots$, with $n + 1 = S(n)$.

::: definition def:zfc-inductive (Inductive set)
A set $I$ is an **inductive set** if $\emptyset \in I$ and $S(x) \in I$ for each $x \in I$.
:::

::: lean def:zfc-inductive
:::

An inductive set contains $\emptyset$, $S(\emptyset)$, $S(S(\emptyset))$, and so on. These sets are all different (@exr:zfc-successors-differ), so an inductive set is infinite. Nothing in the axioms so far says that one exists.

::: definition def:zfc-infinity (Axiom of infinity)
The **axiom of infinity** states that there is an inductive set:
$$ \exists I \, \bigl( \emptyset \in I \wedge \forall x \, (x \in I \to S(x) \in I) \bigr) . $$
:::

::: lean def:zfc-infinity
:::

In the formula, $\emptyset \in I$ stands for $\exists e \, (e \in I \wedge \forall z \, \neg (z \in e))$, and $S(x) \in I$ for a formula of the same kind. An inductive set can have more elements than the sets $\emptyset, S(\emptyset), \dots$. The least inductive set has no others. It is the intersection of all inductive sets, which is a set by @prop:zfc-intersection-set: choose one inductive set $I$, and let
$$ \omega = \{x \in I : x \in J \text{ for each inductive set } J\} . $$
Chapter 2 proves that $\omega$ is inductive, that it is contained in every inductive set, and that it is the set $\mathbb{N}$ of F1, with its induction principle. Here we need only its existence.

## Replacement

Let $A$ be a set and $F$ a class function, given by a formula $\psi(x, y)$ such that for each $x \in A$ there is exactly one $y$ with $\psi(x, y)$. We write $F(x)$ for this $y$. Is the image $F[A] = \{F(x) : x \in A\}$ a set? The axioms so far do not say so. Separation needs a set that contains all the values $F(x)$, and nothing gives one.

::: definition def:zfc-replacement (Axiom schema of replacement)
The **axiom schema of replacement** has one axiom for each formula $\psi(x, y, p_1, \dots, p_k)$ in which $B$ is not free. It says: for all $p_1, \dots, p_k$ and $A$, if each $x \in A$ has exactly one $y$ with $\psi(x, y, p_1, \dots, p_k)$, then some set $B$ contains this $y$ for each $x \in A$.
:::

::: lean def:zfc-replacement
:::

With separation, $B$ gives the image $F[A] = \{y \in B : \exists x \in A \; \psi(x, y)\}$. So replacement says: the image of a set under a class function is a set. You replace each element $x$ of $A$ by $F(x)$, and the result is again a set. @fig:zfc-replacement shows the picture.

::: figure fig:zfc-replacement {fig=f3-zfc-replacement width=0.9}
Replacement. A class function $F$, given by a formula, sends each element of the set $A$ on the left to a set in the class $\mathbf{V}$ on the right. The values form the set $F[A]$, drawn with a boundary. Two elements of $A$ may have the same value, so $F[A]$ can have fewer elements than $A$, but never more.
:::

::: example ex:zfc-replacement-tower (A set that needs replacement)
Let $F(0) = \omega$ and $F(n + 1) = \mathcal{P}(F(n))$ for each $n \in \omega$. By replacement, the image $\{\omega, \mathcal{P}(\omega), \mathcal{P}(\mathcal{P}(\omega)), \dots\}$ is a set, and its union is a set that is larger than each $\mathcal{P}^n(\omega)$. To use replacement we need a formula $\psi(n, y)$ that says "$y = F(n)$". Chapter 2 writes it with the recursion theorem: $y = F(n)$ when there is a function $f$ with domain $S(n)$, $f(0) = \omega$, $f(k + 1) = \mathcal{P}(f(k))$ for each $k < n$, and $f(n) = y$. Without replacement, the axioms of Zermelo do not prove that this set exists (@exr:zfc-fraenkel).
:::

Replacement is the axiom that the letter F in ZFC stands for. It also contains two earlier axioms.

::: proposition prop:zfc-replacement-separation (Separation from replacement)
Each axiom of separation follows from the axioms of replacement and the existence of $\emptyset$.
:::

::: proof
Let $A$ be a set and $\varphi(x)$ a formula. If no $x \in A$ satisfies $\varphi$, then $\{x \in A : \varphi(x)\} = \emptyset$. Otherwise, fix $a \in A$ with $\varphi(a)$, and let
$$ \psi(x, y) \;=\; (\varphi(x) \wedge y = x) \vee (\neg \varphi(x) \wedge y = a) . $$
For each $x \in A$ there is exactly one such $y$: the set $x$ itself if $\varphi(x)$, and $a$ otherwise. So $\psi$ defines a class function $F$ on $A$. Its image $F[A]$ contains each $x \in A$ with $\varphi(x)$, and the value $a$, which also satisfies $\varphi$. It contains nothing else. So $F[A] = \{x \in A : \varphi(x)\}$, and this is a set by replacement.
:::

::: lean prop:zfc-replacement-separation
:::

::: proposition prop:zfc-pairing-from-replacement (Pairing from replacement)
The axiom of pairing follows from the axioms of replacement, power set and the existence of $\emptyset$.
:::

::: proof
The set $\mathcal{P}(\mathcal{P}(\emptyset)) = \{\emptyset, \{\emptyset\}\}$ has two elements. Let $a$ and $b$ be sets, and let $\psi(x, y)$ be $(x = \emptyset \wedge y = a) \vee (x \ne \emptyset \wedge y = b)$. It defines a class function on $\{\emptyset, \{\emptyset\}\}$ with the values $a$ and $b$, so by replacement $\{a, b\}$ is a set.
:::

::: lean prop:zfc-pairing-from-replacement
:::

So separation and pairing are not needed as axioms once we have replacement. Most books keep them, because they are easy to use and because they show what each part of the theory does. @fig:zfc-axiom-map shows which axioms prove which.

::: figure fig:zfc-axiom-map {fig=f3-zfc-axiom-map width=0.9}
Which axioms prove which. An arrow from a group of axioms to an axiom says that the group proves it. Replacement with the empty set proves separation, and replacement with power set proves pairing. Separation with any set proves the empty set. Infinity and union do not follow from the others.
:::

::: check chk:zfc-infinity-replacement
1. Write out $S(S(S(\emptyset)))$, and count its elements.
2. Is the set $\{\emptyset, \{\emptyset\}\}$ inductive? Give a reason.
3. Let $F(x) = \{x\}$. What is $F[\{\emptyset, \{\emptyset\}\}]$? Does it need replacement, or do pairing and union suffice?
:::
