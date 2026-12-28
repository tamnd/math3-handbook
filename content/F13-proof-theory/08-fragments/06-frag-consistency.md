---
title: Each level sees the one below
---

By the second incompleteness theorem $\mathsf{I}\Sigma_1$ does not prove that $\mathsf{I}\Sigma_1$ is consistent. Does $\mathsf{I}\Sigma_2$ prove it? A natural try is: "All axioms are true, the rules keep truth, and $0 = 1$ is false." The trouble is the word "true". No formula defines truth for all sentences (@thm:inc-tarski). But for the formulas with at most $n$ blocks of quantifiers there is a truth formula. And after free-cut elimination only such formulas occur in a proof of $0 = 1$.

## Truth for one class

In this section we use the language $\mathcal{L}_A$, with bounded formulas in $\Sigma_n$ and $\Pi_n$ as in @def:frag-classes. The calculus of @def:frag-induction-rule also works for $\mathcal{L}_A$. Its arithmetic axioms are now the axioms of $\mathsf{Q}$. In @def:pa-robinson two of them have a quantifier without a bound, and we write them with bounded formulas:

- Q3 becomes $\Gamma, \; t = 0, \; \exists y < t \; t = S(y)$;
- Q8 becomes $\Gamma, \; \neg s < t, \; \exists z < t \; s + S(z) = t$ and $\Gamma, \; s + S(u) \ne t, \; s < t$.

In $\mathsf{I}\Sigma_0$ this is the same, since the numbers $y$ and $z$ of the old axioms are smaller than $t$. So all main formulas of axioms are bounded. Let $\Phi_n$ be the set of all $\Sigma_n$ and $\Pi_n$ formulas of $\mathcal{L}_A$, in negation normal form. It is closed as @def:frag-free-cut asks. The proof of @thm:frag-free-cut used only that the main formulas of axioms and induction rules are in $\Phi$. So the theorem holds here too.

An *assignment* $s$ is a code of a finite list that gives a number to each variable that we need. All other variables count as 0. Let $s[x := v]$ be $s$ with the new value $v$ for $x$, and let $\operatorname{val}(t, s)$ be the value of the term $t$. Terms are built with $0, S, +, \cdot$ only, so $\operatorname{val}$ is primitive recursive. For a bounded formula $\theta$ let $\operatorname{Sat}_0(\theta, s)$ say that $\theta$ is true under $s$. It is primitive recursive too: go through the parts of $\theta$, and try all values below the bound at a bounded quantifier.

How do we say that $\exists \vec{y} \, \forall \vec{z} \, \theta$ is true? The formula can have a thousand variables, but it has two blocks. So the truth formula needs two quantifiers. The first one asks for a list of values for $\vec{y}$, and the second one runs over the lists of values for $\vec{z}$:
$$ \mathrm{Tr}_{\Sigma_2}(a, s) \; = \; \exists p \, \forall q \; \; \operatorname{Sat}_0 \bigl( \text{the bounded part of } a, \; s[\vec{y} := p][\vec{z} := q] \bigr) . $$ {#eq:frag-truth-two}
In general let $\mathrm{Tr}_{\Sigma_n}(a, s)$ have $n$ such quantifiers. To find the bounded part of $a$, take off quantifiers from the left until a bounded formula is left. If a block is missing in $a$, its quantifier changes nothing. For $a$ in $\Pi_n$ let $\mathrm{Tr}_{\Pi_n}(a, s)$ be $\neg \mathrm{Tr}_{\Sigma_n}(\neg a, s)$. F5 has the same formulas for sets of numbers (@prop:ahier-truth). We need more: a weak theory must prove that they behave like truth.

::: lemma lem:frag-truth (Truth formulas) {lean="none: Mathlib has no truth definitions for arithmetic"}
Let $n \ge 1$. In $\mathsf{I}\Sigma_1$ the formula $\mathrm{Tr}_{\Sigma_n}$ is $\Sigma_n$, and $\mathrm{Tr}_{\Pi_n}$ is $\Pi_n$. For a formula in both classes they are equivalent. Write $\mathrm{Tr}(a, s)$ for the one that fits to $a$. $\mathsf{I}\Sigma_1$ proves for all codes of formulas in $\Phi_n$ and all assignments $s$:

1. $\mathrm{Tr}$ is right for literals, and $\mathrm{Tr}(\neg A, s) \leftrightarrow \neg \mathrm{Tr}(A, s)$;
2. for bounded $A$ and $B$, $\mathrm{Tr}(A \wedge B, s) \leftrightarrow \mathrm{Tr}(A, s) \wedge \mathrm{Tr}(B, s)$, and the same for $\vee$;
3. $\mathrm{Tr}(\exists x \, A, s) \leftrightarrow \exists v \, \mathrm{Tr}(A, s[x := v])$, and the same for $\forall$;
4. $\mathrm{Tr}(A[t/x], s) \leftrightarrow \mathrm{Tr}(A, s[x := \operatorname{val}(t, s)])$, and $\mathrm{Tr}(A, s)$ depends only on the values of the free variables of $A$.

For each single formula $A(x_1, \dots, x_k)$ in $\Phi_n$ it also proves

5. $\mathrm{Tr}(\ulcorner A \urcorner, s) \leftrightarrow A(s_1, \dots, s_k)$, where $s_i$ is the value of $x_i$ in $s$.
:::

::: proof
*The class.* $\operatorname{Sat}_0$ is primitive recursive, so by @thm:frag-pra-in-isigma it is $\Delta_1$ in $\mathsf{I}\Sigma_1$. If the last of the $n$ quantifiers is $\exists$, write it as a $\Sigma_1$ formula, and if not, as a $\Pi_1$ formula. The new quantifiers join the last block. If a formula has fewer than $n$ blocks, some quantifiers of $\mathrm{Tr}_{\Sigma_n}$ and $\mathrm{Tr}_{\Pi_n}$ do nothing, and what is left is the same.

*Bounded formulas.* For $\operatorname{Sat}_0$ parts 1 and 2 are the equations of its recursion. So is part 3, where $A$ has the form $x < t \wedge B$ or $\neg x < t \vee B$, and only the values $v$ below the value of $t$ matter. For part 4 let $x$ and $t$ be fixed. Use induction on $A$ for the statement that the claim holds for all $s$. This is $\Pi_1$. At a quantifier for $y$ in $A$ apply the hypothesis to $s[y := v]$. By our convention on bound variables we may suppose that $y$ is not in $t$, so $\operatorname{val}(t, s)$ does not change. The claim about free variables has the same proof.

*Blocks.* Part 1 for $\neg$ holds by definition. In part 3 let $\exists x$ be the first quantifier of the first block. A list of values for this block is one value $v$ together with a list for the rest. So $\exists p$ can be split into $\exists v \, \exists p'$, and this is the claim. Part 4 follows from the bounded case, since the lists $p, q, \dots$ give values to other variables than $x$ and those of $t$.

*Part 5.* This is an induction on $A$ outside of the theory. Each step is one of the parts 1 to 3 for the code of a fixed formula.
:::

Parts 1 to 4 are single sentences, with quantifiers over codes. Part 5 is a scheme, one theorem for each $A$. This difference will matter below.

## A proof of consistency

::: theorem thm:frag-consistency (The next level proves consistency) {lean="none: Mathlib has no fragments of arithmetic"}
Let $n \ge 1$.

1. $\mathsf{I}\Sigma_{n + 1}$ proves the consistency of $\mathsf{I}\Sigma_n$, that is, the sentence $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ made from a primitive recursive list of the axioms.
2. $\mathsf{I}\Sigma_n$ does not prove this sentence. So $\mathsf{I}\Sigma_{n + 1}$ is stronger than $\mathsf{I}\Sigma_n$, already for $\Pi_1$ sentences.
3. $\mathsf{PA}$ proves $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ for each $n$. It does not prove the one sentence "for all $n$, $\mathsf{I}\Sigma_n$ is consistent".
:::

@fig:frag-consistency shows the plan of the proof.

::: figure fig:frag-consistency {fig=f13-frag-consistency width=1.0}
How one level sees the one below. On the left a proof of $0 = 1$ in the lower theory loses its free cuts. On the right the higher theory reads the result from the top down with one truth formula, and it has the induction for this.
:::

The proof of part 1 has three steps, and all of them are carried out inside $\mathsf{I}\Sigma_{n + 1}$:

1. turn a proof of $0 = 1$ into a derivation with all formulas in $\Phi_n$;
2. show by induction that each such derivation has a true end;
3. see that $0 = 1$ is not true.

::: proof

1. We argue in $\mathsf{I}\Sigma_{n + 1}$. Suppose that $p$ is a proof of $0 = 1$ in $\mathsf{I}\Sigma_n$.

   *Step 1.* The proofs of @prop:focl-equivalent and @prop:frag-induction-rule turn $p$ into a derivation of the sequent $0 = 1$ in the calculus of $\mathsf{I}\Sigma_n$. By @thm:frag-free-cut there is one without free cuts. These transformations are primitive recursive, and $\mathsf{PRA}$ proves that they do what they should. By @thm:frag-pra-in-isigma our theory contains $\mathsf{PRA}$. In the new derivation all formulas are in $\Phi_n$, as in part 2 of the theorem on free cuts.

   *Step 2.* For a derivation $d$ with all formulas in $\Phi_n$ let $V(d)$ be the statement
$$ \text{for all assignments } s \text{ there is a formula } A \text{ in the last sequent of } d \text{ with } \mathrm{Tr}(A, s) . $$ {#eq:frag-valid-end}
   What is its class? $\mathrm{Tr}$ is made from a $\Sigma_n$ and a $\Pi_n$ formula, so it can be written as a $\Sigma_{n + 1}$ and as a $\Pi_{n + 1}$ formula. The last sequent is a finite list, so "there is a formula in it" is a bounded quantifier. By @lem:frag-bounded and @thm:frag-collection it does not lead out of $\Pi_{n + 1}$. With "for all $s$" in front, $V(d)$ is $\Pi_{n + 1}$ in $\mathsf{I}\Sigma_{n + 1}$. By @thm:frag-induction-least we have the least number principle for its negation. So if $V(d)$ fails for some $d$, take the smallest code $d$ of this kind. The derivations of its premises have smaller codes, and $V$ holds for them. We look at the last rule. Let $s$ be an assignment under which no formula of the last sequent is true.

   - *Logical axioms.* Suppose that all literals of such a sequent are false under $s$. Then all terms with $t \sim u$ in the sense of @lem:focl-axioms have equal values, by induction on the steps that build $\sim$. So by that lemma the sequent has $\top$, or an equation between equal values, or a literal and its negation with equal values. By part 1 of @lem:frag-truth one of them is true, a contradiction. *Arithmetic axioms* are true by the lemma and the laws of $\mathsf{Q}$.
   - *Rules for $\wedge$ and $\vee$.* The main formula is bounded, since in $\Phi_n$ a formula with such an outer sign has no quantifier in front. Use part 2.
   - *Rule for $\forall$.* The premise has $A(y)$, and $y$ is not free in the conclusion. For each number $v$ the side formulas are false under $s[y := v]$ too, by part 4. So $A(y)$ is true under it. By part 3 the main formula $\forall x \, A(x)$ is true under $s$, a contradiction.
   - *Rule for $\exists$.* The formula $A(t)$ is true under $s$. By parts 4 and 3 so is $\exists x \, A(x)$.
   - *Cut.* $C$ and $\neg C$ would both be true under $s$, against part 1.
   - *Induction rule.* The premise is $\Gamma, \neg A(y), A(S(y))$, and $\Gamma$ is false under $s[y := v]$ for each $v$. So $\mathrm{Tr}(A(y), s[y := v])$ implies $\mathrm{Tr}(A(y), s[y := S(v)])$ for each $v$, by part 4. The formula $\neg A(0)$ is false under $s$, so we have $\mathrm{Tr}(A(y), s[y := 0])$. Now $A$ is in $\Sigma_n$, and $\mathrm{Tr}_{\Sigma_n}(A(y), s[y := v])$ is a $\Sigma_n$ formula with the variable $v$. By $\Sigma_n$ induction it holds for all $v$, in particular for the value of $t$. By part 4, $A(t)$ is true under $s$, a contradiction.

   *Step 3.* So $V(d)$ holds for all $d$. But $0 = 1$ is false under each assignment. Hence there is no proof $p$.

2. $\mathsf{I}\Sigma_n$ is consistent, because its axioms are true for the numbers. It contains $\mathsf{PRA}$, and its axioms have a primitive recursive list. So @thm:hilp-second applies. $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ is a $\Pi_1$ sentence.

3. The first claim follows from part 1, since $\mathsf{PA}$ contains $\mathsf{I}\Sigma_{n + 1}$. For the second claim, let $p$ be a proof of $0 = 1$ in $\mathsf{PA}$. From $p$ one can compute an $n$ such that all axioms of induction in $p$ are provable in $\mathsf{I}\Sigma_n$, and a proof of $0 = 1$ in $\mathsf{I}\Sigma_n$. $\mathsf{PRA}$ proves this. So the sentence implies $\mathrm{Con}_{\mathsf{PA}}$, and by @thm:hilp-second $\mathsf{PA}$ does not prove it.
:::

Where do we need more than $\Sigma_n$ induction? Not in the case of the induction rule: this one is an induction of the lower theory, translated with the truth formula. We need it for the way through the derivation. The statement $V(d)$ has a quantifier over all assignments in front of $\mathrm{Tr}$, and this costs one more level.

The same proof works for $n = 0$, with $\operatorname{Sat}_0$ as the truth formula. Then $V(d)$ is $\Pi_1$. So $\mathsf{I}\Sigma_1$ proves the consistency of $\mathsf{I}\Sigma_0$.

## Finitely many axioms

$\mathsf{I}\Sigma_n$ has one axiom of induction for each $\Sigma_n$ formula. With a truth formula one can say all of them in one sentence.

::: proposition prop:frag-finite (Finite axiom systems) {lean="none: Mathlib has no fragments of arithmetic"}
For each $n \ge 1$ there is a finite set of sentences that proves the same formulas as $\mathsf{I}\Sigma_n$.
:::

::: proof
Let $I$ be the sentence
$$ \begin{aligned} \forall a \, \forall x \, \forall s \; \Bigl( & \mathrm{Tr}_{\Sigma_n}(a, s[x := 0]) \wedge \forall v \bigl( \mathrm{Tr}_{\Sigma_n}(a, s[x := v]) \rightarrow \mathrm{Tr}_{\Sigma_n}(a, s[x := S(v)]) \bigr) \\ & \rightarrow \forall v \, \mathrm{Tr}_{\Sigma_n}(a, s[x := v]) \Bigr) . \end{aligned} $$ {#eq:frag-one-axiom}
Up to an equivalence in $\mathsf{I}\Sigma_1$ it is one axiom of $\mathsf{I}\Sigma_n$, with the parameters $a$, $x$ and $s$. Which facts do we need to get back the axiom for a formula $A(x, \vec{z})$ in $\Sigma_n$? We need part 5 of @lem:frag-truth for $A$. This is a different theorem for each $A$, but its proofs have a common stock. They use

- parts 1 to 3 of the lemma, which are finitely many sentences;
- the fact that for all $\vec{z}$ there is an assignment with these values, and the laws of $s[x := v]$ and $\operatorname{val}$, finitely many sentences again;
- true facts on codes of fixed formulas, such as "$\ulcorner A \wedge B \urcorner$ is the conjunction of $\ulcorner A \urcorner$ and $\ulcorner B \urcorner$". They are true $\Sigma_1$ sentences, and $\mathsf{Q}$ proves them (@thm:ginc-sigma-one-complete).

$\mathsf{I}\Sigma_1$ proves the sentences of the first two kinds, and these proofs use only finitely many axioms of $\mathsf{I}\Sigma_1$. Let $F$ be the set of these axioms together with those of $\mathsf{Q}$. Then $F$ proves part 5 for each $A$. So $F$ and $I$ together prove the axiom of induction for each $A$ in $\Sigma_n$. All of them are theorems of $\mathsf{I}\Sigma_n$.
:::

::: corollary cor:frag-not-finite (Peano arithmetic has no finite axiom system) {lean="none: Mathlib has no fragments of arithmetic"}
No finite set of sentences proves the same formulas as $\mathsf{PA}$. In particular $\mathsf{PA}$ is not the same as any $\mathsf{I}\Sigma_n$.
:::

::: proof
Suppose that the finite set $F$ has the theorems of $\mathsf{PA}$. The proofs of the sentences of $F$ in $\mathsf{PA}$ use finitely many axioms. So there is an $n \ge 1$ such that $\mathsf{I}\Sigma_n$ proves all of $F$, and then it proves all theorems of $\mathsf{PA}$. By part 3 of the theorem it proves its own consistency. This is impossible by part 2.
:::

So the infinite list of axioms in $\mathsf{PA}$ is not an accident of the way in which we write it. A finite list always misses something, and we can even say what: the consistency of the fragment that contains it.

::: check chk:frag-consistency

1. Why do we need $\mathrm{Tr}_{\Sigma_n}$, and not only truth for bounded formulas, to say that an induction axiom of $\mathsf{I}\Sigma_n$ is true?
2. In step 2 of the proof, which case uses $\Sigma_n$ induction, and which part of the argument uses more?
3. Where does the proof fail if one does not remove the free cuts first?
4. A friend says: "$\mathsf{PA}$ proves that each $\mathsf{I}\Sigma_n$ is consistent. Each proof in $\mathsf{PA}$ is a proof in some $\mathsf{I}\Sigma_n$. So $\mathsf{PA}$ proves that $\mathsf{PA}$ is consistent." Where is the mistake?
:::
