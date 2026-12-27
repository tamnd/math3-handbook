---
title: Finite means
---

Which methods are finite? Hilbert gave examples and no definition. He computed with strings of signs, he defined functions by recursion, and he used induction for statements that one can check in each case. The proof of @prop:hilp-toy-consistent did the same: it defined the count of the signs $S$ by recursion on terms, and it used induction for an equation between counts. In this section we collect these methods in one theory.

## The theory

The functions come first. A primitive recursive function is built from a few initial functions by composition and by recursion $h(x, 0) = f(x)$, $h(x, y + 1) = g(x, y, h(x, y))$ (@def:prec-primitive-recursive). The steps by which it is built form a finite term, and we call this term a *definition* of the function. One function has many definitions. The theory has one function sign for each definition.

::: definition def:hilp-pra (Primitive recursive arithmetic) {lean="none: Mathlib has no theory PRA"}
The language of $\mathsf{PRA}$ has the sign $=$, the constant $0$, the unary function sign $S$, and a function sign for each definition of a primitive recursive function, with the same number of arguments. **Primitive recursive arithmetic** is the theory $\mathsf{PRA}$ in classical first-order logic with these axioms.

1. $S(x) \ne 0$, and $S(x) = S(y) \rightarrow x = y$.
2. The *defining equations* of each function sign. They are $\operatorname{zero}(x) = 0$, $\operatorname{succ}(x) = S(x)$ and $\operatorname{proj}^k_i(x_1, \dots, x_k) = x_i$ for the initial functions. For a composition $h$ of $g$ with $f_1, \dots, f_l$ the equation is $h(\vec{x}) = g(f_1(\vec{x}), \dots, f_l(\vec{x}))$. For a recursion $h$ from $f$ and $g$ there are the two equations $h(\vec{x}, 0) = f(\vec{x})$ and $h(\vec{x}, S(y)) = g(\vec{x}, y, h(\vec{x}, y))$. If the recursion starts with a number $a$, they are $h(0) = \bar{a}$ and $h(S(y)) = g(y, h(y))$.
3. *Induction* for formulas without quantifiers: for each formula $A(x)$ without quantifiers, which may contain more variables,
$$ A(0) \wedge \forall x \, \bigl( A(x) \rightarrow A(S(x)) \bigr) \rightarrow \forall x \, A(x) . $$ {#eq:hilp-pra-induction}
:::

The free variables in an axiom stand for all numbers, so read a universal quantifier in front of each axiom. We write $f$ for the sign of a definition of $f$, and familiar functions keep their usual notation. So $x + y$ in $\mathsf{PRA}$ is the sign for the definition $\operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$ in @prop:prec-arithmetic. Its defining equations, with those of its parts, give
$$ x + 0 = x, \qquad x + S(y) = S(x + y) , $$ {#eq:hilp-pra-sum}
and these are the last two rules of @sec:hilp-opening. In the same way one gets $x \cdot 0 = 0$ and $x \cdot S(y) = x \cdot y + x$, and the equations for powers, for the predecessor and for the difference $x \mathbin{\dot -} y$ that stops at 0.

@fig:hilp-pra shows the three layers. The first grows upwards: a new function is defined from older ones. The second layer adds the equations of each new function. The third layer is one principle, induction, and it stays at the level of single cases, since the formula $A(x)$ has no quantifiers.

::: figure fig:hilp-pra {fig=f13-hilp-pra width=0.95}
The three layers of $\mathsf{PRA}$. The lowest layer has the function signs, each defined from earlier ones: sum from the successor, product from the sum, power from the product. The middle layer has the two equations of each. The top layer has one rule for all: from $A(0)$ and the step from $A(x)$ to $A(S(x))$ it goes to $A(x)$ for each $x$, for a formula $A$ without quantifiers.
:::

Compare this with $\mathsf{PA}$ (@def:pa-peano-arithmetic). $\mathsf{PA}$ has only the function signs $S$, $+$ and $\cdot$, and induction for all formulas. A formula with quantifiers such as $\forall y \, \exists z \, B(x, y, z)$ speaks about infinitely many numbers in each step of an induction. $\mathsf{PRA}$ forbids this and has more functions in exchange.

The logic of $\mathsf{PRA}$ in our version has quantifiers, although induction does not use them. This is convenient, since we want to write "there is a proof" as a formula of $\mathsf{PRA}$. Hilbert, Bernays and Skolem [@skolem1923; @hilbertbernays1968] preferred a calculus without quantifiers, where induction is a rule for formulas without quantifiers. The two versions prove the same formulas without quantifiers. The reason is the theorem of Herbrand in Section 2.4, and we do not use this fact.

## Three proofs

We prove that addition is commutative. Each induction is for an equation, and the other variables stay fixed.

::: example ex:hilp-commutative (Addition is commutative in $\mathsf{PRA}$)
*First induction:* $0 + x = x$. For $x = 0$ this is $0 + 0 = 0$, an instance of @eq:hilp-pra-sum. Suppose $0 + x = x$. Then $0 + S(x) = S(0 + x) = S(x)$.

*Second induction, on $x$ with $y$ fixed:* $S(y) + x = S(y + x)$. For $x = 0$ both sides are $S(y)$. Suppose the equation for $x$. Then
$$ S(y) + S(x) = S(S(y) + x) = S(S(y + x)) = S(y + S(x)) . $$
The first and the last step use @eq:hilp-pra-sum, and the step in the middle uses the hypothesis.

*Third induction, on $x$ with $y$ fixed:* $y + x = x + y$. For $x = 0$ we have $y + 0 = y = 0 + y$ by the first induction. Suppose $y + x = x + y$. Then
$$ y + S(x) = S(y + x) = S(x + y) = S(x) + y , $$
where the last step is the second induction with the letters exchanged.
:::

F2 proves the same law in $\mathsf{PA}$ (@prop:pa-add-commutative). There one may put the quantifier $\forall y$ into the induction formula. Here this is not allowed, and it is not needed either. Some proofs that use such a quantifier have to change. If the step from $x$ to $S(x)$ needs the hypothesis for another value of $y$, then the induction formula must have $\forall y$ in front, and $\mathsf{PRA}$ needs a new idea. @exr:hilp-trichotomy has a case where a well-chosen equation repairs this.

The order needs no new sign: $x < y$ is an abbreviation for $y \mathbin{\dot -} x \ne 0$, and $x \le y$ for $x \mathbin{\dot -} y = 0$. By @exr:hilp-trichotomy, $\mathsf{PRA}$ proves that exactly one of $x < y$, $x = y$ and $y < x$ holds, and that $x \le y$ means $x < y$ or $x = y$. The usual laws follow by similar inductions, and we use them from now on.

## Formulas without quantifiers are equations

A formula without quantifiers can be long, with several equations, "and", "or" and "not". A function can carry the whole truth value.

::: lemma lem:hilp-indicator (Formulas without quantifiers) {lean="none: Mathlib has no theory PRA"}
For each formula $A(\vec{x})$ of $\mathsf{PRA}$ without quantifiers there is a function sign $\chi_A$ such that $\mathsf{PRA}$ proves
$$ \chi_A(\vec{x}) = 0 \vee \chi_A(\vec{x}) = \bar{1} \qquad \text{and} \qquad A(\vec{x}) \leftrightarrow \chi_A(\vec{x}) = \bar{1} . $$
:::

::: proof
Let $n(z) = 1 \mathbin{\dot -} z$. By induction, $\mathsf{PRA}$ proves that $z = 0$ or $z = S(\operatorname{pred}(z))$. In the first case $n(z) = \bar{1}$, and in the second $n(z) = 0$. So $n(z) = \bar{1}$ is equivalent to $z = 0$.

For an equation $t = u$ let $\chi_A = n\bigl( (t \mathbin{\dot -} u) + (u \mathbin{\dot -} t) \bigr)$. A sum is 0 only if both parts are 0, since $S(z)$ is never 0. By @exr:hilp-trichotomy both differences are 0 if and only if $t = u$. For $\neg A$ take $n(\chi_A)$, and for $A \wedge B$ take $\chi_A \cdot \chi_B$. The other connectives can be written with these two. The equivalences follow from the two possible values of $\chi_A$ and $\chi_B$.
:::

So a formula without quantifiers is as good as an equation. The same holds for bounded quantifiers: a function that runs through all $y < z$ decides $\forall y < z \, A(\vec{x}, y)$, and $\mathsf{PRA}$ proves that it does (@exr:hilp-least-number). We may use such quantifiers in inductions too. This gives the strong form of induction, where the step uses the statement for all smaller numbers. In $\mathsf{PRA}$ a $\Sigma_1$ formula is a formula $\exists \vec{y} \, A$ with $A$ without quantifiers, and a $\Pi_1$ formula is a formula $\forall \vec{y} \, A$ of this kind. A real statement can be written as such a $\Pi_1$ sentence.

## The thesis of Tait

The methods of $\mathsf{PRA}$ without quantifiers are finitary in the sense of @sec:hilp-program. The functions are computed by loops whose length is known in advance, and the induction is for statements that one can check. Is the converse also true? Tait gave arguments that it is [@tait1981]: a function is finitary if and only if it is primitive recursive, and a finitary proof is a proof that one can write in $\mathsf{PRA}$. This is the *thesis of Tait*.

It is a thesis and not a theorem, for the same reason as the thesis of Church and Turing (@def:murec-church-turing). One side of it is an idea that was never defined exactly, so there is nothing to prove. One can only compare the definition with examples. Some of the examples speak against it. Hilbert and his students also used recursions that are not primitive recursive, and the survey of Zach reports the discussion [@zach2007]. In this book "finitary" is a word for motivation. Every theorem says $\mathsf{PRA}$ and means the theory of @def:hilp-pra.

::: pitfall pit:hilp-pra-functions (Having a name for a function and proving that it is total)
The function of Ackermann is computable, and it is not primitive recursive (@thm:prec-ackermann-not-pr). So $\mathsf{PRA}$ has no sign for it. This does not mean that $\mathsf{PRA}$ cannot speak of it: the formula "$z$ codes a computation of the value at $x, y$" has no quantifiers. What $\mathsf{PRA}$ cannot prove is that such a $z$ exists for all $x$ and $y$. Chapters 5 and 8 make this precise.
:::

::: check chk:hilp-pra

1. Which defining equations does the sign for $x \cdot y$ need, if you count those of all its parts except the initial functions?
2. Is $\forall y < x \; \neg (y \cdot y = \bar{2})$ allowed as an induction formula?
3. Why does one function have more than one sign in $\mathsf{PRA}$?
:::
