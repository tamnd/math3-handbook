---
title: Exercises
---

::: exercise exr:qelm-between {level=1}
Eliminate the quantifiers in $\operatorname{DLO}$, and prove both directions.

1. $\exists x \, (x < a \wedge b < x)$
2. $\exists x \, (x < a \wedge x < b \wedge c < x \wedge \neg x = d)$
:::

::: exercise exr:qelm-two-points {level=1}
1. Eliminate the quantifier from $\exists x \, (\neg x = a \wedge \neg x = b)$ modulo $T_\infty$.
2. Do the same modulo the theory of sets with exactly two elements.
:::

::: exercise exr:qelm-binary-space {level=1}
Let $V$ be an infinite vector space over $\mathbb{F}_2$ and $v \in V$. List all subsets of $V$ that are definable over $\{v\}$. How many are there?
:::

::: exercise exr:qelm-three-x {level=1}
Solve $\exists x \, (a < 3x \wedge 3x < b)$ in $\mathbb{Z}$ by cases for the remainder of $a$ modulo $3$. Write the result as a quantifier-free formula of $\mathcal{L}_{\mathbb{Z}}$.
:::

::: exercise exr:qelm-integer-order {level=2}
1. Show that $\operatorname{Th}(\mathbb{Z}, <)$ does not eliminate quantifiers.
2. Add function symbols for $S(x) = x + 1$ and for its inverse $S^{-1}$. Show that the theory of $(\mathbb{Z}, <, S, S^{-1})$ eliminates quantifiers.
:::

::: exercise exr:qelm-first-element {level=2}
Let $T$ be the theory of dense linear orders with a first element and without a last one, in the language $\{<\}$. Show that $T$ does not eliminate quantifiers. Find a language with one more symbol in which it does.
:::

::: exercise exr:qelm-divisible {level=2}
Let $T$ be the theory of the torsion-free divisible abelian groups $G \neq 0$ in the language $\{+, -, 0\}$. Show that $T$ eliminates quantifiers. Show that $T$ is the model companion of the theory of torsion-free abelian groups.
:::

::: exercise exr:qelm-even {level=2}
Show that no quantifier-free formula defines the set of the even numbers in $(\mathbb{Z}, +, <, 0, 1)$, even with parameters.
:::

::: exercise exr:qelm-inductive {level=2}
Show that a model complete theory is inductive. Give an inductive theory that is not model complete.
:::

::: exercise exr:qelm-not-model-complete {level=2}
Give a complete theory that is not model complete. Hint: compare $\mathbb{Z}$ with the even numbers.
:::

::: exercise exr:qelm-fields {level=2}
Show that a field that is existentially closed for the theory of fields is algebraically closed.
:::

::: exercise exr:qelm-frobenius {level=2}
1. Find by elimination the largest number that is not $4x + 7y$ with integers $x, y \geq 0$.
2. Do the same for $ax + by$, where $a, b \geq 2$ have no common prime factor.
:::

::: exercise exr:qelm-equivalence {level=2}
1. Let $T$ be the theory of an equivalence relation $E$ with infinitely many classes, all of them infinite. Show that $T$ eliminates quantifiers and is complete.
2. Now let each class have exactly two elements. Eliminate the quantifier from $\exists x \, (E(x, a) \wedge \neg x = a \wedge \neg x = b)$.
:::

::: exercise exr:qelm-no-product {level=3}
Show that no formula of $\{+, -, 0, <\}$ with parameters defines the multiplication in $\mathbb{R}$. Hint: such a formula would define the parabola $y = x^2$. Look at a point of the parabola that lies on none of finitely many lines.
:::

::: exercise exr:qelm-dense-codense {level=3}
Let $T$ be the theory of dense linear orders without endpoints and with a unary predicate $P$, such that between two different points there is always a point in $P$ and a point outside $P$.

1. Give a countable model. Show that $T$ eliminates quantifiers and is complete.
2. Show that $T$ is the model companion of the theory of linear orders with a unary predicate.
:::

::: exercise exr:qelm-steps {level=3}
Let $\varphi$ be a formula after step 1 of @alg:qelm-cooper, with $n$ atomic formulas that contain $x$. The coefficients of $x$ have an absolute value of at most $A$, and all $m$ in the formulas $D_m$ are at most $M$, where $A, M \geq 1$.

1. Show that $\Delta \leq (AM)^n$. How many formulas does step 5 combine at most?
2. Let $\varphi$ be $y_1 < p_1 x \wedge \dots \wedge y_n < p_n x$ with the first $n$ primes. Find $\Delta$. What is a short quantifier-free form of $\exists x \, \varphi$?
3. Find a bound for $\Delta$ that does not depend on $n$.
:::

::: exercise exr:qelm-groups {level=4}
Let $G$ be an existentially closed group, and let $\chi(x, y)$ be the formula $\forall z \, (zx = xz \to zy = yz)$.

1. Let $\psi(x)$ be a quantifier-free formula without parameters that some tuple in some group $K$ satisfies. Show that a tuple in $G$ satisfies it. Hint: $G \times K$. Conclude that $G$ contains a copy of each finite group.
2. Show by compactness that $G$ has an elementary extension $G'$ with elements $a \neq 1$ and $c$ such that $\chi(a, c)$ is true and $c$ is not a power of $a$.
3. Let $G'$ be any group, $a \neq 1$, and let $c$ be no power of $a$. Let $H$ be the group of all permutations of the set $G'$, and identify $g \in G'$ with the map $x \mapsto gx$. Find an element $t \in H$ that commutes with $a$ and not with $c$. Hint: move only the powers of $a$.
4. Show that the theory of $G$ is not model complete.
:::

::: exercise exr:qelm-three-coins {level=2 compute=true}
Use the package `presburger`. For which integers $c \geq 0$ does $6x + 10y + 15z = c$ have a solution with integers $x, y, z \geq 0$? Let the program also prove that its list is complete. Then check the largest missing number by hand.
:::

::: exercise exr:qelm-lean {level=2 lean=true}
Let $X$ be an infinite type. Prove in Lean the two cases of the elimination of one quantifier in infinite sets: for `s : Finset X`, the statement `∃ x, x = a ∧ ∀ b ∈ s, x ≠ b` is equivalent to `a ∉ s`, and `∃ x, ∀ b ∈ s, x ≠ b` is true.
:::

## Talk about it

- Your friend says: "Elimination of quantifiers makes a theory decidable." Which two things are missing? Look at @prop:qelm-every-theory.
- *Teach it.* Draw the surface of @fig:qelm-opening, and explain to a friend why "there is an $x$" is a shadow.
- Project: Write a program for $\operatorname{DOAG}$. What replaces the numbers $t + 1, \dots, t + \Delta$?
