---
title: Brackets and signs
---

Find the value of $3^{2} + 2 \times (5 - 7)$. The bracket comes first: $5 - 7 = -2$. Then the power: $3^{2} = 9$. Then the product: $2 \times (-2) = -4$. Last, the sum: $9 + (-4) = 5$. @fig:pwr-tree shows these four steps as a tree. Each box takes the values of the boxes below it, so a box can only be worked out after the boxes under it.

::: figure fig:pwr-tree {fig=s10-pwr-tree width=0.8}
The steps of $3^{2} + 2 \times (5 - 7) = 5$. The bracket and the power come first, then the product, and the sum last.
:::

Brackets can sit inside brackets. Then work from the inside out. For example, $2 \times (10 - (3 + 4)) = 2 \times (10 - 7) = 6$. Some books write the outer brackets as square brackets, $2 \times [10 - (3 + 4)]$, so that the pairs are easier to see. Both kinds of brackets mean the same.

## A minus sign before a bracket

Often we want to remove a bracket instead of working out its inside first. For a plus sign before the bracket this is easy: $a + (b + c) = a + b + c$ by the associative law. A minus sign before a bracket needs more care.

::: proposition prop:pwr-minus-bracket (A minus sign before a bracket)
For all numbers $a$ and $b$,
$$-(a + b) = -a - b \quad \text{and} \quad -(a - b) = -a + b.$$
So a minus sign before a bracket changes the sign of each term inside it.
:::

::: proof
By Chapter 5, $-(a + b) = (-1) \times (a + b)$. By the distributive law this is $(-1) \times a + (-1) \times b = (-a) + (-b)$, which is $-a - b$. For the second rule, $a - b = a + (-b)$ by Chapter 4. So $-(a - b) = -a - (-b)$ by the first rule, and $-(-b) = b$ by Chapter 2. So $-(a - b) = -a + b$.
:::

::: example ex:pwr-brackets (Brackets and signs)
1. $10 - (3 - 8) = 10 - (-5) = 15$. Without the work inside: $10 - 3 + 8 = 15$.
2. $7 - (2 + 6) = 7 - 2 - 6 = -1$.
3. $-(4 - 9) = -4 + 9 = 5$.
4. $4 \times [(-2) - (1 - 6)] = 4 \times [(-2) - (-5)] = 4 \times 3 = 12$.
:::

::: example ex:pwr-brackets-non (A non-example)
Leo writes $10 - (3 - 8) = 10 - 3 - 8 = -1$. He removes the bracket but keeps the sign of the 8. The minus sign before the bracket changes every sign inside, so $-(3 - 8) = -3 + 8$. The right value is $10 - 3 + 8 = 15$, the same as $10 - (-5)$.
:::

## The fraction bar and the calculator

A fraction bar is a division, and it is also a bracket. In $\tfrac{6 + 4}{7 - 2}$ you work out the top and the bottom first, and then divide: $\tfrac{10}{5} = 2$. So $\tfrac{6 + 4}{7 - 2}$ means $(6 + 4) \div (7 - 2)$. Without the brackets, $6 + 4 \div 7 - 2$ is a different number.

A calculator that follows the order of operations does not see the fraction bar. You must type the brackets that the bar hides. In the same way, to find $(-3)^{2}$ you must type the brackets around $-3$.

## A method for any expression

::: example ex:pwr-method-brackets (An expression with brackets and powers)
Find the value of
$$\frac{(-2)^{3} + 4 \times (1 - 3)}{-4}.$$

Step 1. The fraction bar is a bracket, so work out the top first. Inside the bracket: $1 - 3 = -2$.

Step 2. The power: $(-2)^{3} = -8$. The top is now $(-8) + 4 \times (-2)$.

Step 3. The product: $4 \times (-2) = -8$. The top is $(-8) + (-8) = -16$.

Step 4. Divide by the bottom: $(-16) \div (-4) = 4$. The signs are the same, so the quotient is positive. The value is 4.
:::

::: pitfall pit:pwr-calculator (Type the hidden brackets)
To find $\tfrac{12 + 18}{2 + 3}$ on a calculator, the keys $12 + 18 \div 2 + 3$ give $12 + 9 + 3 = 24$. That is wrong. Type $(12 + 18) \div (2 + 3)$ to get the right value, 6. Estimate first, so that you notice a wrong answer.
:::

::: check chk:pwr-brackets-and-signs
1. Find $15 - (4 - 11)$ in two ways: inside first, and by removing the bracket.
2. Remove the brackets: $-(a + 3)$ and $-(5 - b)$, for numbers $a$ and $b$.
3. Find $\tfrac{3^{2} - 1}{(-2)^{2}}$.
4. Which keys give $\tfrac{20}{4 + 6}$ on a calculator?
:::
