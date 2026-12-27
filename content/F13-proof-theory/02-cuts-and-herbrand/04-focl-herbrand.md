---
title: The theorem of Herbrand
---

A derivation without cuts proves $\exists x \, A$ by steps for $\exists$, and each such step has a term. This section collects these terms and shows that they are the finite list that we asked for in @sec:focl-opening.

## Formulas without quantifiers

First we need to see that for formulas without quantifiers nothing is hidden, and that a program can decide which of them are valid.

::: lemma lem:focl-quantifier-free (Validity without quantifiers) {lean="none: the calculus is not in Mathlib"}
Let $\Gamma$ be a sequent without quantifiers. Replace a formula $A \vee B$ of $\Gamma$ by the two formulas $A, B$. Replace a sequent $\Gamma', A \wedge B$ by the two sequents $\Gamma', A$ and $\Gamma', B$. Go on until all formulas are literals. This process ends, and $\Gamma$ is valid if and only if each sequent at the end is an axiom. So a program can decide whether $\Gamma$ is valid.
:::

::: proof
Each replacement makes the number of signs $\wedge$ and $\vee$ in a sequent smaller, so the process ends. A set $\Gamma', A \vee B$ is valid if and only if $\Gamma', A, B$ is, since in a structure one of the formulas $A, B$ is true exactly if $A \vee B$ is. In the same way, $\Gamma', A \wedge B$ is valid if and only if both $\Gamma', A$ and $\Gamma', B$ are. A sequent of literals is valid if and only if it is an axiom, and @lem:focl-axioms tells how to check this.
:::

The next lemma does the main work of this section. A formula is *prenex* if all its quantifiers stand in front (@def:fol-prenex). The part behind the quantifiers is its *matrix*.

::: lemma lem:focl-instances (The minor formulas are enough) {lean="none: the calculus is not in Mathlib"}
Let a derivation without cuts of a set $\Gamma$ of prenex formulas be given. Let $I$ be the set of the formulas of $\Gamma$ without quantifiers and of all minor formulas without quantifiers in the steps for $\forall$ and $\exists$. Then $I$ is valid.
:::

::: proof
We use induction on the derivation. For an axiom, $I$ contains the literals of $\Gamma$.

If the last rule is the one for $\forall$ or $\exists$, let $I'$ be the set for the derivation of the premise. The premise contains only formulas of $\Gamma$ and the minor formula. If the minor formula has no quantifier, it is in $I$ by definition. So $I' \subseteq I$, and $I$ is valid since $I'$ is.

If the last rule is the one for $\wedge$, its main formula $A \wedge B$ is prenex and does not begin with a quantifier, so it has no quantifiers and is in $I$. By the induction hypothesis $I, A$ and $I, B$ are valid. Take a structure and an assignment in which no formula of $I$ is true. Then $A$ and $B$ are true, and so $A \wedge B$ is true, a contradiction. The rule for $\vee$ is treated in the same way.
:::

## The theorem

A sentence $\forall \vec y \, B$ with $B$ free of quantifiers is a *universal sentence*. A *closed instance* of $B$ is a formula $B(\vec s\,)$ with terms $\vec s$ that have no variables.

::: theorem thm:focl-herbrand (Herbrand's theorem) {lean="none: Herbrand's theorem is not in Mathlib"}
Let the language have at least one constant. Let $U$ be a set of universal sentences, and let $\exists \vec x \, A$ be a sentence with $A$ free of quantifiers. These are equivalent:

1. $U \vdash \exists \vec x \, A$.
2. There are closed instances $B_1, \dots, B_n$ of the matrices of sentences in $U$, and tuples $\vec t_1, \dots, \vec t_m$ of closed terms with $m \geq 1$, such that the formula
$$ B_1 \wedge \dots \wedge B_n \ \to \ A(\vec t_1) \vee \dots \vee A(\vec t_m) $$
is valid.

The terms can be read from each derivation without cuts of $\exists \vec x \, A$ and the negations of the sentences of $U$ that are used.
:::

::: proof
*From 1 to 2.* A derivation in natural deduction uses only finitely many sentences of $U$. By @prop:focl-equivalent and @thm:focl-cut-elimination, there is a derivation without cuts of the sequent $\Gamma$ that consists of $\exists \vec x \, A$ and of $\exists \vec y \, \neg B$ for these sentences $\forall \vec y \, B$. All formulas of $\Gamma$ are prenex and have only the quantifier $\exists$. By the subformula property there is no step for $\forall$, and each formula of the derivation that begins with $\exists$ is $\exists \vec x \, A$ or $\exists \vec y \, \neg B$ with terms for the first few variables. So each minor formula without quantifiers in a step for $\exists$ is an instance $A(\vec t\,)$ or $\neg B(\vec s\,)$. A formula of $\Gamma$ without quantifiers counts as an instance of itself. By @lem:focl-instances, a finite set of such instances is valid.

The terms may have free variables. Put a constant for all of them; the set stays valid. If no instance of $A$ is in the set, add one, which is possible since there is a constant. The set now consists of $\neg B_1, \dots, \neg B_n, A(\vec t_1), \dots, A(\vec t_m)$, and its disjunction is the formula in 2.

*From 2 to 1.* From $U$ we derive $B_1, \dots, B_n$ by ${\forall}\mathrm{E}$. The valid formula in 2 is derivable by completeness, and so $U \vdash A(\vec t_1) \vee \dots \vee A(\vec t_m)$. Each $A(\vec t_i)$ gives $\exists \vec x \, A$ by ${\exists}\mathrm{I}$, and ${\vee}\mathrm{E}$ joins the cases.
:::

The theorem is called **Herbrand's theorem**. It turns a question about quantifiers into a question about finitely many formulas without them. The disjunction $A(\vec t_1) \vee \dots \vee A(\vec t_m)$ is called a *Herbrand disjunction*. If the derivation has height $h$, it has fewer than $2^h$ steps for $\exists$, and so there are fewer than $2^h$ instances in it, if none was added by hand. If the language has no constant, we add one. Structures are not empty, so this does not change which sentences of the old language are derivable.

::: example ex:focl-two-pairs (The opening question)
Let $U$ consist of $\neg Q(s)$ and $Q(p(p(s, s), s))$; they have no quantifiers, and so they are universal sentences. In @sec:focl-opening we proved $\exists x \, \exists y \, E(x, y)$ from $U$. The formula
$$ \neg Q(s) \wedge Q(p(p(s, s), s)) \ \to \ E(s, s) \vee E(p(s, s), s) $$
is valid, by a truth table for the three atoms $Q(s)$, $Q(p(s, s))$ and $Q(p(p(s, s), s))$. So it has the form of point 2 with $m = 2$. The two structures of @sec:focl-opening show that $m = 1$ is not possible. The proof by cases left a disjunction with two members because each such proof must.
:::

::: example ex:focl-successor (One term is not enough)
The derivation in @ex:focl-two-terms has two steps for $\exists$, with the terms $c$ and $f(c)$. So
$$ (P(c) \to P(f(c))) \ \vee \ (P(f(c)) \to P(f(f(c)))) $$
is valid. If the first member is false, then $P(f(c))$ is false, and the second member is true. No single closed term $t$ is enough. Take the structure whose elements are the terms $c, f(c), f(f(c)), \dots$, each with itself as value, and let $P$ hold for $t$ only. Then $P(t) \to P(f(t))$ is false. @fig:focl-herbrand marks the two terms in the derivation.
:::

::: figure fig:focl-herbrand {fig=f13-focl-herbrand width=1.0}
The derivation of @ex:focl-two-terms, where $D$ is $\exists x \, (P(x) \to P(f(x)))$. The terms of the two steps for $\exists$ are marked. The two instances of $P(x) \to P(f(x))$ for these terms are the Herbrand disjunction.
:::

::: pitfall pit:focl-existential-axiom (Axioms with an existential quantifier)
The theorem needs universal axioms. From $U = \{\exists x \, P(x)\}$ we get $\exists x \, P(x)$ in one step. But for no closed terms is $P(t_1) \vee \dots \vee P(t_m)$ a consequence of $U$: in a structure with two elements, $P$ can hold for an element that no closed term names. @sec:focl-skolem gives such an element a name first.
:::

## Search

The theorem gives a method to find the list with no derivation in hand. List all closed terms, those of small depth first. For $k = 0, 1, 2, \dots$ take all instances of $A$, and of $\neg B$ for each axiom $\forall \vec y \, B$, with terms of depth at most $k$. Then test by @lem:focl-quantifier-free whether they are valid together. If $\exists \vec x \, A$ follows from finitely many universal sentences, then the search ends with a list. @sec:focl-computing has the program.

If $\exists \vec x \, A$ does not follow, the search runs for ever, unless there are only finitely many closed terms. So for a language with finitely many constants and no other function symbols the search is a decision method. In general it is not, and @prop:focl-no-bound will show that no program can tell in advance how large the depth of the terms must be.

::: check chk:focl-herbrand
1. Let $c$ and $d$ be constants. Find a Herbrand disjunction for $\exists x \, (P(x) \to P(c) \wedge P(d))$. How many members does it need?
2. Why does the proof of @thm:focl-herbrand need that the derivation has no cuts?
3. In which place does the proof use that there is a closed term?
4. Let $U = \{\forall y \, R(y, f(y))\}$. Which terms does the theorem give for $\exists x \, R(c, x)$? Which instance of the axiom is used?
:::
