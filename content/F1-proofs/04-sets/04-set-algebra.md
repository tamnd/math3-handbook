---
title: The laws of set algebra
---

Numbers obey laws such as $a + b = b + a$ and $a(b + c) = ab + ac$. Sets obey laws of the same kind for $\cup$, $\cap$ and the complement. Each law of sets comes from a law of logic, because $\cup$ is built on "or", $\cap$ on "and", and the complement on "not". The method of proof is element chasing, with @prop:extensionality.

::: proposition prop:sets-basic-laws (First laws of union and intersection)
Let $A$, $B$ and $C$ be sets. Then:

1. $A \cup B = B \cup A$ and $A \cap B = B \cap A$;
2. $(A \cup B) \cup C = A \cup (B \cup C)$ and $(A \cap B) \cap C = A \cap (B \cap C)$;
3. $A \cup A = A$ and $A \cap A = A$;
4. $A \cup \varnothing = A$ and $A \cap \varnothing = \varnothing$;
5. $A \cap B \subseteq A \subseteq A \cup B$.
:::

::: proof
We prove the first law of part 2. The others follow in the same way from the matching laws of logic. For each $x$,
$$ x \in (A \cup B) \cup C \iff (x \in A \text{ or } x \in B) \text{ or } x \in C \iff x \in A \text{ or } (x \in B \text{ or } x \in C) \iff x \in A \cup (B \cup C) . $$
The first and the last step are the definition of the union, used twice. The middle step is the law $(P \lor Q) \lor R \iff P \lor (Q \lor R)$ of Chapter 1. So the two sets have the same elements, and they are equal.
:::

This proof is a chain of biconditionals, and it proves both inclusions at once. A chain of this kind is the shortest proof when each step is a law of logic. When a step needs more thought, two separate inclusions are clearer. The next proof shows both styles.

::: proposition prop:distributive-sets (Distributive laws)
Let $A$, $B$ and $C$ be sets. Then
$$ A \cap (B \cup C) = (A \cap B) \cup (A \cap C) \quad\text{and}\quad A \cup (B \cap C) = (A \cup B) \cap (A \cup C) . $$
:::

::: proof
We prove the first law by two inclusions.

Let $x \in A \cap (B \cup C)$. Then $x \in A$, and $x \in B$ or $x \in C$. We look at the two cases. If $x \in B$, then $x \in A$ and $x \in B$, so $x \in A \cap B$. If $x \in C$, then in the same way $x \in A \cap C$. In both cases $x \in (A \cap B) \cup (A \cap C)$.

Now let $x \in (A \cap B) \cup (A \cap C)$. Then $x \in A \cap B$ or $x \in A \cap C$. In the first case $x \in A$ and $x \in B$. Then $x \in B \cup C$, so $x \in A \cap (B \cup C)$. The second case is the same with $C$ in place of $B$. So the two sets are equal.

For the second law we use a chain. For each $x$,
$$ x \in A \cup (B \cap C) \iff P \lor (Q \land R) \iff (P \lor Q) \land (P \lor R) \iff x \in (A \cup B) \cap (A \cup C), $$
where $P$, $Q$ and $R$ are the statements $x \in A$, $x \in B$ and $x \in C$. The middle step is the distributive law of "or" over "and" from Chapter 1.
:::

The proof by two inclusions used a proof by cases: "$x \in B$ or $x \in C$" splits the argument into two parts. Most proofs about unions need cases in this way.

A Venn diagram helps you to guess a law and to check it. In @fig:venn-three, $B \cup C$ is the set of the regions 2 to 7, so $A \cap (B \cup C)$ consists of the regions 4, 5 and 7. On the right side, $A \cap B$ consists of the regions 4 and 7, and $A \cap C$ of the regions 5 and 7, so their union consists of the regions 4, 5 and 7. The two sides agree. This check is in fact a proof, because the eight regions cover all eight patterns of membership. It works like a truth table with eight rows. For four or more sets, discs cannot show all the patterns, and then the logic of the proof above is safer than a picture.

## De Morgan's laws

Chapter 1 showed that "not ($P$ or $Q$)" means "(not $P$) and (not $Q$)", and that "not ($P$ and $Q$)" means "(not $P$) or (not $Q$)". These are De Morgan's laws for statements. For sets they say how the complement acts on unions and intersections.

::: theorem thm:de-morgan-sets (De Morgan's laws for sets)
Let $A$ and $B$ be subsets of a universal set $U$. Then
$$ (A \cup B)^{c} = A^{c} \cap B^{c} \quad\text{and}\quad (A \cap B)^{c} = A^{c} \cup B^{c} . $$
:::

::: proof
For each $x \in U$,
$$ x \in (A \cup B)^{c} \iff \text{not } (x \in A \text{ or } x \in B) \iff x \notin A \text{ and } x \notin B \iff x \in A^{c} \cap B^{c} . $$
The middle step is De Morgan's law for statements. The second law has the same proof with "and" and "or" exchanged.
:::

::: lean thm:de-morgan-sets
:::

@fig:de-morgan-sets shows the first law. In words: an element is outside the union when it is outside both sets. The same proof gives the laws with any set $C$ in place of $U$, as $C \setminus (A \cup B) = (C \setminus A) \cap (C \setminus B)$.

::: figure fig:de-morgan-sets {fig=f1-de-morgan-sets width=1.0}
De Morgan's law $(A \cup B)^{c} = A^{c} \cap B^{c}$. (a) The union of $A$ and $B$. (b) Its complement in $U$. (c) The complements of $A$ and of $B$, each in a light tint. The two tints overlap in the strong region, which is the region of (b).
:::

## Laws with inclusions

Some facts about sets are statements about inclusions. Here is a useful one.

::: proposition prop:sets-subset-intersection (Inclusion and intersection)
For sets $A$ and $B$, $A \subseteq B$ if and only if $A \cap B = A$.
:::

::: proof
Suppose $A \subseteq B$. By part 5 of @prop:sets-basic-laws, $A \cap B \subseteq A$. For the other inclusion, let $x \in A$. Then $x \in B$, since $A \subseteq B$, so $x \in A \cap B$. Thus $A \cap B = A$.

Conversely, suppose $A \cap B = A$, and let $x \in A$. Then $x \in A \cap B$, so $x \in B$. Thus $A \subseteq B$.
:::

The same fact holds for the union: $A \subseteq B$ if and only if $A \cup B = B$. You prove it in @exr:sets-union-subset.

## A false law

Not every formula that looks right is a law. Is $(A \cup B) \setminus B = A$ for all sets? Try $A = B = \{1\}$. The left side is $\{1\} \setminus \{1\} = \varnothing$, and the right side is $\{1\}$. So the formula is false, and one counterexample proves this. The correct law is $(A \cup B) \setminus B = A \setminus B$: removing $B$ also removes the part of $A$ inside $B$. A Venn diagram shows such errors at once, and it is a good habit to draw one before you try to prove a law.

::: check chk:sets-laws
1. Use the regions of @fig:venn-three to check $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$.
2. Prove $A \setminus B = A \cap B^{c}$ for subsets $A$ and $B$ of $U$, with a chain of biconditionals.
3. Is $A \setminus (B \setminus C) = (A \setminus B) \setminus C$ for all sets? Test $A = B = C = \{1\}$.
:::
