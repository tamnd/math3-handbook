---
title: Solutions
---

## Check yourself

::: answer chk:hilp-opening

1. Each use of the rule $t + Su = S(t + u)$ takes one sign $S$ from the right summand. The numeral on the right has two of them, so after two uses the rule $t + 0 = t$ ends the sum.
2. Yes. Both sides have two signs $S$, and the text shows that such an equation has a derivation.
3. The step for the new rule. The left side $t + u$ has $|t|_S + |u|_S$ signs $S$ and the right side has $|t|_S$. These numbers differ when $u$ has a sign $S$.
:::

::: answer chk:hilp-program

1. Yes. It has no unbounded quantifier, and a program decides it. There is one case, with a finite check of the possible divisors.
2. In general not. The negation is equivalent to $\exists x_1 \cdots \exists x_k \, \neg \theta$, a $\Sigma_1$ sentence. If it is false, no finite check shows this.
3. In the last sentence of the proof. $T$ proves $\theta(\bar{n}_1, \dots, \bar{n}_k)$ and its negation, and only a consistent theory cannot do this.
:::

::: answer chk:hilp-pra

1. Two equations for the product, two for the sum, and the equations of the compositions inside them: one for $\operatorname{succ} \circ \operatorname{proj}^3_3$ and one for the step $\operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1)$. So there are six.
2. As it stands it has a quantifier, so it is not an instance of @eq:hilp-pra-induction. But the quantifier is bounded, and by @exr:hilp-least-number a function decides the formula. $\mathsf{PRA}$ proves the induction for the equation with this function, and so also for the formula.
3. The signs belong to definitions, and a function has many definitions. For example, $x + y$ and $y + x$ come from two different terms.
:::

::: answer chk:hilp-arithmetization

1. The first is the numeral of one fixed number, the code of the formula $A(x)$ with the letter $x$ in it. The second is a term with the free variable $x$. For $x = n$ its value is the code of the sentence $A(\bar{n})$.
2. It says that the check of a given number $p_h(\vec{x}, y)$ has the value 1. The proof is computed by the function $p_h$, so no "there is a proof" is needed.
3. The third condition needs the theorem, since it speaks inside $\mathsf{PRA}$ about an arbitrary $p$. The first condition needs only the lemma, for one fixed number $m$. The second one needs neither of them, only the operation $\operatorname{mp}$.
:::

::: answer chk:hilp-second

1. Only the last step, when $T$ proves $G^{\circ}$ and $\neg G^{\circ}$. Everything before it holds for each theory with the other hypotheses.
2. Yes. If it were not, $\mathsf{PA}$ would prove $\mathrm{Con}_{\mathsf{PA}}$, against @thm:hilp-second.
3. We use that $\mathsf{PA}$ is consistent, to know that none of the numbers $0, \dots, k$ codes a proof of $0 = 1$. For the fixed number $k$ this is a finite check, and $\mathsf{PRA}$ can do it. The general statement for all numbers is what $\mathsf{PA}$ does not prove.
:::

::: answer chk:hilp-relative

1. It becomes: there is an even $x$ with $2 + x = 4$. This is true with $x = 2$.
2. The proof with models speaks of infinite sets and of truth in them, and it uses the completeness theorem. The language of $\mathsf{PRA}$ speaks about numbers only, and so about finite objects.
3. If $T$ proves $\bot$, then $S$ proves $\bot$. So $T$ is consistent if $S$ is.
:::

::: answer chk:hilp-speedup

1. Yes. Then no $s$ satisfies $H(n, s)$, so the right side of @eq:hilp-speedup-formula is true for a trivial reason, and so is $L(\bar{n})$.
2. The theorem is used for @eq:hilp-speedup-con, where $x$, $s$ and $q$ are variables. The lemma is enough in the last two steps, where all numbers are fixed.
3. The theorem says only that each proof of $A$ in $\mathsf{PA}$ has a large code. The last step of its proof gives such a proof.
:::

::: answer chk:hilp-questions

1. $T$ then proves $\mathrm{Con}_T$, and by @thm:hilp-second $T$ is not consistent. So a consistent $T$ does not prove this principle.
2. In the fourth row. $\mathrm{Con}_{\mathsf{PA}}$ is a true statement that $\mathsf{PA}$ does not prove. The sentences in the table are new examples that speak about numbers, trees and colours and not about proofs.
:::

::: answer chk:hilp-computing

1. `Check` tests the derivation line by line. It does not matter how the derivation was found.
2. It proves that no derivation whose terms all have at most seven signs reaches $0 = S0$. It says nothing about derivations with longer terms.
3. The recursions go down to 0 in steps of 1. The product $x \cdot y$ adds $x$ exactly $y$ times, and each of these sums has $x$ steps. So $6 \cdot 7$ has $42$ steps of sums. The power $2^5$ computes $1 \cdot 2$, $2 \cdot 2$, $4 \cdot 2$, $8 \cdot 2$ and $16 \cdot 2$, and this takes $2 \cdot (1 + 2 + 4 + 8 + 16) = 62$ steps of sums.
:::

## Exercises

::: solution exr:hilp-one-plus-two

| Line | Equation | Reason |
| --- | --- | --- |
| 1 | $S0 + SS0 = S(S0 + S0)$ | sum with $S$ |
| 2 | $S0 + S0 = S(S0 + 0)$ | sum with $S$ |
| 3 | $S0 + 0 = S0$ | sum with $0$ |
| 4 | $S(S0 + 0) = SS0$ | $S$ on both sides of 3 |
| 5 | $S0 + S0 = SS0$ | chain of 2 and 4 |
| 6 | $S(S0 + S0) = SSS0$ | $S$ on both sides of 5 |
| 7 | $S0 + SS0 = SSS0$ | chain of 1 and 6 |
:::

::: solution exr:hilp-six-signs
A term with $n + 1 \ge 2$ signs is either $S(t)$ with a term $t$ of $n$ signs, or $(t + u)$ with $i$ signs in $t$ and $j$ signs in $u$, where $i + j = n$. A term can be read in one way only, so nothing is counted twice. For $n = 5$ this gives
$$ c_6 = c_5 + c_1 c_4 + c_2 c_3 + c_3 c_2 + c_4 c_1 = 9 + 4 + 2 + 2 + 4 = 21 . $$
:::

::: solution exr:hilp-which-pi-one

1. Yes. The part after the two quantifiers has no quantifier.
2. No, it begins with $\exists$. But $x \cdot x = \bar{2}$ is false for $x \ge 2$, so the sentence is equivalent to $\exists x < \bar{2} \; x \cdot x = \bar{2}$, which has a bounded quantifier only. This is a $\Pi_1$ sentence with no quantifier in front, and it is false.
3. Yes. The quantifier for $y$ is bounded by the term $S(x)$.
4. No, the quantifier for $y$ has no bound. The theorem of Bertrand and Chebyshev gives a prime $y$ with $x < y \le 2x$ for each $x \ge 1$. So the sentence is equivalent to the one with the bound $y < S(S(S(x + x)))$. Both are true.
5. No, as it is written. But "there are no $x$ and $y$" is "for all $x$ and $y$ not", so $\forall x \, \forall y \, \neg ( \bar{0} < y \wedge x \cdot x = \bar{2} \cdot (y \cdot y) )$ is equivalent. It says that $\sqrt{2}$ is not a fraction.
:::

::: solution exr:hilp-multiplication

1. Let $g = \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1)$. The equations are $\operatorname{zero}(x) = 0$, $\operatorname{proj}^3_3(x, y, z) = z$, $\operatorname{proj}^3_1(x, y, z) = x$, $g(x, y, z) = \operatorname{add}(\operatorname{proj}^3_3(x, y, z), \operatorname{proj}^3_1(x, y, z))$, $x \cdot 0 = \operatorname{zero}(x)$ and $x \cdot S(y) = g(x, y, x \cdot y)$, with those of $\operatorname{add}$. So $x \cdot 0 = 0$, and $x \cdot S(y) = g(x, y, x \cdot y) = x \cdot y + x$.
2. Induction on $x$ for the equation $0 \cdot x = 0$. The case $0 \cdot 0 = 0$ is an instance of part 1. If $0 \cdot x = 0$, then $0 \cdot S(x) = 0 \cdot x + 0 = 0 \cdot x = 0$.
:::

::: solution exr:hilp-new-rule

1. The equation $0 + 0 = 0$ is an instance of the rule for sums with $0$. With $S$ on both sides we get $S(0 + 0) = S0$. The rule for sums with $S$ gives $0 + S0 = S(0 + 0)$, and a chain gives $0 + S0 = S0$. The new rule, with $t = 0$, $u = S0$ and $v = S0$, gives $0 = S0$.
2. Both sides of $t + u = u + t$ have $|t|_S + |u|_S$ signs $S$. So the new rule keeps the property of @prop:hilp-toy-consistent, and the proof still works. There are no new equations: an equation with the same number of signs $S$ on both sides has a derivation in the old calculus.
:::

::: solution exr:hilp-associative
Use induction on $z$ for the equation $(x + y) + z = x + (y + z)$, with $x$ and $y$ fixed. For $z = 0$ both sides are $x + y$ by @eq:hilp-pra-sum. Suppose the equation for $z$. Then
$$ (x + y) + S(z) = S((x + y) + z) = S(x + (y + z)) = x + S(y + z) = x + (y + S(z)) . $$
All steps except the second one use @eq:hilp-pra-sum.
:::

::: solution exr:hilp-trichotomy
We use the laws of addition from @ex:hilp-commutative.

1. Induction on $y$. For $y = 0$: $S(x) \mathbin{\dot -} S(0) = \operatorname{pred}(S(x)) = x = x \mathbin{\dot -} 0$. The step applies $\operatorname{pred}$ to both sides. For the second equation use induction on $x$ with $u$ fixed. For $x = 0$ it says $(0 + u) \mathbin{\dot -} 0 = u$. For the step, $(S(x) + u) \mathbin{\dot -} S(x) = S(x + u) \mathbin{\dot -} S(x) = (x + u) \mathbin{\dot -} x = u$.
2. Induction on $y$. For $y = 0$ we have $0 + x = x$. Step: if $x \mathbin{\dot -} y = 0$, then $x \mathbin{\dot -} S(y) = \operatorname{pred}(0) = 0$. If not, then $y + (x \mathbin{\dot -} y) = x$ and $x \mathbin{\dot -} y = S(w)$ with $w = \operatorname{pred}(x \mathbin{\dot -} y) = x \mathbin{\dot -} S(y)$. So $S(y) + w = S(y + w) = y + S(w) = x$.
3. Induction on $y$ with $x$ fixed. For $y = 0$ the premise is $x = 0$, and $0 = 0 + (0 \mathbin{\dot -} 0)$. Step: suppose $x \mathbin{\dot -} S(y) = 0$. If $x \mathbin{\dot -} y = 0$, then $y = x + v$ with $v = y \mathbin{\dot -} x$ by the hypothesis. So $S(y) = x + S(v)$, and $S(y) \mathbin{\dot -} x = S(v)$ by part 1, which gives the claim. If $x \mathbin{\dot -} y \ne 0$, then its predecessor $x \mathbin{\dot -} S(y)$ is $0$, so $x \mathbin{\dot -} y = S(0)$. By part 2, $x = y + S(0) = S(y)$. Then $S(y) \mathbin{\dot -} x = 0$ by part 1 with $u = 0$, and $S(y) = x + 0$.
4. If both differences are 0, then $y = x + 0 = x$ by part 3. If $x = y$, use part 1 with $u = 0$.
5. If neither $x < y$ nor $y < x$, then both differences are 0 and $x = y$. If $x = y$, then both differences are 0, so $x < y$ and $y < x$ are false. It remains to exclude $x < y$ and $y < x$ together. By induction on $u$, $y \mathbin{\dot -} (y + u) = 0$: the step applies $\operatorname{pred}$ to 0. If $y < x$, then $x = y + (x \mathbin{\dot -} y)$ by part 2, so $y \mathbin{\dot -} x = 0$, and $x < y$ is false. Finally, $x \mathbin{\dot -} y = 0$ says that $y < x$ is false, which means $x < y$ or $x = y$.
:::

::: solution exr:hilp-cases
Define $\operatorname{cond}$ by recursion on the last argument: $\operatorname{cond}(u, v, 0) = v$ and $\operatorname{cond}(u, v, S(z)) = u$. Let
$$ h(\vec{x}) = \operatorname{cond} \bigl( f(\vec{x}), g(\vec{x}), \chi_A(\vec{x}) \bigr) $$
with $\chi_A$ from @lem:hilp-indicator. If $A(\vec{x})$, then $\chi_A(\vec{x}) = S(0)$ and $h(\vec{x}) = f(\vec{x})$. If $\neg A(\vec{x})$, then $\chi_A(\vec{x})$ is not $S(0)$, so it is 0, and $h(\vec{x}) = g(\vec{x})$.
:::

::: solution exr:hilp-twin-primes

1. $\forall x \, \exists y \, ( x < y \wedge \mathrm{Prime}(y) \wedge \mathrm{Prime}(S(S(y))) )$. The quantifier $\exists y$ has no bound and stands behind $\forall x$. This does not show that no $\Pi_1$ sentence is equivalent to the conjecture. It says only that this form is not one. No $\Pi_1$ sentence is known that one can prove to be equivalent to the conjecture.
2. $\forall x \, \exists y < S((x + \overline{10}) \cdot (x + \overline{10})) \, ( x < y \wedge \mathrm{Prime}(y) \wedge \mathrm{Prime}(S(S(y))) )$. It implies the conjecture and says more.
3. The conjecture is not a $\Pi_1$ sentence in this form. If set theory proves it, then set theory proves for each number $n$ that a pair of twin primes above $n$ exists. This is a $\Sigma_1$ sentence. A consistent theory can prove a false $\Sigma_1$ sentence. So the consistency of set theory does not exclude that the pairs stop at some place.
:::

::: solution exr:hilp-from-lob
$\mathrm{Con}_T$ is $\neg \Box_T \bot$, that is, $\Box_T \bot \rightarrow \bot$. This is the premise of the theorem of Löb for the sentence $A = \bot$. If $T \vdash \mathrm{Con}_T$, then $T \vdash \bot$, and $T$ is not consistent.
:::

::: solution exr:hilp-compose

1. Translate the formulas of $\iota$ by $\kappa$. The domain is $\varepsilon(x) \wedge \delta^{\kappa}(x)$, the relation sign $R$ gets the formula $(R^{\iota})^{\kappa}$, and the function sign $f$ gets $(f^{\iota})^{\kappa}$.
2. $T$ proves $A^{\iota}$ for each axiom $A$ of $S$. The proof of @thm:hilp-relative translates a proof in $T$ into a proof in $U$: if $T \vdash B$ for a sentence $B$, then $U \vdash B^{\kappa}$. So $U \vdash (A^{\iota})^{\kappa}$. This formula is equivalent to the translation of $A$ in part 1. The only difference is in the quantifiers. $\forall x \, (\delta(x) \rightarrow \dots)$ becomes $\forall x \, (\varepsilon(x) \rightarrow (\delta^{\kappa}(x) \rightarrow \dots))$, and two premises can be joined by "and". The case of $\exists$ is similar. In the same way $U$ proves the first two conditions of @def:hilp-theory-interpretation.
3. $\mathsf{PRA}$ proves $\mathrm{Con}_U \rightarrow \mathrm{Con}_T$ and $\mathrm{Con}_T \rightarrow \mathrm{Con}_S$, and so it proves $\mathrm{Con}_U \rightarrow \mathrm{Con}_S$.
:::

::: solution exr:hilp-finite-extension

1. Suppose that $T$ with $\neg A$ proves $\bot$. By the rule for $\neg$ in classical logic, $T$ proves $A$. This is excluded.
2. $T$ does not prove $A$, so $T$ with $\neg A$ is consistent by part 1. $T$ does not prove $\neg A$, so $T$ with $\neg \neg A$ is consistent, and $\neg \neg A$ is equivalent to $A$.
3. Take $T = \mathsf{PA}$ and $A = \mathrm{Con}_{\mathsf{PA}}$. By @thm:hilp-second and part 1, $\mathsf{PA}$ with $\neg \mathrm{Con}_{\mathsf{PA}}$ is consistent. It proves the $\Sigma_1$ sentence "a proof of $\bot$ in $\mathsf{PA}$ exists", and this is false. The proposition speaks about $\Pi_1$ sentences. A false $\Pi_1$ sentence has a counterexample $\bar{n}$, and $\mathsf{Q}$ can check it. A false $\Sigma_1$ sentence has infinitely many cases that fail, and no finite check in $\mathsf{Q}$ covers them.
:::

::: solution exr:hilp-bare-interpretation

1. Put the $n$-th axiom of $\mathsf{PA}$ at the place $2n$ and $\alpha_n$ at the place $2n + 1$. The check of a proof in $\mathsf{PA}^{+}$ is primitive recursive, so $\alpha_n$ is a primitive recursive function of $n$. The standard model satisfies $\mathsf{PA}$ and $\mathrm{Con}_{\mathsf{PA}}$, so $\mathsf{PA}^{+}$ is consistent. Hence each $\alpha_n$ is $0 = 0$ in fact, and $\mathsf{PA}$ proves it.
2. Work in $\mathsf{PRA}$ and suppose that $q$ is a proof of $0 = 1$ in $\mathsf{PA}^{+}$. Then $\alpha_q$ is $0 = 1$ by definition, and it is an axiom of $S$. So $S$ proves $0 = 1$, and $\mathrm{Con}_S$ is false.
3. Suppose that $\mathsf{PRA}$ proves $\mathrm{Con}_{\mathsf{PA}} \rightarrow \mathrm{Con}_S$. With part 2, $\mathsf{PRA}$ proves $\mathrm{Con}_{\mathsf{PA}} \rightarrow \mathrm{Con}_{\mathsf{PA}^{+}}$. The theory $\mathsf{PA}^{+}$ contains $\mathsf{PRA}$ and has the axiom $\mathrm{Con}_{\mathsf{PA}}$, so it proves $\mathrm{Con}_{\mathsf{PA}^{+}}$. By @thm:hilp-second it is not consistent. This is false. In @thm:hilp-relative the second condition fails: for each $n$ there is a proof of $\alpha_n$ in $\mathsf{PA}$, but no primitive recursive function writes these proofs in such a way that $\mathsf{PRA}$ knows it.
:::

::: solution exr:hilp-strange-axioms

1. If $\mathrm{Ax}^{*}(y)$ is true, then $y = \alpha(n)$ is the code of an axiom. Conversely, let $y = \alpha(n)$. $\mathsf{PA}$ is consistent, so no derivation of $0 = 1$ uses only $\alpha(0), \dots, \alpha(n)$, and $\mathrm{Ax}^{*}(y)$ is true.
2. Work in $\mathsf{PA}$. Suppose that $p$ is a derivation of $0 = 1$ and all its open assumptions satisfy $\mathrm{Ax}^{*}$. By the fact that we may use, $p$ has at least one open assumption. For each open assumption $y$ there is a number $n$ as in $\mathrm{Ax}^{*}(y)$. The derivation has finitely many open assumptions, so we can choose one $n$ for each and take the largest of them, say $m$. $\mathsf{PA}$ can do this by induction on the number of assumptions. All open assumptions of $p$ are among $\alpha(0), \dots, \alpha(m)$. So $p$ is a derivation of $0 = 1$ from these axioms. But $m$ was chosen for one of the assumptions, and $\mathrm{Ax}^{*}$ says that no such derivation exists. This is a contradiction.
3. The theorem speaks of $\mathrm{Con}_T$ made from a primitive recursive list of the axioms, where a proof can be checked. The formula $\mathrm{Ax}^{*}(y)$ says that something does *not* exist among infinitely many derivations. It is true for the same numbers as "$y$ is on the list $\alpha$", and $\mathsf{PA}$ does not prove this equivalence: with it, $\mathsf{PA}$ would prove $\mathrm{Con}_{\mathsf{PA}}$ from $\mathrm{Con}^{*}$. So $\mathrm{Con}^{*}$ is true and provable, and it says less than $\mathrm{Con}_{\mathsf{PA}}$.
:::

::: solution exr:hilp-least-number

1. Let $c(0) = 0$, and let $c(S(z)) = z$ if $b(z) = 1$ and $A(z)$, and $c(S(z)) = c(z)$ otherwise. By @exr:hilp-cases, $b$ and $c$ have signs in $\mathsf{PRA}$. (Define the pair of the two values by one recursion, or use the sign of $b$ in the recursion of $c$.)
2. Call the formula $E(z)$. It has no quantifiers. $E(0)$ holds since $b(0) = 1$. Suppose $E(z)$. If $b(z) = 1$ and $\neg A(z)$, then $b(S(z)) = 1$. If $b(z) = 1$ and $A(z)$, then $c(S(z)) = z$, and $z < S(z)$, $A(z)$ and $b(z) = 1$ hold. If $b(z) \ne 1$, then $c(S(z)) = c(z)$, and $E(z)$ gives $c(z) < z < S(z)$ and the other two parts.
3. Induction on $z$ with $v$ fixed. No $v$ is smaller than 0. Suppose the claim for $z$, and let $b(S(z)) = 1$ and $v < S(z)$. Then $b(z) = 1$ and $\neg A(z)$. Either $v < z$, and the hypothesis gives $\neg A(v)$, or $v = z$. For the equivalence, suppose $\forall v < z \, \neg A(v)$. If $b(z) \ne 1$, then part 2 gives $c(z) < z$ and $A(c(z))$, a contradiction. So $b(z) = 1$. If one starts with $\neg A$ in place of $A$, the function $b$ decides $\forall v < z \, A(v)$.
4. Suppose $A(z)$. Then $b(S(z)) = 0$. Let $y = c(S(z))$. By part 2, $A(y)$ and $b(y) = 1$, and by part 3 no $v < y$ satisfies $A(v)$.
:::

::: solution exr:hilp-pi-one-reflection

1. Take $k = \operatorname{inst}_{\theta^{\circ}}$ from part 2 of @lem:hilp-operations.
2. This is @eq:hilp-sigma-complete for the formula $C(x) = \neg \theta(x)$, since $(\neg \theta)^{\circ}$ is $\neg \theta^{\circ}$.
3. Work in $\mathsf{PRA}$ and suppose $\neg \theta(x)$. By part 2, $T$ has a proof of $\neg \theta^{\circ}(\dot{x})$, which is $\theta^{\circ}(\dot{x}) \rightarrow \bot$. With the proof $k(x)$ of $\theta^{\circ}(\dot{x})$, the operation $\operatorname{mp}$ gives a proof of $\bot$ in $T$. So $\mathrm{Con}_T$ is false. Hence $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \theta(x)$. If $\mathsf{PRA}$ proved $\mathrm{Con}_T$, it would prove $\theta(x)$ without any ideal method.
4. By @exr:hilp-finite-extension, $T$ is consistent, so $\mathrm{Con}_T$ is true. $T$ proves the $\Sigma_1$ sentence $\Box_{\mathsf{PA}} \bot$, and this sentence is false. The axioms of $\mathsf{PRA}$ and $\mathrm{Con}_T$ are true in the natural numbers, so they do not prove a false sentence.
:::

::: solution exr:hilp-seven-signs
The program is `Search` in `examples/F13/checker`, and @sec:hilp-computing describes it. The table has its results. The last two columns agree in each case.

| At most $n$ signs | Terms | Equations | Same number of signs $S$ | Found |
| --- | --- | --- | --- | --- |
| 5 | 17 | 289 | 83 | 83 |
| 6 | 38 | 1444 | 384 | 384 |
| 7 | 89 | 7921 | 2025 | 2025 |
:::

::: solution exr:hilp-lean-invariant

```lean
import Mathlib

/-- Closed terms from `0`, `S` and `+`. -/
inductive Tm
  | zero : Tm
  | succ : Tm → Tm
  | add : Tm → Tm → Tm

namespace Tm

/-- The number of signs `S` in a term. -/
def countS : Tm → ℕ
  | zero => 0
  | succ t => countS t + 1
  | add t u => countS t + countS u

/-- `Der t u`: the equation `t = u` has a derivation. -/
inductive Der : Tm → Tm → Prop
  | refl (t) : Der t t
  | sym {t u} : Der t u → Der u t
  | trans {t u v} : Der t u → Der u v → Der t v
  | succ {t u} : Der t u → Der (succ t) (succ u)
  | left {t u} (v) : Der t u → Der (add t v) (add u v)
  | right {t u} (v) : Der t u → Der (add v t) (add v u)
  | addZero (t) : Der (add t zero) t
  | addSucc (t u) : Der (add t (succ u)) (succ (add t u))

/-- Each rule keeps the number of signs `S`. -/
theorem Der.countS_eq {t u : Tm} (h : Der t u) : t.countS = u.countS := by
  induction h <;> (try simp only [countS]) <;> omega

/-- The calculus of sums is consistent. -/
theorem not_der_zero_one : ¬ Der zero (succ zero) := by
  intro h
  have h' := h.countS_eq
  simp [countS] at h'

end Tm
```

The tactic `induction h` gives one goal for each rule. The definition of `countS` turns each goal into an equation between sums, and `omega` proves it.
:::
