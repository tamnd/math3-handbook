---
title: Substructures, isomorphisms and prenex form
---

This section compares structures. A substructure is a part of a structure that is closed under its functions, and it keeps the formulas with no quantifiers. An isomorphism is a renaming of the elements, and it keeps all formulas. The last part of the section brings each formula into a form with all quantifiers in front, which the later chapters use to measure how complex a formula is.

## Substructures

::: definition def:fol-substructure (Substructure)
Let $\mathfrak{A}$ and $\mathfrak{B}$ be $\mathcal{L}$-structures. Then $\mathfrak{A}$ is a **substructure** of $\mathfrak{B}$, written $\mathfrak{A} \subseteq \mathfrak{B}$, when $A \subseteq B$ and:

1. $c^{\mathfrak{A}} = c^{\mathfrak{B}}$ for each constant symbol $c$;
2. $f^{\mathfrak{A}}(a_1, \dots, a_n) = f^{\mathfrak{B}}(a_1, \dots, a_n)$ for each $n$-ary function symbol $f$ and all $a_1, \dots, a_n \in A$;
3. $R^{\mathfrak{A}} = R^{\mathfrak{B}} \cap A^n$ for each $n$-ary relation symbol $R$.
:::

::: lean def:fol-substructure
:::

So a substructure is given by its universe: a nonempty [[subset]] $A \subseteq B$ that contains each $c^{\mathfrak{B}}$ and is closed under each $f^{\mathfrak{B}}$. The relations are cut down to $A$. For a language with only relation symbols, each nonempty subset is the universe of a substructure.

::: example ex:fol-substructures (Substructures)
1. $(\mathbb{Z}, <) \subseteq (\mathbb{Q}, <) \subseteq (\mathbb{R}, <)$, and each nonempty set of rational numbers, with the order, is a substructure of $(\mathbb{Q}, <)$.
2. In the language $\{0, +\}$ the even integers form a substructure of $(\mathbb{Z}, 0, +)$. In the language $\{0, 1, +, \cdot\}$ they do not, since $1$ is not even.
3. In the structure $\mathfrak{A}$ of @fig:fol-structure-tables, a substructure contains $c^{\mathfrak{A}} = 0$ and is closed under $f^{\mathfrak{A}}$, so it contains $0$, $1$, $2$ and $3$. The only substructure of $\mathfrak{A}$ is $\mathfrak{A}$ itself.
:::

::: proposition prop:fol-substructure-qf (Substructures keep formulas with no quantifiers)
Let $\mathfrak{A} \subseteq \mathfrak{B}$, let $\varphi$ be a formula with no quantifiers, and let $s$ be an assignment for $\mathfrak{A}$. Then $\mathfrak{A} \models \varphi[s]$ if and only if $\mathfrak{B} \models \varphi[s]$.
:::

::: proof
An assignment for $\mathfrak{A}$ is also an assignment for $\mathfrak{B}$, since $A \subseteq B$. By induction on terms, $t^{\mathfrak{A}}[s] = t^{\mathfrak{B}}[s]$ for each term $t$: this holds for variables and constant symbols by clause 1, and it passes through function symbols by clause 2. For an atomic formula $R(t_1, \dots, t_n)$ the tuple of values lies in $A^n$, and by clause 3 it is in $R^{\mathfrak{A}}$ exactly when it is in $R^{\mathfrak{B}}$. Equations and $\bot$ are the same in both. The connectives follow by induction.
:::

::: lean prop:fol-substructure-qf
:::

Quantifiers are not kept. The order $(\mathbb{Q}, <)$ satisfies the density sentence
$$
\delta = \forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y)) ,
$$
and its substructure $(\mathbb{Z}, <)$ does not: there is no integer between $0$ and $1$. The witness $z = 1/2$ in $\mathbb{Q}$ is not in the substructure. But a sentence of the form $\forall x_1 \cdots \forall x_n \, \theta$, with $\theta$ free of quantifiers, does pass from $\mathfrak{B}$ to each substructure (@exr:fol-universal-substructure).

## Isomorphisms

::: definition def:fol-isomorphism (Isomorphism of structures)
Let $\mathfrak{A}$ and $\mathfrak{B}$ be $\mathcal{L}$-structures. An **isomorphism** from $\mathfrak{A}$ to $\mathfrak{B}$ is a bijective function $h \colon A \to B$ such that:

1. $h(c^{\mathfrak{A}}) = c^{\mathfrak{B}}$ for each constant symbol $c$;
2. $h(f^{\mathfrak{A}}(a_1, \dots, a_n)) = f^{\mathfrak{B}}(h(a_1), \dots, h(a_n))$ for each $n$-ary function symbol $f$ and all $a_1, \dots, a_n \in A$;
3. $(a_1, \dots, a_n) \in R^{\mathfrak{A}}$ if and only if $(h(a_1), \dots, h(a_n)) \in R^{\mathfrak{B}}$, for each $n$-ary relation symbol $R$ and all $a_1, \dots, a_n \in A$.

The structures are *isomorphic*, written $\mathfrak{A} \cong \mathfrak{B}$, when there is an isomorphism from $\mathfrak{A}$ to $\mathfrak{B}$.
:::

::: lean def:fol-isomorphism
:::

An isomorphism renames the elements and keeps everything that the language can see. Here bijective is meant in the sense of @def:bijective. The inverse of an isomorphism is an isomorphism, and the composition of two isomorphisms is an isomorphism, so $\cong$ is an equivalence relation on the structures of a language. The map $n \mapsto 2n$ is an isomorphism from $(\mathbb{Z}, 0, +)$ to the substructure of the even integers, so a structure can be isomorphic to a proper substructure of itself. @fig:fol-isomorphism shows an isomorphism between two graphs.

::: figure fig:fol-isomorphism {fig=f2-fol-isomorphism width=0.95}
Two structures for the language $\{E\}$ and an isomorphism $h$ between them. The left one is the graph $\mathfrak{G}$ with universe $\{a, b, c, d\}$; the right one has universe $\{1, 2, 3, 4\}$. The map $h$ sends $a \mapsto 2$, $b \mapsto 3$, $c \mapsto 1$ and $d \mapsto 4$, and each edge of $\mathfrak{G}$ goes to an edge on the right, and each edge on the right comes from an edge of $\mathfrak{G}$.
:::

::: theorem thm:fol-isomorphism-invariance (Isomorphisms keep satisfaction)
Let $h$ be an isomorphism from $\mathfrak{A}$ to $\mathfrak{B}$. For each formula $\varphi$ and each assignment $s$ for $\mathfrak{A}$,
$$
\mathfrak{A} \models \varphi[s] \quad \text{if and only if} \quad \mathfrak{B} \models \varphi[h \circ s] .
$$
In particular, isomorphic structures satisfy the same sentences.
:::

::: proof
First, $h(t^{\mathfrak{A}}[s]) = t^{\mathfrak{B}}[h \circ s]$ for each term $t$, by induction on $t$: for a variable both sides are $h(s(x))$, for a constant symbol use clause 1, and for $f(t_1, \dots, t_n)$ use clause 2 and the induction hypothesis. Now use induction on $\varphi$, for all $s$ at once.

For $R(t_1, \dots, t_n)$, clause 3 and the fact about terms give the claim. For $t_1 = t_2$: $t_1^{\mathfrak{A}}[s] = t_2^{\mathfrak{A}}[s]$ holds if and only if $h(t_1^{\mathfrak{A}}[s]) = h(t_2^{\mathfrak{A}}[s])$, because $h$ is injective, and this is $t_1^{\mathfrak{B}}[h \circ s] = t_2^{\mathfrak{B}}[h \circ s]$. The connectives follow from the induction hypothesis.

For $\forall x \, \psi$: note that $h \circ (s(x \mid a)) = (h \circ s)(x \mid h(a))$. So $\mathfrak{A} \models \forall x \, \psi[s]$ means that $\mathfrak{A} \models \psi[s(x \mid a)]$ for each $a \in A$, which by the induction hypothesis means that $\mathfrak{B} \models \psi[(h \circ s)(x \mid h(a))]$ for each $a \in A$. Since $h$ is surjective, $h(a)$ runs over all of $B$ when $a$ runs over $A$, so this means that $\mathfrak{B} \models \psi[(h \circ s)(x \mid b)]$ for each $b \in B$, which is $\mathfrak{B} \models \forall x \, \psi[h \circ s]$. The case $\exists x \, \psi$ is the same.
:::

::: lean thm:fol-isomorphism-invariance
:::

The proof uses each property of $h$ at one place. The relation clause handles relation symbols, injectivity handles $=$, and surjectivity handles the quantifiers. The tests of examples/F2/fol check the theorem on the structure $\mathfrak{A}$, moved by a bijection of $\{0, 1, 2, 3\}$, for a list of formulas and all assignments.

The theorem is the main tool to show that two structures are not isomorphic: find a sentence that is true in one and false in the other. @fig:fol-zq-orders shows two examples with orders.

::: figure fig:fol-zq-orders {fig=f2-fol-zq-orders width=0.95}
Three orders told apart by sentences. $(\mathbb{N}, <)$ has a least element, and $(\mathbb{Z}, <)$ has none, so the sentence $\exists x \, \forall y \, \neg (y < x)$ separates them. $(\mathbb{Z}, <)$ has a gap between $0$ and $1$, and $(\mathbb{Q}, <)$ has a point in each interval, so the density sentence $\delta$ separates them.
:::

So $(\mathbb{N}, <)$, $(\mathbb{Z}, <)$ and $(\mathbb{Q}, <)$ are not isomorphic, although the three sets have the same size, by F1, Chapter 10. The converse of the theorem fails. The orders $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ are not isomorphic, since $\mathbb{Q}$ is countable and $\mathbb{R}$ is not, and so there is no bijection between them at all. Yet they satisfy the same sentences, as Chapter 9 proves. First-order sentences can tell apart some structures that are not isomorphic, but not all of them.

On $n$ elements, a structure for $\{E\}$ is one of the $2^{n^2}$ relations, and two relations give isomorphic structures when a permutation of the elements maps one onto the other. A program that tries each permutation finds $2$, $10$ and $104$ classes for $n = 1, 2, 3$, and @exr:fol-relations-three finds $104$ by hand.

## Prenex form

The quantifiers of a formula can always be moved to the front.

::: definition def:fol-prenex (Prenex form)
A formula is in **prenex form** when it is $Q_1 x_1 \, Q_2 x_2 \cdots Q_n x_n \, \theta$, where each $Q_i$ is $\forall$ or $\exists$, the variables $x_1, \dots, x_n$ are distinct, and $\theta$ has no quantifiers. The string $Q_1 x_1 \cdots Q_n x_n$ is the *prefix*, and $\theta$ is the *matrix*.
:::

::: lean def:fol-prenex
:::

For example, the density sentence $\delta$ is not in prenex form, and $\forall x \, \forall y \, \exists z \, (x < y \to (x < z \wedge z < y))$ is a prenex formula that is logically equivalent to it. The moves that bring a formula into prenex form are the following.

::: lemma lem:fol-prenex-rules (Moving quantifiers)
Let $x$ be a variable with $x \notin \operatorname{FV}(\psi)$. Then each formula on the left is logically equivalent to the formula on the right:

1. $\neg \forall x \, \varphi$ and $\exists x \, \neg \varphi$; $\neg \exists x \, \varphi$ and $\forall x \, \neg \varphi$;
2. $\forall x \, \varphi \wedge \psi$ and $\forall x \, (\varphi \wedge \psi)$; $\exists x \, \varphi \wedge \psi$ and $\exists x \, (\varphi \wedge \psi)$; the same with $\vee$ in place of $\wedge$, and with $\psi$ on the left of $\wedge$ or $\vee$;
3. $\forall x \, \varphi \to \psi$ and $\exists x \, (\varphi \to \psi)$; $\exists x \, \varphi \to \psi$ and $\forall x \, (\varphi \to \psi)$;
4. $\psi \to \forall x \, \varphi$ and $\forall x \, (\psi \to \varphi)$; $\psi \to \exists x \, \varphi$ and $\exists x \, (\psi \to \varphi)$.
:::

::: proof
Part 1 is part 3 of @prop:fol-valid-examples. For the others, fix $\mathfrak{A}$ and $s$, and note that $\psi$ holds under $s(x \mid a)$ exactly when it holds under $s$, by @thm:fol-coincidence, since $x \notin \operatorname{FV}(\psi)$. We prove the first equivalence of part 3; the rest are similar.

Suppose $\mathfrak{A} \models (\forall x \, \varphi \to \psi)[s]$. If $\varphi$ fails under $s(x \mid a)$ for some $a$, then $\varphi \to \psi$ holds under $s(x \mid a)$, and $\exists x \, (\varphi \to \psi)$ holds. Otherwise $\forall x \, \varphi$ holds, so $\psi$ holds under $s$, and so under $s(x \mid a)$ for each $a$; pick any $a \in A$, which exists since $A$ is not empty. Conversely, let $\varphi \to \psi$ hold under $s(x \mid a)$ for some $a$. If $\forall x \, \varphi$ holds under $s$, then $\varphi$ holds under $s(x \mid a)$, so $\psi$ holds under $s(x \mid a)$, and so under $s$.
:::

The rule for $\forall x \, \varphi \to \psi$ turns $\forall$ into $\exists$, because the quantifier sits in the hypothesis of the implication, as in $\neg \forall x \, \varphi \vee \psi$. Some rules use the fact that the universe is not empty. On an empty universe, $\forall x \, (\varphi \wedge \psi)$ would be true and $\forall x \, \varphi \wedge \psi$ false when $\psi$ is false. This is one reason why @def:fol-structure asks for a nonempty universe.

::: theorem thm:fol-prenex (Prenex form)
Each formula $\varphi$ is logically equivalent to a formula in prenex form with the same free variables.
:::

::: proof
First replace each part $\psi \leftrightarrow \chi$ by $(\psi \to \chi) \wedge (\chi \to \psi)$, which is logically equivalent to it by part 1 of @prop:fol-valid-examples, and use @lem:fol-replacement. Now use induction on formulas with no $\leftrightarrow$. In each step, the new formula has the same free variables as the old one.

An atomic formula is in prenex form, with an empty prefix. If $\varphi = Q x \, \psi$, and $\psi$ is equivalent to the prenex formula $\psi^*$, then $\varphi$ is equivalent to $Q x \, \psi^*$ by @lem:fol-replacement. If the variable $x$ occurs in the prefix of $\psi^*$, rename that inner bound variable first by @prop:fol-renaming; then $Q x \, \psi^*$ is in prenex form. If $\varphi = \neg \psi$ and $\psi$ is equivalent to $Q_1 x_1 \cdots Q_n x_n \, \theta$, then part 1 of @lem:fol-prenex-rules, applied $n$ times, moves the $\neg$ inward past each quantifier and switches each $Q_i$.

Let $\varphi = \psi \circ \chi$ with $\circ$ one of $\wedge$, $\vee$ and $\to$, and let $\psi^*$ and $\chi^*$ be prenex forms of $\psi$ and $\chi$. By @prop:fol-renaming, rename the bound variables of $\psi^*$ and $\chi^*$ to new variables, so that no bound variable of one formula occurs in the other formula, and all the bound variables are distinct. Now let $\psi^* = Q x \, \psi'$. Then $x \notin \operatorname{FV}(\chi^*)$, so parts 2 and 3 of @lem:fol-prenex-rules move $Q x$ to the front of $\psi^* \circ \chi^*$, switched when $\circ$ is $\to$. Repeat this for each quantifier of $\psi^*$, and then, with part 2 and part 4, for each quantifier of $\chi^*$. The result is in prenex form.
:::

::: lean thm:fol-prenex
:::

The proof is an algorithm. @fig:fol-prenex-steps runs it on one formula.

::: figure fig:fol-prenex-steps {fig=f2-fol-prenex-steps width=0.95}
The prenex form of $\forall x \, R(x, y) \to \neg \exists x \, R(y, x)$, step by step. Each line is logically equivalent to the line above it. The rules, named at the right, push $\neg$ inward (part 1) and pull $\forall x$ out of the hypothesis as $\exists x$ (part 3). Then they rename the second bound $x$ to $z$ and pull $\forall z$ out of the conclusion (part 4).
:::

A formula has many prenex forms. In @fig:fol-prenex-steps we could pull $\forall z$ out first and get $\forall z \, \exists x \, (R(x, y) \to \neg R(y, z))$. The prefix gives a first measure of the complexity of a formula. A prenex formula with only $\forall$ in its prefix is *universal*, and one with only $\exists$ is *existential*. By @exr:fol-universal-substructure, a universal sentence that is true in a structure is true in each substructure.

::: check chk:fol-isomorphism
1. Find all isomorphisms from $(\{0, 1, 2\}, <)$ to itself.
2. Give a sentence that is true in $(\mathbb{N}, <)$ and false in $(\{0, 1, 2, 3\}, <)$, and one that is true in $(\{0, 1, 2, 3\}, <)$ and false in $(\mathbb{N}, <)$.
3. Put $\exists x \, R(x) \to \exists x \, S(x)$ into prenex form in two different ways.
:::
