---
title: Dividing and forking
---

An heir adds nothing new to a type over a model. We now look for a condition that a single formula can fail, and that makes sense over each set $A$. The idea is a count of copies. A formula $\varphi(x, b)$ says a lot about $x$ over $A$ if there are infinitely many copies of $b$ over $A$ whose sets have no common point.

Work in the big model $\mathbb{U}$ of $T$. Tuples and small sets lie in $\mathbb{U}$.

::: definition def:stbl-dividing (Dividing)
Let $\varphi(x, y)$ be a formula, $b$ a tuple and $A$ a small set. The formula $\varphi(x, b)$ *divides over* $A$ if there is a sequence $(b_i)_{i \in \mathbb{N}}$ that is indiscernible over $A$, with $b_0 = b$, such that the set $\{\varphi(x, b_i) : i \in \mathbb{N}\}$ has no solution in $\mathbb{U}$. This property is called **dividing**.
:::

The model $\mathbb{U}$ is saturated, so finitely many of the $\varphi(x, b_i)$ have no common solution. Since the sequence is indiscernible, there is a $k$ such that no $k$ of them have one. A formula without any solution divides over each set: take $b_i = b$ for all $i$.

::: example ex:stbl-dividing-classes (Equality and classes)
In an infinite set without structure, $x = b$ divides over $A$ if and only if $b \notin A$. If $b \notin A$, take different elements $b_0 = b, b_1, b_2, \dots$ outside $A$. This sequence is indiscernible over $A$, since the permutations of $\mathbb{U}$ are automorphisms. No $x$ is equal to two of them. If $b \in A$, then $b_i = b$ for all $i$ in each sequence that is indiscernible over $A$, and $b$ is a solution.

Let $E$ be an equivalence relation with infinitely many classes, all infinite. The formula $x \mathrel{E} b$ divides over $A$ if and only if the class of $b$ contains no element of $A$. The proof is the same, with elements $b_i$ of different classes that contain no element of $A$.
:::

::: example ex:stbl-dividing-lines (Lines in the plane over the complex numbers)
Let $M$ be the field of the algebraic numbers in $\mathbb{C}$, and let $b, b'$ be algebraically independent complex numbers. Consider the line $x_2 = b x_1 + b'$ with the parameter $(b, b')$. Take infinitely many pairs $(b_i, b'_i)$, all entries algebraically independent and starting with $(b, b')$. By @prop:mtyp-prime-ideals such a sequence is indiscernible over $M$. Three of these lines have no common point. If $x$ lay on three of them, then the determinant of the rows $(b_i, 1, b'_i)$ for these $i$ would be $0$. This is a polynomial relation between the entries. So the formula divides over $M$.

The line $x_2 = b x_1$ does not divide over $M$. It contains the point $(0, 0)$, and so does each line $x_2 = b_i x_1$. @fig:stbl-dividing shows both families.
:::

::: figure fig:stbl-dividing {fig=f8-stbl-dividing width=0.9}
On the left six lines of the first family. Any two of them meet, and no three have a common point. On the right six lines of the second family, with a common point that has algebraic coordinates. The picture shows real lines and only six of infinitely many.
:::

Dividing has one defect. The definition does not tell us that a disjunction of two formulas that divide is again a formula that divides. The next definition removes this defect.

::: definition def:stbl-forking (Forking)
The formula $\varphi(x, b)$ *forks over* $A$ if there are formulas $\psi_1(x, c_1), \dots, \psi_k(x, c_k)$ that divide over $A$, such that
$$ \models \forall x \, \big( \varphi(x, b) \to \psi_1(x, c_1) \vee \dots \vee \psi_k(x, c_k) \big) . $$
A type *forks over* $A$, or *divides over* $A$, if it contains a formula that does. This property is called **forking**.
:::

A formula that divides also forks, with $k = 1$. The gain is the following. Let $q(x)$ be a partial type over $B$, closed under conjunctions, that does not fork over $A \subseteq B$. Then it lies in a complete type over $B$ that does not fork over $A$. For otherwise $q$ and the negations of all $\mathcal{L}(B)$-formulas that fork over $A$ would have no common solution. By compactness some formula of $q$ would imply a disjunction of formulas that fork, and so it would fork itself.

## Over a model in a stable theory

Over a model of a stable theory both notions have a concrete meaning. A formula divides if and only if it has no solution in the model. The proof needs a good sequence of copies of $b$.

::: lemma lem:stbl-heir-sequence (A sequence of heirs is indiscernible)
Let $\mathfrak{M}$ be a model, let $b$ be a tuple such that $r = \operatorname{tp}(b / M)$ is definable, and let $b_0 = b$. For each $i \geq 1$ let $b_i$ realize the heir of $r$ over $M \cup \{b_0, \dots, b_{i-1}\}$. Then the sequence $(b_i)_{i \in \mathbb{N}}$ is indiscernible over $M$.
:::

::: proof
We show by induction on $n$ that $(b_{i_0}, \dots, b_{i_n})$ and $(b_0, \dots, b_n)$ have the same type over $M$ for all $i_0 < \dots < i_n$. For $n = 0$ both types are $r$. Let $n \geq 1$ and let $\chi(y_0, \dots, y_n)$ be an $\mathcal{L}(M)$-formula. We read $y_n$ as the object and the other variables as parameters. The tuple $b_{i_n}$ realizes the heir of $r$ over a set that contains $b_{i_0}, \dots, b_{i_{n-1}}$. So by part 2 of @lem:stbl-definable-heir
$$ \models \chi(b_{i_0}, \dots, b_{i_n}) \quad \text{if and only if} \quad \models d_r \chi(b_{i_0}, \dots, b_{i_{n-1}}) . $$
By induction the right side is equivalent to $\models d_r \chi(b_0, \dots, b_{n-1})$. By the same lemma this is equivalent to $\models \chi(b_0, \dots, b_n)$.
:::

::: theorem thm:stbl-forking-models (Forking over a model)
Let $T$ be stable, let $\mathfrak{M}$ be a model, let $\varphi(x, y)$ be an $\mathcal{L}(M)$-formula and $b$ a tuple in $\mathbb{U}$. The following are equivalent.

1. $\varphi(x, b)$ has a solution in $M$.
2. $\varphi(x, b)$ does not fork over $M$.
3. $\varphi(x, b)$ does not divide over $M$.
:::

::: proof
*From 1 to 2.* Let $m$ in $M$ be a solution, and let $\varphi(x, b)$ imply $\psi_1(x, c_1) \vee \dots \vee \psi_k(x, c_k)$. Then $\models \psi_j(m, c_j)$ for some $j$. Let $(e_i)$ be indiscernible over $M$ with $e_0 = c_j$. All $e_i$ have the same type over $M$. So $m$ satisfies each $\psi_j(x, e_i)$, and $\psi_j(x, c_j)$ does not divide over $M$. So $\varphi(x, b)$ does not fork over $M$.

*From 2 to 3.* A formula that divides also forks.

*From 3 to 1.* Suppose that $\varphi(x, b)$ has no solution in $M$ and does not divide over $M$. The type $r = \operatorname{tp}(b / M)$ is definable, since $T$ is stable. Take the sequence $(b_i)$ of @lem:stbl-heir-sequence with $b_0 = b$. It is indiscernible over $M$, so the formulas $\varphi(x, b_i)$ have a common solution. No $\varphi(x, b_i)$ has a solution in $M$, since $b_i$ and $b$ have the same type over $M$. And by @thm:stbl-unique-heir the type of $b_i$ over $M \cup \{b_0, \dots, b_{i-1}\}$ is a coheir of $r$.

Fix $N$. We replace $b_N, b_{N-1}, \dots, b_0$ one after the other by tuples $m_0, m_1, \dots, m_N$ in $M$, and we choose tuples $a_0, \dots, a_N$ in $M$ on the way. Suppose that $m_j$ and $a_j$ are chosen for $j < n$, and that the formulas
$$ \varphi(x, m_0), \dots, \varphi(x, m_{n-1}), \varphi(x, b_0), \dots, \varphi(x, b_{N-n}) $$
have a common solution. For $n = 0$ this is so. The following statement on $y$ is true for $y = b_{N-n}$.

1. The formulas $\varphi(x, m_j)$ with $j < n$, $\varphi(x, b_i)$ with $i < N - n$, and $\varphi(x, y)$ have a common solution.
2. $\varphi(a_i, y)$ is false for each $i < n$.

Its parameters lie in $M \cup \{b_0, \dots, b_{N-n-1}\}$. The type of $b_{N-n}$ over this set is a coheir, so some $y = m_n$ in $M$ satisfies the statement. In particular $\varphi(x, m_0), \dots, \varphi(x, m_n)$ have a common solution. These are formulas over $M$, so they have one in $M$. Let $a_n$ be such a solution. The next step can begin.

In the end $\varphi(a_i, m_j)$ is true if $j \leq i$, by the choice of $a_i$, and false if $i < j$, by the choice of $m_j$. So $\neg \varphi$ has a staircase of length $N + 1$. Since $N$ was arbitrary, $\varphi$ is not stable, a contradiction. (The parameters of $\varphi$ in $M$ do no harm, as Section 12.2 explains.)
:::

::: corollary cor:stbl-forking-types (Four names for one extension)
Let $T$ be stable, let $\mathfrak{M}$ be a model, $M \subseteq B$, and let $q \in S_n(B)$ extend $p \in S_n(M)$. The following are equivalent: $q$ is an heir of $p$; $q$ is a coheir of $p$; $q$ does not divide over $M$; $q$ does not fork over $M$. For each $p$ and each $B$ there is exactly one such $q$.
:::

::: proof
By @thm:stbl-unique-heir there is exactly one heir over $B$, and it is the only coheir. By @thm:stbl-forking-models a formula of $q$ has a solution in $M$ exactly when it does not divide over $M$, and exactly when it does not fork over $M$. So the last three conditions are equivalent.
:::

The theorem needs stability. In a dense order without endpoints let $\mathfrak{M} = (\mathbb{Q}, <)$ and let $b$ be greater than all rational numbers. Then $x > b$ has no solution in $M$. But it does not divide over $M$. For any $b_0, b_1, b_2, \dots$ there is an element greater than all of them, since $\mathbb{U}$ is saturated. @exr:stbl-interval finds out which intervals divide.

::: check chk:stbl-forking

1. In an infinite vector space over $\mathbb{Q}$ let $b$ be a vector outside the subspace $A$. Show that $x = b$ divides over $A$.
2. Let $E$ be an equivalence relation with exactly two classes, both infinite. Does $x \mathrel{E} b$ divide over $\emptyset$?
3. Let $\varphi(x, b)$ divide over $A$, and let $A_0 \subseteq A$. Show that $\varphi(x, b)$ divides over $A_0$.
:::
