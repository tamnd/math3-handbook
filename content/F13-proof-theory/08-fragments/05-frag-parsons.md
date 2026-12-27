---
title: The theorem of Parsons, Mints and Takeuti
---

A proof in $\mathsf{I}\Sigma_1$ shows that for each $x$ there is a $y$ with some property that a machine can check. How can one find $y$? In this section we read a function out of the proof. It turns out to be primitive recursive, whatever the proof does. This is the promise of Chapter 5 for the first level, and it closes the case of the function of Ackermann.

## Reading a proof as a program

We begin with one proof. In the language with signs we need a short formula for $y = 2^x$. Take the number $y$ and halve it $x$ times, where the half of an odd number is 0. Let $P(x, y)$ say that the result is 1. This is an equation of $\mathsf{PRA}$. For example, $P(5, 32)$ is true, since we get 32, 16, 8, 4, 2, 1. $\mathsf{PRA}$ proves the two facts $P(0, 1)$ and $P(x, y) \rightarrow P(S(x), y + y)$.

::: example ex:frag-witness-power (The witness function for $2^x$)
Here is the proof that $2^x$ exists, as a derivation in the calculus of $\mathsf{I}\Sigma_1$.

| | Sequent | Rule | Function for $\exists w$ |
| --- | --- | --- | --- |
| 1 | $\neg P(y, v), \; P(S(y), v + v)$ | provable in $\mathsf{PRA}$ | |
| 2 | $\neg P(y, v), \; \exists w \, P(S(y), w)$ | $\exists$ from 1 | $v + v$ |
| 3 | $\forall v \, \neg P(y, v), \; \exists w \, P(S(y), w)$ | $\forall$ from 2 | $g(y, v) = v + v$ |
| 4 | $\forall v \, \neg P(0, v), \; \exists w \, P(x, w)$ | induction from 3 | $h(x, v)$ |
| 5 | $P(0, 1)$ | provable in $\mathsf{PRA}$ | |
| 6 | $\exists w \, P(0, w)$ | $\exists$ from 5 | 1 |
| 7 | $\exists w \, P(x, w)$ | cut of 6 and 4 | $h(x, 1)$ |

The last column has for each sequent a function that finds a witness. In line 3 the formula $\forall v \, \neg P(y, v)$ takes a number $v$ in: if $P(y, v)$ holds for this $v$, then $g(y, v)$ is a witness for $S(y)$. The induction repeats this step. So its function is made by a recursion:
$$ h(0, v) = v , \qquad h(S(y), v) = g(y, h(y, v)) = h(y, v) + h(y, v) . $$ {#eq:frag-witness-power}
In the cut, line 6 delivers the number 1, and line 4 takes it in. For $x = 5$ the values of $h(0, 1), \dots, h(5, 1)$ are 1, 2, 4, 8, 16, 32. So $h(x, 1) = 2^x$.
:::

Look at the last three rules. A cut becomes a composition of functions, and an induction becomes a primitive recursion. These are the two ways to make new primitive recursive functions. This is the idea of the **witnessing method**: follow a derivation from the top down, and carry a function that finds the witnesses of each sequent. @fig:frag-witness shows the numbers that flow through our example.

::: figure fig:frag-witness {fig=f13-frag-witness width=1.0}
The derivation of @ex:frag-witness-power as a flow of numbers. Each box is one sequent. Numbers enter a box on the left, for its formula with $\forall$, and leave it on the right as witnesses. The box of the induction contains the step box and uses it again and again.
:::

## The witnessing lemma

We need formulas with one quantifier each. By @prop:frag-signs a list of quantifiers of one kind can be joined into one. So we may take $\mathsf{I}\Sigma_1$ with induction only for formulas $\exists v \, B$ and $B$, with $B$ without quantifiers. Let $\Phi$ be the set of all formulas
$$ B , \qquad \exists v \, B , \qquad \forall u \, B \qquad (B \text{ without quantifiers, in negation normal form}). $$ {#eq:frag-simple-class}
This set fits @def:frag-free-cut. If the end of a derivation is in $\Phi$, then by @thm:frag-free-cut we may suppose that all formulas are in $\Phi$. Hence each sequent has the form
$$ \forall u \, A_1(u), \dots, \forall u \, A_p(u), \; \exists v \, B_1(v), \dots, \exists v \, B_q(v), \; D $$ {#eq:frag-witness-sequent}
where $D$ stands for the formulas without quantifiers. All these formulas can contain free variables. Let $\vec{z}$ be a list of them.

What does it mean to witness this sequent? The formulas with $\forall$ take in a number each, say $u_1, \dots, u_p$. If all formulas $A_i(u_i)$ are false and $D$ is false, then one of the formulas with $\exists$ must be true, and we want to know a witness.

::: lemma lem:frag-witnessing (Witnesses) {lean="none: Mathlib has no fragments of arithmetic and no theory PRA"}
For each derivation in the calculus of $\mathsf{I}\Sigma_1$ with all formulas in $\Phi$ there are function signs $f_1, \dots, f_q$ of $\mathsf{PRA}$ such that, with the last sequent written as in @eq:frag-witness-sequent,
$$ \mathsf{PRA} \; \vdash \; \bigvee_i A_i(u_i) \; \vee \; \bigvee_j B_j\bigl(f_j(\vec{z}, \vec{u})\bigr) \; \vee \; D . $$ {#eq:frag-witness-disjunction}
:::

The proof goes from the top of the derivation down to its end, with one case for each rule. Before you read it, try the cut and the induction with @ex:frag-witness-power in mind.

::: proof
We use induction on the height of the derivation. The induction is outside of $\mathsf{PRA}$: for each derivation we build the signs and one proof in $\mathsf{PRA}$. Some things are common to all cases.

- *Tests.* By @lem:hilp-indicator each formula without quantifiers has a function sign that tells whether it is true. So "take $a$ if $B(a)$ is true, and $b$ if not" is primitive recursive.
- *Two copies.* A sequent is a set, so a rule can make a formula that is there already. If we have two functions $f$ and $f'$ for the same formula $\exists v \, B$, take $f$ if $B(f)$ is true, and $f'$ if not. For two copies of $\forall u \, A$ use the same number $u$.
- *Lost variables.* If a free variable of a premise does not occur in the conclusion, put 0 for it.

In each case we suppose that the disjunction for the conclusion is false for some values, and look for a contradiction. The argument uses only the disjunctions for the premises, logic and, in the last case, an induction without quantifiers. So it is a proof in $\mathsf{PRA}$.

*Axiom.* The literals of an axiom are in $D$, and $\mathsf{PRA}$ proves $D$. Let all $f_j$ be 0.

*Rules for $\vee$ and $\wedge$.* The main formula has no quantifier, since it is in $\Phi$. For $\vee$ keep the functions of the premise. For $\wedge$ let $g_j$ and $g_j'$ be the functions of the premises with $D_1$ and $D_2$. Take $g_j$ if $B_j(g_j)$ is true, and $g_j'$ if not. If the conclusion is false, no $g_j$ and no $g_j'$ is a witness. So the first premise gives $D_1$ and the second one $D_2$. Then $D_1 \wedge D_2$ is true, a contradiction.

*Rule for $\forall$.* The premise has $A(y)$ with an eigenvariable $y$, and the conclusion has $\forall u \, A(u)$. The new number $u$ is put for $y$ in the functions of the premise.

*Rule for $\exists$.* The premise has $B(t)$, and the conclusion has $\exists v \, B(v)$. The function for this formula is $t$, and the other functions stay.

*Cut.* If the cut formula has no quantifier, do as for $\wedge$. If not, the premises are $\Gamma, \exists v \, B(v)$ and $\Gamma, \forall v \, \neg B(v)$. Let $g_j$ and $g$ be the functions of the first premise, with $g$ for the cut formula. Let $h_j(\dots, v)$ be the functions of the second premise, where $v$ is the number for the cut formula. Take
$$ f_j = \begin{cases} g_j & \text{if } B_j(g_j) \text{ is true,} \\ h_j(\dots, g) & \text{if not.} \end{cases} $$ {#eq:frag-witness-cut}
Suppose that the conclusion is false. Then no $g_j$ is a witness, so the first premise gives $B(g)$. Now use the second premise with $v = g$. The formula $\neg B(g)$ is false, so some $h_j(\dots, g)$ is a witness. But this is $f_j$, a contradiction.

*Induction rule.* Let the induction formula be $\exists v \, B(y, v)$. The premise is $\Gamma, \; \forall v \, \neg B(y, v), \; \exists v \, B(S(y), v)$. Its functions are $g(y, v)$ for the last formula and $g_j(y, v)$ for the side formulas, where $v$ is the number for the second formula. We do not write the other arguments $\vec{z}$ and $\vec{u}$. The conclusion is $\Gamma, \; \forall v \, \neg B(0, v), \; \exists v \, B(t, v)$. Define
$$ h(0, v) = v , \qquad h(S(y), v) = g(y, h(y, v)) . $$ {#eq:frag-witness-recursion}
The function for $\exists v \, B(t, v)$ is $h(t, v)$. For a side formula $\exists v \, B_j$ we look for a step at which a side formula gets its witness. Let $m$ be the least $y < t$ such that $g_i(y, h(y, v))$ is a witness for some side formula $\exists v \, B_i$, and let $m = 0$ if there is none. Take $f_j = g_j(m, h(m, v))$.

Suppose that the conclusion is false. Then $\neg B(0, v)$ is false, so $B(0, v)$ is true. No side formula has a witness at $m$, and so by the choice of $m$ none has one at any $y < t$. So for each $y < t$ the premise, with $h(y, v)$ for its number $v$, gives
$$ B\bigl(y, h(y, v)\bigr) \rightarrow B\bigl(S(y), h(S(y), v)\bigr) . $$
By induction on $y$ for the formula $y \le t \rightarrow B(y, h(y, v))$, which has no quantifiers, we get $B(t, h(t, v))$. This is a contradiction. If the induction formula has no quantifier, leave out $h$ and the numbers $v$, and argue in the same way.
:::

What if a side formula gets its witness in the middle of an induction? The induction would then be broken: the step no longer has to give $B(S(y), \dots)$. The proof does not try to repair it. It returns the witness of the side formula from the first place where this happens. For this, all formulas must be testable, and so it is important that $B$ has no quantifiers. This is where the method, in this form, stops for $\mathsf{I}\Sigma_2$.

## The theorem

::: theorem thm:frag-parsons (Parsons, Mints, Takeuti) {lean="none: Mathlib has no fragments of arithmetic and no theory PRA"}
Let $\theta(\vec{x}, \vec{y})$ be a formula without quantifiers in the language of $\mathsf{PRA}$. If $\mathsf{I}\Sigma_1 \vdash \forall \vec{x} \, \exists \vec{y} \, \theta(\vec{x}, \vec{y})$, then there are function signs $\vec{f}$ with
$$ \mathsf{PRA} \vdash \theta\bigl(\vec{x}, \vec{f}(\vec{x})\bigr) . $$
So $\mathsf{I}\Sigma_1$ and $\mathsf{PRA}$ prove the same $\Pi_2$ sentences.
:::

::: proof
$\mathsf{I}\Sigma_1$ also proves $\exists \vec{y} \, \theta(\vec{x}, \vec{y})$ with free variables $\vec{x}$. Join the list $\vec{y}$ into one variable. Then the end is in $\Phi$, and by part 1 of @thm:frag-free-cut there is a derivation with all formulas in $\Phi$. Apply @lem:frag-witnessing to it. The end has no formula with $\forall$ and no $D$. So the disjunction is $\theta(\vec{x}, f(\vec{x}))$, where the parts of the number $f(\vec{x})$ are the values for $\vec{y}$.

For the last claim, let $\mathsf{I}\Sigma_1$ prove a $\Pi_2$ sentence. By the first part and the rule for $\exists$, $\mathsf{PRA}$ proves it. The other direction holds because $\mathsf{I}\Sigma_1$ contains $\mathsf{PRA}$.
:::

What does it mean that $\mathsf{PRA}$ proves a $\Pi_2$ sentence? In this volume $\mathsf{PRA}$ has all of first-order logic, so the sentence is one of its formulas (@def:hilp-pra). In a version of $\mathsf{PRA}$ without quantifiers one cannot write it. But then the theorem still says something: the formula $\theta(\vec{x}, \vec{f}(\vec{x}))$ has no quantifiers.

The theorem is about $\Pi_2$ sentences, and not about all sentences. $\mathsf{PRA}$ does not prove all axioms of $\mathsf{I}\Sigma_1$. @exr:frag-pra-no-induction leads you to a proof of this.

A sentence of $\mathcal{L}_A$ with bounded quantifiers inside is covered too. By @prop:frag-signs one can write its bounded part without quantifiers.

## What $\mathsf{I}\Sigma_1$ cannot compute

::: corollary cor:frag-primitive-recursive (The provably total functions of $\mathsf{I}\Sigma_1$) {lean="none: Mathlib has no fragments of arithmetic and no theory PRA"}
For a function $f \colon \mathbb{N} \to \mathbb{N}$ the following are equivalent.

1. $f$ is primitive recursive.
2. $f$ is provably total in $\mathsf{PRA}$.
3. $f$ is provably total in $\mathsf{I}\Sigma_1$.

The same holds for functions with more arguments.
:::

::: proof
*From 1 to 2.* We need one program for $f$ that $\mathsf{PRA}$ trusts. Take the search program of @lem:ptot-search for the formula $y = f(x)$ and the output $u(x, y) = y$. $\mathsf{PRA}$ proves $\exists y \; y = f(x)$, and so by the lemma it proves $\mathrm{Tot}(\bar{e})$. By part 2 of the lemma the output is $f(x)$.

*From 2 to 3.* $\mathsf{I}\Sigma_1$ contains $\mathsf{PRA}$.

*From 3 to 1.* Let $e$ compute $f$, and let $\mathsf{I}\Sigma_1$ prove $\forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. By @thm:frag-parsons there is a primitive recursive $g$ such that $\mathsf{PRA}$ proves $\mathrm{Run}(\bar{e}, x, g(x))$. The theorems of $\mathsf{PRA}$ are true. So $f(x) = U(g(x))$, and $f$ is primitive recursive.
:::

::: example ex:frag-ackermann (The function of Ackermann in $\mathsf{I}\Sigma_2$)
*A formula for the graph.* Call a finite list $w$ of triples $(a, b, c)$ *good* if each triple in it is of one of these kinds.

- $a = 0$ and $c = S(b)$.
- $a = S(a')$ and $b = 0$, and $(a', 1, c)$ is earlier in the list.
- $a = S(a')$ and $b = S(b')$, and for some $d$ the triples $(a, b', d)$ and $(a', d, c)$ are earlier.

A list can be coded by one number, and "$w$ is good" is a primitive recursive condition. Let $G(x, y, z)$ be the $\Sigma_1$ formula "there is a good list that contains $(x, y, z)$". If two lists are good, so is the first one followed by the second one. So $\mathsf{PRA}$ proves
$$ G(0, y, S(y)) , \quad G(x, 1, z) \rightarrow G(S(x), 0, z) , \quad G(S(x), y, d) \wedge G(x, d, z) \rightarrow G(S(x), S(y), z) . $$

*Two inductions.* We argue in $\mathsf{I}\Sigma_2$ as in @ex:frag-four-proofs. The outer induction is on $x$ for the formula $\forall y \, \exists z \, G(x, y, z)$. It is $\Pi_2$, and by @thm:frag-induction-least $\mathsf{I}\Sigma_2$ has induction for it. The inner induction is on $y$ for the $\Sigma_1$ formula $\exists z \, G(S(x), y, z)$. So $\mathsf{I}\Sigma_2$ proves $\forall x \, \forall y \, \exists z \, G(x, y, z)$. By @lem:ptot-search the program that searches for a good list is provably total.

*Where $\mathsf{I}\Sigma_1$ is not enough.* The inner induction is one of $\mathsf{I}\Sigma_1$, and so is everything before it. Only the outer induction is not. For a fixed number $m$, $\mathsf{I}\Sigma_1$ proves $\forall y \, \exists z \, G(\bar{m}, y, z)$ by $m$ inner inductions, one after another. It does not prove the statement for all $x$, and this is not a lack of skill. The function of Ackermann is not primitive recursive (@thm:prec-ackermann-not-pr). So by @cor:frag-primitive-recursive no program for it is provably total in $\mathsf{I}\Sigma_1$.
:::

This is the claim of @sec:frag-opening on all proofs: each proof that $A(x, y)$ always has a value, by any program, uses induction for a formula that is not $\Sigma_1$.

::: check chk:frag-parsons

1. In @ex:frag-witness-power the formula $P(0, 5)$ is false. Compute $h(3, 5)$. Why does this not contradict the lemma?
2. In the case of the cut, why do we test $B_j(g_j)$ first? Could we always take $h_j(\dots, g)$?
3. The proof of the lemma uses induction in $\mathsf{PRA}$ in one case. For which formula?
4. Where does the proof of @lem:frag-witnessing fail for an induction formula $\exists v \, \forall w \, B(y, v, w)$?
:::
