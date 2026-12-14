---
title: Think of a number
---

Try the trick of @fig:let-opening with some numbers of your own. Start with 7: double it to get 14, add 6 to get 20, halve it to get 10, and take away 7 to get 3. Start with 100: you get 200, then 206, then 103, then 3. @fig:let-trick-table shows six starting numbers, and each one ends at 3.

::: figure fig:let-trick-table {fig=s11-let-trick-table width=0.85}
The trick for six starting numbers. The rows differ, but the last row is 3 in each column.
:::

The table makes us believe that the answer is always 3. But it does not prove it. There are more numbers than any table can hold, and a table cannot tell us what happens for a number that is not in it. We need a way to talk about every number at once.

## A name for any number

The way is to give the secret number a name. In @fig:let-opening the name is the letter $n$. The letter is like a closed box with a number inside: we do not see the number, but we can still say what happens to it.

::: definition def:let-variable (Variable) {lean="none: a word for a use of letters in school algebra, not a statement"}
A **variable** is a letter that stands for a number. The number can be one that we do not know yet, or any number from a set that we choose.
:::

The same letter can hold different numbers at different times, as the box in @fig:let-box does. In the trick, $n$ is the secret number of your friend. Tomorrow another friend has another secret number, and $n$ stands for that one.

::: figure fig:let-box {fig=s11-let-box width=0.6}
The variable $n$ is the name of a box. The box can hold 2 today, 5 tomorrow and 13 the day after. The name stays the same.
:::

::: example ex:let-variables (Letters in rules)
Here are some rules with letters.

- A box holds 6 eggs. Then $b$ boxes hold $6 \times b$ eggs. The letter $b$ is the number of boxes.
- A taxi costs 3 euros to start and 2 euros for each kilometre. A ride of $k$ kilometres costs $3 + 2 \times k$ euros. The letter $k$ is the number of kilometres.
- Your age now is $a$ years. In 5 years your age is $a + 5$ years.
:::

Not every letter in mathematics is a variable. In "the rope is $5$ m long" the letter m is short for "metre". It is the name of a unit, and it does not stand for a number. In "$a$ is a side of the triangle" the letter names a side, and the length of the side is a number that we can call $a$ too. When you meet a letter, ask: which number does it stand for?

## Why the trick works

Now we can prove that the trick always gives 3. We follow the box in @fig:let-opening and we never look inside it.

::: proposition prop:let-trick (The trick gives 3)
Think of a number, double it, add 6, halve the result, and take away the number you thought of. The answer is 3 for every starting number.
:::

::: proof
Call the starting number $n$. Doubling gives two boxes, $2n$. Adding 6 gives two boxes and six units, $2n + 6$. Halving cuts the two boxes into one box and the six units into three units, so we have $n + 3$. Taking away the box that holds the starting number leaves the three units. At no step did we use which number is in the box, so the answer is 3 for every number.
:::

::: lean prop:let-trick
:::

The proof does what the table could not do. The table checks six numbers. The proof uses a letter for any number, so it checks all numbers at once.

::: pitfall pit:let-fruit (A letter is a number, not a thing)
Some learners read $3a + 2b$ as "3 apples and 2 bananas". That reading goes wrong fast. In the rule "a pen costs $a$ cents and a book costs $b$ cents", the letter $a$ is the price of a pen in cents, which is a number. Then $3a + 2b$ is the price of 3 pens and 2 books. Always say "$a$ is the number of ..." or "$a$ is the price of ...".
:::

::: check chk:let-variable
1. Do the trick with the starting number 12. Do you get 3?
2. A bus ticket costs 2 euros. Write the cost of $t$ tickets.
3. In "the box weighs $4$ kg", is the letter kg a variable?
4. Change the trick so that the answer is always 5. Which step do you change?
:::
