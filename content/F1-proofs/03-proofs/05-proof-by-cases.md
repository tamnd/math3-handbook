---
title: Proof by cases and by exhaustion
---

Sometimes one argument does not fit all the objects, but two arguments do: one for the even integers and one for the odd ones. Each integer is in one of the two groups by @prop:even-or-odd. So if the claim holds in each group, it holds for all integers.

A **proof by cases** splits the hypothesis into cases that cover all the possibilities, and proves the conclusion in each case. The logic behind it is a tautology in the sense of Chapter 1:
$$ \bigl( (P_1 \Rightarrow Q) \wedge (P_2 \Rightarrow Q) \bigr) \Rightarrow \bigl( (P_1 \vee P_2) \Rightarrow Q \bigr) . $$
You can check it with a truth table of eight rows. The same holds for three cases or more.

::: proposition prop:pf-consecutive-product (Two consecutive integers)
For each integer $n$, the product $n(n + 1)$ is even.
:::

::: proof
Let $n$ be an integer. By @prop:even-or-odd, $n$ is even or $n$ is odd.

Case 1: $n$ is even, say $n = 2k$. Then $n(n + 1) = 2 \cdot k(2k + 1)$, and $k(2k + 1)$ is an integer, so $n(n + 1)$ is even.

Case 2: $n$ is odd, say $n = 2k + 1$. Then $n + 1 = 2k + 2 = 2(k + 1)$, and $n(n + 1) = 2 \cdot (2k + 1)(k + 1)$ is even.

The two cases cover all integers, so $n(n + 1)$ is even for each integer $n$.
:::

::: lean prop:pf-consecutive-product
:::

@fig:pf-cases-tree draws the proof as a tree. The root is the hypothesis, each branch is a case, and every branch must end at the conclusion.

::: figure fig:pf-cases-tree {fig=f1-cases-tree width=0.75}
A proof by cases that $n(n + 1)$ is even. The integers split into the even and the odd ones, and each branch reaches the conclusion.
:::

::: example ex:pf-squares-mod-four (Squares and the number 4)
Claim: for each integer $n$, the square $n^2$ has the form $4j$ or $4j + 1$ for an integer $j$.

Case 1: $n = 2k$. Then $n^2 = 4k^2$, which is $4j$ with $j = k^2$.

Case 2: $n = 2k + 1$. Then $n^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$, which is $4j + 1$ with $j = k^2 + k$.

So no square has the form $4j + 2$ or $4j + 3$. For example, $4 \cdot 500 + 3 = 2003$ is not a square, and you know this without a calculator.
:::

## Proof by exhaustion

When there are finitely many cases, you can check each of them. A **proof by exhaustion** is a proof by cases in which each case is one object, or a small group of objects, that we check by computation.

::: example ex:pf-last-digit (The last digit of a square)
Claim: no square of an integer ends in the digit 2, 3, 7 or 8.

Write $n = 10a + b$, where $b$ is the last digit of $n$ (for $n \ge 0$). Then
$$ n^2 = 100a^2 + 20ab + b^2 = 10(10a^2 + 2ab) + b^2 , $$
so $n^2$ has the same last digit as $b^2$. There are ten cases for $b$:

| $b$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $b^2$ | 0 | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 |
| last digit | 0 | 1 | 4 | 9 | 6 | 5 | 6 | 9 | 4 | 1 |

The last digits are 0, 1, 4, 5, 6 and 9. None of them is 2, 3, 7 or 8. For a negative $n$ we have $n^2 = (-n)^2$ with $-n > 0$, so the claim holds for all integers.
:::

The proof has ten cases, all checked. That is a proof, unlike the checks of the opening: here the cases cover all integers, because each integer has one of the ten last digits. A computer can do a proof by exhaustion with millions of cases. Then the hard part is the argument that the cases cover all the possibilities.

::: pitfall pit:pf-missing-case (A case that is missing)
"Let $x$ be a real number. If $x > 0$, then ... . If $x < 0$, then ... ." The proof forgets $x = 0$. Before you start the cases, write why they cover all the possibilities, as we did with @prop:even-or-odd above. A case that you forget is often the one where the claim fails.
:::

::: check chk:pf-cases
1. Prove that $n^2 + n + 1$ is odd for each integer $n$, with two cases.
2. Prove that $|x| \ge x$ for each real number $x$. Which cases do you use?
3. Is 4444447 a square? Answer with @ex:pf-squares-mod-four or @ex:pf-last-digit.
:::
