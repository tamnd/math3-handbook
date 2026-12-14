---
title: Exercises
---

::: exercise exr:sets-list-elements {level=1}
List the elements of each set.

1. $\{x \in \mathbb{Z} \mid \lvert x \rvert \leq 2\}$.
2. $\{x \in \mathbb{R} \mid x^2 = 2x\}$.
3. $\{3k + 1 \mid k \in \{0, 1, 2, 3\}\}$.
4. $\{n \in \mathbb{N} \mid n \text{ divides } 30 \text{ and } n \text{ is odd}\}$.
5. $\{x \in \mathbb{N} \mid x + 5 = 2\}$.
:::

::: exercise exr:sets-member-or-subset {level=1}
Let $A = \{1, \{1\}, \{2, 3\}\}$. True or false?

1. $1 \in A$.
2. $\{1\} \in A$ and $\{1\} \subseteq A$.
3. $2 \in A$.
4. $\{2, 3\} \subseteq A$.
5. $\varnothing \in A$ and $\varnothing \subseteq A$.
6. $\lvert A \rvert = 3$.
:::

::: exercise exr:sets-operations-compute {level=1}
Let $U = \{1, 2, \dots, 12\}$, $A = \{n \in U \mid n \text{ is even}\}$, $B = \{n \in U \mid n \text{ divides } 12\}$ and $C = \{n \in U \mid n \geq 8\}$. Find $A \cap B$, $A \cup C$, $B \setminus A$, $C^{c}$, $(A \cup B)^{c}$ and $A \cap B \cap C$.
:::

::: exercise exr:sets-intervals {level=1}
Write each set as an interval or a union of intervals.

1. $[-1, 4) \cap (2, 6]$.
2. $[-1, 4) \cup (2, 6]$.
3. $[-1, 4) \setminus (2, 6]$.
4. The complement of $(0, 1]$ in $\mathbb{R}$.
5. $\{x \in \mathbb{R} \mid x^2 > 4\}$.
:::

::: exercise exr:sets-power-set-compute {level=1}
1. List the elements of $\mathcal{P}(\{a, b, c\})$.
2. List the elements of $\mathcal{P}(\varnothing)$ and of $\mathcal{P}(\mathcal{P}(\varnothing))$.
3. How many elements do $\mathcal{P}(\{1, 2, 3, 4, 5\})$ and $\mathcal{P}(\mathcal{P}(\{1, 2\}))$ have?
:::

::: exercise exr:sets-product-compute {level=1}
Let $A = \{1, 2\}$ and $B = \{x, y, z\}$.

1. List the elements of $A \times B$ and of $B \times A$.
2. List the elements of $A \times A$, and give $\lvert A \times B \times A \rvert$.
3. Find $(A \times B) \cap (B \times A)$.
:::

::: exercise exr:sets-union-subset {level=2}
Let $A$ and $B$ be sets. Prove that $A \subseteq B$ if and only if $A \cup B = B$.
:::

::: exercise exr:sets-difference-laws {level=2}
Let $A$, $B$ and $C$ be sets. Prove, by element chasing:

1. $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$;
2. $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$;
3. $A \setminus (A \setminus B) = A \cap B$.
:::

::: exercise exr:sets-false-laws {level=2}
Each formula is false for some sets. Find sets that show this, and draw a Venn diagram that explains the error.

1. $(A \setminus B) \cup B = A$.
2. $A \cup (B \cap C) = (A \cup B) \cap C$.
3. $A \setminus (B \setminus C) = (A \setminus B) \setminus C$.
4. If $A \cup C = B \cup C$, then $A = B$.
:::

::: exercise exr:sets-power-set-laws {level=2}
Let $A$ and $B$ be sets.

1. Prove that $A \subseteq B$ if and only if $\mathcal{P}(A) \subseteq \mathcal{P}(B)$.
2. Prove that $\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$.
3. Prove that $\mathcal{P}(A) \cup \mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$, and show by an example that the two sets can differ.
:::

::: exercise exr:sets-product-laws {level=2}
Let $A$, $B$ and $C$ be sets. Prove that $A \times (B \cup C) = (A \times B) \cup (A \times C)$ and $A \times (B \cap C) = (A \times B) \cap (A \times C)$. Draw the first law with a grid as in @fig:product-grid.
:::

::: exercise exr:sets-lean-laws {level=2 lean=true}
In Lean with Mathlib, a set `A : Set α` is a property of the objects of the type `α`, and `x ∈ A` is that property at `x`. Two sets are equal when they have the same elements: this is the lemma `Set.ext`, the rule of @prop:extensionality.

1. Prove the first distributive law of @prop:distributive-sets for sets `A B C : Set α`. Start with `ext x` to reduce the equality to an `↔` for one element `x`.
2. Prove the first of De Morgan's laws of @thm:de-morgan-sets, where Lean writes the complement of `A` as `Aᶜ`.
:::

::: exercise exr:sets-symmetric-difference {level=3}
The symmetric difference of two sets is $A \mathbin{\triangle} B = (A \setminus B) \cup (B \setminus A)$, the set of the elements that are in exactly one of $A$ and $B$.

1. Compute $\{1, 2, 3, 4\} \mathbin{\triangle} \{3, 4, 5\}$, and shade $A \mathbin{\triangle} B$ in a Venn diagram.
2. Prove that $A \mathbin{\triangle} B = (A \cup B) \setminus (A \cap B)$, $A \mathbin{\triangle} \varnothing = A$ and $A \mathbin{\triangle} A = \varnothing$.
3. Prove that $(A \mathbin{\triangle} B) \mathbin{\triangle} C = A \mathbin{\triangle} (B \mathbin{\triangle} C)$.
4. Show that $A \mathbin{\triangle} X = B$ has exactly one solution $X$ for given sets $A$ and $B$.
:::

::: exercise exr:sets-interval-families {level=3}
Find each union or intersection, and prove your answer by two inclusions.

1. $\bigcup_{n=1}^{\infty} [\tfrac1n, 2 - \tfrac1n]$.
2. $\bigcap_{n=1}^{\infty} (-\tfrac1n, \tfrac1n)$.
3. $\bigcap_{n=1}^{\infty} [n, \infty)$.
4. $\bigcup_{n=1}^{\infty} [-n, n]$ and $\bigcap_{n=1}^{\infty} (1 - \tfrac1n, 1 + \tfrac1n)$.
:::

::: exercise exr:sets-kuratowski {level=3}
Define $(a, b) = \{\{a\}, \{a, b\}\}$ as in @rem:sets-kuratowski. Prove that $\{\{a\}, \{a, b\}\} = \{\{c\}, \{c, d\}\}$ holds exactly when $a = c$ and $b = d$. Treat the cases $a = b$ and $a \neq b$ apart. Then show that the simpler choice $\{a, \{b\}\}$ fails: find $a$, $b$, $c$, $d$ with $\{a, \{b\}\} = \{c, \{d\}\}$ but $(a, b) \neq (c, d)$.
:::

::: exercise exr:sets-count-union {level=3}
For finite sets, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$.

1. Prove this rule. Write $A \cup B$ as the union of the disjoint sets $A \setminus B$, $A \cap B$ and $B \setminus A$.
2. Find the rule for $\lvert A \cup B \cup C \rvert$, with the regions of @fig:venn-three.
3. How many integers from 1 to 1000 are divisible by 2, by 3 or by 5?
:::

::: exercise exr:sets-power-set-induction {level=3 lean=true}
Prove @prop:sets-power-set-size in a second way. Let $A$ have $n + 1$ elements, and fix one element $a \in A$. Split the subsets of $A$ into those that contain $a$ and those that do not. Show that each group has as many members as $\mathcal{P}(A \setminus \{a\})$. Conclude that $\lvert \mathcal{P}(A) \rvert = 2 \lvert \mathcal{P}(A \setminus \{a\}) \rvert$. Chapter 7 turns this step into a proof by induction. In Lean with Mathlib the result for a finite set `s : Finset α` is the lemma `Finset.card_powerset`; find it, and read its statement.
:::

::: exercise exr:sets-no-universal-set {level=4 source=vanheijenoort1967}
Russell's letter to Frege of 1902 [@vanheijenoort1967, pages 124 to 125] shows that Frege's rule leads to a contradiction. Use the axiom of separation of @sec:russell-paradox: for each set $A$ and each property $P$, $\{x \in A \mid P(x)\}$ is a set.

1. Let $A$ be a set, and let $R_A = \{x \in A \mid x \notin x\}$. Prove that $R_A \notin A$.
2. Conclude that no set contains every set as an element.
3. Prove that for each set $A$ there is a set that is not an element of $A$, and find one when $A = \{\varnothing\}$.
4. Explain why the collection of all sets with one element is not a set. (Show that from it, with the union of a set of sets, you could build a set of all sets.)
:::

## Talk about it

- Discuss with a partner why $\{1, 2\} = \{2, 1\}$ but $(1, 2) \neq (2, 1)$. Find three things in daily life where order matters and three where it does not.
- Explain to a friend the difference between $\in$ and $\subseteq$, with a box of boxes. Then ask them whether $\varnothing \in \varnothing$ and whether $\varnothing \subseteq \varnothing$.
- Discuss why a Venn diagram with three discs proves a law of three sets, and why four discs are not enough for four sets. Try to draw four sets with all sixteen regions.
- Teach someone the proof of $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ by two inclusions. Let them say at each step which law of logic or which definition it uses.
- A small project: search for the families of sets that a library or a shop uses, such as the books on each shelf or the items on each list. Write some of their unions and intersections, and find two that are disjoint.
