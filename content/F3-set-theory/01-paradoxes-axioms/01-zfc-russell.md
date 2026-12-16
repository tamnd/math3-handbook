---
title: Naive comprehension and Russell's paradox
---

Take the property "$x$ is a natural number greater than 5". It defines the set $\{6, 7, 8, \dots\}$. Take the property "$x$ is a set with two elements". Does it define a set? In F1 the answer seemed to be yes, since each property seemed to define the set of the objects that have it. This section shows that the answer is no, and that the reason is not a detail. Some properties define no set at all.

## The rule of comprehension

The first writers on sets, Cantor and Frege, used sets as the extensions of properties. The rule that they used is called comprehension.

> *Naive comprehension.* For each property $P(x)$ there is a set $\{x : P(x)\}$ whose elements are exactly the objects $x$ that have the property $P$.

The rule is natural, and most of the sets of F1 come from it. The set $\{x \in \mathbb{R} : x^2 < 2\}$ comes from the property "$x$ is a real number and $x^2 < 2$". The empty set comes from the property "$x \ne x$". If the rule were true, it would give one tool for all of set theory.

The rule is not true. In June 1902 Bertrand Russell wrote to Gottlob Frege that it leads to a contradiction, and Frege replied that the foundation of his work on arithmetic was gone [@vanheijenoort1967]. F1 proved the contradiction as @thm:russell. We prove it again here, in the form that this chapter uses.

## Russell's paradox

::: example ex:zfc-russell-set (The Russell collection)
Let $R$ be the collection of all sets $x$ with $x \notin x$. Most sets that you know are in $R$. The set $\{1, 2\}$ is not one of its own elements, so $\{1, 2\} \in R$. The set $\mathbb{N}$ is not a natural number, so $\mathbb{N} \in R$. A set $x$ with $x \in x$ would be strange, and no set of F1 is one. But comprehension does not forbid such sets, and it says that $R$ is a set.
:::

Now ask if $R \in R$. @fig:zfc-russell shows the two cases.

- If $R \in R$, then $R$ has the property that defines $R$, so $R \notin R$.
- If $R \notin R$, then $R$ has the property "$x \notin x$", so $R \in R$.

Each case leads to the other, so $R \in R$ if and only if $R \notin R$. This is a contradiction. So comprehension is false: the property "$x \notin x$" defines no set. This argument is **Russell's paradox**.

::: figure fig:zfc-russell {fig=f3-zfc-russell width=0.85}
The two cases of Russell's paradox. Left: if $R$ is inside the collection $R$, then it fails the test $x \notin x$, so it must be outside. Right: if $R$ is outside, it passes the test, so it must be inside. The arrows go round, and neither case is stable.
:::

The proof uses no fact about sets. It uses only the logic of a relation $\in$. Suppose that some $r$ has the property that, for every $x$, $x \in r$ if and only if $x \notin x$. Take $x = r$: then $r \in r$ if and only if $r \notin r$, which is false. So no $r$ has this property. The same argument shows that no barber shaves exactly the people who do not shave themselves. We use this form of the argument in @thm:zfc-no-universal-set, and Section 1.8 writes it in Lean.

## Cantor's paradox

Cantor's theorem gives a second paradox. By @thm:cantor-power-set, no set $A$ has a surjection onto its power set $\mathcal{P}(A)$. Suppose that comprehension gives the set $U = \{x : x = x\}$ of all sets. Each subset of $U$ is a set, so it is an element of $U$, and $\mathcal{P}(U) \subseteq U$. Then the map that sends $x$ to $x$ when $x \subseteq U$, and to $\emptyset$ otherwise, is a surjection from $U$ onto $\mathcal{P}(U)$. This contradicts Cantor's theorem. Cantor described a paradox of this kind in a letter to Dedekind of 1899, which is translated in van Heijenoort's source book [@vanheijenoort1967]. Each set is a subset of $U$, so the map sends each $x$ to $x$. The proof of Cantor's theorem then builds the diagonal set $\{x \in U : x \notin x\}$, which is Russell's set $R$. So the two paradoxes are one argument.

## The Burali-Forti paradox

There is a third paradox, about the ordinals, which Chapter 3 defines. The ordinals are well ordered by size. If they formed a set, that set would be an ordinal larger than each ordinal, so larger than itself. This is the Burali-Forti paradox. We state it here only to name it, and Chapter 3 proves it in full. It shows that the collection of all ordinals is not a set.

## The way out

The three paradoxes have one source. Each of them takes a collection that is too large, the collection of all sets with some property, and treats it as a set. Zermelo's axioms of 1908 [@zermelo1908] remove the source. They allow you to form $\{x : P(x)\}$ only when you cut it out of a set $A$ that you already have:
$$ \{x \in A : P(x)\} . $$
This is the axiom of separation of Section 1.3. The other axioms say that some sets exist: the empty set, pairs, unions, power sets, an infinite set, and images. With this rule, Russell's argument no longer gives a contradiction. It gives a theorem: for each set $A$, the set $\{x \in A : x \notin x\}$ is not an element of $A$. So no set contains all sets (@thm:zfc-no-universal-set).

There is a second way out, which Russell proposed in 1908 [@russell1908]. Each object gets a type, and a set may contain only objects of a lower type, so the question "$x \in x$?" cannot be asked. The type theory of Lean comes from this idea, and Section 1.8 shows how it treats sets. This book follows Zermelo, and its sets all live in one universe with one relation $\in$.

::: check chk:zfc-russell
1. Let $A = \{1, \{1\}, \{\{1\}\}\}$. Which elements $x$ of $A$ satisfy $x \in A$ and $x \notin x$? Is the set $\{x \in A : x \notin x\}$ an element of $A$?
2. In the barber form of the argument, what plays the role of $r$, and what plays the role of $x \in y$?
3. Why does the diagonal set in the proof of Cantor's theorem, for the map in the text, equal Russell's set?
:::
