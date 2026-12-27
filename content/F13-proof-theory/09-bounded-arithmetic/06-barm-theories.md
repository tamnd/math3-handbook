---
title: The theories of Buss
---

An ordinary induction from 0 to $x$ is a chain of $x$ steps. For a number with 100 digits no program can follow it. We now replace it by a chain with one step for each digit. How much weaker is this axiom? It is not stronger than ordinary induction for the same formulas, and with one more quantifier it is not weaker.

## The base theory

Both kinds of theories have the same base, a theory $\mathsf{BFP}$ in the language of @sec:barm-formulas. All its axioms are open formulas:

1. the defining equations of all signs: for the projections, $2x$ and $c$ the usual ones, and for a composition $f(\vec{x}) = h(g_1(\vec{x}), \dots, g_m(\vec{x}))$. For bounded recursion on notation they are $f(\vec{x}, 0) = g(\vec{x})$ and, for $z \ne 0$ and $v = h(\vec{x}, z, f(\vec{x}, \lfloor z / 2 \rfloor))$, the two cases $f(\vec{x}, z) = v$ if $v \le k(\vec{x}, z)$, and $f(\vec{x}, z) = k(\vec{x}, z)$ if not. For the other basic functions we take the laws in 2 and 3;
2. the laws of $0, S, +, \cdot, \le$ in $\mathbb{N}$, that is the laws of an ordered semiring, with $x < S(y) \leftrightarrow x \le y$; $x + (y \mathbin{\dot{-}} x) = y$ for $x \le y$, and $y \mathbin{\dot{-}} x = 0$ for $y \le x$; $x = 2 \lfloor x / 2 \rfloor + (x \bmod 2)$ with $x \bmod 2 \le 1$; and $x = \mathrm{div}(x, y) \cdot y + \mathrm{rem}(x, y)$ with $\mathrm{rem}(x, y) < y$ for $y \ne 0$;
3. for lengths: $|0| = 0$, and $|z| = S(|\lfloor z / 2 \rfloor|)$ for $z \ne 0$; $0 \mathbin{\#} 1 = 1$, and $x \mathbin{\#} 1 = 2 \cdot (\lfloor x / 2 \rfloor \mathbin{\#} 1)$ for $x \ne 0$; $x < x \mathbin{\#} 1$; $x \mathbin{\#} 0 = 1$, and $x \mathbin{\#} y = (x \mathbin{\#} \lfloor y / 2 \rfloor) \cdot (x \mathbin{\#} 1)$ for $y \ne 0$; $|x|$ and $x \mathbin{\#} y$ do not fall when $x$ or $y$ grows;
4. for cutting numbers: $\mathrm{sh}(x, x) = 0$; for the number $\mathrm{top}(x, u)$ that the first $u$ digits of $x$ form, $\mathrm{top}(x, 0) = 0$, $\mathrm{top}(x, u) = x$ for $u \ge |x|$, and $\lfloor \mathrm{top}(x, S(u)) / 2 \rfloor = \mathrm{top}(x, u)$ for $u < |x|$;
5. for pairs: $\langle y, z \rangle = (y + z) \cdot (y + z) + y$ does not fall when $y$ or $z$ grows; $\ell(\langle y, z \rangle) = y$ and $r(\langle y, z \rangle) = z$.

All axioms are true for the natural numbers. The list has what the proofs in this chapter use, and it is not a minimal one. From the pair $n$ one gets $y + z$ as the square root of $n$, and so $\ell$ and $r$ are in $\mathsf{FP}$.

Here the cut-off is useful. For each sign $f$ the theory $\mathsf{BFP}$ *proves* $f(\vec{x}) \le b_f(\vec{x})$ for some term $b_f$ with $0, S, +, \cdot, \#$. We see this by induction on the definition of $f$. For a recursion the axioms say $f \le g + k$, so $b_g + b_k$ is good. For a composition put the bounds of the inner functions into the bound of the outer one. The bounds do not fall when their arguments grow.

::: lemma lem:barm-closure (Joining quantifiers) {lean="none: Mathlib has no classes of bounded formulas for this language"}
Let $i \ge 1$. Up to equivalence in $\mathsf{BFP}$ the following hold.

1. If $A$ and $B$ are in $\Sigma^b_i$, then so are $A \wedge B$, $A \vee B$ and $\exists y \le t \, A$. If they are in $\Pi^b_i$, then so are $A \wedge B$, $A \vee B$ and $\forall y \le t \, A$.
2. A combination of $\Sigma^b_i$ formulas by $\neg$, $\wedge$, $\vee$, $\rightarrow$ is in $\Sigma^b_{i + 1}$ and in $\Pi^b_{i + 1}$.
:::

::: proof

1. We use induction on $i$. The claims for $\Pi^b_i$ follow from those for $\Sigma^b_i$ by negation. With a quantifier that does nothing, such as $\exists y \le 0$, each formula in $\Sigma^b_i$ gets the form $\exists y \le s \, C$ with $C$ in $\Pi^b_{i - 1}$. Now one number holds a pair of witnesses. $\exists y \le s \, C(y) \, \wedge \, \exists z \le t \, D(z)$ is equivalent to
$$ \exists u \le \langle s, t \rangle \; \bigl( \ell(u) \le s \wedge r(u) \le t \wedge C(\ell(u)) \wedge D(r(u)) \bigr) . $$
The part in brackets is in $\Pi^b_{i - 1}$, for $i = 1$ because it is open, and for $i > 1$ by the induction hypothesis. For $\vee$ write $(\ell(u) \le s \wedge C(\ell(u))) \vee (r(u) \le t \wedge D(r(u)))$ in the brackets. The same works for $\exists y \le t \, \exists z \le s(y) \, C(y, z)$, with the bound $\langle t, b_s(t) \rangle$, since $s(y) \le b_s(y) \le b_s(t)$.

2. $\Sigma^b_i$ and $\Pi^b_i$ are both contained in $\Sigma^b_{i + 1}$ and in $\Pi^b_{i + 1}$. Push the negations inside and use part 1 for $i + 1$.
:::

## Induction on the digits

::: definition def:barm-polynomial-induction (Polynomial induction) {lean="none: Nat.binaryRec is the induction principle in Mathlib, and there is no theory with it as a schema"}
**Polynomial induction** for a formula $A(x)$, which can have parameters, is the axiom
$$ A(0) \; \wedge \; \forall x \, \bigl( A(\lfloor x / 2 \rfloor) \rightarrow A(x) \bigr) \; \rightarrow \; \forall x \, A(x) . $$ {#eq:barm-pind}
:::

It is true for the natural numbers, by strong induction, since $\lfloor x / 2 \rfloor < x$ for $x > 0$. To reach 37 we go through the numbers that the first digits of 37 form: $0, 1, 2, 4, 9, 18, 37$. These are 6 steps, where the ordinary induction has 37. @fig:barm-induction shows both.

::: figure fig:barm-induction {fig=f13-barm-induction width=0.95}
Two ways from 0 to 37. The upper row has 37 steps of length one. The lower row has six steps, one for each binary digit of 37, which is 100101 in binary. Each step doubles the number, and adds one if the new digit is 1.
:::

::: definition def:barm-theories (The theories $\mathsf{S}^i_2$ and $\mathsf{T}^i_2$) {lean="none: Mathlib has no theories of bounded arithmetic"}
Let $i \ge 1$. $\mathsf{S}^i_2$ is $\mathsf{BFP}$ with polynomial induction for all $\Sigma^b_i$ formulas. $\mathsf{T}^i_2$ is $\mathsf{BFP}$ with ordinary induction, $A(0) \wedge \forall x \, (A(x) \rightarrow A(S(x))) \rightarrow \forall x \, A(x)$, for all $\Sigma^b_i$ formulas.
:::

The names come from Buss. His theories have only the few signs of @rem:barm-buss-language and a finite list of basic axioms. For $i \ge 1$ his $\mathsf{S}^i_2$ and $\mathsf{T}^i_2$ can define all functions in $\mathsf{FP}$. If one adds signs for them and uses the signs in the inductions, no new theorems in the old language appear [@buss1998fragments, Sections 1.3.3 and 1.3.4]. The axioms of $\mathsf{BFP}$ are provable there too, by inductions on the digits. So our theories prove the same sentences with his signs as his do.

## An example: square roots

::: example ex:barm-square-root (Each number has an integer square root)
We show in $\mathsf{S}^1_2$ that $\exists y \le x \, R(x, y)$ holds for all $x$, with $R$ of @eq:barm-root. The usual proof goes from $x$ to $x + 1$: the root stays or grows by one. This is a proof in $\mathsf{T}^1_2$.

For an induction on the digits we need a step from a shorter number. Let us remove *two* digits: let $q = \lfloor x / 4 \rfloor$ and let $s$ be its root, so $s^2 \le q < (s + 1)^2$. Then
$$ (2s)^2 = 4 s^2 \le 4q \le x < 4 (q + 1) \le 4 (s + 1)^2 = (2s + 2)^2 . $$
So the root of $x$ is $2s$ or $2s + 1$, and one test decides.

But polynomial induction gives us only $\lfloor x / 2 \rfloor$ and not $\lfloor x / 4 \rfloor$. So we carry two roots along. Let $A(x)$ be $\exists y \le x \, R(x, y)$, and let $B(x)$ be $A(x) \wedge A(\lfloor x / 2 \rfloor)$. It is in $\Sigma^b_1$ by @lem:barm-closure. $B(0)$ holds, since 0 is the root of 0. If $B(\lfloor x / 2 \rfloor)$ holds, then $\lfloor x / 2 \rfloor$ and $\lfloor x / 4 \rfloor$ have roots. The second one gives a root of $x$ as above, and so $B(x)$. For $x = 99$ this is what happens:

| number | 0 | 1 | 3 | 6 | 12 | 24 | 49 | 99 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| root | 0 | 1 | 1 | 2 | 3 | 4 | 7 | 9 |

The root 9 of 99 comes from the root 4 of 24: it is 8 or 9, and $81 \le 99$.
:::

## Ordinary induction gives polynomial induction

::: proposition prop:barm-s-in-t ($\mathsf{T}^i_2$ proves $\mathsf{S}^i_2$) {lean="none: Mathlib has no theories of bounded arithmetic"}
Let $i \ge 1$. $\mathsf{T}^i_2$ proves polynomial induction for all $\Sigma^b_i$ formulas.
:::

::: proof
Let $A$ be in $\Sigma^b_i$. Suppose that $A(0)$ holds and that $A(\lfloor x / 2 \rfloor)$ implies $A(x)$ for each $x$. Fix a number $a$. We prove $A(\mathrm{top}(a, u))$ by ordinary induction on $u$. This formula is in $\Sigma^b_i$, since we only put a term for $x$.

For $u = 0$ it is $A(0)$. Suppose that it holds for $u$. If $u < |a|$, then $\mathrm{top}(a, u)$ is the half of $\mathrm{top}(a, S(u))$, and the assumption on $A$ gives $A(\mathrm{top}(a, S(u)))$. If $u \ge |a|$, then both numbers are $a$. So the formula holds for all $u$. For $u = |a|$ it is $A(a)$.
:::

## One more quantifier pays for the long way

In the other direction we have to climb from 0 to $a$ by steps of length one, and have only about $|a|$ steps of polynomial induction. The trick is to speak about *jumps*. If $A$ survives each jump of length $u$, it survives each jump of length $2u$, because this is two jumps of length $u$.

"For each start $x$" is a new quantifier with $\forall$. So we need polynomial induction for $\Pi^b_{i + 1}$ formulas.

::: lemma lem:barm-pi-induction (Going down) {lean="none: Mathlib has no theories of bounded arithmetic"}
Let $j \ge 1$. $\mathsf{S}^j_2$ proves polynomial induction for all $\Pi^b_j$ formulas.
:::

::: proof
Let $C$ be in $\Pi^b_j$, with $C(0)$ and $C(\lfloor x / 2 \rfloor) \rightarrow C(x)$ for all $x$. Suppose that $C(a)$ is false. Then $C(\lfloor a / 2 \rfloor)$ is false too, and so on down to 0. This is an induction for the $\Sigma^b_j$ formula $D(w) := \neg C(\mathrm{sh}(a, w))$, where $\mathrm{sh}(a, w)$ is $a$ without its last $|w|$ digits.

$D(0)$ holds, since $\mathrm{sh}(a, 0) = a$. Let $w > 0$, and suppose $D(\lfloor w / 2 \rfloor)$. By the definition of $\mathrm{sh}$ in @ex:barm-addition, $\mathrm{sh}(a, w)$ is the half of $\mathrm{sh}(a, \lfloor w / 2 \rfloor)$. If $C$ is false for a number, it is false for its half. So $D(w)$ holds. By polynomial induction we have $D(a)$. But $\mathrm{sh}(a, a) = 0$, so $C(0)$ is false, a contradiction.
:::

::: theorem thm:barm-t-in-s ($\mathsf{S}^{i + 1}_2$ proves $\mathsf{T}^i_2$) {lean="none: Mathlib has no theories of bounded arithmetic"}
Let $i \ge 1$. $\mathsf{S}^{i + 1}_2$ proves ordinary induction for all $\Sigma^b_i$ formulas.
:::

::: proof
Let $A$ be in $\Sigma^b_i$, with $A(0)$ and $A(x) \rightarrow A(S(x))$ for all $x$. Fix a number $a$. Let $C(u)$ say that $A$ survives each jump of length $u$ that stays below $a$:
$$ C(u) \; := \; \forall x \le a \; \bigl( x + u \le a \wedge A(x) \; \rightarrow \; A(x + u) \bigr) . $$ {#eq:barm-jump}
By part 2 of @lem:barm-closure the formula in brackets is in $\Pi^b_{i + 1}$, and by part 1 so is $C(u)$. Hence by @lem:barm-pi-induction we may use polynomial induction for $C$.

$C(0)$ holds. Now let $u > 0$ and $e = \lfloor u / 2 \rfloor$, and suppose $C(e)$. Let $x + u \le a$ and $A(x)$. Since $x + e \le a$, we have $A(x + e)$ by $C(e)$. We also have $(x + e) + e \le a$, so we may use $C(e)$ a second time, now for the start $x + e$, and get $A(x + 2e)$. If $u$ is even, then $u = 2e$ and we are done. If $u$ is odd, then $u = 2e + 1$, and one step of the assumption on $A$ leads from $x + 2e$ to $x + u$. So $C(u)$ holds.

By polynomial induction $C(a)$ holds. For $x = 0$ it says that $A(0)$ implies $A(a)$.
:::

So the theories form one ladder (@fig:barm-theories):
$$ \mathsf{S}^1_2 \subseteq \mathsf{T}^1_2 \subseteq \mathsf{S}^2_2 \subseteq \mathsf{T}^2_2 \subseteq \cdots $$ {#eq:barm-ladder}
Their union is called $\mathsf{S}_2$ or $\mathsf{T}_2$. It has induction for all bounded formulas of our language, since each of them is equivalent to a formula in some $\Sigma^b_i$.

::: figure fig:barm-theories {fig=f13-barm-theories width=0.9}
The ladder of the theories. Each step from $\mathsf{S}^i_2$ to $\mathsf{T}^i_2$ keeps the formulas and makes the induction longer. Each step from $\mathsf{T}^i_2$ to $\mathsf{S}^{i + 1}_2$ adds one quantifier and makes the induction short again. For no step is it known whether it adds a theorem.
:::

Compare this with the ladder of $\mathsf{I}\Sigma_n$ in Chapter 8. There each step is strict (@thm:frag-strict). Here nobody knows this for any step, and @sec:barm-complexity explains what depends on it.

::: check chk:barm-theories

1. Through which numbers does polynomial induction go on its way to 100?
2. Why is $B(x)$ in @ex:barm-square-root a conjunction, and not only $A(x)$?
3. In the proof of @thm:barm-t-in-s, why does $C$ need a universal quantifier over the start $x$?
:::
