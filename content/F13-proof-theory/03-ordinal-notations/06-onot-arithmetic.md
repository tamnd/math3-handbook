---
title: PRA and the codes
---

A code is a finite object, so it can have a number, and a theory of numbers can speak about it. In this section $\mathsf{PRA}$ learns the order and the operations. It proves all the laws that we have used so far. It does not prove that the order is a well-order, and we write down two ways to say this in arithmetic.

## Numbers for codes

F5 codes a finite sequence by one number: $\operatorname{code}() = 0$ and $\operatorname{code}(a_1, \dots, a_k) = \operatorname{cons}(a_1, \operatorname{code}(a_2, \dots, a_k))$, with $\operatorname{cons}(a, z) = 1 + \pi(a, z)$ and the pairing $\pi$ of @eq:rgm-pairing. An expression is the list of its exponents, so we use this coding again and again, from the inside to the outside. The *number* of an expression is
$$ \# 0 = 0, \qquad \#(\omega^{a_1} + \dots + \omega^{a_k}) = \operatorname{code}(\# a_1, \dots, \# a_k) . $$ {#eq:onot-number}
So $\operatorname{cons}(a, u)$ is the number of the expression with $\omega^a$ in front and then the terms of $u$. Each number $x \ge 1$ is $\operatorname{cons}(a, u)$ for exactly one pair, and $a$ and $u$ are smaller than $x$ (@eq:rgm-pairing and the proof of @prop:prec-coding). So each number is the number of exactly one expression. The first ones are

| Number | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Expression | $0$ | $1$ | $\omega$ | $2$ | $\omega^\omega$ | $\omega + 1$ | $1 + \omega$ | $\omega^2$ | $\omega^\omega + 1$ | $\omega \cdot 2$ | $3$ | $\omega^{\omega^\omega}$ |

The number 6 belongs to no code, since the exponents of $1 + \omega$ go up. Let $\operatorname{Code}(x)$ say that $x$ is the number of a code.

## What PRA proves

::: proposition prop:onot-arithmetization (Codes in $\mathsf{PRA}$) {lean="none: Mathlib has no theory PRA"}
The relations $\operatorname{Code}(x)$ and $x \prec y$, the norm $N(x)$, the sums $x \oplus y$ and $x \mathbin{\hat{+}} y$, the power $\hat\omega^x$ and the member $x[n]$, all for numbers of codes, are primitive recursive. For suitable definitions of them $\mathsf{PRA}$ proves:

1. for all $x$ and $y$ exactly one of $x \prec y$, $x = y$ and $y \prec x$ holds; if $x \prec y$ and $y \prec z$, then $x \prec z$; and never $x \prec 0$;
2. for all codes $x, y, z$: $x \oplus y$ is a code, $x \oplus y = y \oplus x$, $(x \oplus y) \oplus z = x \oplus (y \oplus z)$, $x \oplus 0 = x$, and if $y \prec z$ then $x \oplus y \prec x \oplus z$;
3. the following laws for all codes $x, y, z$ and all $n$. First, $\hat\omega^x$, $x \mathbin{\hat{+}} y$ and $x[n]$ are codes. For the power, $x \prec \hat\omega^x$, and if $x \prec y$ then $\hat\omega^x \prec \hat\omega^y$. For the ordinary sum, $(x \mathbin{\hat{+}} y) \mathbin{\hat{+}} z = x \mathbin{\hat{+}} (y \mathbin{\hat{+}} z)$, and if $y \prec z$ then $x \mathbin{\hat{+}} y \prec x \mathbin{\hat{+}} z$. If $x, y \prec \hat\omega^z$, then $x \oplus y \prec \hat\omega^z$. If $x \ne 0$, then $x[n] \prec x$. If $x$ is a limit, $y \prec x$ and $N(y) \le n$, then $y \prec x[n]$.
:::

In the first part $x$ and $y$ are any numbers. The hats only separate operations on codes from the sum of numbers, and after this section we leave them out.

::: proof
*Definitions.* Each function is defined by recursion from smaller numbers. The order has these equations:
$$ \begin{aligned} & \text{not } x \prec 0, \qquad 0 \prec \operatorname{cons}(b, v), \\ & \operatorname{cons}(a, u) \prec \operatorname{cons}(b, v) \; \leftrightarrow \; a \prec b \, \vee \, (a = b \wedge u \prec v) . \end{aligned} $$ {#eq:onot-order-pra}
This is the order of @def:onot-code: the first exponents decide if they differ, and if they agree, the rest decides. The right side asks about the pairs $(a, b)$ and $(u, v)$. Both have smaller members than the pair on the left, and $\pi$ grows strictly in each argument. So the truth value at $\pi(x, y)$ is computed from truth values at smaller numbers. This is a course-of-values recursion, and it stays primitive recursive (@prop:prec-course-of-values). Its history is built by an ordinary recursion, and $\mathsf{PRA}$ proves by induction on the length of the history that each entry is right. So $\mathsf{PRA}$ proves @eq:onot-order-pra.

The other definitions have the same form. $\operatorname{Code}(0)$ holds, and $\operatorname{Code}(\operatorname{cons}(a, u))$ says that $a$ and $u$ are codes, and that $u = 0$ or the first entry of $u$ is not above $a$. Further $\hat\omega^x = \operatorname{cons}(x, 0)$, $x \oplus 0 = 0 \oplus x = x$, and
$$ \operatorname{cons}(a, u) \oplus \operatorname{cons}(b, v) = \begin{cases} \operatorname{cons}(b, \operatorname{cons}(a, u) \oplus v) & \text{if } a \prec b, \\ \operatorname{cons}(a, u \oplus \operatorname{cons}(b, v)) & \text{otherwise.} \end{cases} $$ {#eq:onot-merge}
The norm has $N(\operatorname{cons}(a, u)) = 1 + N(a) + N(u)$. The ordinary sum follows @eq:onot-ordinary-sum by recursion on $x$, and $x[n]$ follows @def:onot-fundamental-sequence by recursion on $x$ with $n$ fixed.

*The order.* In $\mathsf{PRA}$ we may use induction for formulas with bounded quantifiers, also in the strong form (@lem:hilp-indicator and the text after it). Let $A(k)$ say that for all $x, y \le k$ exactly one of $x \prec y$, $x = y$, $y \prec x$ holds. We prove $A(k)$ from $A(j)$ for all $j < k$. If $x = 0$ or $y = 0$, use the first line of @eq:onot-order-pra. Let $x = \operatorname{cons}(a, u)$ and $y = \operatorname{cons}(b, v)$. All four parts are below $k$. By the hypothesis exactly one of $a \prec b$, $a = b$, $b \prec a$ holds. In the first case only $x \prec y$ holds, and in the third case only $y \prec x$. In the second case exactly one of $u \prec v$, $u = v$, $v \prec u$ holds, and $x$ and $y$ are in the same relation as $u$ and $v$.

Let $B(k)$ say that for all $x, y, z \le k$, if $x \prec y$ and $y \prec z$ then $x \prec z$. Here $y$ and $z$ are not $0$, and for $x = 0$ the claim is clear. Let $a, b, c$ be the first entries of $x, y, z$, and $u, v, w$ the rests. Then $a \prec b$ or $a = b$, and $b \prec c$ or $b = c$. If at least one $\prec$ is there, the hypothesis gives $a \prec c$, and $x \prec z$. If $a = b = c$, then $u \prec v$ and $v \prec w$. The hypothesis gives $u \prec w$, and again $x \prec z$.

*The natural sum.* We follow @sec:onot-natural-sum. Let $m(x, e)$ be the number of entries $e$ in $x$: $m(0, e) = 0$, and $m(\operatorname{cons}(a, u), e)$ is $m(u, e) + 1$ if $a = e$, and $m(u, e)$ if not. By induction on a bound for the sum of the numbers $x$ and $y$, @eq:onot-merge gives
$$ m(x \oplus y, e) = m(x, e) + m(y, e) . $$ {#eq:onot-count-pra}
The same induction shows that $x \oplus y$ is a code if $x$ and $y$ are: the first entry of $x \oplus y$ is one of the two first entries, and it is not below the other one. Next, if $x = \operatorname{cons}(a, u)$ is a code and $a \prec f$, then $m(x, f) = 0$. This is an induction on $x$, because $u = 0$, or the first entry of $u$ is not above $a$ and so it is below $f$.

Now @lem:onot-count. For codes $x$ and $y$ let $E(x, y)$ say that there is an $e \le y$ with $m(x, e) < m(y, e)$ and with $m(x, f) = m(y, f)$ for all $f \le x + y$ with $e \prec f$. The bound for $f$ loses nothing, since an entry of $x$ is smaller than $x$. We claim that $x \prec y$ implies $E(x, y)$. The induction is on a bound for $x$ and $y$. For $x = 0$ take the first entry of $y$ as $e$. For $x = \operatorname{cons}(a, u)$ and $y = \operatorname{cons}(b, v)$ with $a \prec b$ take $e = b$: neither $b$ nor any $f$ above $b$ occurs in $x$, and no $f$ above $b$ occurs in $y$. For $a = b$ and $u \prec v$ take the $e$ of $u$ and $v$. One more entry $a$ on both sides changes nothing.

Conversely $E(x, y)$ implies $x \prec y$. By the first part of the proposition it is enough to exclude $x = y$ and $y \prec x$. If $x = y$, all counts are equal. If $y \prec x$, then $E(y, x)$ holds with some $e'$. If $e = e'$, each of two counts is smaller than the other. If $e \prec e'$, the counts at $e'$ are equal by $E(x, y)$, and they differ by $E(y, x)$. The case $e' \prec e$ is the same.

So two codes with equal counts are equal, since otherwise one of them is smaller and a count differs. With @eq:onot-count-pra the laws in part 2 follow from laws of numbers, as in the proof of @prop:onot-natural-sum.

*The other operations.* These are short inductions of the same kind. For $x \prec \hat\omega^x$, let $x = \operatorname{cons}(a, u)$. By the hypothesis $a \prec \operatorname{cons}(a, 0)$, and $\operatorname{cons}(a, 0)$ is $x$ or below $x$. So $a \prec x$, and then $\operatorname{cons}(a, u) \prec \operatorname{cons}(x, 0)$. The law $\hat\omega^x \prec \hat\omega^y$ is one case of @eq:onot-order-pra. The same equation shows that a code is below $\hat\omega^z$ if and only if it is $0$ or its first entry is below $z$, and this gives the law for $x, y \prec \hat\omega^z$. The laws of $\hat{+}$ are inductions on $x$, by the cases of @eq:onot-ordinary-sum. For the last claims, $x[n] \prec x$ and part 2 of @lem:onot-norm-step, the proofs in @sec:onot-fundamental are inductions with $n$ fixed, and all codes in them are bounded by $x$ and $y$. So $\mathsf{PRA}$ can carry them out.
:::

For two given codes there is more: if $a < b$ is true, then $\mathsf{PRA}$ proves the closed formula $\overline{\# a} \prec \overline{\# b}$, by @lem:hilp-computes. The proposition is about all codes at once.

Part 3 of @lem:onot-norm-step is not in the list. Our proof used that the codes are well-ordered. For a walk with one fixed number $n$ this is not needed. Read $\omega$ as the number $n + 2$ in each code. Then each code has a number as its value, and each step with the number $n$ makes this value smaller. $\mathsf{PRA}$ can carry this out. The method does not work for all descending sequences of codes, for example if the number may change at each step.

## Saying that the order is a well-order

A well-order is defined with all subsets. No formula of arithmetic has a quantifier over subsets, so a theory of numbers can only say something weaker. There are two common ways. The first is induction along the order, for one formula at a time.

::: definition def:onot-ti-schema (Transfinite induction for formulas) {lean="none: Mathlib has no theory PRA"}
Let $T$ be a theory that contains $\mathsf{PRA}$, and let $A(x)$ be a formula of $T$, possibly with more free variables. In this definition the quantifiers $\forall x$ and $\forall y$ run over codes, and a formula of $\mathsf{PRA}$ stands for its translation into $T$. We put
$$ \begin{aligned} \mathrm{Prog}(A) \; &= \; \forall x \, \bigl( \forall y \, (y \prec x \rightarrow A(y)) \rightarrow A(x) \bigr) , \\ \mathrm{TI}(\alpha, A) \; &= \; \mathrm{Prog}(A) \rightarrow \forall x \, (x \prec \alpha \rightarrow A(x)) . \end{aligned} $$ {#eq:onot-ti}
In words, $\mathrm{Prog}(A)$ says that $A$ is *progressive*: it holds for a code if it holds for all smaller codes. For $\alpha = \varepsilon_0$ leave out the condition $x \prec \alpha$. The **schema of transfinite induction** up to $\alpha$ in $T$ is the set of all formulas $\mathrm{TI}(\alpha, A)$, one for each formula $A$ of $T$.
:::

Each of these sentences is true for the natural numbers. If $A$ is progressive and fails for some code, take the smallest code for which it fails (@thm:onot-order-type). It holds for all smaller ones, and this is a contradiction. The question is which of the sentences a theory proves.

::: example ex:onot-ti-omega (Transfinite induction up to $\omega$)
$\mathsf{PRA}$ proves $\mathrm{TI}(\omega, A)$ for each formula $A$ without quantifiers. Let $c(0) = 0$ and $c(i + 1) = \operatorname{cons}(0, c(i))$. So $c(i)$ is the number of the code $i$, and $\mathsf{PRA}$ proves that the codes $x \prec \omega$ are the values $c(i)$, and that $c(j) \prec c(i)$ is equivalent to $j < i$. Suppose $\mathrm{Prog}(A)$. Let $B(i)$ be $\forall j < i \; A(c(j))$. It has only a bounded quantifier. $B(0)$ holds. If $B(i)$ holds, then $A$ holds for all codes below $c(i)$, so $A(c(i))$ holds and $B(i + 1)$ too. By induction $B(i)$ holds for all $i$. In $\mathsf{PA}$ the same proof works for every formula $A$, because $\mathsf{PA}$ has induction for $B$.
:::

The second way speaks about sequences. It looks at those sequences that are given by a function sign.

::: definition def:onot-descent (Descent principle) {lean="none: Mathlib has no theory PRA"}
Let $f(\vec z, i)$ be a function sign of $\mathsf{PRA}$. The *descent principle* for $f$ is the sentence
$$ \forall \vec z \; \exists i \; \neg \bigl( \operatorname{Code}(f(\vec z, i)) \wedge \operatorname{Code}(f(\vec z, i + 1)) \wedge f(\vec z, i + 1) \prec f(\vec z, i) \bigr) . $$ {#eq:onot-descent}
:::

So no sequence $f(\vec z, 0), f(\vec z, 1), \dots$ is a sequence of codes that goes down for ever. These sentences are true too. The first way implies the second.

::: lemma lem:onot-ti-descent (Induction gives descent) {lean="none: Mathlib has no theory PRA"}
Let $T$ contain $\mathsf{PRA}$. For each $f$ there is a formula $D(x)$ such that $T$ with the axiom $\mathrm{TI}(\varepsilon_0, D)$ proves the descent principle for $f$.
:::

::: proof
Write $f(i)$ for $f(\vec z, i)$, and let $G(j)$ be the formula after $\exists i$ in @eq:onot-descent, with $j$ for $i$: the sequence does not go down at $j$. Let $D(x)$ be $\forall i \, ( f(i) = x \rightarrow \exists j \ge i \; G(j) )$. We show that $D$ is progressive. Let $x$ be a code, let $D(y)$ hold for all $y \prec x$, and let $f(i) = x$. If $G(i)$ holds, take $j = i$. If not, then $f(i + 1)$ is a code below $x$. So $D(f(i + 1))$ holds, and it gives a $j \ge i + 1$ with $G(j)$. By $\mathrm{TI}(\varepsilon_0, D)$ the formula $D$ holds for all codes. If $f(0)$ is a code, $D(f(0))$ gives a $j$ with $G(j)$. If $f(0)$ is no code, $G(0)$ holds.
:::

There are now three statements about the codes, and they must not be mixed up.

- *The order is a well-order.* This is @thm:onot-order-type. It speaks about all sets of codes, and it is a theorem of set theory.
- *Transfinite induction for the formulas of $T$.* This is a schema. A theory can prove some of its members and not others.
- *The descent principle.* It speaks only about sequences with a primitive recursive definition, one sentence for each $f$.

Chapter 4 proves two facts about them. Peano arithmetic proves $\mathrm{TI}(\alpha, A)$ for each code $\alpha$ and each formula $A$. If it is consistent, it does not prove all sentences $\mathrm{TI}(\varepsilon_0, A)$. And there is one function $f$ with this property: $\mathsf{PRA}$ with the descent principle for $f$ proves that $\mathsf{PA}$ is consistent. So by @thm:hilp-second a consistent $\mathsf{PA}$ does not prove this descent principle, and $\mathsf{PRA}$ does not either.

::: check chk:onot-arithmetic

1. Which expression has the number 12, if $12 = 1 + \pi(3, 1)$? Use the table.
2. Which bounded quantifiers does the formula $B(k)$ have, and why does $\mathsf{PRA}$ allow them?
3. Is the formula $D(x)$ in the proof of @lem:onot-ti-descent allowed in the induction of $\mathsf{PRA}$?
4. Suppose that $\mathsf{PA}$ proves $\mathrm{TI}(\alpha, A)$ for each $\alpha < \varepsilon_0$. Why does it not follow that it proves $\mathrm{TI}(\varepsilon_0, A)$?
:::
