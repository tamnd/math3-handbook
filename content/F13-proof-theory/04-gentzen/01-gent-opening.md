---
title: Why the old proof does not work
---

Chapter 1 began with a small set of rules for equations, and it proved that $0 = 1$ has no derivation from them (@prop:hilp-toy-consistent). The proof was short. Each line of a derivation has a property that a machine can check, and $0 = 1$ does not have it. Let us try the same for Peano arithmetic.

## The first plan: truth

A line of a proof in $\mathsf{PA}$ is a formula with quantifiers. The property that all lines share is truth in the natural numbers. To check that $\forall x \, A(x)$ is true, one has to check $A(0), A(1), A(2), \dots$, and no machine finishes this. With more quantifiers the task gets worse.

The property need not be decidable. We can try to define it in $\mathsf{PA}$ and to prove in $\mathsf{PA}$ that the axioms have it and that the rules keep it. The theorem of Tarski says that this fails at the first step: no formula of arithmetic defines the truth of the sentences of arithmetic (@thm:inc-tarski). Set theory can define it, and so set theory proves that $\mathsf{PA}$ is consistent. But this is a proof with stronger means than the theory that it is about.

## The second plan: remove the cuts

Chapter 2 has another consistency proof. After cut elimination each formula in a derivation is a subformula of a formula in the last sequent (@cor:focl-subformula). So the empty sequent is not derivable. No truth is needed here.

For $\mathsf{PA}$ we have to say what happens with the axioms. If they stay in the last sequent with a negation sign, a derivation without cuts of $\neg B_1, \dots, \neg B_k, \; 0 = 1$ shows nothing: the formulas $\neg B_i$ can have any subformulas. So we take the axioms of induction out of the sequent and make a rule from them. From the start and the step infer the conclusion for any term $t$:
$$ \text{from} \quad \Gamma, A(0) \quad \text{and} \quad \Gamma, \neg A(y), A(S(y)) \quad \text{infer} \quad \Gamma, A(t) . $$ {#eq:gent-induction-rule}
Here the variable $y$ is not free in $\Gamma$ and not in $A(x)$. This is the *rule of induction*. With cuts it is as strong as the axioms (@exr:gent-induction-rule).

Now we want to remove the cuts. Look at a derivation of $\forall x \; S(0 + x) = S(x)$. It first proves $0 + z = z$ by induction, and then it uses this for one step. Let $D$ be the set of the negations of Q4 and Q5, the axioms of addition from @def:pa-robinson.

| Line | Sequent | Rule |
| --- | --- | --- |
| 1 | $D, \ 0 + 0 = 0$ | exists, from an axiom |
| 2 | $D, \ 0 + y \ne y, \ 0 + S(y) = S(y)$ | exists twice, from an axiom |
| 3 | $D, \ 0 + z = z$ | induction, from lines 1 and 2 |
| 4 | $0 + z \ne z, \ S(0 + z) = S(z)$ | axiom |
| 5 | $D, \ S(0 + z) = S(z)$ | cut on $0 + z = z$, from lines 3 and 4 |
| 6 | $D, \ \forall x \; S(0 + x) = S(x)$ | for all, with the eigenvariable $z$ |

The proof of @lem:focl-reduction would move the cut up. On the right there is an axiom, so nothing is above it. On the left it would need the formula $0 + z = z$ in the premises of the last rule. But these premises speak about $0$ and about $y$ (@fig:gent-opening). The cut is stuck, although its formula is a literal.

In this example another derivation without a cut exists: use the induction for the formula $S(0 + x) = S(x)$ itself. This repair is luck. An induction often needs a formula that says more than the claim, and then the cut that takes the claim out of it cannot be avoided in this way.

## What if z were a number?

Put the number 3 in the place of $z$ in lines 3 to 5. Then the induction is not needed at all. Write $A(x)$ for $0 + x = x$. Line 2 is true for each $y$, so we have derivations of
$$ A(0), \qquad \neg A(0), A(1), \qquad \neg A(1), A(2), \qquad \neg A(2), A(3), $$
all with $D$ on the side. Three cuts give $A(3)$, and these cuts are ordinary ones. They can move up. So the induction is stuck only because of the variable $z$. The variable disappears later, by the rule for $\forall$ in line 6.

This is the idea of the chapter. We do not use a variable for "any number". In the place of line 6 we take infinitely many premises, one for each number:
$$ \text{from} \quad \Gamma, A(0), \quad \Gamma, A(1), \quad \Gamma, A(2), \quad \dots \quad \text{infer} \quad \Gamma, \forall x \, A(x) . $$
Then there are no variables in the derivation outside the quantifiers, and each induction unfolds into cuts.

The price is that a derivation is an infinite tree. Its height can be infinite too. For $A(3)$ we needed 3 cuts and for $A(n)$ we need $n$, so no finite number bounds the heights of all premises. The proof of cut elimination is an induction on heights, and now it is an induction on ordinals. We have to answer three questions:

- Which ordinals occur as heights? The answer is in Sections 4.4 and 4.5: all are below $\varepsilon_0$.
- Is this large ordinal needed, or is our bound bad? Sections 4.6 and 4.7 show that no smaller ordinal works.
- What has been gained, if the objects are infinite? Section 4.8 returns to finite objects, and then one principle about the codes is the only thing that $\mathsf{PA}$ does not have.

::: check chk:gent-opening

1. Put the number 2 in the place of $z$ in lines 3 to 5. Which cuts replace the induction, and on which formulas?
2. The rule of induction allows any term $t$. For which terms can one unfold it into cuts as above?
3. Set theory proves that $\mathsf{PA}$ is consistent by the first plan. Does this contradict the theorem of Tarski?
:::
