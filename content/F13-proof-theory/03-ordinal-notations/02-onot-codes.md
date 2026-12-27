---
title: Codes
---

The ordinal $\omega^\omega + \omega \cdot 2$ is an infinite set. Its name is a string of a few signs. In F3 each ordinal below $\varepsilon_0$ got such a name: write it in Cantor normal form, then write the exponents in Cantor normal form, and so on. The exponents are smaller than the ordinal, so this ends (@prop:oar-epsilon-zero). Now we start at the other end. We take the names as objects, define an order on them without a word about ordinals, and prove that this order is the one of the ordinals.

## Expressions and codes

In a normal form we write each term as often as it occurs, so $\omega \cdot 3$ becomes $\omega + \omega + \omega$. Then a name has only one kind of part, its exponents.

::: definition def:onot-code (Codes below $\varepsilon_0$) {lean="none: planned in math3-lean with an own type of codes"}

1. An *expression* is a finite sum
$$ \omega^{a_1} + \omega^{a_2} + \dots + \omega^{a_k} $$
with $k \ge 0$, where $a_1, \dots, a_k$ are expressions. They are its *exponents*. The sum with $k = 0$ is written $0$.
2. Let $a$ have the exponents $a_1, \dots, a_k$, and let $b$ have the exponents $b_1, \dots, b_l$. If there is a place $i \le \min(k, l)$ with $a_i \ne b_i$, take the first one. Then $a < b$ if $a_i < b_i$, and $b < a$ if $b_i < a_i$. If there is no such place, then $a < b$ if $k < l$, $b < a$ if $l < k$, and $a = b$ if $k = l$.
3. An **ordinal notation** below $\varepsilon_0$, for short a *code*, is an expression whose exponents are codes with $a_1 \ge a_2 \ge \dots \ge a_k$.
:::

Each part is a recursion. The exponents of an expression contain fewer signs $\omega$ than the expression, so the first part builds each expression in finitely many steps, from $0$ up. To compare $a$ and $b$ one compares exponents of $a$ with exponents of $b$, and together they have fewer signs. So the comparison ends. It gives exactly one of the three answers $a < b$, $a = b$ and $b < a$, and $a = b$ means that the two expressions are the same.

We use short forms: $1$ for $\omega^0$, $\omega$ for $\omega^1$, $\omega^a \cdot n$ for $n$ equal terms, and $n$ for $1 \cdot n$. So $\omega^2 + \omega \cdot 3 + 1$ is short for
$$ \omega^{\omega^0 + \omega^0} + \omega^{\omega^0} + \omega^{\omega^0} + \omega^{\omega^0} + \omega^0 . $$
An expression is also a finite tree. The root stands for the expression. It has one branch for each exponent, from left to right in the order of the sum, and at the end of the branch is the tree of this exponent. @fig:onot-codes shows four codes. The tree of $0$ is the root only.

::: figure fig:onot-codes {fig=f13-onot-codes width=0.95}
Four codes as trees: $3$, $\omega + 2$, $\omega^2 + \omega$ and $\omega^{\omega + 1}$. Each vertex except the root stands for one sign $\omega$, and the tree above a vertex is the exponent of this $\omega$.
:::

::: example ex:onot-codes (Codes and expressions that are no codes)
$\omega^{\omega^2 + 1} + \omega^3$ is a code: the exponents are $\omega^2 + 1$ and $3$, both are codes, and $\omega^2 + 1 > 3$. The expression $1 + \omega$ has the exponents $0$ and $1$, which go up, so it is no code. The expression $\omega^{1 + \omega} + 1$ is no code either. Its own exponents $1 + \omega$ and $0$ go down, but $1 + \omega$ is no code.
:::

## Comparing

Part 2 of the definition is a program.

::: algorithm alg:onot-compare (Compare two expressions) {lean="none: planned in math3-lean with an own type of codes"}
Input: expressions $a$ and $b$ with the exponents $a_1, \dots, a_k$ and $b_1, \dots, b_l$. Output: $<$, $=$ or $>$.

1. For $i = 1, 2, \dots, \min(k, l)$ compare $a_i$ and $b_i$ by this algorithm. If the answer is $<$ or $>$, return it.
2. Return the answer of the comparison of the numbers $k$ and $l$.
:::

::: example ex:onot-compare (One comparison)
Compare $a = \omega^{\omega^2 + 1} + \omega^3$ and $b = \omega^{\omega^2 + 1} + \omega^2 \cdot 5$, as in @fig:onot-compare. The first exponents are both $\omega^2 + 1$. The second exponents are $3 = 1 + 1 + 1$ and $2 = 1 + 1$. They agree at both places that they share, and $3$ has one term more. So $2 < 3$, and $b < a$. The code $b$ has six terms and $a$ has two, but the algorithm never comes to the point where it would compare 2 with 6.
:::

::: figure fig:onot-compare {fig=f13-onot-compare width=0.95}
The trees of $\omega^{\omega^2 + 1} + \omega^3$ and $\omega^{\omega^2 + 1} + \omega^2 \cdot 5$. The first branches are equal. The second branches differ, and the marked vertex on the left has no partner on the right. This vertex decides.
:::

## Codes are the ordinals below $\varepsilon_0$

An expression becomes an ordinal if we read its signs as the operations of F3. Its *value* $o(a)$ is given by
$$ o(0) = 0, \qquad o(\omega^{a_1} + \dots + \omega^{a_k}) = \omega^{o(a_1)} + \dots + \omega^{o(a_k)} . $$ {#eq:onot-value}
On the left there is an expression, and on the right there are a sum and powers of ordinals.

::: theorem thm:onot-order-type (The order of the codes) {lean="none: planned in math3-lean with an own type of codes"}
For codes $a$ and $b$:

1. $a < b$ if and only if $o(a) < o(b)$, and $a = b$ if and only if $o(a) = o(b)$;
2. $o(a) < \varepsilon_0$, and each ordinal below $\varepsilon_0$ is the value of exactly one code.

So the codes with the order of @def:onot-code are a well-ordered set of the type $\varepsilon_0$.
:::

::: proof
We need one fact about ordinals. If $\xi < \omega^\gamma$ and $\eta < \omega^\gamma$, then $\xi + \eta < \xi + \omega^\gamma = \omega^\gamma$, by part 3 of @prop:oar-add-laws and @lem:oar-absorb. So a finite sum of ordinals below $\omega^\gamma$ is below $\omega^\gamma$.

*Part 1.* It is enough to show that $a < b$ implies $o(a) < o(b)$. Then $b < a$ implies $o(b) < o(a)$, and $a = b$ implies $o(a) = o(b)$. Exactly one of the three cases holds on each side, so the implications can be turned round.

We use induction on the number of signs $\omega$ in $a$ and $b$ together. Let $a < b$, with exponents $a_1, \dots, a_k$ and $b_1, \dots, b_l$.

*Case 1: $a_j = b_j$ for $j \le k$, and $k < l$.* Then $o(b) = o(a) + \sigma$, where $\sigma$ is the sum of the powers for $b_{k + 1}, \dots, b_l$. Since $\sigma > 0$, we get $o(b) > o(a)$.

*Case 2: $a_j = b_j$ for $j < i$, and $a_i < b_i$.* Let $\delta$ be the sum of the first $i - 1$ powers, which $a$ and $b$ share. Then $o(a) = \delta + \rho$, where $\rho$ is the sum of the powers for $a_i, \dots, a_k$. Because $a$ is a code, $a_j \le a_i < b_i$ for $j \ge i$. For equal codes the values are equal, and for smaller codes the hypothesis of the induction applies. So $o(a_j) \le o(a_i) < o(b_i)$. Each term of $\rho$ is below $\omega^{o(b_i)}$, and so is $\rho$. Therefore
$$ o(a) = \delta + \rho < \delta + \omega^{o(b_i)} \le o(b) . $$

*Part 2.* For the first claim use induction on the code $a$. Recall that $\varepsilon_0$ is the supremum of $e_0 = \omega$, $e_{n + 1} = \omega^{e_n}$ (@eq:oar-epsilon-zero). The values of the finitely many exponents of $a$ are below $\varepsilon_0$, so they are all below one $e_n$. Then each term of $o(a)$ is below $\omega^{e_n}$, and so is the sum. So $o(a) < e_{n + 1} < \varepsilon_0$.

We prove by [[transfinite-induction|transfinite induction]] that each $\alpha < \varepsilon_0$ is a value. For $\alpha = 0$ take the code $0$. Let $\alpha > 0$, with the normal form $\omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_m} \cdot c_m$. By part 2 of @prop:oar-epsilon-zero, $\beta_i < \alpha$. So $\beta_i = o(b_i)$ for a code $b_i$, by the hypothesis. From $\beta_1 > \dots > \beta_m$ and part 1 we get $b_1 > \dots > b_m$. So
$$ \omega^{b_1} \cdot c_1 + \dots + \omega^{b_m} \cdot c_m $$
is a code, and its value is $\alpha$. By part 1 no other code has this value.

So $o$ is a one-to-one map from the codes onto the ordinals below $\varepsilon_0$, and it keeps the order.
:::

The proof used that the exponents of a code do not go up. This condition is needed for more than uniqueness.

::: pitfall pit:onot-falling (All expressions)
The order of @def:onot-code compares all expressions, also those that are no codes. On all expressions it is still a linear order, but it is no well-order:
$$ \omega > 1 + \omega > 1 + 1 + \omega > 1 + 1 + 1 + \omega > \dots $$
Compare the first two. The first exponent of $\omega$ is $1$, and the first exponent of $1 + \omega$ is $0$. The second and the third agree at the first place and differ in the same way at the second. The values of all these expressions are $\omega$. So a program that works with codes must check that its input is a code.
:::

## Two readings of one name

From now on we use Greek letters $\alpha, \beta, \gamma$ for codes, and we write $\alpha$ also for the value $o(\alpha)$. By the theorem this does no harm for the order. We say "code" when the finite object is needed, for example when a machine reads it. We say "ordinal" when only the place in the order counts.

@fig:onot-line shows where the first codes stand. The ordinals $e_0 = \omega$, $e_1 = \omega^\omega$, $e_2 = \omega^{\omega^\omega}$ and so on are values of codes, and the proof showed that each code is below one of them. The ordinal $\varepsilon_0$ is not the value of a code.

::: figure fig:onot-line {fig=f13-onot-line width=1.0}
The ordinals up to $\varepsilon_0$. The picture is not to scale: each part between two marked towers has the order type of the tower at its right end. The towers $e_0, e_1, e_2, \dots$ come as near to $\varepsilon_0$ as we want, and $\varepsilon_0$ itself has no code.
:::

::: check chk:onot-codes

1. Write $\omega^{\omega + 1} + 2$ with the signs $0$, $+$ and $\omega$ with exponents only.
2. Which of these expressions are codes: $\omega + \omega^2$, $\omega^\omega + \omega^\omega$, $\omega^{\omega + \omega^2}$?
3. Which is larger, $\omega^\omega \cdot 7 + \omega^5$ or $\omega^{\omega + 1}$? At which place does the algorithm decide?
4. Where does the proof of case 2 need that $a$ is a code?
:::
