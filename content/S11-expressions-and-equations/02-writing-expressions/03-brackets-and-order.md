---
title: Brackets and order
---

Ask two friends to think of the number 5. The first friend adds 3 and then doubles. The second friend doubles and then adds 3. The first friend gets 16, but the second friend gets 13. The steps are the same, but the order is different. @fig:wri-machines shows the two orders as two rows of machines.

::: figure fig:wri-machines {fig=s11-wri-machines width=0.8}
(a) The first machine adds 3 and the second doubles: $5$ becomes $8$ and then $16$. (b) The first machine doubles and the second adds 3: $5$ becomes $10$ and then $13$.
:::

With a letter, the first rule is $2(n + 3)$ and the second rule is $2n + 3$. Chapter 1 gave the order of operations: brackets first, then powers, then products, then sums. Without brackets, the product $2n$ comes before the sum. So when the words add first, you need brackets.

## Brackets follow the words

To write a rule with several steps, write the steps in the order of the words. Each time a step acts on the whole result so far, put that result in brackets.

::: example ex:wri-three-steps (Three steps)
Add 4 to $n$, multiply the result by 3, and then take away 2.

Step 1. Add 4: $n + 4$.

Step 2. Multiply the whole result by 3. The sum must come first, so it goes in brackets: $3(n + 4)$.

Step 3. Take away 2: $3(n + 4) - 2$. A subtraction at the end needs no brackets, because the product comes before it.

Step 4. Test with $n = 1$. The words give $1 + 4 = 5$, then $15$, then $13$. The expression gives $3 \cdot 5 - 2 = 13$.
:::

A bar model shows why the two rules of @fig:wri-machines are different. In @fig:wri-order-bars, the rule $2(n + 3)$ has two copies of the bar $n + 3$. The rule $2n + 3$ has two bars $n$ and only one part 3.

::: figure fig:wri-order-bars {fig=s11-wri-order-bars width=0.8}
The bar of $2(n + 3)$ is two copies of $n + 3$, so it holds the part 3 twice. The bar of $2n + 3$ holds the part 3 once. For $n = 5$ the bars are $16$ and $13$ long.
:::

The picture also shows that the first bar is always 3 longer than the second, for every $n$.

## Squares and brackets

Powers follow the same rule. "Add 1 to $n$, then square" is $(n + 1)^2$. "Square $n$, then add 1" is $n^2 + 1$. For $n = 3$ the first is $4^2 = 16$ and the second is $3^2 + 1 = 10$. @fig:wri-square-plus draws both as small squares.

::: figure fig:wri-square-plus {fig=s11-wri-square-plus width=0.6}
For $n = 3$, the square $(n + 1)^2$ has side 4 and holds 16 small squares. The square $n^2$ has side 3 and holds 9, and $n^2 + 1$ adds one more square to make 10.
:::

::: example ex:wri-half-sum (Half of a sum)
Write "half of the sum of $a$ and $b$".

Step 1. The sum: $a + b$.

Step 2. Half of the whole sum: $\frac{a + b}{2}$. The line of the fraction acts as a bracket, because it is under all of $a + b$.

Step 3. Test with $a = 6$ and $b = 10$. The sum is 16, and half of it is 8. The expression gives $\frac{16}{2} = 8$. The row $a + \frac{b}{2}$ gives $6 + 5 = 11$, so it is a different expression.
:::

## A phrase with two meanings

The phrase "three times a number plus one" does not give one expression. It can mean $3n + 1$ or $3(n + 1)$, and for $n = 2$ these are 7 and 9. A phrase with two meanings is not a good rule. Write instead "one more than three times $n$" for $3n + 1$. Write "three times the sum of $n$ and one" for $3(n + 1)$.

::: pitfall pit:wri-brackets (Forgotten brackets)
Learners often write "double the sum of $n$ and 3" as $2n + 3$, or "the square of $n + 1$" as $n + 1^2$. Both miss the brackets. When a step acts on a whole result, put the result in brackets: $2(n + 3)$ and $(n + 1)^2$. Test with a number: for $n = 5$, $2(n + 3) = 16$ but $2n + 3 = 13$.
:::

::: check chk:wri-brackets
1. Write as expressions: "add 5 to $n$, then multiply by 4"; "multiply $n$ by 4, then add 5". Find both values for $n = 2$.
2. Write "take 1 from $n$, then square" as an expression, and find its value for $n = 6$.
3. Say in words the steps of $\frac{x + 2}{3}$.
4. Which phrase gives $3(n + 1)$: "one more than three times $n$", or "three times one more than $n$"?
:::
