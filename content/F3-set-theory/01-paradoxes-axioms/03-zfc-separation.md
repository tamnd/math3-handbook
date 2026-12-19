---
title: Extensionality, separation and the empty set
---

Is $\{1, 2\}$ the same set as $\{2, 1, 1\}$? In F1 the answer was yes, since a set is determined by its elements (@prop:extensionality). In ZFC this is the first axiom. The second axiom is the safe form of comprehension of Section 1.1. With these two axioms we get the empty set, intersections and differences, and the first theorem of set theory: there is no set of all sets.

## Extensionality

::: definition def:zfc-extensionality (Axiom of extensionality)
The **axiom of extensionality** states that two sets with the same elements are equal:
$$ \forall a \, \forall b \, \bigl( \forall x \, (x \in a \leftrightarrow x \in b) \to a = b \bigr) . $$
:::

::: lean def:zfc-extensionality
:::

The converse, that equal sets have the same elements, is a law of logic: equal objects have the same properties. So a set is determined by its elements, and nothing else about it counts: not the order in which we list them, and not how often we list them. The sets $\{1, 2\}$ and $\{2, 1, 1\}$ have the same elements, so they are equal.

Extensionality is the tool for proving that two sets are equal. To show $a = b$, you show $a \subseteq b$ and $b \subseteq a$. This is the method of F1, Section 4.2, and now it rests on an axiom.

## Separation

::: definition def:zfc-separation (Axiom schema of separation)
For each formula $\varphi(x, p_1, \dots, p_k)$ in which $b$ is not free, the **axiom schema of separation** has the axiom
$$ \forall p_1 \dots \forall p_k \, \forall A \, \exists b \, \forall x \, \bigl( x \in b \leftrightarrow (x \in A \wedge \varphi(x, p_1, \dots, p_k)) \bigr) . $$
:::

::: lean def:zfc-separation
:::

The axiom for $\varphi$ says that, for each set $A$ and each choice of the parameters, the class $\{x \in A : \varphi(x)\}$ is a set. By extensionality this set is unique, and we write it $\{x \in A : \varphi(x)\}$. The difference from naive comprehension is the set $A$. Separation does not form the collection of all sets with a property. It cuts the sets with the property out of a set that you already have. @fig:zfc-separation shows the difference.

::: figure fig:zfc-separation {fig=f3-zfc-separation width=0.9}
Left: separation. Inside a given set $A$, the elements that satisfy $\varphi$ form the set $\{x \in A : \varphi(x)\}$, drawn shaded. Right: naive comprehension takes the sets with the property $\varphi$ from the class $\mathbf{V}$ of all sets, which has no boundary, and the result need not be a set.
:::

Separation is a schema: one axiom for each formula $\varphi$. A theory with infinitely many axioms is no problem. A proof is finite, so it uses only finitely many of them.

## The empty set

Separation needs a set to start from. The logic of this book assumes that there is at least one object, and the axiom of infinity in Section 1.5 gives a set too. So some set $A$ exists.

::: proposition prop:zfc-empty-unique (The empty set)
There is exactly one set with no elements.
:::

::: proof
Let $A$ be a set. By separation with the formula $x \ne x$, the set $e = \{x \in A : x \ne x\}$ exists. Each $x$ satisfies $x = x$, so $e$ has no element. If $e'$ is another set with no element, then $e$ and $e'$ have the same elements, and $e = e'$ by extensionality.
:::

::: lean prop:zfc-empty-unique
:::

We write $\emptyset$ for this set. The proof shows a pattern that occurs often. An axiom gives a set with a property, and extensionality makes the set unique, so that we can give it a name.

## Intersections and differences

For sets $A$ and $B$, separation gives
$$ A \cap B = \{x \in A : x \in B\}, \qquad A \setminus B = \{x \in A : x \notin B\} . $$
Both are subsets of $A$. The union $A \cup B$ is not of this form, since its elements need not lie in one given set. Section 1.4 gets it from the axiom of union.

Separation also gives the intersection of a nonempty set of sets. If $\mathcal{F}$ is a set and $\mathcal{F} \ne \emptyset$, its intersection is the class of the sets that are in every member of $\mathcal{F}$.

::: proposition prop:zfc-intersection-set (The intersection of a set of sets)
Let $\mathcal{F}$ be a nonempty set. Then the class $\bigcap \mathcal{F} = \{x : \forall F \in \mathcal{F} \; x \in F\}$ is a set.
:::

::: proof
Choose $A \in \mathcal{F}$. Each $x$ in the class is in $A$. So the class equals $\{x \in A : \forall F \in \mathcal{F} \; x \in F\}$, which is a set by separation with the parameter $\mathcal{F}$.
:::

::: lean prop:zfc-intersection-set
:::

The proof does not work for $\mathcal{F} = \emptyset$. Each set $x$ satisfies "$x \in F$ for every $F \in \emptyset$", so $\bigcap \emptyset$ would be the class of all sets. By the next theorem, that class is not a set.

## There is no set of all sets

::: theorem thm:zfc-no-universal-set (No set of all sets)
For each set $A$, the set $\{x \in A : x \notin x\}$ is not an element of $A$. So no set contains every set, and the class $\mathbf{V}$ of all sets is a proper class.
:::

::: proof
Let $r = \{x \in A : x \notin x\}$, which is a set by separation. Suppose that $r \in A$. If $r \in r$, then $r$ is in $A$ and satisfies $x \notin x$, so $r \notin r$. If $r \notin r$, then $r$ is in $A$ and satisfies $x \notin x$, so $r \in r$. Both cases are false, so $r \notin A$. If some set $U$ contained every set, then $r = \{x \in U : x \notin x\}$ would be an element of $U$, which the first part of the proof excludes.
:::

::: lean thm:zfc-no-universal-set
:::

This is Russell's argument, now with a set $A$ in it. With naive comprehension the argument was a contradiction. With separation it is a theorem: each set misses some set. In this way the axioms turn each paradox of Section 1.1 into a proof that some class is proper.

::: example ex:zfc-separation-small (A small case)
Let $A = \{\emptyset, \{\emptyset\}\}$. Neither element is a member of itself, so $r = \{x \in A : x \notin x\} = A$. Indeed $A \notin A$, since $A$ has two elements and neither of them is $A$. The theorem says the same for each set: some set, here $A$ itself, is not in $A$.
:::

::: check chk:zfc-separation
1. Use extensionality to show that $\{a, a\} = \{a\}$, where $\{a\}$ is the set whose only element is $a$.
2. Write $A \setminus (A \setminus B)$ as a set given by separation from $A$, and show that it equals $A \cap B$.
3. Let $\mathcal{F} = \{\{1, 2, 3\}, \{2, 3, 4\}, \{3, 4, 5\}\}$. Compute $\bigcap \mathcal{F}$.
:::
