---
title: Exercises
---

::: exercise exr:fol-terms-formulas {level=1}
In the language $\mathcal{L}_{\mathrm{ar}}$, decide for each string whether it is a term, a formula or neither. Write each term and each formula in the usual notation.

1. $+ S x \cdot y 0$
2. $S + x$
3. ${<} S 0 + x y$
4. $\forall x = x$
5. $\exists x \, ({<} x y \to \forall y = x y)$
6. $\forall 0 \, {<} 0 0$
7. $\neg = \cdot x x S 0$
:::

::: exercise exr:fol-free-variables {level=1}
In the language $\{c, f, R\}$, find $\operatorname{FV}(\varphi)$ for each formula, and say which formulas are sentences.

1. $\forall x \, (R(x, y) \to \exists y \, R(y, x))$
2. $\exists x \, R(x, x) \wedge R(x, c)$
3. $\forall x \, \forall y \, (R(x, y) \to R(f(y), f(x)))$
4. $\exists z \, (f(z) = x) \to \forall x \, (f(z) = x)$

Then give a formula $\varphi$ with $\operatorname{FV}(\varphi) = \{x\}$ in which $x$ also has a bound occurrence.
:::

::: exercise exr:fol-evaluate-four {level=1}
Decide each sentence in the structure $\mathfrak{A}$ of @fig:fol-structure-tables, and give a witness or a counterexample.

1. $f(c) = f(f(f(f(c))))$
2. $\forall x \, \exists y \, (R(x, y) \wedge \neg (y = x))$
3. $\forall x \, \forall y \, \forall z \, ((R(x, y) \wedge R(y, z)) \to R(x, z))$
4. $\exists x \, R(x, c)$

Decide each sentence in the graph $\mathfrak{G}$ of @fig:fol-digraph-structure.

5. $\forall x \, \forall y \, \forall z \, ((E(x, y) \wedge E(y, z)) \to E(z, x))$
6. $\exists x \, \exists y \, (E(x, y) \wedge E(y, x))$
7. $\forall x \, (\exists y \, E(y, x) \to \exists y \, E(x, y))$
:::

::: exercise exr:fol-evaluate-z5 {level=1}
Decide each sentence of the language $\{0, 1, +, \cdot\}$ in $\mathbb{Z}_5$ and in $\mathbb{Z}_6$.

1. $\forall x \, \exists y \, (x + y = 0)$
2. $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$
3. $\forall x \, \forall y \, (x \cdot y = 0 \to (x = 0 \vee y = 0))$
4. $\exists x \, (x \cdot x = 1 + 1 + 1 + 1)$
5. $\forall x \, (x + x + x + x + x = 0)$
6. $\forall x \, \exists y \, (y \cdot y = x)$
:::

::: exercise exr:fol-count-structures {level=1}
1. How many structures for the language $\{c, f, R\}$ have the universe $\{0, 1\}$?
2. How many structures for a language with one constant symbol and one binary function symbol have a universe with $n$ elements, fixed in advance? Compute the number for $n = 2$.
3. How many structures for $\{E\}$ with the universe $\{0, 1, 2\}$ are models of $\forall x \, \forall y \, (E(x, y) \to E(y, x))$?
:::

::: exercise exr:fol-write-sentences {level=2}
Write a sentence for each property.

1. In the empty language: the universe has exactly three elements.
2. In the language $\{<\}$: $<$ is a strict total order with a least element and no greatest element.
3. In the language $\{0, 1, +, \cdot\}$: each element has a square root; and each element other than $0$ has exactly two square roots.
4. In the language $\{E\}$: some vertex has exactly one outgoing edge.
5. In the language $\{c, f, R\}$: $f$ is a bijection.

Which of the sentences of part 3 are true in $\mathbb{Z}_5$?
:::

::: exercise exr:fol-coincidence-terms {level=2}
1. Let $s_1$ and $s_2$ agree on $\operatorname{var}(t)$. Prove that $t^{\mathfrak{A}}[s_1] = t^{\mathfrak{A}}[s_2]$, by induction on $t$.
2. Give a structure, a formula $\varphi$, and two assignments that agree at each variable except one variable of $\operatorname{FV}(\varphi)$, such that one assignment satisfies $\varphi$ and the other does not.
3. Explain where the definition of $\mathfrak{A} \models \sigma$ for sentences uses @thm:fol-coincidence.
:::

::: exercise exr:fol-countermodel {level=2}
Give a countermodel to each formula.

1. $\forall x \, (R(x) \vee S(x)) \to (\forall x \, R(x) \vee \forall x \, S(x))$
2. $(\exists x \, R(x) \wedge \exists x \, S(x)) \to \exists x \, (R(x) \wedge S(x))$
3. $\forall x \, \exists y \, R(x, y) \to \exists x \, R(x, x)$
4. $(\forall x \, \exists y \, R(x, y) \wedge \forall x \, \forall y \, \forall z \, ((R(x, y) \wedge R(y, z)) \to R(x, z))) \to \exists x \, R(x, x)$

Then show that the formula of part 4 is true in each finite structure.
:::

::: exercise exr:fol-z-q-addition {level=2}
1. Give a sentence of the language $\{0, +\}$ that is true in $(\mathbb{Q}, 0, +)$ and false in $(\mathbb{Z}, 0, +)$. Conclude that the two structures are not isomorphic.
2. Give a sentence of $\{0, +\}$ that is true in $(\mathbb{Z}_5, 0, +)$ and false in $(\mathbb{Z}, 0, +)$.
3. Let $2\mathbb{Z}$ be the set of even integers. Show that $(\mathbb{Z}, 0, +)$ and $(2\mathbb{Z}, 0, +)$ satisfy the same sentences.
:::

::: exercise exr:fol-valid-or-not {level=2}
Decide whether each formula is valid. Give a proof or a countermodel.

1. $\exists x \, (R(x) \wedge S(x)) \to (\exists x \, R(x) \wedge \exists x \, S(x))$
2. $\forall x \, (R(x) \to S(x)) \to (\exists x \, R(x) \to \exists x \, S(x))$
3. $(\forall x \, R(x) \to \forall x \, S(x)) \to \forall x \, (R(x) \to S(x))$
4. $\neg \exists y \, \forall x \, (R(x, y) \leftrightarrow \neg R(x, x))$
5. $\forall x \, (x = c) \to \forall x \, \forall y \, (x = y)$
6. $\exists x \, \exists y \, \neg (x = y)$
:::

::: exercise exr:fol-count-models {level=2 compute=true}
Use the function `CountModels` of examples/F2/fol, or a program of your own, to count the models with universe $\{0, 1, \dots, n - 1\}$, for $n = 1, 2, 3, 4$, of:

1. the axioms of a partial order in the language $\{<\}$, with $<$ read as $\leq$: reflexivity, antisymmetry and transitivity;
2. the axioms of an equivalence relation.

Explain the numbers for the equivalence relations by F1, Chapter 6. How long does your program take for $n = 4$, and why does $n = 5$ take much longer?
:::

::: exercise exr:fol-simultaneous-substitution {level=3}
The *simultaneous substitution* $\varphi[t_1/x_1, \dots, t_n/x_n]$, for distinct variables $x_1, \dots, x_n$, replaces each free occurrence of each $x_i$ by $t_i$ in one step.

1. Define it by recursion on terms and formulas, as in @def:fol-term-substitution.
2. Show that $R(x, y)[y/x, x/y] = R(y, x)$, while $(R(x, y)[y/x])[x/y] = R(x, x)$. So simultaneous substitution is not substitution done one variable at a time.
3. Define "substitutable" for simultaneous substitution, and prove: if each $t_i$ is substitutable for $x_i$ in $\varphi$, then $\mathfrak{A} \models \varphi[t_1/x_1, \dots, t_n/x_n][s]$ if and only if $\mathfrak{A} \models \varphi[s']$, where $s'(x_i) = t_i^{\mathfrak{A}}[s]$ for each $i$ and $s'(y) = s(y)$ for the other variables $y$.
:::

::: exercise exr:fol-homomorphism-positive {level=3}
Let $h \colon A \to B$ be a bijective function that satisfies clauses 1 and 2 of @def:fol-isomorphism, and only one direction of clause 3: if $(a_1, \dots, a_n) \in R^{\mathfrak{A}}$, then $(h(a_1), \dots, h(a_n)) \in R^{\mathfrak{B}}$.

1. Let $\varphi$ be built from atomic formulas other than $\bot$ with $\wedge$, $\vee$, $\forall$ and $\exists$ only. Prove that $\mathfrak{A} \models \varphi[s]$ implies $\mathfrak{B} \models \varphi[h \circ s]$.
2. Give an example of such an $h$ and a formula with $\neg$ that is true in $\mathfrak{A}$ and false in $\mathfrak{B}$.
3. Where does the proof of part 1 use that $h$ is surjective? Does it use that $h$ is injective?
:::

::: exercise exr:fol-prenex-forms {level=3}
1. Find a prenex form of $(\forall x \, R(x) \wedge \exists x \, S(x)) \to \exists x \, (R(x) \wedge S(x))$.
2. Find a prenex form of $\neg \forall x \, (R(x) \to \exists y \, S(x, y))$.
3. Find a prenex form of $\exists x \, R(x) \leftrightarrow \exists y \, S(y)$, and count the quantifiers in it.
4. Show by a countermodel that $\forall x \, R(x) \vee \forall x \, S(x)$ is not logically equivalent to $\forall x \, (R(x) \vee S(x))$. Which step of the proof of @thm:fol-prenex prevents this mistake?
:::

::: exercise exr:fol-relations-three {level=3}
A permutation $\pi$ of $\{0, 1, 2\}$ maps a relation $E$ on $\{0, 1, 2\}$ to $\pi(E) = \{(\pi(a), \pi(b)) : (a, b) \in E\}$, and two relations give isomorphic structures for $\{E\}$ when some $\pi$ maps one onto the other.

1. Show that a relation $E$ with $\pi(E) = E$ is a union of orbits of $\pi$ on the set of pairs, and count the relations with $\pi(E) = E$ for each of the six permutations.
2. Use the counting lemma of Burnside, which says that the number of classes is the average of these six numbers, to show that there are $104$ isomorphism classes.
3. Do the same for $\{0, 1\}$, and check the answer $10$ by a list of the classes.
:::

::: exercise exr:fol-universal-substructure {level=3}
A *universal* sentence is a sentence $\forall x_1 \cdots \forall x_n \, \theta$ with $\theta$ free of quantifiers, and an *existential* sentence is $\exists x_1 \cdots \exists x_n \, \theta$.

1. Prove: if $\mathfrak{A} \subseteq \mathfrak{B}$ and a universal sentence is true in $\mathfrak{B}$, then it is true in $\mathfrak{A}$.
2. Prove: if $\mathfrak{A} \subseteq \mathfrak{B}$ and an existential sentence is true in $\mathfrak{A}$, then it is true in $\mathfrak{B}$.
3. Conclude that each nonempty subset of a strict total order, with the order cut down to it, is a strict total order.
4. Show that the density sentence $\delta$ is not logically equivalent to any universal sentence.
:::

::: exercise exr:fol-tarski-sequences {level=4 source=tarski1971}
This exercise writes the definition of satisfaction with sequences in place of assignments. Read the definition of satisfaction in the paper of the source, and compare it with @def:fol-satisfaction. Let $\mathfrak{A}$ be a structure, and let a *sequence* be a function $\mathbb{N} \to A$, so that the sequence $(a_0, a_1, a_2, \dots)$ assigns $a_i$ to the variable $v_i$.

1. Show that $s \mapsto (s(v_0), s(v_1), \dots)$ is a bijection from the assignments onto the sequences.
2. Write clauses 6 and 7 of @def:fol-satisfaction for sequences: a sequence satisfies $\forall v_i \, \varphi$ when each sequence that differs from it at most at place $i$ satisfies $\varphi$.
3. Show that a sentence is satisfied by all sequences or by none.
4. Explain why truth cannot be defined by a recursion on sentences only: which clause would need the truth of a formula that is not a sentence?
:::

::: exercise exr:fol-many-sorted {level=4 source=enderton2001}
A *many-sorted* language has a set of sorts, variables of each sort, and symbols whose arguments and values have given sorts. A structure has a nonempty universe $A_i$ for each sort $i$, and a quantifier on a variable of sort $i$ ranges over $A_i$. For example, a vector space over a field is a structure with two sorts, scalars and vectors.

1. Turn a many-sorted language $\mathcal{L}$ into a language $\mathcal{L}^*$ with one sort, by a new unary relation symbol $S_i$ for each sort $i$. Translate each formula $\varphi$ of $\mathcal{L}$ into a formula $\varphi^*$ of $\mathcal{L}^*$, by replacing $\forall x \, \psi$, for $x$ of sort $i$, with $\forall x \, (S_i(x) \to \psi^*)$, and $\exists x \, \psi$ with $\exists x \, (S_i(x) \wedge \psi^*)$.
2. Turn a many-sorted structure $\mathfrak{A}$ into an $\mathcal{L}^*$-structure $\mathfrak{A}^*$ with the union of the $A_i$ as universe, assuming the $A_i$ are disjoint. Say how to interpret a function symbol outside its sorts.
3. Prove that $\mathfrak{A} \models \sigma$ if and only if $\mathfrak{A}^* \models \sigma^*$, for each sentence $\sigma$ of $\mathcal{L}$.
4. Write a set of sentences of $\mathcal{L}^*$ whose models are, up to the choice in part 2, exactly the structures $\mathfrak{A}^*$.
:::
