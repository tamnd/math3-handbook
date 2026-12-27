---
title: One quantifier is much
---

The language of $\mathsf{I}\Sigma_1$ has only the function signs $S$, $+$ and $\cdot$. How can this theory speak about $2^x$? The formula must say: there is a sequence $1, 2, 4, \dots$ in which each number is twice the one before, and $y$ stands at the place $x$. So we need codes for sequences. Gödel found them (@thm:inc-beta). There we proved with ordinary mathematics that the codes exist. Now the theory itself must prove it, with induction for one $\exists$ only. In the end each primitive recursive function has a definition in $\mathsf{I}\Sigma_1$.

## Formulas that the theory decides

A formula is *$\Delta_1$ in $\mathsf{I}\Sigma_1$* if it is $\Sigma_1$ and also $\Pi_1$ in $\mathsf{I}\Sigma_1$. We say that a $\Sigma_1$ formula $F(\vec{x}, y)$ *defines a function* in $\mathsf{I}\Sigma_1$ if $\mathsf{I}\Sigma_1$ proves that for all $\vec{x}$ there is exactly one $y$ with $F(\vec{x}, y)$.

::: lemma lem:frag-delta-one (Working with $\Delta_1$ formulas) {lean="none: Mathlib has no fragments of arithmetic"}

1. The $\Delta_1$ formulas in $\mathsf{I}\Sigma_1$ are closed under all connectives and under bounded quantifiers.
2. $\mathsf{I}\Sigma_1$ has induction and the least number principle for them.
3. If $F(\vec{x}, y)$ defines a function in $\mathsf{I}\Sigma_1$, then $F$ is $\Delta_1$. If also $B(y)$ is $\Delta_1$, then so is the formula "the value $y$ of $F$ at $\vec{x}$ satisfies $B$".
:::

::: proof

1. For the connectives see @sec:frag-principles, and for the bounded quantifiers use @lem:frag-bounded with $m = 1$. It applies because $\mathsf{I}\Sigma_1$ proves $\mathsf{B}\Sigma_1$.
2. An equivalent formula in $\Sigma_1$ has both.
3. The formula $F(\vec{x}, y)$ is equivalent to $\forall z \, ( F(\vec{x}, z) \rightarrow z = y )$, and this is $\Pi_1$. The second formula can be written as $\exists y \, ( F(\vec{x}, y) \wedge B(y) )$ and as $\forall y \, ( F(\vec{x}, y) \rightarrow B(y) )$.
:::

## Every short sequence has a code

Recall that $\beta(c, d, i)$ is the remainder of $c$ on division by $m_i = 1 + (i + 1) \cdot d$ (@def:inc-beta). The formula $\beta(c, d, i) = y$ is bounded, and $\mathsf{I}\Sigma_0$ proves that there is exactly one such $y$. We write $u \equiv v \pmod m$ if $u$ and $v$ have the same remainder on division by $m$. $\mathsf{I}\Sigma_0$ proves the usual laws of congruences.

::: lemma lem:frag-coding (Codes of sequences) {lean="none: Mathlib has no fragments of arithmetic"}
Let $F(x, y)$ be a $\Sigma_1$ formula, which can have more free variables. $\mathsf{I}\Sigma_1$ proves:
$$ \forall x \le n \; \exists y \, F(x, y) \rightarrow \exists c \, \exists d \; \forall x \le n \; F \bigl( x, \beta(c, d, x) \bigr) . $$
:::

The proof in F2 uses the theorem on simultaneous congruences and facts on common divisors. Here each step must be an induction for a simple formula. There are four steps:

1. a bound $w$ for all values;
2. a number $d$ that all small numbers divide;
3. inverses of $m_i$ modulo $m_j$, by a direct computation;
4. an induction that corrects $c$ for one place after the other.

::: proof
Work in $\mathsf{I}\Sigma_1$ and suppose $\forall x \le n \, \exists y \, F(x, y)$.

1. *The bound.* By collection for $\Sigma_1$ there is a $w$ with $\forall x \le n \, \exists y \le w \, F(x, y)$.

2. *The number $d$.* For each $m$ there is a $d \ne 0$ that all $e$ with $1 \le e \le m$ divide. This is a $\Sigma_1$ formula, and we use induction on $m$. For $m = 0$ take $d = 1$. If $d$ is good for $m$, then $d \cdot S(m)$ is good for $S(m)$. Let $m$ be the largest of the numbers $n$, $w$ and 1, and fix a good $d$. Then $w \le m \le d$, so $w$ is smaller than all the numbers $m_i$.

3. *Inverses.* We call $u$ *invertible modulo* $v$ if there is an $s < v$ with $s \cdot u \equiv 1 \pmod v$. This is a bounded formula. If $u$ and $u'$ are invertible modulo $v$, so is $u \cdot u'$: multiply the inverses. We claim that $m_i$ is invertible modulo $m_j$ if $i \ne j$ and $i, j \le n$.
Let first $i = j + e$ with $e \ge 1$. Since $e \le n$, there is a $g$ with $d = e \cdot g$. Modulo $m_j$ we have $m_i = m_j + e \cdot d \equiv e \cdot d$. We also have $(j + 1) \cdot d + 1 \equiv 0$, so the square of $(j + 1) \cdot d$ is $\equiv 1$. Together,
$$ (j + 1)^2 \cdot g \cdot m_i \; \equiv \; (j + 1)^2 \cdot g \cdot e \cdot d \; = \; \bigl( (j + 1) \cdot d \bigr)^2 \; \equiv \; 1 \pmod{m_j} . $$ {#eq:frag-inverse}
Now let $j = i + e$ with $e \ge 1$. Then $m_i + e \cdot d = m_j \equiv 0$, so the same product is the opposite of 1. Multiply it once more by $m_j - 1$, which is also the opposite of 1.

4. *The induction.* Let $E(k)$ say that there are numbers $c$ and $M$ such that

   - $M$ is invertible modulo $m_j$ for each $j$ with $k \le j \le n$,
   - $m_i$ divides $M$ for each $i < k$ with $i \le n$,
   - $F(i, \beta(c, d, i))$ holds for each $i < k$ with $i \le n$.

   The first two conditions are bounded formulas. The third one is a bounded quantifier in front of a $\Sigma_1$ formula. So $E(k)$ is $\Sigma_1$ by @lem:frag-bounded. $E(0)$ holds with $c = 0$ and $M = 1$. Suppose $E(k)$ holds with $c$ and $M$, and let $k \le n$. Take $y \le w$ with $F(k, y)$, and $s$ with $s \cdot M \equiv 1 \pmod{m_k}$. We add a multiple of $M$ to $c$:
$$ c' = c + t \cdot M \qquad \text{with} \qquad t = s \cdot \bigl( y + (m_k - 1) \cdot c \bigr) . $$ {#eq:frag-correct}
   Modulo $m_k$ we get $c' \equiv c + y + (m_k - 1) \cdot c \equiv y$. Since $y \le w < m_k$, the remainder is $y$, and so $F(k, \beta(c', d, k))$. For $i < k$ the number $m_i$ divides $M$, so $c'$ and $c$ have the same remainder, and nothing changes at the earlier places. With $M' = M \cdot m_k$ the first two conditions hold for $S(k)$, by step 3. So $E(S(k))$ holds. If $k > n$, then $E(k)$ implies $E(S(k))$ with the same numbers. By induction we have $E(S(n))$, and this is the claim.
:::

::: example ex:frag-powers-code (The powers of two up to 32)
We code $1, 2, 4, 8, 16, 32$. The number $d = 6$ is large enough: it gives the numbers $7, 13, 19, 25, 31, 37$, no two of them have a common divisor larger than 1, and each is larger than its value. Now correct one place after the other, each time with the smallest $t$:

| Place | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| divisor $m_i$ | 7 | 13 | 19 | 25 | 31 | 37 |
| value $2^i$ | 1 | 2 | 4 | 8 | 16 | 32 |
| number $c$ | 1 | 15 | 1562 | 43058 | 475308 | 7175183 |

The number 15 has the remainder 1 on division by 7 and the remainder 2 on division by 13. The step to 1562 adds $17 \cdot 91$, and since $91 = 7 \cdot 13$, the two earlier remainders stay. The pair $c = 7175183$, $d = 6$ codes all six numbers. @fig:frag-sequence shows how a formula reads $2^5 = 32$ from it.
:::

::: figure fig:frag-sequence {fig=f13-frag-sequence width=1.0}
The computation of $2^5$ as a coded sequence. The numbers $c$ and $d$ give a remainder at each place. The formula checks the start 1, it checks that each value is twice the one before, and it reads the value at the place 5.
:::

## Recursion

A recursion makes a sequence step by step. A formula says: there is a code of a sequence that starts well, in which each step is right, and which has $y$ at the end.

::: lemma lem:frag-recursion (Definition by recursion) {lean="none: Mathlib has no fragments of arithmetic"}
Let $G(\vec{x}, y)$ and $H(\vec{x}, i, z, y)$ define functions $g$ and $h$ in $\mathsf{I}\Sigma_1$. Let $R(\vec{x}, n, y)$ be the formula
$$ \exists c \, \exists d \, \Bigl( G \bigl( \vec{x}, \beta(c, d, 0) \bigr) \wedge \forall i < n \; H \bigl( \vec{x}, i, \beta(c, d, i), \beta(c, d, S(i)) \bigr) \wedge \beta(c, d, n) = y \Bigr) . $$ {#eq:frag-recursion}
Then $R$ is $\Sigma_1$ in $\mathsf{I}\Sigma_1$, it defines a function $f$ there, and $\mathsf{I}\Sigma_1$ proves $f(\vec{x}, 0) = g(\vec{x})$ and $f(\vec{x}, S(n)) = h(\vec{x}, n, f(\vec{x}, n))$.
:::

::: proof
$R$ is $\Sigma_1$, since the quantifier $\forall i < n$ in front of a $\Sigma_1$ formula is allowed by @lem:frag-bounded. If $c, d$ satisfy the first two conditions of $R$ for $\vec{x}$ and $n$, we say that they *code a run up to* $n$. Then they also code a run up to each smaller number.

*Only one value.* Let $c, d$ and $c', d'$ code runs up to $n$. Then $i \le n \rightarrow \beta(c, d, i) = \beta(c', d', i)$ follows by induction on $i$, for a bounded formula, because $g$ and $h$ have only one value.

*A value exists.* We use induction on $n$ for the $\Sigma_1$ formula $\exists y \, R(\vec{x}, n, y)$. For $n = 0$, @lem:frag-coding gives a code of the sequence with the one member $g(\vec{x})$. Let $c, d$ code a run up to $n$. We cannot add a new member to this code, since the new value can be larger than the divisor at its place. So we make a new code. Let $F(i, y)$ be the formula
$$ \bigl( i \le n \wedge y = \beta(c, d, i) \bigr) \; \vee \; \bigl( i = S(n) \wedge H(\vec{x}, n, \beta(c, d, n), y) \bigr) . $$
It is $\Sigma_1$, and for each $i \le S(n)$ there is exactly one $y$. By @lem:frag-coding there are $c', d'$ with $F(i, \beta(c', d', i))$ for all $i \le S(n)$. They code a run up to $S(n)$.

*The equations.* The first one is the start condition. A code of a run up to $S(n)$ is also one of a run up to $n$. So its member at the place $n$ is $f(\vec{x}, n)$, and the next one is $h(\vec{x}, n, f(\vec{x}, n))$.
:::

Look at the two inductions for a $\Sigma_1$ formula: one inside a sequence, to correct $c$, and one along its length, with a new code each time. Collection is used in both.

::: example ex:frag-power-formula (The formula for $2^x$)
Here $g = 1$ and $h(i, z) = z + z$. The formula for $y = 2^x$ is
$$ P(x, y) = \exists c \, \exists d \, \bigl( \beta(c, d, 0) = 1 \wedge \forall i < x \; \beta(c, d, S(i)) = \beta(c, d, i) + \beta(c, d, i) \wedge \beta(c, d, x) = y \bigr) . $$ {#eq:frag-power}
Everything after $\exists c \, \exists d$ is bounded. By the lemma, $\mathsf{I}\Sigma_1$ proves $P(0, 1)$ and $P(x, y) \rightarrow P(S(x), y + y)$, the two facts that @ex:frag-four-proofs needed. It also proves that $2^x$ has exactly one value for each $x$. For $x = 5$ and $y = 32$ the numbers $c = 7175183$ and $d = 6$ are witnesses.
:::

## All of PRA

Primitive recursive functions come from a few initial functions by composition and recursion. So we can now define all of them.

::: theorem thm:frag-pra-in-isigma (PRA inside $\mathsf{I}\Sigma_1$) {lean="none: Mathlib has no fragments of arithmetic and no theory PRA"}

1. For each function sign $f$ of $\mathsf{PRA}$ there is a $\Sigma_1$ formula $G_f(\vec{x}, y)$ that defines a function in $\mathsf{I}\Sigma_1$ such that $\mathsf{I}\Sigma_1$ proves the defining equations of these functions. On the numbers, $G_f$ defines the function $f$ itself.
2. $\mathsf{I}\Sigma_1$ contains $\mathsf{PRA}$ in the sense of @def:hilp-contains-pra. So does each theory in the language $\mathcal{L}_A$ that proves the axioms of $\mathsf{I}\Sigma_1$, in particular $\mathsf{I}\Sigma_n$ for $n \ge 1$ and $\mathsf{PA}$.
:::

::: proof

1. We follow the definition of $f$. For the initial functions take $y = 0$, $y = S(x)$ and $y = x_i$. For a composition take $\exists \vec{z} \, ( G_{f_1}(\vec{x}, z_1) \wedge \dots \wedge G_{f_l}(\vec{x}, z_l) \wedge G_g(\vec{z}, y) )$. For a recursion take @eq:frag-recursion. For the two signs that stand for sum and product take $y = x_1 + x_2$ and $y = x_1 \cdot x_2$. Their equations are axioms of $\mathsf{Q}$.

2. *The translation.* First give each term $t$ of $\mathsf{PRA}$ a formula $V_t(z)$ that says "$z$ is the value of $t$". If $t$ has only the signs $0$, $S$, $+$ and $\cdot$, it is $z = t$. Otherwise $t = f(s_1, \dots, s_k)$, and $V_t(z)$ is $\exists \vec{y} \, ( V_{s_1}(y_1) \wedge \dots \wedge V_{s_k}(y_k) \wedge G_f(\vec{y}, z) )$. An equation $s = t$ stays as it is if both terms have only signs of $\mathcal{L}_A$. Otherwise its translation is $\exists z \, ( V_s(z) \wedge V_t(z) )$. The connectives and the quantifiers do not change.

   *Condition 1.* The clauses for $\bot$ and $\rightarrow$ hold by definition. A numeral is a term of $\mathcal{L}_A$. So if we put $\bar{n}$ for a variable, each term stays in its case, and $A(\bar{n})^{\circ}$ is $A^{\circ}(\bar{n})$. The code of $A^\circ$ is computed by a recursion along $A$, and $\mathsf{PRA}$ proves the facts by induction along this recursion.

   *Condition 2.* Let $M$ be a model of $\mathsf{I}\Sigma_1$. By part 1 each formula $G_f$ defines a function on $M$. Take these functions as the meaning of the signs $f$. Then a formula $A$ of $\mathsf{PRA}$ is true in $M$ for the same elements as $A^\circ$. The axioms on $S$ and the defining equations are true in $M$. If $A$ has no quantifiers, then $A^\circ$ is $\Delta_1$ by @lem:frag-delta-one, and so the axiom of induction for $A$ is true in $M$. So each theorem $A$ of $\mathsf{PRA}$ is true in $M$. Then $A^\circ$ is true in each model of $\mathsf{I}\Sigma_1$, and by the completeness theorem $\mathsf{I}\Sigma_1 \vdash A^\circ$.
:::

Chapter 1 took this theorem as a promise. Now the whole of @sec:hilp-arithmetization applies to each fragment from $\mathsf{I}\Sigma_1$ on, and so does the second incompleteness theorem. By @thm:hilp-second, $\mathsf{I}\Sigma_1$ does not prove its own consistency.

## Signs for all functions

The formulas $G_f$ are long, and nobody wants to see them in a proof. From now on we use signs. Let $\Sigma_n^+$ and $\Pi_n^+$ be defined as in @def:frag-classes, but for formulas of the language of $\mathsf{PRA}$, with "without quantifiers" in the place of "bounded".

::: definition def:frag-signs (The fragments with signs) {lean="none: Mathlib has no fragments of arithmetic"}
For $n \ge 1$ the theory $\mathsf{I}\Sigma_n^+$ is $\mathsf{PRA}$ with the schema of induction for all formulas in $\Sigma_n^+$.
:::

::: proposition prop:frag-signs (Nothing new) {lean="none: Mathlib has no fragments of arithmetic"}
Let $n \ge 1$.

1. For a formula $A$ of $\mathcal{L}_A$, $\mathsf{I}\Sigma_n^+ \vdash A$ if and only if $\mathsf{I}\Sigma_n \vdash A$. For each formula $A$ of the language of $\mathsf{PRA}$, $\mathsf{I}\Sigma_n^+ \vdash A$ implies $\mathsf{I}\Sigma_n \vdash A^\circ$.
2. In $\mathsf{PRA}$ each bounded formula is equivalent to an equation, and each $\Sigma_n^+$ formula is equivalent to one in which each list of variables has one member.
:::

::: proof
We begin with part 2. @exr:hilp-least-number removes a bounded quantifier, and @lem:hilp-indicator turns the result into an equation. For the second claim use a pairing function $\langle a, b \rangle$ with its two inverse functions $(c)_0$ and $(c)_1$. The formula $\exists y_1 \, \exists y_2 \, B(y_1, y_2)$ is equivalent to $\exists y \, B((y)_0, (y)_1)$.

Part 1, from the right to the left: $\mathsf{PRA}$ proves the axioms of $\mathsf{Q}$. By part 2 the induction axioms of $\mathsf{I}\Sigma_n$ are among those of $\mathsf{I}\Sigma_n^+$, up to equivalence. From the left to the right we argue as for @thm:frag-pra-in-isigma, with a model of $\mathsf{I}\Sigma_n$. One thing is new: the induction for a formula $A = \exists \vec{y}_1 \, \forall \vec{y}_2 \cdots B$ in $\Sigma_n^+$. Here $B^\circ$ is $\Delta_1$. If the last quantifiers are $\exists$, write $B^\circ$ as a $\Sigma_1$ formula, and if they are $\forall$, as a $\Pi_1$ formula. The new quantifiers join the last list. So $A^\circ$ is $\Sigma_n$ in $\mathsf{I}\Sigma_n$, and the model satisfies induction for it. A formula $A$ of $\mathcal{L}_A$ is equivalent to its own translation. The two can differ only in how they write $x < y$: $\mathcal{L}_A$ says with a quantifier that a difference exists, and $\mathsf{PRA}$ says $y \mathbin{\dot -} x \ne 0$. $\mathsf{I}\Sigma_1$ proves that the two forms are equivalent.
:::

So the signs are only a matter of comfort for theorems. They are not only that for truth. A computer can evaluate a bounded formula of $\mathcal{L}_A$ by a primitive recursive procedure. For formulas with all primitive recursive signs this is not possible. One procedure that decides all of them would decide each primitive recursive relation, and by the diagonal method it would not be primitive recursive itself. Sections 8.4, 8.5 and 8.7 use the language with signs, and we write $\mathsf{I}\Sigma_n$, $\Sigma_n$ and $\Pi_n$ without the plus. @sec:frag-consistency needs a definition of truth, and it goes back to $\mathcal{L}_A$.

::: check chk:frag-isigma-one

1. Check with a calculator that 1562 has the right remainders at the places 0, 1 and 2.
2. In the proof of @lem:frag-coding, where do we need that $d$ is divisible by small numbers, and where that $d$ is large?
3. Why does the step in the proof of @lem:frag-recursion need a new code, although the sequence only gets one new member?
:::
