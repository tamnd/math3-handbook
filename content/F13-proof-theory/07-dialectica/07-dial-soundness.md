---
title: Each proof has its term
---

The formula $A^D$ claims that a witness exists. We now show that a proof of $A$ provides one, as a term of System T. To check that the witness is good we need no quantifiers. Calculations with terms are enough, and induction for formulas that one can compute.

## A theory of equations

Let $\mathsf{T}$ be the following part of $\mathsf{HA}^\omega$. Its formulas are built from equations between terms of type $\mathbb{N}$ with $\wedge$, $\rightarrow$ and $\bot$. There are no quantifiers, but variables of all types may occur. Formulas with convertible terms count as the same. The rules are:

- all classical laws of propositional logic, the rules for equality, and the two axioms about $S$;
- *substitution*: from $A(x)$ infer $A(t)$, for a variable and a term of the same type;
- *induction*: from $A(0)$ and $A(x) \rightarrow A(S x)$ infer $A(t)$, where $x$ and $t$ have type $\mathbb{N}$.

We say "the equations of System T" for $\mathsf{T}$. The classical laws are harmless, since equations between numbers can be decided. $\mathsf{T}$ contains the calculations of $\mathsf{PRA}$ without quantifiers. In particular each formula $A$ of $\mathsf{T}$ has its characteristic term $\chi_A$, and $\mathsf{T} \vdash A \leftrightarrow \chi_A = \underline{1}$ and $\mathsf{T} \vdash \neg A \leftrightarrow \chi_A = 0$: the proof of @lem:hilp-indicator uses only formulas without quantifiers.

In proofs by induction the step often uses the claim for another value of a second variable. The rule above does not allow this directly, since we cannot write $\forall y$ in the claim. But we can follow the values backwards.

::: lemma lem:dial-parameter (Induction with a moving parameter) {lean="none: Mathlib has no System T"}
Let $y$ be a list of variables and $p(x, y)$ a list of terms of the same types. If $\mathsf{T}$ proves $A(0, y)$ and $A(x, p(x, y)) \rightarrow A(S x, y)$, then $\mathsf{T}$ proves $A(x, y)$.
:::

::: proof
Fix $n$ and $y$. By @lem:dial-lists there is a list of terms $q(k)$ with $q(0) = y$ and $q(S k) = p(n \mathbin{\dot -} S k, q(k))$. We prove $B(x)$, which is $x \le n \rightarrow A(x, q(n \mathbin{\dot -} x))$, by induction on $x$. For $x = 0$ it is a case of the first premise. Let $B(x)$ hold and $S x \le n$. Let $k = n \mathbin{\dot -} S x$. Then $n \mathbin{\dot -} x = S k$ and $n \mathbin{\dot -} S k = x$, so $q(n \mathbin{\dot -} x) = p(x, q(k))$. By $B(x)$ we have $A(x, p(x, q(k)))$, and the second premise gives $A(S x, q(k))$. This is $B(S x)$. For $x = n$ we get $A(n, q(0)) = A(n, y)$.
:::

## A hypothesis that is used twice

In a derivation of $B$ from $A$, the assumption $A$ may be used in two places. Each place makes its own attack on the witness $u$ of $A$. So we get two challenges $s$ and $s'$, but the clause for $\rightarrow$ has room for one. Which one should we take? Ask $A_D$ itself. If $u$ fails at $s$, then $s$ is a good attack, and we take it. If $u$ survives $s$, we take $s'$.

::: lemma lem:dial-contraction (Two challenges become one) {lean="none: Mathlib has no System T"}
Let $s$ and $s'$ be lists of terms with the types of the challenges of $A$. Put $s'' = \operatorname{if}(\chi_{A_D(u, s)}, s, s')$. Then
$$ \mathsf{T} \vdash A_D(u, s'') \rightarrow A_D(u, s) \wedge A_D(u, s') . $$
:::

::: proof
If $\neg A_D(u, s)$, then the characteristic term is 0 and $A_D(u, s'')$ is equivalent to $A_D(u, s)$, which is false. If $A_D(u, s)$, then the characteristic term is $\underline{1}$ and $A_D(u, s'')$ is equivalent to $A_D(u, s')$. In both cases the implication holds.
:::

This is the place where it matters that $A_D$ is decidable. By repeated use of the lemma each finite, nonempty list of challenges to the same assumption becomes one challenge. If there is none, we take $0^\sigma$.

## The theorem

::: theorem thm:dial-soundness (Soundness of the Dialectica interpretation) {lean="none: Mathlib has no System T"}
Let $A$ be a theorem of $\mathsf{HA}^\omega$ with the axioms $\mathsf{MP}^\omega$, $\mathsf{IP}_\forall$ and $\mathsf{AC}$ of @eq:dial-principles. Then there is a list $t$ of terms of System T, with no free variables except those of $A$, such that $\mathsf{T} \vdash A_D(t, x)$. If $A$ is a sentence, the terms are closed.
:::

::: proof
We show more. *Let $A_1, \dots, A_m \vdash B$ in the theory of the theorem. Then there are lists of terms $t(\vec{u})$ and $s_i(\vec{u}, y)$ such that*
$$ \mathsf{T} \vdash (A_1)_D \bigl( u_1, s_1(\vec{u}, y) \bigr) \wedge \dots \wedge (A_m)_D \bigl( u_m, s_m(\vec{u}, y) \bigr) \rightarrow B_D \bigl( t(\vec{u}), y \bigr) . $$ {#eq:dial-sequent}
So $t$ is a witness for $B$, made from the witnesses $\vec{u}$ of the assumptions, and each $s_i$ turns a challenge $y$ to $t$ into a challenge to $u_i$. By @lem:dial-contraction it is enough to give for each $i$ some finite list of challenges such that all of them together imply $B_D(t, y)$. So for a rule with several premises we collect the challenges from all premises. Free variables of the premises that do not occur in the conclusion get the value $0^\sigma$. We leave out $\vec{u}$ where possible and use induction on the derivation.

- *Assumption $A_i$.* Take $t = u_i$ and the challenge $s_i(y) = y$.
- *$\wedge$.* For the introduction join the two witnesses. A challenge to $A \wedge B$ is a pair $x, y$. Use $x$ in the first premise and $y$ in the second one. For the elimination of $A$ from $A \wedge B$ take the first part of the witness, and use the challenge $x, 0^\sigma$ in the premise. The other elimination is the same.
- *$\vee$-introduction.* Take $0, t, 0^\sigma$ or $\underline{1}, 0^\sigma, t$, and use the part of the challenge that belongs to the chosen side.
- *$\vee$-elimination.* Let $z, a, b$ be the witness for $A \vee B$. The derivation of $C$ from $A$ gives a witness $c(v)$ and a challenge $p(v, w)$ to $A$, where $w$ is a challenge to $C$. The derivation from $B$ gives $c'(v')$ and $p'(v', w)$. Take $\operatorname{if}(z, c(a), c'(b))$ as the witness for $C$. Use the challenge $p(a, w), p'(b, w)$ in the premise $A \vee B$. In $\mathsf{T}$ we have $z = 0$ or not, and in the second case $z = S(\mathit{pred} \, z)$, by an induction on $z$. Here $\mathit{pred} \, z = R_{\mathbb{N}} \, 0 \, (\lambda k . \lambda r . \, k) \, z$ is the predecessor. If $z = 0$, then the premise gives $A_D(a, p(a, w))$, and this implies $C_D(c(a), w)$. The other case is the same with $B$.
- *$\rightarrow$-introduction.* The derivation of $B$ from $A$ and $\Gamma$ gives $t(v)$ and a challenge $p(v, y)$ to $A$. Take $V = \lambda v . \, t(v)$ and $X = \lambda v . \lambda y . \, p(v, y)$. Then @eq:dial-sequent for the premise is, up to the brackets, @eq:dial-sequent for the conclusion.
- *$\rightarrow$-elimination (modus ponens).* Let $V, X$ be the witness for $A \rightarrow B$ and $a$ the witness for $A$. Take $V a$ for $B$. Given a challenge $y$ to $V a$, use the challenge $a, y$ in the premise $A \rightarrow B$ and the challenge $X a y$ in the premise $A$. Then we have $A_D(a, X a y)$ and $A_D(a, X a y) \rightarrow B_D(V a, y)$, and so $B_D(V a, y)$.
- *$\bot$.* The formula $\bot$ has empty lists. So the challenges to the $A_i$ from the premise do not depend on anything, and the conjunction of the $(A_i)_D$ implies $\bot$. It then implies $B_D(0^\sigma, y)$.
- *$\forall$.* If $t(z)$ is the witness for $A(z)$, take $U = \lambda z . \, t(z)$. A challenge to $\forall z \, A(z)$ is a pair $z, x$. For the elimination with a term $q$ take $U q$ and use the challenge $q, x$.
- *$\exists$.* If $t$ is the witness for $A(q)$, take $q, t$. For the elimination let $q, a$ be the witness for $\exists z \, A(z)$. The derivation of $C$ from $A(z)$ gives $c(z, v)$ and a challenge $p(z, v, w)$ to $A(z)$. Take $c(q, a)$, and use the challenge $p(q, a, w)$ in the first premise.
- *Equality and axioms.* The equation $q = q$ is an axiom of $\mathsf{T}$. From $q = q'$ and $A(q)$ with the witness $a$ we get $A(q')$ with the same witness and the same challenge, by the rule for equality in $\mathsf{T}$. The axioms about $S$ have no quantifiers, and so they are their own interpretations.
- *The three principles.* $\mathsf{MP}^\omega$ was treated in @ex:dial-markov. For $\mathsf{AC}$, both $\forall x \, \exists y \, A$ and $\exists Y \, \forall x \, A$ have the interpretation $\exists Y, U \, \forall x, w \, A_D(U x, w, x, Y x)$. For $\mathsf{IP}_\forall$, both sides have the interpretation $\exists y, u, X \, \forall w \, ( B(X w) \rightarrow A_D(u, w, y) )$. If the two sides of an implication have the same interpretation, then $V = \lambda u . \, u$ and $X = \lambda u . \lambda y . \, y$ are witnesses.

*Induction.* Let the premise $A(0)$ give the witness $a$ and the challenges $s_i(y)$. Let the derivation of $A(S x)$ from $A(x)$ give the witness $g(x, v)$, the challenge $p(x, v, y)$ to $A(x)$ and the challenges $r_i(x, v, y)$ to $A_i$. The witness for $A(x)$ comes from the recursion
$$ U(0) = a , \qquad U(S x) = g(x, U(x)) . $$
Now we need challenges $S_i(x, y)$ to the $A_i$. In the step from $x$ to $S x$, the assumption $A_i$ is attacked in two places: directly by $r_i$, and in the proof of $A(x)$. So we merge, as in @lem:dial-contraction:
$$ S_i(0, y) = s_i(y) , \qquad S_i(S x, y) = \operatorname{if} \bigl( \chi_{(A_i)_D(u_i, r)}, \, r , \, S_i(x, p(x, U(x), y)) \bigr) \quad \text{with} \quad r = r_i(x, U(x), y) . $$ {#eq:dial-induction-challenge}
This is a recursion for the function $\lambda y . \, S_i(x, y)$, so its terms exist by @lem:dial-lists. Let $G(x, y)$ be the formula $\bigwedge_i (A_i)_D(u_i, S_i(x, y)) \rightarrow A_D(U(x), y, x)$. We have $\mathsf{T} \vdash G(0, y)$ by the first premise. We show $G(x, p(x, U(x), y)) \rightarrow G(S x, y)$. Let all $(A_i)_D(u_i, S_i(S x, y))$ hold. By @lem:dial-contraction, all $(A_i)_D(u_i, r_i(x, U(x), y))$ and all $(A_i)_D(u_i, S_i(x, p(x, U(x), y)))$ hold. The second group and $G(x, p(x, U(x), y))$ give $A_D(U(x), p(x, U(x), y), x)$. With the first group the second premise gives $A_D(g(x, U(x)), y, S x)$. This is $G(S x, y)$. By @lem:dial-parameter $\mathsf{T} \vdash G(x, y)$, and we put the term of the conclusion for $x$.
:::

@fig:dial-soundness shows the terms for a small derivation. The witnesses are results that flow forward, and the challenges ask of each input only what was used.

::: figure fig:dial-soundness {fig=f13-dial-soundness width=0.95}
The terms for a derivation with two steps, modus ponens and then a merge. Witnesses travel down from the assumptions to the conclusion. Challenges travel up. The assumption $C$ is used twice and receives two challenges. The term "if" sends up the one that hits.
:::

::: remark rem:dial-extensionality (Why extensionality is missing)
Suppose that we add the axiom @eq:dial-extensionality. Its interpretation asks for a term $X$ with
$$ f(X F f g) = g(X F f g) \rightarrow F f = F g . $$
If $F f \ne F g$, then $X$ must find a place where $f$ and $g$ differ. Let $g$ be the zero function, let $f_n$ have the value 1 at $n$ and 0 elsewhere, and let $F h$ be 0 if $h$ is the zero function and 1 if not. Then $X F f_n g$ must be $n$. But the closed terms of System T cannot do this in the standard model. W. A. Howard proved that for each closed term $X$ there is a bound for $X F f_n g$ that depends only on bounds for the inputs [@troelstra1973, appendix]. All $f_n$ have the bound 1, so $X F f_n g$ would be bounded for all $n$ together. Hence no closed term of System T interprets extensionality.
:::

## From Peano arithmetic to terms

::: corollary cor:dial-peano (Peano arithmetic) {lean="none: Mathlib has no System T"}

1. If $\mathsf{PA} \vdash A$, then there is a list $t$ of terms of System T with $\mathsf{T} \vdash (A^N)_D(t, x)$.
2. Let $P(\vec{x}, y)$ have no quantifiers. If $\mathsf{PA} \vdash \forall \vec{x} \, \exists y \, P(\vec{x}, y)$, then there is a closed term $t$ of System T with $\mathsf{T} \vdash P(\vec{x}, t \vec{x})$.
3. If $\mathsf{T}$ does not prove $0 = \underline{1}$, then $\mathsf{PA}$ is consistent. This implication has a proof in $\mathsf{PRA}$.
:::

::: proof
*Part 1.* By @thm:dial-negative $\mathsf{HA} \vdash A^N$. This is a theorem of $\mathsf{HA}^\omega$, and @thm:dial-soundness applies.

*Part 2.* We write $P$ without $\vee$, as an equation if you like. The negative translation is $\forall \vec{x} \, \neg \forall y \, \neg P$. The formula $\forall y \, \neg P$ has the challenge $y$ and no witness. So its negation has the witness $y$, and the interpretation of the whole is $\exists Y \, \forall \vec{x} \; \neg \neg P(\vec{x}, Y \vec{x})$. By part 1 there is a closed term $t$ for $Y$ with $\mathsf{T} \vdash \neg \neg P(\vec{x}, t \vec{x})$, and $\mathsf{T}$ has classical propositional logic.

*Part 3.* If $\mathsf{PA} \vdash \bot$, then by part 1 $\mathsf{T} \vdash \bot$, since $\bot$ has empty lists. From $\bot$ follows $0 = \underline{1}$. The proof of the theorem is a primitive recursive recipe that turns a derivation in $\mathsf{PA}$ into terms and a derivation in $\mathsf{T}$. That the recipe is correct is a statement about finite objects, proved by induction on derivations with a property that can be checked. So $\mathsf{PRA}$ can carry it out.
:::

In part 2 we did not need the trick of Friedman. The interpretation of $\neg \neg \exists y \, P$ still has the witness $y$, as we saw in @ex:dial-markov.

Compare part 3 with the theorem of Gentzen (@thm:gent-consistency). Gentzen reduces the consistency of $\mathsf{PA}$ to an induction along $\varepsilon_0$ for a property that can be checked. Gödel reduces it to a theory without quantifiers that speaks about functionals of all finite types. Both must pay for it, by the second theorem of Gödel (@thm:hilp-second): $\mathsf{PA}$ cannot prove that $\mathsf{T}$ is consistent, if it is consistent itself. The next section shows the price. Each closed term of type $\mathbb{N}$ has a value, and $\mathsf{PA}$ cannot prove this for all terms at once.

::: check chk:dial-soundness

1. A derivation of $B$ uses the assumption $A$ three times. How many tests of $A_D$ does the merged challenge contain?
2. In modus ponens, which of the two terms $V$ and $X$ is used on the way down and which on the way up?
3. Why is the challenge in @eq:dial-induction-challenge defined by a recursion of a function type and not of the type $\mathbb{N}$?
:::
