---
title: Division undoes multiplication
---

Ana has 12 negative counters. She puts them into 3 equal groups. Each group gets 4 negative counters, so each group has the value $-4$, as in @fig:idv-share. Three groups of $-4$ make $-12$. So sharing $-12$ into 3 equal parts gives $-4$.

::: figure fig:idv-share {fig=s10-idv-share width=0.7}
Twelve negative counters shared into 3 equal groups. Each group has the value $-4$, so $(-12) \div 3 = -4$.
:::

Sharing works when we divide by a whole number. But how do we share into $-3$ groups? Sharing has no meaning there. A better idea works for all numbers: division undoes multiplication. In the earlier books, $12 \div 3 = 4$ because $4 \times 3 = 12$. We keep this meaning for all numbers.

::: definition def:idv-quotient (Quotient) {lean="none: the school meaning of a / b as the missing factor; Mathlib defines division on Rat as multiplication by the inverse"}
For two numbers $a$ and $b$, with $b$ not 0, the quotient $a \div b$ is the number $c$ with $c \times b = a$.
:::

So to find $a \div b$, ask the question "what times $b$ gives $a$?". To find $(-12) \div 3$, ask "what times 3 gives $-12$?". By Chapter 5, $(-4) \times 3 = -12$, so $(-12) \div 3 = -4$.

The definition says "the number $c$". Could two different numbers both fit? The next proposition shows that this cannot happen when $b$ is not 0.

::: proposition prop:idv-one-quotient (Only one quotient)
Let $b$ be a number that is not 0. If $c \times b = a$ and $d \times b = a$, then $c = d$.
:::

::: proof
Suppose that $c$ and $d$ are different. Then $c - d$ is not 0. By the distributive law, $(c - d) \times b = c \times b - d \times b = a - a = 0$. But $c - d$ and $b$ are both not 0. By Chapter 5, the size of their product is the product of two positive numbers, $\lvert c - d \rvert \times \lvert b \rvert$, and this is not 0. This is a contradiction. So $c = d$.
:::

One multiplication fact gives two division facts. From $(-4) \times 3 = -12$ we get $(-12) \div 3 = -4$. By the commutative law, $3 \times (-4) = -12$ too, so $(-12) \div (-4) = 3$. @fig:idv-family shows this family of three facts.

::: figure fig:idv-family {fig=s10-idv-family width=0.65}
A family of facts. The product at the top, $-12$, divided by one number at the bottom gives the other number at the bottom.
:::

::: example ex:idv-quotient (Quotients from products)
1. $(-15) \div 5 = -3$, because $(-3) \times 5 = -15$.
2. $15 \div (-5) = -3$, because $(-3) \times (-5) = 15$.
3. $(-15) \div (-5) = 3$, because $3 \times (-5) = -15$.
4. $0 \div (-5) = 0$, because $0 \times (-5) = 0$.
5. $(-7) \div 2 = -3.5$, because $(-3.5) \times 2 = -7$. A quotient of two integers is not always an integer.
:::

::: example ex:idv-quotient-non (A non-example)
Ben writes $(-12) \div 3 = 4$, because $12 \div 3 = 4$. He checks by multiplying back: $4 \times 3 = 12$. But he needs $-12$, not 12. So 4 is not the quotient. The correct quotient is $-4$, and $(-4) \times 3 = -12$.
:::

## A method: ask the multiplication question

::: example ex:idv-method-check (Finding a quotient by multiplying back)
Find $(-35) \div 7$.

Step 1. Write the multiplication question: "what times 7 gives $-35$?".

Step 2. Find the size. Without the signs, $5 \times 7 = 35$. So the answer is 5 or $-5$.

Step 3. Find the sign. $5 \times 7 = 35$, but $(-5) \times 7 = -35$. So the answer is $-5$.

Step 4. Write the quotient and check it: $(-35) \div 7 = -5$, and $(-5) \times 7 = -35$.
:::

::: pitfall pit:idv-order (The order of the numbers is important)
For multiplying, the order does not change the product. For dividing, the order is important. $(-12) \div 3 = -4$, but $3 \div (-12) = -0.25$, because $(-0.25) \times (-12) = 3$. Always ask "what times the second number gives the first number?".
:::

::: check chk:idv-division-undoes-multiplication
1. Find $(-24) \div 6$ and check by multiplying back.
2. From the fact $(-9) \times 5 = -45$, write two division facts.
3. Mia says that $(-20) \div 4 = 5$. Use multiplication to show that she is wrong.
4. Find $(-9) \div 2$ and $2 \div (-8)$.
:::
