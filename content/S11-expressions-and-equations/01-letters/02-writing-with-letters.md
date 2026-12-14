---
title: Writing with letters
---

A shop sells sweets in bags. Each bag holds the same number of sweets, and we call that number $n$. You buy 3 bags and 2 loose sweets, as in @fig:let-bags. How many sweets do you have? Each bag gives $n$ sweets, so the bags give $n + n + n$ sweets, which is $3 \times n$. With the 2 loose sweets you have $3 \times n + 2$ sweets.

::: figure fig:let-bags {fig=s11-let-bags width=0.5}
Three bags with $n$ sweets in each and two loose sweets. Together they make $3n + 2$ sweets, whatever the number $n$ is.
:::

If a bag holds 10 sweets, you have 32 sweets. If a bag holds 25, you have 77. The short line $3 \times n + 2$ holds all these answers at once.

## Short forms

Mathematicians write letters in a short way. Here are the rules that the whole book uses.

| Long form | Short form | Read as |
| --- | --- | --- |
| $3 \times n$ | $3n$ | "three $n$" |
| $n \times 3$ | $3n$ | the number comes first |
| $1 \times n$ | $n$ | the 1 is not written |
| $a \times b$ | $ab$ | "$a$ $b$" |
| $n \times n$ | $n^2$ | "$n$ squared" |
| $n \times n \times n$ | $n^3$ | "$n$ cubed" |
| $n \div 4$ | $\frac{n}{4}$ | "$n$ over 4" |
| $3 \times (n + 2)$ | $3(n + 2)$ | "three times bracket $n$ plus 2" |

Between two numbers we keep a sign for "times", because $3 \times 4$ written as $34$ is a different number. In this book the sign is a raised dot: $3 \cdot 4 = 12$. The sign $\times$ is easy to mix up with the letter $x$, so we use it less as letters appear.

The square $n^2$ has a picture: it is the number of small squares in a square with $n$ squares on each side. @fig:let-square shows the first four.

::: figure fig:let-square {fig=s11-let-square width=0.7}
A square with side $n$ holds $n \cdot n = n^2$ small squares. The numbers $1, 4, 9, 16$ are the first square numbers.
:::

## Expressions

The line $3n + 2$ is an expression. It tells you how to compute a number once you know $n$.

::: definition def:let-expression (Expression) {lean="none: a word of school algebra; Lean has its own terms"}
An **expression** is a row of numbers, letters, signs of operations and brackets that gives a number when each letter is given a number. An expression with at least one letter is also called an **algebraic expression**.
:::

::: example ex:let-expressions (Expressions)
Each line is an expression.

- $3n + 2$, the sweets of @fig:let-bags.
- $2a + 2b$, the perimeter of a rectangle with sides $a$ and $b$.
- $n^2$, the number of small squares in a square of side $n$.
- $\frac{p}{4}$, the share of each of 4 friends who split $p$ euros.
- $7$, an expression with no letter. Its value is always 7.
:::

Two rows of signs are not expressions. The row $3 + \times n$ has no meaning, because the sign $+$ has nothing on its right. The row $3n + 2 = 17$ is a sentence that says two expressions are equal: it is true for one number $n$ and false for all others. Such a sentence is an equation, and Chapter 5 is about equations. An expression is not true or false; it is a recipe for a number.

## Words into letters

To write an expression from a rule, choose a letter for the number that changes, say what it stands for, and then write each step of the rule.

::: example ex:let-words (From a rule to an expression)
A cinema ticket costs 9 euros and a drink costs 3 euros. A group of $g$ friends each buy a ticket and a drink. Write the total cost.

Step 1. The letter: $g$ is the number of friends.

Step 2. One friend pays $9 + 3 = 12$ euros.

Step 3. The group pays $12$ euros $g$ times, which is $12g$ euros.

If you add the tickets and the drinks apart, you get $9g + 3g$ euros. That is the same number for every $g$, and Chapter 3 shows how to see this at once.
:::

::: pitfall pit:let-three-forms (Three expressions that look alike)
The expressions $2n$, $n + 2$ and $n^2$ are different. For $n = 5$ they are $10$, $7$ and $25$. Read each one aloud: "two times $n$", "$n$ plus two", "$n$ times $n$". Do not write $n2$ for $2n$: the number goes first.
:::

::: check chk:let-writing
1. Write in the short form: $5 \times x$, $y \times 4$, $1 \times t$, $m \times m$.
2. A pencil costs $p$ cents. Write the cost of 6 pencils and a ruler that costs 80 cents.
3. Is $4 + 5 = 9$ an expression?
4. For $n = 3$, compute $2n$, $n + 2$ and $n^2$.
:::
