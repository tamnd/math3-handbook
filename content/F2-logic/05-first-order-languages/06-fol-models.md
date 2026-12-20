---
title: Models, validity and consequence
---

Satisfaction says when one structure makes one formula true. This section turns it into the notions that Chapter 1 had for propositional logic: models in place of satisfying assignments, valid formulas in place of tautologies, and consequence. It also shows how sets of sentences describe classes of structures, such as the orders or the equivalence relations.

## Models and consequence

::: definition def:fol-model (Model)
Let $\Gamma$ be a set of sentences of a language $\mathcal{L}$. An $\mathcal{L}$-structure $\mathfrak{A}$ is a **model** of $\Gamma$, written $\mathfrak{A} \models \Gamma$, when $\mathfrak{A} \models \sigma$ for each $\sigma \in \Gamma$. The set $\Gamma$ is *satisfiable* when it has a model.
:::

::: lean def:fol-model
:::

Axioms are written as sentences, and their models are the structures that obey them. For a formula $\varphi$ with free variables, we also write $\mathfrak{A} \models \varphi$ when each assignment satisfies $\varphi$. If $\operatorname{FV}(\varphi) = \{x_1, \dots, x_n\}$, this holds exactly when $\mathfrak{A} \models \forall x_1 \cdots \forall x_n \, \varphi$, so the free variables of an axiom are read as universally quantified, as in the usual statement $x + y = y + x$ of a law of algebra.

::: definition def:fol-consequence (Consequence and validity)
Let $\Gamma$ be a set of formulas and $\varphi$ a formula of $\mathcal{L}$. Then $\varphi$ is a *consequence* of $\Gamma$, written $\Gamma \models \varphi$, when for each $\mathcal{L}$-structure $\mathfrak{A}$ and each assignment $s$ for $\mathfrak{A}$: if $\mathfrak{A} \models \gamma[s]$ for each $\gamma \in \Gamma$, then $\mathfrak{A} \models \varphi[s]$. A formula $\varphi$ is **valid**, written $\models \varphi$, when $\varnothing \models \varphi$, that is, when each structure satisfies $\varphi$ under each assignment. Two formulas $\varphi$ and $\psi$ are *logically equivalent* when $\varphi \models \psi$ and $\psi \models \varphi$.
:::

::: lean def:fol-consequence
:::

For sentences, $\Gamma \models \sigma$ says: each model of $\Gamma$ is a model of $\sigma$. The notation $\models$ now has three uses: $\mathfrak{A} \models \varphi[s]$ with a structure on the left, $\Gamma \models \varphi$ with a set of formulas on the left, and $\models \varphi$ with nothing on the left. The thing on the left tells them apart. Valid formulas play the role of the tautologies, and logical equivalence extends the [[logical-equivalence|logical equivalence]] of F1 to formulas with quantifiers.

The proofs of @prop:plf-consequence-unsat and @prop:plf-semantic-deduction work word for word, with structures and assignments in place of truth assignments. So $\Gamma \models \varphi$ holds exactly when no structure and assignment satisfy $\Gamma \cup \{\neg \varphi\}$, and $\Gamma \cup \{\varphi\} \models \psi$ holds exactly when $\Gamma \models \varphi \to \psi$. To show $\Gamma \not\models \varphi$, we give a *countermodel*: a structure and an assignment that satisfy $\Gamma$ and not $\varphi$.

## Axioms and their models

Here are some sets of axioms. We write them with free variables, read as universally quantified.

1. The axioms of a strict order, in the language $\{<\}$: irreflexivity $\neg (x < x)$ and transitivity $(x < y \wedge y < z) \to x < z$. A *strict total order* also has trichotomy, $(x < y \vee x = y) \vee y < x$, and a *dense order* also has $x < y \to \exists z \, (x < z \wedge z < y)$.
2. The axioms of an equivalence relation, in the language $\{E\}$: $E(x, x)$, $E(x, y) \to E(y, x)$ and $(E(x, y) \wedge E(y, z)) \to E(x, z)$.
3. The axioms of a group, in the language $\{e, \cdot\}$: $(x \cdot y) \cdot z = x \cdot (y \cdot z)$, $x \cdot e = x \wedge e \cdot x = x$, and $\exists y \, (x \cdot y = e \wedge y \cdot x = e)$.

The models of the first set are exactly the strict orders. The models of the second are exactly the sets with an equivalence relation, in the sense of @def:equivalence-relation. The models of the third are exactly the groups. A theorem about strict orders that uses only the axioms is a consequence of the axioms. For example, the axioms of a strict order have the consequence $x < y \to \neg (y < x)$: if $a < b$ and $b < a$ in a model, then $a < a$ by transitivity, which irreflexivity forbids.

The axioms of a strict order do not have trichotomy as a consequence. A countermodel is the universe $\{0, 1\}$ with the empty relation: it is irreflexive and transitive, and $0$ and $1$ are not comparable. This is the general way to show that an axiom does not follow from others: give a model of the others in which it fails.

## Valid formulas

::: proposition prop:fol-valid-examples (Some valid formulas)
For all formulas $\varphi$ and $\psi$, each variable $x$ and $y$, and each term $t$, these formulas are valid:

1. each formula obtained from a tautology $\theta(p_1, \dots, p_n)$ by replacing each $p_i$ with a formula $\varphi_i$;
2. $\forall x \, \varphi \to \exists x \, \varphi$;
3. $\neg \forall x \, \varphi \leftrightarrow \exists x \, \neg \varphi$ and $\neg \exists x \, \varphi \leftrightarrow \forall x \, \neg \varphi$;
4. $\exists x \, \forall y \, \varphi \to \forall y \, \exists x \, \varphi$;
5. $\forall x \, (\varphi \to \psi) \to (\forall x \, \varphi \to \forall x \, \psi)$;
6. $\varphi \to \forall x \, \varphi$, when $x \notin \operatorname{FV}(\varphi)$;
7. $t = t$.
:::

::: proof
Fix a structure $\mathfrak{A}$ and an assignment $s$.

1. Define a truth assignment $v$ by $v(p_i) = 1$ when $\mathfrak{A} \models \varphi_i[s]$, and $v(p_i) = 0$ otherwise. Induction on $\theta$, as in @lem:plf-substitution-values, shows that $\mathfrak{A}$ satisfies the replaced formula under $s$ exactly when $\overline{v}(\theta) = 1$. Since $\theta$ is a tautology, $\overline{v}(\theta) = 1$.
2. If $\mathfrak{A} \models \varphi[s(x \mid a)]$ for each $a \in A$, then for some $a$, since $A$ is not empty.
3. Clauses 4, 6 and 7 of @def:fol-satisfaction turn the first formula into "not for each $a$, $\varphi$ holds under $s(x \mid a)$", and the second into "for some $a$, $\varphi$ fails under $s(x \mid a)$". These are the same by the negation law of F1 (@prop:negate-forall). The second formula is the same with @prop:negate-exists.
4. This is @prop:exists-forall-implies-forall-exists of F1, applied to the predicate "$\mathfrak{A} \models \varphi[s(x \mid a)(y \mid b)]$" of $a$ and $b$.
5. Suppose $\mathfrak{A}$ satisfies $\forall x \, (\varphi \to \psi)$ and $\forall x \, \varphi$ under $s$. For each $a$, both $\varphi \to \psi$ and $\varphi$ hold under $s(x \mid a)$, so $\psi$ holds under $s(x \mid a)$.
6. If $\mathfrak{A} \models \varphi[s]$, then $\mathfrak{A} \models \varphi[s(x \mid a)]$ for each $a$ by @thm:fol-coincidence, because $s$ and $s(x \mid a)$ agree on $\operatorname{FV}(\varphi)$.
7. $t^{\mathfrak{A}}[s] = t^{\mathfrak{A}}[s]$.
:::

The formulas of part 1 are *tautological*: their validity comes from propositional logic and needs no fact about quantifiers. For example, $\forall x \, R(x) \vee \neg \forall x \, R(x)$ is tautological, the instance of $p \vee \neg p$ with $\forall x \, R(x)$ for $p$. The formula $\forall x \, R(x) \to R(c)$ is valid, by @cor:fol-instance, but not tautological: the instance $p \to q$ of its propositional form is no tautology.

The converse of part 4 is not valid. In the empty language, $\forall y \, \exists x \, (x = y)$ is true in each structure, with the witness $x = y$, and $\exists x \, \forall y \, (x = y)$ is true only in structures with one element. So a structure with two elements is a countermodel to $\forall y \, \exists x \, (x = y) \to \exists x \, \forall y \, (x = y)$. Part 6 needs its side condition: $x = c \to \forall x \, (x = c)$ fails in a structure with two elements, under an assignment with $s(x) = c^{\mathfrak{A}}$.

## Counting elements

The empty language can still speak about the number of elements. For $n \geq 1$ let
$$
\lambda_n = \exists x_1 \, \exists x_2 \cdots \exists x_n \bigwedge_{1 \leq i < j \leq n} \neg (x_i = x_j) ,
$$
where the big conjunction is the conjunction of the $\binom{n}{2}$ formulas $\neg (x_i = x_j)$, grouped to the left, and $\lambda_1 = \exists x_1 \, \neg \bot$.

::: proposition prop:fol-at-least-n (Counting with sentences)
For each structure $\mathfrak{A}$ and each $n \geq 1$:

1. $\mathfrak{A} \models \lambda_n$ if and only if $A$ has at least $n$ elements;
2. $\mathfrak{A} \models \lambda_n \wedge \neg \lambda_{n + 1}$ if and only if $A$ has exactly $n$ elements;
3. $\mathfrak{A}$ is a model of $\{\lambda_n : n \geq 1\}$ if and only if $A$ is infinite.
:::

::: proof
By clause 7 of @def:fol-satisfaction, applied $n$ times, $\mathfrak{A} \models \lambda_n$ when there are $a_1, \dots, a_n \in A$ that satisfy each $\neg (x_i = x_j)$, that is, $a_i \neq a_j$ for $i < j$. Such elements exist exactly when $A$ has at least $n$ elements. Parts 2 and 3 follow from part 1.
:::

::: lean prop:fol-at-least-n
:::

So "the universe has exactly $n$ elements" and "the universe is infinite" can be said in first-order logic, the first by one sentence and the second by an infinite set of sentences. Chapter 8 shows that "the universe is finite" cannot be said by any set of sentences.

Sentences with a relation symbol cut out finer classes. On the universe $\{0, 1, \dots, n - 1\}$, the models of the axioms of a strict total order are the $n!$ strict total orders, one for each list of the elements from least to greatest. The function `CountModels` of examples/F2/fol runs @alg:fol-eval on each relation on $n$ elements, and counts $1$, $2$, $6$, $24$ and $120$ models for $n = 1, \dots, 5$. For $n = 5$ it skips the relations with a pair $(a, a)$, which fail irreflexivity. @exr:fol-count-models counts the models of other axioms in the same way.

::: check chk:fol-models
1. Give a countermodel to $\forall x \, \exists y \, R(x, y) \to \exists y \, \forall x \, R(x, y)$.
2. Is $\exists x \, (R(x) \to \forall y \, R(y))$ valid? (Try the cases: some element fails $R$, or none does.)
3. Write a sentence of the empty language that is true exactly in the structures with at most two elements.
:::
