---
title: Russell's paradox
---

In this chapter we formed sets in the form $\{x \in A \mid P(x)\}$, always inside a set $A$ that we had before. Why not drop the $A$ and form $\{x \mid P(x)\}$, the set of all objects with the property $P$? Gottlob Frege built his foundations of mathematics on this rule. In 1901 Bertrand Russell found that the rule leads to a contradiction, and he told Frege in a letter of June 1902.

## The argument

Most sets are not elements of themselves. The set $\{1, 2\}$ is not an element of $\{1, 2\}$, since its elements are numbers. But if every collection were a set, there would be a set of all sets, and it would be an element of itself. So the property "$x \notin x$" makes sense, and Russell asked about the collection of the sets with this property:
$$ R = \{x \mid x \notin x\} . $$
Is $R$ an element of $R$? If $R \in R$, then $R$ has the property of the elements of $R$, so $R \notin R$. If $R \notin R$, then $R$ has the property, so $R \in R$. Both answers lead to their own negation.

::: theorem thm:russell (Russell's paradox)
There is no set $R$ such that, for each set $x$, $x \in R$ if and only if $x \notin x$.
:::

::: proof
Suppose that such a set $R$ exists. The property holds for each set $x$, so it holds for $x = R$: $R \in R$ if and only if $R \notin R$. A statement of the form "$P$ if and only if not $P$" is false whether $P$ is true or false. This is a contradiction, so no such set exists.
:::

::: lean thm:russell
:::

The theorem is a proof by contradiction of the kind of Chapter 3, and nothing in it is a trick. The paradox lies only in the expectation that every property gives a set. The theorem says that the property "$x \notin x$" does not.

There is a story with the same logic. A village has one barber, who shaves exactly those men of the village who do not shave themselves. Does the barber shave himself? If he does, he must not, and if he does not, he must. The way out is the same: no village has such a barber.

## The diagonal

@fig:russell-table shows the argument as a table. Take some sets $s_1, s_2, s_3, \dots$, and write a 1 in row $i$ and column $j$ when $s_i \in s_j$, and a 0 when not. Column $j$ then lists the elements of $s_j$. The diagonal, where row and column have the same number, says which sets are elements of themselves. The collection $R$ would have the column that we get when we flip each entry of the diagonal. This column differs from column $j$ in row $j$, for each $j$. So $R$ is none of the sets in the table, and this holds for every table of sets.

::: figure fig:russell-table {fig=f1-russell-table width=0.6}
A table of membership: the entry in row $s_i$ and column $s_j$ is 1 when $s_i \in s_j$. The diagonal (marked) records which sets are elements of themselves. The column $R$ is the diagonal with 0 and 1 exchanged, so it differs from each column $s_j$ in row $s_j$.
:::

The same diagonal idea appears again in Chapter 10. There Cantor's theorem shows that no function from a set $A$ onto $\mathcal{P}(A)$ exists, and the proof flips a diagonal in the same way.

## How mathematics avoids the paradox

Two answers to Russell's paradox are in use, and both are present in this book.

The first answer is the one of Ernst Zermelo, in 1908. His axioms allow $\{x \in A \mid P(x)\}$ for a set $A$ that we already have, but not $\{x \mid P(x)\}$. This rule is the axiom of separation: a property can pick elements out of a set, but it cannot collect objects from nowhere. Other axioms then say which sets exist: the empty set, $\mathbb{N}$, the union and the power set of a set, and so on. With separation, Russell's argument proves something useful: for each set $A$, the set $\{x \in A \mid x \notin x\}$ is not an element of $A$. So no set contains all sets (@exr:sets-no-universal-set).

The second answer is type theory, which Russell himself proposed in 1908. Each object has a type, such as "natural number", "real number" or "set of natural numbers", and a set of type "set of $T$" holds only objects of type $T$. Then $x \in x$ is not a false statement but a statement that cannot be written, as the type of $x$ cannot be both $T$ and "set of $T$". Lean, the proof assistant of this book, works in a type theory. There a set of natural numbers has the type `Set ℕ`, and it is the same thing as a property of natural numbers.

In practice the two answers agree with the habit of this chapter. Each set that we build lives inside a set that we had before: a set of numbers inside $\mathbb{R}$, a set of pairs inside $A \times B$, a set of subsets inside $\mathcal{P}(A)$. Then no paradox can arise. The volume on logic and the foundations of mathematics returns to Zermelo's axioms and to type theory in detail.

::: check chk:sets-russell
1. In the table of @fig:russell-table, is $s_2 \in s_2$? Is $s_2$ an element of the collection $R$?
2. Let $A = \{\varnothing, \{\varnothing\}\}$. Find $\{x \in A \mid x \notin x\}$ and check that it is not an element of $A$.
3. Suppose the barber of the story is a woman, and the rule speaks only of the men of the village. Why is there no contradiction now?
:::
