---
title: Proofs with letters
---

Two learners count the matches in a row of $n$ squares. Sara counts 4 matches for each square, which gives $4n$. Then she sees that each shared side is counted twice. There are $n - 1$ shared sides, so she takes them away once and gets $4n - (n - 1)$. Tom counts 1 match for the left side and 3 more for each square, which gives $3n + 1$. @fig:sam-shared shows the case $n = 4$.

::: figure fig:sam-shared {fig=s11-sam-shared width=0.45}
A row of 4 squares. The count $4 \cdot 4$ uses each shared match twice. Taking away the $4 - 1 = 3$ shared matches once gives 13, the number of matches in the row.
:::

Both counts give 13 for $n = 4$. Are the two expressions equivalent? Both are linear, so the two-value test works. A proof with letters works for every expression, linear or not, so we use it here.

## A chain of equal expressions

We start from one expression and change it step by step. Each step uses a law of numbers, so each new expression is equivalent to the one before. The last expression is then equivalent to the first.

$$
\begin{aligned} 4n - (n - 1) &= 4n - n + 1 && \text{a minus before a bracket changes both signs} \\ &= 3n + 1 && \text{collect like terms} \end{aligned}
$$

So $4n - (n - 1)$ and $3n + 1$ are equivalent, and Sara and Tom count the same number of matches for every row.

::: example ex:sam-chain (A proof in two steps)
Prove that $3(x + 2) + 2(x - 1)$ is equivalent to $5x + 4$.

Step 1. [[expand|Expand]] both brackets with the distributive law: $3x + 6 + 2x - 2$.

Step 2. Collect [[like-terms|like terms]]: $3x + 2x = 5x$ and $6 - 2 = 4$. This gives $5x + 4$.

@fig:sam-chain checks the chain at two numbers. Each line of the chain has the same value, as it must.
:::

::: figure fig:sam-chain {fig=s11-sam-chain width=0.65}
Each line of the chain, with its step and its values at $x = 5$ and $x = -1$. The values in each shaded column are equal.
:::

A check with values does not prove the chain, but it finds most errors in it. If two lines of a chain have different values at one number, a step is wrong.

## The square of a sum

Now we can find the correct rule for $(a + b)^2$.

::: proposition prop:sam-square-of-sum (The square of a sum)
For all numbers $a$ and $b$, $(a + b)^2 = a^2 + 2ab + b^2$.
:::

::: proof
$(a + b)^2$ means $(a + b)(a + b)$. Use the distributive law for the first bracket: $(a + b)(a + b) = a(a + b) + b(a + b)$. Use it again for each part: $a(a + b) = a^2 + ab$ and $b(a + b) = ba + b^2$. Since $ba = ab$, the sum is $a^2 + ab + ab + b^2$. Collect the like terms $ab + ab = 2ab$ and you get $a^2 + 2ab + b^2$. Each step holds for all numbers, so the result holds for all numbers.
:::

::: lean prop:sam-square-of-sum
:::

@fig:sam-area-letters shows the proof for lengths $a$ and $b$. It is @fig:sam-square-sum with letters instead of numbers.

::: figure fig:sam-area-letters {fig=s11-sam-area-letters width=0.4}
An area model of a square of side $a + b$. It has four parts: $a^2$, two rectangles $ab$ and $b^2$.
:::

The trick of Chapter 1 is also a chain. Think of $n$, double it, add 6, halve, and take away $n$. In letters this is $\frac{2n + 6}{2} - n$. Halving $2n + 6$ gives $n + 3$, and $n + 3 - n = 3$. So the expression is equivalent to $3$, for every number $n$.

::: pitfall pit:sam-minus-bracket (A minus before a bracket)
A learner writes $4n - (n - 1) = 4n - n - 1 = 3n - 1$. Check at $n = 1$: the first expression is $4 - 0 = 4$, but $3n - 1$ is $2$. The minus sign before the bracket takes away all of $n - 1$. Taking away $-1$ is the same as adding $1$, so the correct line is $4n - n + 1$.
:::

Computers can check proofs like these. In the proof assistant Lean, the library Mathlib has a command named `ring` that proves an equivalence such as $(a + b)^2 = a^2 + 2ab + b^2$ from the laws of numbers [@mathlib2026].

::: check chk:sam-proofs
1. Prove that $2(x + 4) + 3x$ is equivalent to $5x + 8$. Name each step.
2. Prove that $(x + 1)^2 = x^2 + 2x + 1$, and check your result at $x = 3$.
3. Find the error: $10 - (x + 2) = 10 - x + 2 = 12 - x$.
:::
