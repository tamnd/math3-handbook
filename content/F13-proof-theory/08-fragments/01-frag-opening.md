---
title: How much induction is in a proof?
---

Peano arithmetic has one axiom of induction for each formula. A single proof uses only finitely many of them, and often only one or two. So we can ask of each proof: for which formulas does it use induction? This section looks at four proofs. We mark the induction formula in each of them and count its quantifiers.

## Four proofs

::: example ex:frag-four-proofs (Four inductions)
*Addition is commutative.* Fix $x$ and use induction on $y$ for the formula $y + x = x + y$. For $y = 0$ this is $0 + x = x$. The step is $S(y) + x = S(y + x) = S(x + y) = x + S(y)$. The equation $0 + x = x$ and the law $S(y) + x = S(y + x)$ have their own inductions on $x$, for equations again. @ex:hilp-commutative has the details. No induction formula of this proof has a quantifier. The other variable is a *parameter*: it stays fixed during the induction.

*Division with remainder.* Fix a number $y \ne 0$ and use induction on $x$ for the formula
$$ \exists q \le x \; \exists r < y \; \bigl( x = y \cdot q + r \bigr) . $$ {#eq:frag-division}
For $x = 0$ take $q = r = 0$. Suppose $x = y \cdot q + r$. If $S(r) < y$, then $q$ and $S(r)$ are good for $S(x)$. If not, then $S(r) = y$. So $S(x) = y \cdot q + y = y \cdot S(q)$, and $S(q)$ and 0 are good. The formula has two quantifiers, and both have a bound. For given $x$ and $y$ a finite check decides it.

*Powers of two exist.* Let $P(x, y)$ be a formula that says $y = 2^x$. For now we need only two facts about it: $P(0, 1)$, and $P(x, y) \rightarrow P(S(x), y + y)$. We use induction on $x$ for
$$ \exists y \, P(x, y) . $$ {#eq:frag-power-exists}
If $y$ is good for $x$, then $y + y$ is good for $S(x)$. The quantifier has no bound here. Could we give it one? A bound must be a term of the language. Terms are built from $x$, $0$, $S$, $+$ and $\cdot$, so they are polynomials, and $2^x$ is larger than each polynomial if $x$ is large.

*The function of Ackermann has values.* The function $A$ has the equations $A(0, y) = y + 1$, $A(x + 1, 0) = A(x, 1)$ and $A(x + 1, y + 1) = A(x, A(x + 1, y))$ (@def:prec-ackermann). There are two inductions. The outer one is on $x$, for the formula
$$ \forall y \, \exists z \, \bigl( A(x, y) = z \bigr) . $$ {#eq:frag-ackermann-exists}
Suppose that it holds for $x$. The inner induction is on $y$, for $\exists z \, ( A(S(x), y) = z )$. Let $z$ be the value at $S(x), y$. Then the value at $S(x), S(y)$ is $A(x, z)$, and it exists by the outer hypothesis for the number $z$.
:::

In the last proof the outer hypothesis is used at the place $z$, and not at $y$. This is why the formula needs $\forall y$. Look at the numbers. To compute $A(2, 3)$, the inner induction finds $A(2, 0) = A(1, 1) = 3$, then $A(2, 1) = A(1, 3) = 5$, then $A(2, 2) = A(1, 5) = 7$ and $A(2, 3) = A(1, 7) = 9$. So for one value in the row $x = 2$ we need the row $x = 1$ at the places 1, 3, 5 and 7. For the row $x = 4$ the places become huge: the value $A(4, 1) = 65533$ already uses the row $x = 3$ at the place 13. No bound is known in advance, so the hypothesis must hold for all $y$.

## What the count means

This table sorts the four proofs.

| Theorem | Induction formula | Quantifiers |
| --- | --- | --- |
| $x + y = y + x$ | $y + x = x + y$ | none |
| division with remainder | @eq:frag-division | bounded only |
| $2^x$ exists | @eq:frag-power-exists | one $\exists$ |
| $A(x, y)$ exists | @eq:frag-ackermann-exists | one $\forall$ before one $\exists$ |

We count something in a proof, and not in the theorem. A theorem can have many proofs, and a clever proof may use a simpler formula than the first one that comes to mind. The proof that addition is commutative in @prop:pa-add-commutative can be read with a quantifier $\forall x$ in the induction formula, and it does not need this quantifier.

So the interesting claim is one about all proofs: each proof of this theorem uses induction for a formula with so many quantifiers. In the last two rows of the table such a claim is true. No proof with induction for bounded formulas only shows that $2^x$ exists for all $x$. Chapter 9 proves this. And no proof with induction only for formulas with one $\exists$ shows that the function of Ackermann has all its values. We prove this in @sec:frag-parsons, by a look at what such proofs can compute. The number of quantifiers in the inductions is a measure of strength.

## The theories of this chapter

Here is an overview for later. The exact definitions come in @sec:frag-principles, and each entry has its proof or its source in this chapter or in Chapter 9. "Total" means that the theory proves that the function has a value for each number.

| Theory | It has | It proves | It does not prove |
| --- | --- | --- | --- |
| $\mathsf{I}\Sigma_0$ | induction for bounded formulas | division with remainder | $2^x$ is total |
| $\mathsf{PRA}$ | signs for all primitive recursive functions, and induction without quantifiers | $2^x$ is total | induction for formulas $\exists y \, \theta$ |
| $\mathsf{I}\Sigma_1$ | induction for formulas $\exists y \, \theta$ | all that $\mathsf{PRA}$ proves | the function of Ackermann is total |
| $\mathsf{B}\Sigma_2$ | collection: one bound for finitely many witnesses | all that $\mathsf{I}\Sigma_1$ proves | induction for formulas $\exists y \, \forall z \, \theta$ |
| $\mathsf{I}\Sigma_2$ | induction for formulas $\exists y \, \forall z \, \theta$ | the function of Ackermann is total | $F_{\omega^\omega}$ is total |
| $\mathsf{I}\Sigma_n$ | induction for $n$ alternating quantifiers | $\mathsf{I}\Sigma_{n - 1}$ is consistent, for $n \ge 2$ | $\mathsf{I}\Sigma_n$ is consistent |
| $\mathsf{PA}$ | induction for all formulas | each $\mathsf{I}\Sigma_n$ is consistent | all $\mathsf{I}\Sigma_n$ are consistent |

The last row has a small surprise. For each fixed $n$ there is a proof in $\mathsf{PA}$ that $\mathsf{I}\Sigma_n$ is consistent. But $\mathsf{PA}$ does not prove the one sentence that says this for all $n$. This sentence would imply the consistency of $\mathsf{PA}$, since each proof uses only finitely many axioms.

::: check chk:frag-opening

1. The induction in @eq:frag-division has the parameter $y$. Does the proof still work if you put $\forall y \, (y \ne 0 \rightarrow \dots)$ into the induction formula? What is the price?
2. To compute $A(2, 4)$ in the way of the text, at which places do you need the row $x = 1$?
3. A friend says: "The theorem that $x + y = y + x$ has two universal quantifiers in front, so its proof needs induction for formulas with quantifiers." What is wrong?
:::
