---
title: The method
---

The proof in Section 2.1 has four steps, and the content of the problem enters only in the last one. This section fixes the pattern, uses it for orders, and says what it cannot give.

## Four steps

@fig:cpct-steps shows the steps with the coloring in them.

::: figure fig:cpct-steps {fig=f8-cpct-steps width=0.95}
The four steps of a proof by compactness, with the coloring of a graph as the example. The picture leaves out the last part of each proof: from the model of all sentences we have to read off the object that we want.
:::

Each step answers a question.

1. *Which new symbols?* We need names for the parts of the object that we want, and usually names for the given elements.
2. *Which sentences?* They say everything about the object that we want to know, one small condition in each sentence.
3. *What does a finite part say?* It contains finitely many names. So it speaks about a finite piece of the problem.
4. *Which model satisfies the finite part?* Here we use the assumption, or a theorem on finite objects.

After the four steps the compactness theorem gives a model of all sentences. A condition that needs infinitely many formulas in one sentence does not fit into Step 2, as the coloring with infinitely many colors showed.

## Extending an order

A *partial order* on a set $X$ is taken in its strict form here: a transitive relation $<$ on $X$ with $x < x$ for no $x$. Two different elements can be incomparable. In a *linear order* they never are. A linear order $<'$ *extends* $<$ if $x < y$ implies $x <' y$.

::: lemma lem:cpct-finite-order (The finite case)
Each partial order on a finite set extends to a linear order on the same set.
:::

::: proof
We use induction on the number of elements. For the empty set there is nothing to do. Let $X$ be finite and nonempty. Then $X$ has a minimal element $m$: start with any element and go to a smaller one as long as there is one. No element comes twice, by transitivity, so this ends. By the hypothesis the order on $X \setminus \{m\}$ extends to a linear order there. Put $m$ before all other elements. This keeps all relations, since no element is smaller than $m$.
:::

::: theorem thm:cpct-order-extension (Extension to a linear order)
Let $<$ be a partial order on a set $X$. Then there is a linear order on $X$ that extends $<$.
:::

::: proof
*Step 1, the new symbols.* The language has a binary relation symbol $\prec$ and a constant $c_x$ for each $x \in X$.

*Step 2, the sentences.* Let $\Sigma$ contain the axioms of linear orders for $\prec$, the sentences $c_x \neq c_y$ for all $x \neq y$ in $X$, and the sentences $c_x \prec c_y$ for all $x, y$ in $X$ with $x < y$.

*Step 3, a finite part.* In a finite part of $\Sigma$ only finitely many constants occur. Let $Y \subseteq X$ be a finite set that contains the elements with these names. If $X$ is not empty, choose $Y$ nonempty.

*Step 4, a model of the finite part.* By @lem:cpct-finite-order there is a linear order $<_Y$ on $Y$ that extends the restriction of $<$ to $Y$. Take the structure $(Y, <_Y)$, let $c_x$ have the value $x$ for $x \in Y$, and give the other constants any value in $Y$. All sentences of the finite part are true.

By compactness $\Sigma$ has a model $\mathfrak{M}$. For $x, y \in X$ let $x <' y$ if $\mathfrak{M} \models c_x \prec c_y$. The values of the constants are different elements of a linear order. So two different elements of $X$ are comparable, and $<'$ is a linear order on $X$. It extends $<$ because of the last kind of sentences. For $X = \emptyset$ the claim is empty.
:::

The model can have many more elements than $X$. The theorem speaks about the set $X$ itself, and we get it because we restrict the order of the model to the names. This works for universal properties like transitivity. A property like density would be lost. F2 has the countable case in propositional logic (@ex:psc-order). For all sets the theorem is due to Szpilrajn, who published it in 1930 [@szpilrajn1930].

::: example ex:cpct-divisibility (Divisibility inside a linear order)
On the positive integers let $x < y$ mean that $x$ divides $y$ and $x \neq y$. The numbers 2 and 3 are incomparable. The usual order of the integers extends this partial order, because a divisor of $y$ is at most $y$. There are other extensions. Let $\Omega(n)$ be the number of prime factors of $n$, counted with multiplicity. Put $x$ before $y$ if $\Omega(x) < \Omega(y)$, or if $\Omega(x) = \Omega(y)$ and $x$ is smaller than $y$ in the usual order. The list begins with 1, then come all primes, then the products of two primes $4, 6, 9, 10, \dots$, and so on. If $x$ divides $y$ and $x \neq y$, then $\Omega(x) < \Omega(y)$, so this linear order extends divisibility too. In it the number 4 has infinitely many elements before it. @fig:cpct-extension shows the divisors of 12 with two linear orders.
:::

::: figure fig:cpct-extension {fig=f8-cpct-extension width=0.95}
Left: the divisors of 12, where a line leads up from a number to its multiples. Right: two linear orders that extend divisibility, with small numbers at the bottom. The first is the usual order, and in the second one 3 comes before 2 and 6 before 4. There are three more extensions, which the picture leaves out.
:::

If $x$ and $y$ are incomparable, we can choose which one comes first. Add the relation $x < y$ to the partial order, with all relations $u < w$ for $u \leq x$ and $y \leq w$. The result is again a partial order (check it, or see the answer to question 2 below), and the theorem extends it. So a partial order is the intersection of all linear orders that extend it.

## What the method does not give

*No construction.* The proof gives no rule that decides which one of two incomparable elements comes first. It shows that an order exists, and it uses the axiom of choice through the compactness theorem. For the subsets of $\mathbb{N}$, ordered by inclusion, a linear extension can be written down (question 3).

*No bound.* F2 proves with compactness that a sentence that is true in all fields of characteristic $0$ is true in all fields of characteristic $p$ for all large $p$ (@prop:lsk-char-p). The proof takes a finite part of a set of sentences, and it does not say how large $p$ must be. A bound must come from another argument, for example from an algorithm for the theory in question. Section 2.8 meets the same problem in the theorem of Ramsey.

::: check chk:cpct-method

1. Why does the proof of @thm:cpct-order-extension need the sentences $c_x \neq c_y$?
2. Let $x$ and $y$ be incomparable in a partial order. Add all pairs $(u, w)$ with $u \leq x$ and $y \leq w$. Why is no element smaller than itself in the new relation?
3. Write down a linear order on the set of all subsets of $\mathbb{N}$ that extends the inclusion.
:::
