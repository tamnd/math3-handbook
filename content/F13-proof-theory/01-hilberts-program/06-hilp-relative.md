---
title: Consistent if that one is
---

$\mathsf{PRA}$ cannot prove that $\mathsf{PA}$ is consistent. It can prove many statements of the form "if $T$ is consistent, then so is $S$". Such a statement moves the doubt from one theory to another one. This is a part of Hilbert's program that works, and this section shows when.

## Interpretations between theories

F2 defined an interpretation of one structure in another one (@def:dfn-interpretation). We need the same idea for theories, where proofs replace truth. Our version is simpler: exactly one object of $T$ plays the part of an object of $S$.

::: definition def:hilp-theory-interpretation (Interpretation of a theory) {lean="none: Mathlib has maps between languages, but no interpretations of theories"}
Let $S$ and $T$ be theories, and let the language of $S$ have finitely many signs. An *interpretation* $\iota$ of $S$ in $T$ consists of formulas of $T$. There is a formula $\delta(x)$ for the *domain*. There is a formula $R^{\iota}(\vec{x})$ for each relation sign $R$ of $S$, and a formula $f^{\iota}(\vec{x}, y)$ for each function sign or constant $f$ of $S$. The translation $A^{\iota}$ of a formula $A$ replaces the signs of $S$ by these formulas and restricts all quantifiers to $\delta$. Equality stays equality. The theory $T$ must prove:

1. $\exists x \, \delta(x)$;
2. for each $f$: if $\delta$ holds for each component of $\vec{x}$, then exactly one $y$ satisfies $\delta(y)$ and $f^{\iota}(\vec{x}, y)$;
3. $A^{\iota}$ for each axiom $A$ of $S$.
:::

An atomic formula with a term inside another one is first written with new variables for the inner values, as in @def:hilp-contains-pra. "Restricts" means that $\forall x \, A$ becomes $\forall x \, (\delta(x) \rightarrow A^{\iota})$ and $\exists x \, A$ becomes $\exists x \, (\delta(x) \wedge A^{\iota})$.

::: example ex:hilp-even-numbers (Arithmetic on the even numbers)
We interpret $\mathsf{PA}$ in $\mathsf{PA}$ with the even numbers as the domain. The number $2n$ plays the part of $n$. So let
$$ \begin{aligned} & \delta(x) \colon \exists z \; x = z + z , & & S^{\iota}(x, y) \colon y = S(S(x)) , \\ & {+}^{\iota}(x, z, y) \colon y = x + z , & & {\cdot}^{\iota}(x, z, y) \colon y + y = x \cdot z . \end{aligned} $$
The constant 0 and the order stay. The product needs a correction: $m \cdot n$ is played by $2mn$, which is half of $2m \cdot 2n$. The true sentence $SS0 + SS0 = SSSS0$ becomes the statement $4 + 4 = 8$ about the numbers of $\mathsf{PA}$.

$\mathsf{PA}$ proves the first two conditions by its laws for even numbers (@prop:pa-division). It proves the translations of the eight axioms of $\mathsf{Q}$. The axiom of induction for a formula $A(x)$ becomes
$$ A^{\iota}(0) \wedge \forall x \, \bigl( \delta(x) \rightarrow ( A^{\iota}(x) \rightarrow A^{\iota}(S(S(x))) ) \bigr) \rightarrow \forall x \, ( \delta(x) \rightarrow A^{\iota}(x) ) , $$
and $\mathsf{PA}$ proves this by its own induction on $z$ for the formula $A^{\iota}(z + z)$. There are infinitely many induction axioms, and one pattern of proof serves for all of them. A program can write the proof when it gets $A$.
:::

If $\iota$ is an interpretation of $S$ in $T$ and $T$ is consistent, then $S$ is consistent. With models this is short. Take a model of $T$. The elements that satisfy $\delta$, with the relations and functions given by the formulas, form a model of $S$, so $S$ is consistent (@cor:fnd-consistent-if-model). But this argument is ideal. It uses the completeness theorem, and the model can be infinite. We want the statement in $\mathsf{PRA}$, and there we have to work with proofs.

::: theorem thm:hilp-relative (Relative consistency in $\mathsf{PRA}$) {lean="none: Mathlib has no arithmetization of proofs"}
Let $S$ and $T$ be theories with primitive recursive lists of axioms, and let $\iota$ be an interpretation of $S$ in $T$. Suppose that one of these conditions holds:

1. $S$ is given by a finite list of axioms;
2. there is a primitive recursive function $g$ such that $\mathsf{PRA}$ proves: for each $n$, $g(n)$ is a proof in $T$ of the translation of the $n$-th axiom of $S$.

Then $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \mathrm{Con}_S$.
:::

The theories $S$ and $T$ need not contain $\mathsf{PRA}$. Here $\mathrm{Con}_T$ says that no $p$ is a proof of $\bot$ in $T$, and $\mathsf{PRA}$ can say this for each primitive recursive list of axioms.

::: proof
The plan is to define a primitive recursive function $r$ that turns a proof of $\bot$ in $S$ into a proof of $\bot$ in $T$. Then we check in $\mathsf{PRA}$ that $r$ does this.

*The first condition gives the second.* If $A_1, \dots, A_j$ are the axioms of $S$, then $T$ has fixed proofs of $A_1^{\iota}, \dots, A_j^{\iota}$. Let $g$ choose among these $j$ codes. By @lem:hilp-computes, $\mathsf{PRA}$ proves that each of them passes the check.

*Translation of a derivation.* Let $D$ be a derivation in the language of $S$, with open assumptions $C_1, \dots, C_j$ and conclusion $B$. By recursion on $D$ we build a derivation $D^{\iota}$ in the language of $T$. Its conclusion is $B^{\iota}$. Its open assumptions are among $C_1^{\iota}, \dots, C_j^{\iota}$, the formulas $\delta(x)$ for variables $x$ that are free somewhere in $D$, and finitely many theorems of $T$ from the first two conditions of @def:hilp-theory-interpretation.

- The rules for the connectives stay the same, since the translation does not change the connectives.
- For the rule ${\forall}\mathrm{I}$ we have a derivation of $B^{\iota}(y)$ in which $\delta(y)$ can be an open assumption. We close it with ${\to}\mathrm{I}$ and then use ${\forall}\mathrm{I}$. This gives $\forall x \, (\delta(x) \rightarrow B^{\iota}(x))$. The condition on $y$ still holds.
- Take the rule ${\forall}\mathrm{E}$ with a term $t$. The second condition gives, by recursion on $t$, a derivation of "exactly one $y$ with $\delta(y)$ is the value of $t$". Its assumptions are $\delta(x)$ for the variables $x$ of $t$. The formula $B(t)^{\iota}$ is equivalent to $B^{\iota}(y)$ for this $y$, by recursion on $B$. So $\forall x \, (\delta(x) \rightarrow B^{\iota}(x))$ gives $B(t)^{\iota}$.
- The rule ${\exists}\mathrm{I}$ and the rules for equality have terms too, and $y$ takes the place of $t$ in the same way.
- The rule ${\exists}\mathrm{E}$ discharges an assumption $B(y)$. After the translation the discharged assumption is $\delta(y) \wedge B^{\iota}(y)$, and it gives both $\delta(y)$ and $B^{\iota}(y)$.

Each case adds a piece of derivation that one can write down from $B$, $t$ and the finitely many formulas of $\iota$. So $D \mapsto D^{\iota}$ is primitive recursive on the codes, by course-of-values recursion.

*The end.* Let $D$ be a proof of $\bot$ in $S$. Its open assumptions are axioms of $S$. In $D^{\iota}$ put the proof $g(n)$ on top of the translation of the $n$-th axiom, and put the fixed proofs on top of the other theorems of $T$. The only assumptions left are formulas $\delta(z)$ for some variables $z$. Now $T$ proves $\exists z \, \delta(z)$ and $\bot$ has no free variables, so ${\exists}\mathrm{E}$ removes these assumptions one by one. The result $r(D)$ is a proof of $\bot$ in $T$.

*In $\mathsf{PRA}$.* "If $D$ passes the check for derivations, then $D^{\iota}$ does, with the assumptions that were named" is a formula without unbounded quantifiers. $\mathsf{PRA}$ proves it by strong induction on the code of $D$, with one case for each rule. The second condition says that $\mathsf{PRA}$ knows the same for the values of $g$. So $\mathsf{PRA}$ proves: if $p$ is a proof of $\bot$ in $S$, then $r(p)$ is a proof of $\bot$ in $T$. This gives $\neg \mathrm{Con}_S \rightarrow \neg \mathrm{Con}_T$.
:::

Condition 2 holds for @ex:hilp-even-numbers. A finitary argument cannot use infinitely many separate proofs. It needs one rule that writes them, and a finitary proof that the rule is right. If neither condition holds, the conclusion can fail. @exr:hilp-bare-interpretation has a theory $S$ with the same theorems as $\mathsf{PA}$, so the identity interprets it in $\mathsf{PA}$. But $\mathsf{PRA}$ does not prove that $S$ is consistent if $\mathsf{PA}$ is.

F7 used relative consistency to compare theories by strength (@sec:tstr-ways), with $\mathsf{PA}$ as the theory that proves the implication. Set theory is a typical case. It interprets $\mathsf{PA}$ with the finite ordinals as numbers, and one pattern proves the translations of all induction axioms. So $\mathsf{PRA}$ proves that $\mathsf{PA}$ is consistent if set theory is. If set theory is consistent, no interpretation of this kind goes in the other direction. Otherwise $\mathsf{PRA}$ would prove that $\mathrm{Con}_{\mathsf{PA}}$ implies the consistency of set theory. But set theory proves $\mathrm{Con}_{\mathsf{PA}}$, so it would prove its own consistency, against @thm:hilp-second.

## Conservative extensions

Consistency is about one formula, $\bot$. The same question makes sense for other formulas: does the larger theory prove anything new about the objects of the smaller one?

::: definition def:hilp-conservative (Conservative extension) {lean="none: Mathlib has no derivations for first-order logic"}
Let the language of $S$ be a part of the language of $T$, and let $T$ prove every theorem of $S$. Let $\Phi$ be a set of sentences of $S$. The theory $T$ is *conservative over $S$ for $\Phi$* if $S$ proves each sentence of $\Phi$ that $T$ proves. If $\Phi$ is the set of all sentences of $S$, then $T$ is a **conservative extension** of $S$.
:::

If $T$ contains $\mathsf{PRA}$ by a translation, we say that $T$ is conservative over $\mathsf{PRA}$ for $\Phi$ if $T \vdash A^{\circ}$ implies $\mathsf{PRA} \vdash A$ for each $A$ in $\Phi$.

::: example ex:hilp-conservative (New signs and new axioms)
Add to $\mathsf{PA}$ a function sign $q$ and one axiom, $\forall x \, (q(x) \cdot q(x) \le x \wedge x < S(q(x)) \cdot S(q(x)))$, so $q(x)$ is the integer part of $\sqrt{x}$. Each model of $\mathsf{PA}$ has exactly one such function, since $\mathsf{PA}$ proves that exactly one $y$ has the property. So each model of $\mathsf{PA}$ becomes a model of the new theory. If the new theory proves a sentence $A$ of $\mathsf{PA}$, then $A$ is true in each model of $\mathsf{PA}$, and $\mathsf{PA}$ proves $A$ by completeness (@thm:henk-completeness). The extension is conservative.

$\mathsf{PA}$ with the axiom $\mathrm{Con}_{\mathsf{PA}}$ is not a conservative extension of $\mathsf{PA}$. It proves $\mathrm{Con}_{\mathsf{PA}}$, which is a sentence of $\mathsf{PA}$, and $\mathsf{PA}$ does not prove it.
:::

Now we can say what Hilbert wanted in another way. If $\mathsf{PRA}$ proved $\mathrm{Con}_T$, as he hoped, then $T$ would be conservative over $\mathsf{PRA}$ for real statements, by @exr:hilp-pi-one-reflection. Conversely, if $T$ is conservative over $\mathsf{PRA}$ for $\Pi_1$ sentences, then $T$ is consistent, since $\mathsf{PRA}$ does not prove $0 = 1$. So conservativity for real statements gives what Hilbert wanted from a consistency proof. Gödel's theorem shows that no theory $T$ that proves $\mathrm{Con}_{\mathsf{PRA}}$ has this property. But weaker theories can have it, and some of them contain infinite sets. The question that remains of the program is then:

$$ \begin{gathered} \text{Which ideal methods are conservative over which finite methods,} \\ \text{and for which real statements?} \end{gathered} $$ {#eq:hilp-remaining-question}

This book has several answers. $\mathsf{PA}$ and its intuitionistic version prove the same sentences of the form $\forall x \, \exists y \, \theta$ with bounded $\theta$ (Section 7.4). Arithmetic with induction for $\Sigma_1$ formulas proves no such sentence that $\mathsf{PRA}$ does not prove (Section 8.5). The same holds for a theory of infinite sets in which one can develop a good part of analysis (Section 10.8).

::: check chk:hilp-relative

1. What does the interpretation of @ex:hilp-even-numbers make of the sentence $\exists x \, (S0 + x = SS0)$, and is the result true?
2. Why does the proof with models not give $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \mathrm{Con}_S$?
3. Let $T$ be conservative over $S$ for the one sentence $\bot$. What does this say?
:::
