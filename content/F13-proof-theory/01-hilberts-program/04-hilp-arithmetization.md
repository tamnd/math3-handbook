---
title: PRA talks about proofs
---

$\mathsf{PRA}$ is a theory of numbers. The consistency of a theory is a statement about proofs. To bring them together, we use the idea of Gödel from F2: a proof is a finite object, so it can be a number. The function that checks a proof is then a function on numbers, and $\mathsf{PRA}$ has a sign for it.

## A function that checks proofs

F2 gives each formula $A$ of arithmetic a number $\ulcorner A \urcorner$ and each derivation a number (@def:inc-godel-number). We use the same coding for other languages. If a language has infinitely many function signs, as $\mathsf{PRA}$ has, we need a code for each sign. For $\mathsf{PRA}$ we take the code of the definition, as in @sec:prec-diagonal. We call the number of an object its *code*.

Let $T$ be a theory whose axioms are given by a list $\alpha(0), \alpha(1), \alpha(2), \dots$, where $\alpha$ is a primitive recursive function and $\alpha(n)$ is the code of an axiom. A *proof* in $T$ is a derivation in natural deduction (@def:fnd-derivable) together with a number $n$, such that each open assumption is one of the axioms $\alpha(0), \dots, \alpha(n)$. $\mathsf{PRA}$ and $\mathsf{PA}$ have such a list. A primitive recursive check decides if $n$ is the code of an axiom. If it is, let $\alpha(n) = n$, and if not, let $\alpha(n)$ be a fixed axiom. The function
$$ \mathrm{Prf}_T(p, a) = \begin{cases} 1 & \text{if } p \text{ codes a proof in } T \\ & \text{and } a \text{ is the code of its last formula,} \\ 0 & \text{otherwise} \end{cases} $$ {#eq:hilp-prf}
is primitive recursive. To check a tree, one checks the last rule and then the smaller trees above it. Their codes are smaller numbers, so this is a course-of-values recursion (@prop:prec-course-of-values). All searches in the check are bounded (@thm:prec-closure). F2 writes $\mathrm{Prf}_T$ for a formula. Here it is a function sign of $\mathsf{PRA}$, for the definition that one gets by writing down this check. We write $\mathrm{Prf}_T(p, a)$ also for the formula $\mathrm{Prf}_T(p, a) = \bar{1}$.

Inside $\mathsf{PRA}$ there are now two kinds of numerals. $\bar{n}$ is the numeral of a fixed number $n$. For a variable $x$, the function $\operatorname{num}(x)$ with $\operatorname{num}(0) = \ulcorner 0 \urcorner$ gives the code of the numeral with $x$ signs $S$. If $A(x)$ is a formula, then $\ulcorner A(\dot{x}) \urcorner$ is the function of $x$ that gives the code of $A(\bar{n})$ for $x = n$. It is primitive recursive, since it replaces the variable by $\operatorname{num}(x)$ in a fixed string. The dot says that the value of $x$ is put in, and not the letter $x$. @fig:hilp-levels shows a derivation, its code, and a statement of $\mathsf{PRA}$ about the code.

::: figure fig:hilp-levels {fig=f13-hilp-levels width=1.0}
Three levels. On the left is a proof, a tree of formulas with $A$ at the root. In the middle is its code, a number $p$. On the right is a formula about this number: the check of $p$ and $\ulcorner A \urcorner$ has the value 1. This formula is an equation of $\mathsf{PRA}$, so it can have a proof in $\mathsf{PRA}$, and the way to the right can start again.
:::

## PRA computes

First we stay outside. If a primitive recursive function has a value, then $\mathsf{PRA}$ proves the equation.

::: lemma lem:hilp-computes ($\mathsf{PRA}$ proves true values) {lean="none: Mathlib has no theory PRA"}
Let $f$ be a function sign with $k$ arguments and $f(n_1, \dots, n_k) = m$. Then $\mathsf{PRA} \vdash f(\bar{n}_1, \dots, \bar{n}_k) = \bar{m}$. So $\mathsf{PRA}$ proves each closed formula without quantifiers that is true, and it refutes each one that is false.
:::

::: proof
We use induction on the definition of $f$. For the initial functions the equation is an instance of an axiom. For a composition, $\mathsf{PRA}$ proves the values $f_i(\bar{n}) = \bar{m}_i$ and $g(\bar{m}_1, \dots, \bar{m}_l) = \bar{m}$ by the hypothesis, and the defining equation joins them. For a recursion $h$ from $f$ and $g$ we prove $h(\bar{n}, \bar{j}) = \overline{h(n, j)}$ for $j = 0, 1, 2, \dots$ in turn. The case $j = 0$ uses $f$. The step from $j$ to $j + 1$ uses the value at $j$, a value of $g$, and the second defining equation.

For the last claim, let $m \ne n$. The first axiom of $\mathsf{PRA}$ refutes $\bar{m} = \bar{n}$: it removes one $S$ on both sides until one side is 0. Each closed term is equal to the numeral of its value, by induction on the term. So each closed equation is proved or refuted, and the connectives follow.
:::

The proof is a recipe. It takes the numbers $n_1, \dots, n_k$ and writes a proof. The program `Prove` in @sec:hilp-computing follows it and writes one line for each value that it needs. For $2 + 2 = 4$ there are 10 lines, for $6 \cdot 7 = 42$ there are 212, and for $2^{10} = 1024$ there are 8368. The recipe is itself a primitive recursive function. So we can ask $\mathsf{PRA}$ if the recipe works.

## PRA knows that it computes

We need two operations on proofs. One joins a proof of $A \rightarrow B$ and a proof of $A$. The other puts numerals into a theorem.

::: lemma lem:hilp-operations (Two operations on proofs) {lean="none: Mathlib has no arithmetization of proofs"}
Let $T$ be a theory with a primitive recursive list of axioms, in a language that contains $0$ and $S$.

1. There is a function $\operatorname{mp}$ with this property, and $\mathsf{PRA}$ proves it. Let $p$ be a proof in $T$ of an implication with premise $a$ and conclusion $b$, and let $q$ be a proof in $T$ of $a$. Then $\operatorname{mp}(p, q)$ is a proof in $T$ of $b$.
2. For each theorem $A(x_1, \dots, x_k)$ of $T$ there is a function $\operatorname{inst}_A$ with
$$ \mathsf{PRA} \vdash \mathrm{Prf}_T \bigl( \operatorname{inst}_A(\vec{x}), \ulcorner A(\dot{x}_1, \dots, \dot{x}_k) \urcorner \bigr) . $$
:::

::: proof

1. $\operatorname{mp}(p, q)$ puts the two trees side by side, writes the conclusion under them by the rule ${\to}\mathrm{E}$, and takes the larger of the two bounds for the axioms. The check of the new tree asks if the last step is an instance of the rule and if the two smaller trees pass the check. This is the recursion that defines $\mathrm{Prf}_T$, so $\mathsf{PRA}$ proves it. A larger bound for the axioms does no harm.
2. Take a proof of $\forall x_1 \cdots \forall x_k \, A$ in $T$. It is one fixed object. Let $\operatorname{inst}_A(\vec{x})$ be the code of this proof with $k$ more steps by the rule ${\forall}\mathrm{E}$, for the terms $\operatorname{num}(x_1), \dots, \operatorname{num}(x_k)$. The check of the fixed part has the value 1 by @lem:hilp-computes. The check of the last $k$ steps compares strings that differ in the numerals only. For this, $\mathsf{PRA}$ proves by induction on $x$ that $\operatorname{num}(x)$ is the code of a closed term.
:::

::: theorem thm:hilp-provable-completeness ($\mathsf{PRA}$ proves that it computes) {lean="none: Mathlib has no arithmetization of proofs"}
For each function sign $f$ of $\mathsf{PRA}$ there is a function sign $p_f$ with the same arguments such that
$$ \mathsf{PRA} \vdash \; y = f(\vec{x}) \rightarrow \mathrm{Prf}_{\mathsf{PRA}} \bigl( p_f(\vec{x}), \ulcorner f(\dot{\vec{x}}) = \dot{y} \urcorner \bigr) . $$ {#eq:hilp-provable-completeness}
:::

In words: $\mathsf{PRA}$ proves for all $\vec{x}$ at once that the true equation for $f$ at $\vec{x}$ has a proof in $\mathsf{PRA}$. The lemma before was a statement about $\mathsf{PRA}$ for each single tuple of numbers. This theorem is one statement inside $\mathsf{PRA}$, with variables.

::: proof
The proof is an induction on the definition of $f$, as in @lem:hilp-computes. In each case we write down $p_f$ from the operations of @lem:hilp-operations and check in $\mathsf{PRA}$ that it works. In formulas with more than one arrow, read $A \rightarrow B \rightarrow C$ as $A \rightarrow (B \rightarrow C)$.

*Initial functions.* The formula $\operatorname{zero}(x) = 0$ is a theorem $A(x)$ of $\mathsf{PRA}$, so $p_f(x) = \operatorname{inst}_A(x)$ works. The same holds for a projection. For the successor take $A(x)$ to be $\operatorname{succ}(x) = S(x)$. The code of $S(\bar{n})$ is the code of the numeral of $n + 1$, that is, $\mathsf{PRA}$ proves that $\operatorname{num}(S(x))$ is the code of $S$ applied to $\operatorname{num}(x)$. So $\ulcorner A(\dot{x}) \urcorner$ is the code of $\operatorname{succ}(\dot{x}) = \dot{y}$ for $y = S(x)$.

*Composition.* Let $h(\vec{x}) = g(f_1(\vec{x}), \dots, f_l(\vec{x}))$. The formula
$$ A(\vec{x}, y_1, \dots, y_l, z): \quad f_1(\vec{x}) = y_1 \rightarrow \cdots \rightarrow f_l(\vec{x}) = y_l \rightarrow g(y_1, \dots, y_l) = z \rightarrow h(\vec{x}) = z $$
is a theorem of $\mathsf{PRA}$. Work in $\mathsf{PRA}$ with given $\vec{x}$. Let $y_i = f_i(\vec{x})$ and $z = g(y_1, \dots, y_l) = h(\vec{x})$. Then $\operatorname{inst}_A(\vec{x}, \vec{y}, z)$ is a proof of the instance of $A$ at these numerals. By the hypothesis for $f_1, \dots, f_l$ and $g$, we also have proofs of its $l + 1$ premises, namely $p_{f_i}(\vec{x})$ and $p_g(\vec{y})$. Use $\operatorname{mp}$ $l + 1$ times. The result is $p_h(\vec{x})$, a composition of functions that we have.

*Recursion.* Let $h(\vec{x}, 0) = f(\vec{x})$ and $h(\vec{x}, S(y)) = g(\vec{x}, y, h(\vec{x}, y))$. $\mathsf{PRA}$ proves the two formulas
$$ \begin{aligned} A(\vec{x}, z): \quad & f(\vec{x}) = z \rightarrow h(\vec{x}, 0) = z , \\ B(\vec{x}, y, w, z): \quad & h(\vec{x}, y) = w \rightarrow g(\vec{x}, y, w) = z \rightarrow h(\vec{x}, S(y)) = z . \end{aligned} $$
We define $p_h$ by recursion on $y$. The value $p_h(\vec{x}, 0)$ joins $\operatorname{inst}_A(\vec{x}, f(\vec{x}))$ with $p_f(\vec{x})$ by $\operatorname{mp}$. The value $p_h(\vec{x}, S(y))$ joins the instance of $B$ at $\vec{x}$, $y$, $w = h(\vec{x}, y)$ and $z = h(\vec{x}, S(y))$ first with $p_h(\vec{x}, y)$ and then with $p_g(\vec{x}, y, w)$. This is a primitive recursion, so $p_h$ has a sign.

It remains to prove in $\mathsf{PRA}$ that $p_h(\vec{x}, y)$ is a proof of $h(\dot{\vec{x}}, \dot{y}) = \dot{z}$ for $z = h(\vec{x}, y)$. For fixed $\vec{x}$ this is an equation $E(y)$ between values of primitive recursive functions, so induction on $y$ is allowed. $E(0)$ follows from the hypothesis for $f$, and $E(S(y))$ follows from $E(y)$ and the hypothesis for $g$. A recursion that starts with a number $a$ has the axiom $h(0) = \bar{a}$ for $y = 0$, and the step is the same.
:::

Two inductions are at work here, and they live in different places. The induction on the definition of $f$ is ours. It gives one theorem of $\mathsf{PRA}$ for each $f$, and $\mathsf{PRA}$ has no single theorem for all $f$. The induction on $y$ is inside $\mathsf{PRA}$, and its formula has no quantifiers.

## Theories that contain PRA

We want to use the theorem for other theories, such as $\mathsf{PA}$. The language of $\mathsf{PA}$ has no sign for the power function. But it has formulas that define the graphs of all computable functions (@prop:ginc-graph), and so one can translate.

::: definition def:hilp-contains-pra (A theory that contains PRA) {lean="none: Mathlib has no theory PRA"}
Let $T$ be a theory whose language contains $0$ and $S$. We say that $T$ *contains* $\mathsf{PRA}$ if there is a translation that gives each formula $A$ of $\mathsf{PRA}$ a formula $A^{\circ}$ of $T$ with the same free variables, such that:

1. $\bot^{\circ}$ is $\bot$, $(A \rightarrow B)^{\circ}$ is $A^{\circ} \rightarrow B^{\circ}$, and $A(\bar{n})^{\circ}$ is $A^{\circ}(\bar{n})$ for each number $n$; the code of $A^{\circ}$ is a primitive recursive function of the code of $A$, and $\mathsf{PRA}$ proves these facts;
2. $T \vdash A^{\circ}$ for each theorem $A$ of $\mathsf{PRA}$.
:::

We read $\neg A$ as $A \rightarrow \bot$, so the translation also respects negation. If all signs of $\mathsf{PRA}$ belong to the language of $T$ and $T$ proves the axioms of $\mathsf{PRA}$, take $A^{\circ} = A$. For $\mathsf{PA}$ replace an equation $f(s_1, \dots, s_k) = u$ by the $\Sigma_1$ formula of the graph of $f$ at $s_1, \dots, s_k, u$, and keep an equation with $+$ or $\cdot$ as it is. If a function sign stands inside another one, name the inner value first with a new variable. The signs $0$ and $S$ stay as they are, so numerals are not taken apart. The first condition holds by the way in which the formulas are made. The second one says that $\mathsf{PA}$ proves the defining equations and the induction of $\mathsf{PRA}$ for the translated formulas. This is a fact about the $\beta$ function of Gödel, and Section 8.3 proves it for a small part of $\mathsf{PA}$. Until then we use it as a stated fact.

Let $T$ contain $\mathsf{PRA}$ and have a primitive recursive list of axioms. For a sentence $A$ of $\mathsf{PRA}$ we write
$$ \Box_T A \quad \text{for} \quad \exists p \; \mathrm{Prf}_T \bigl( p, \overline{\ulcorner A^{\circ} \urcorner} \bigr) , \qquad \text{and} \qquad \mathrm{Con}_T = \neg \Box_T \bot . $$ {#eq:hilp-box}
So $\Box_T A$ is a $\Sigma_1$ sentence of $\mathsf{PRA}$ that says "$T$ proves $A$". It plays the part of the sentence $\mathrm{Prov}_T(\overline{\ulcorner A^{\circ} \urcorner})$ of F2. $\mathrm{Con}_T$ is equivalent to a $\Pi_1$ sentence. We can also use $0 = 1$ in place of $\bot$, since $T$ refutes $0 = 1$ and $\mathsf{PRA}$ knows this one proof.

::: corollary cor:hilp-derivability (Derivability conditions in $\mathsf{PRA}$) {lean="none: Mathlib has no arithmetization of proofs"}
Let $T$ be a theory that contains $\mathsf{PRA}$ and has a primitive recursive list of axioms. For all sentences $A$ and $B$ of $\mathsf{PRA}$:

1. if $T \vdash A^{\circ}$, then $\mathsf{PRA} \vdash \Box_T A$;
2. $\mathsf{PRA} \vdash \Box_T (A \rightarrow B) \rightarrow (\Box_T A \rightarrow \Box_T B)$;
3. $\mathsf{PRA} \vdash \Box_T A \rightarrow \Box_T \Box_T A$.

Moreover, for each formula $C(\vec{x})$ of $\mathsf{PRA}$ without quantifiers,
$$ \mathsf{PRA} \vdash C(\vec{x}) \rightarrow \exists p \; \mathrm{Prf}_T \bigl( p, \ulcorner C^{\circ}(\dot{\vec{x}}) \urcorner \bigr) . $$ {#eq:hilp-sigma-complete}
:::

::: proof

1. A proof of $A^{\circ}$ in $T$ has a code $m$, and $\mathrm{Prf}_T(\bar{m}, \overline{\ulcorner A^{\circ} \urcorner})$ is a true closed equation. $\mathsf{PRA}$ proves it by @lem:hilp-computes.

2. This is part 1 of @lem:hilp-operations, since $(A \rightarrow B)^{\circ}$ is $A^{\circ} \rightarrow B^{\circ}$.

We prove @eq:hilp-sigma-complete before part 3. Go back to the proof of @thm:hilp-provable-completeness. For one function $f$ it uses finitely many theorems $A$ of $\mathsf{PRA}$, their instances at numerals, and $\operatorname{mp}$. The translations $A^{\circ}$ are theorems of $T$, and by condition 1 of @def:hilp-contains-pra their instances are the translations of the instances. So the same construction gives a function $p^T_f$, and $\mathsf{PRA}$ proves that $p^T_f(\vec{x})$ is a proof in $T$ of the translation of $f(\dot{\vec{x}}) = \dot{y}$ for $y = f(\vec{x})$. Take $f = \chi_C$ from @lem:hilp-indicator. Work in $\mathsf{PRA}$ and suppose $C(\vec{x})$. Then $\chi_C(\vec{x}) = \bar{1}$, so $T$ proves the translation of $\chi_C(\dot{\vec{x}}) = \bar{1}$. The formula $\chi_C(\vec{x}) = \bar{1} \rightarrow C(\vec{x})$ is a theorem of $\mathsf{PRA}$. An instance of its translation and $\operatorname{mp}$ give a proof of $C^{\circ}(\dot{\vec{x}})$ in $T$.

3. Let $a = \ulcorner A^{\circ} \urcorner$, and let $C(p)$ be the formula $\mathrm{Prf}_T(p, \bar{a})$. Work in $\mathsf{PRA}$ and suppose $C(p)$. By @eq:hilp-sigma-complete, $T$ proves the translation of $C(\dot{p})$. The formula $C(p) \rightarrow \Box_T A$ is a theorem of $\mathsf{PRA}$, by the rule for $\exists$. An instance of its translation and $\operatorname{mp}$ give a proof of $(\Box_T A)^{\circ}$ in $T$. So $\Box_T \Box_T A$.
:::

F5 has these conditions for theories that contain $\mathsf{PA}$ (@prop:ginc-derivability), and it takes the second and the third one from the literature. Now all three are proved, and they hold in the weak theory $\mathsf{PRA}$. A finitary mathematician can check the reasoning in the next section.

::: pitfall pit:hilp-reflection (Knowing about a proof and having it)
The converse of the third condition is not on the list, and neither is $\Box_T A \rightarrow A$. If $\mathsf{PRA}$ proves "$T$ proves $A$", then a proof of $A$ in $T$ exists in fact, because $\mathsf{PRA}$ proves only true sentences. But the implication $\Box_T A \rightarrow A$ inside $T$ is a new claim. By the theorem of Löb (@thm:ginc-lob), $\mathsf{PA}$ proves it only when $\mathsf{PA}$ proves $A$ itself.
:::

::: check chk:hilp-arithmetization

1. What is the difference between $\overline{\ulcorner A(x) \urcorner}$ and $\ulcorner A(\dot{x}) \urcorner$?
2. The induction formula $E(y)$ in the proof of @thm:hilp-provable-completeness speaks of proofs. Why has it no quantifier?
3. Which of the three conditions needs @thm:hilp-provable-completeness, and which one needs only @lem:hilp-computes?
:::
