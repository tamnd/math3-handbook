---
title: What 16 sets know
---

The stage $V_4$ of the cumulative hierarchy has 16 elements. Imagine that these 16 sets are the whole world. Somebody who lives there knows the relation $\in$ between them and nothing else. Which axioms of set theory does this person believe?

## A world with 16 sets

Recall the stages: $V_0 = \emptyset$ and $V_{n+1} = \mathcal{P}(V_n)$ (@def:cum-stage). They have 0, 1, 2, 4 and 16 elements for $n = 0, 1, 2, 3, 4$. The elements of $V_3$ are
$$ 0 = \emptyset, \quad 1 = \{0\}, \quad \{1\}, \quad 2 = \{0, 1\} , $$
and the elements of $V_4$ are the 16 subsets of $V_3$. @fig:absm-opening shows all of them as dots.

::: figure fig:absm-opening {fig=f9-absm-opening width=0.95}
The stages $V_0$ to $V_4$ as rows of dots. Each row contains the row below it, and the new sets of a stage are filled. The ring marks the two elements $a = V_3$ and $b = \{V_2\}$ of $V_4$. The pair $\{a, b\}$ is the hollow square above. It has the rank 4, so it lies outside $V_4$.
:::

*Extensionality is true in $V_4$.* Let two of the 16 sets have the same elements in $V_4$. Each element of an element of $V_4$ is in $V_4$ too. So the two sets have the same elements, and they are equal. A person in $V_4$ can tell the 16 sets apart by looking at their elements.

*Foundation is true in $V_4$.* Each nonempty set among the 16 has an element with which it has no element in common, and this element is in $V_4$.

*Pairing is false in $V_4$.* The axiom asks for a set $c$ with $a \in c$ and $b \in c$, for any two sets $a$ and $b$. Let us count. There are $16 \cdot 15 / 2 = 120$ pairs $\{a, b\}$ with $a \ne b$, and 16 sets $\{a, a\} = \{a\}$. This makes 136 sets. Which of them are elements of $V_4$? The set $\{a, b\}$ is an element of $V_4$ exactly when $a$ and $b$ are in $V_3$. Since $V_3$ has 4 elements, there are $6 + 4 = 10$ such sets. The other 126 pairs are outside. A person in $V_4$ sees the sets $V_3$ and $\{V_2\}$ and finds no set that contains both.

So the person believes extensionality and foundation, and does not believe pairing. The sentence did not change, but the world did. Pairing is true in $\mathbf{V}$, and it is false in $V_4$, since "there is a set $c$" now means "there is a set $c$ among the 16".

::: check chk:absm-opening
1. How many of the pairs $\{a, b\}$ with $a, b \in V_3$ are elements of $V_3$? Count the pairs with $a = b$ too.
2. Is the sentence "there is a set with exactly three elements" true in $V_3$? Is it true in $V_4$?
3. Find two different elements of $\{0, 1, 2, \{0, 2\}\}$ that have the same elements in the set $\{0, 1, \{0, 2\}\}$.
:::

## The large question

The 16 sets are too few for mathematics. Now take a set $M$ that is countable and transitive, and in which many axioms of ZFC are true. Section 1.7 proves that for each finite list of the axioms such a set exists. So $M$ can satisfy all the axioms that a mathematician uses in a whole life. A person who lives in $M$ does algebra and analysis there. The person proves the theorem of Cantor: the real line is not countable.

But $M$ is countable. So it contains only countably many real numbers, and from outside we can write them in one list $r_0, r_1, r_2, \dots$ The person in $M$ claims that no such list exists. Both of us are right. The words "there is no list" mean for the person that no list is an element of $M$. And our list is not in $M$.

What else does $M$ not know? At least one real number is missing in $M$, since we can apply Cantor's diagonal to our list. The set that $M$ calls "the set of all subsets of $\omega$" is not the true one, and the ordinal that $M$ calls $\omega_1$ is countable. But $M$ is not wrong about everything. It has the correct number $\omega$, the correct sum of two ordinals, and the correct answer to the question if a given relation is a well-order.

This chapter finds the line between the two kinds of notions. It is the first tool of the book. In Chapters 4 to 6 we add a new real number to such a set $M$ and get a larger model $M[G]$. Then we must know at each step which statements about the elements of $M$ stay true.

The chapter works with four questions.

1. What does "true in $M$" mean, and what does it prove about consistency? (Section 1.2)
2. When is an axiom true in a transitive class? (Section 1.3)
3. Which notions keep their meaning in a transitive model? (Sections 1.4 and 1.5)
4. Where do models come from? (Sections 1.6 to 1.8)

Section 1.9 gives the questions of this section to a computer.
