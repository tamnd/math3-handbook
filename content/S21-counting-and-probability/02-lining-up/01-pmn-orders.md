---
title: "Orders of all the objects"
---

Four runners, $A$, $B$, $C$ and $D$, run a race, and no two of them finish at the same time. In how many orders can they finish?

## A list in dictionary order

We list the orders in dictionary order. The orders that start with $A$ are
$$ ABCD, \ ABDC, \ ACBD, \ ACDB, \ ADBC, \ ADCB. $$
After $A$, three runners are left, and they can follow in $3 \cdot 2 \cdot 1 = 6$ orders. In the same way, 6 orders start with $B$, 6 with $C$ and 6 with $D$. So there are $4 \cdot 6 = 24$ orders.

::: definition def:pmn-arrangement (Arrangement)
Let $S$ be a finite set of $n$ objects. An **arrangement** of $S$ is a list of all the $n$ objects of $S$ in some order, with each object exactly once.
:::

The 24 orders of the race are the arrangements of $\{A, B, C, D\}$. The orders of the guests at the start of the chapter are the arrangements of the set of guests.

## The number of arrangements

::: theorem thm:pmn-orders (Number of arrangements)
Let $n \ge 1$. A set of $n$ objects has exactly $n \cdot (n - 1) \cdot (n - 2) \cdots 2 \cdot 1$ arrangements.
:::

::: proof
Fill the $n$ places of the list from the left. The first place can take any of the $n$ objects. For each way to fill the first $j - 1$ places, the place $j$ can take any object that is not used yet. There are $n - (j - 1)$ such objects, whatever the earlier choices were. By @cor:mpr-steps the number of lists is $n \cdot (n - 1) \cdots (n - (n - 1))$, and the last factor is 1.
:::

The proof shows the pattern of the whole chapter. The options at each place change with the earlier places, but their number does not. This is the condition of the multiplication principle.

::: example ex:pmn-books (Books on a shelf)
In how many orders can you put 5 different books on a shelf?

The books are the objects, and an order on the shelf is an arrangement. By @thm:pmn-orders there are $5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 120$ orders.
:::

::: example ex:pmn-math (The letters of MATH)
How many arrangements has the set of letters of the word MATH? How many of them start with the vowel A?

The four letters are different, so there are $4 \cdot 3 \cdot 2 \cdot 1 = 24$ arrangements. If A is first, the other three letters fill the other three places in any order. So $3 \cdot 2 \cdot 1 = 6$ arrangements start with A. This is $\frac{1}{4}$ of the 24 arrangements, because each of the 4 letters starts the same number of arrangements.
:::

## Arrangements and strings

An arrangement of a set $S$ of $n$ objects is a string of length $n$ from $S$, as in @sec:mpr-words, but a special one. A string allows repeats, and an arrangement uses each object exactly once. With $S = \{A, B, C\}$ there are $3^3 = 27$ strings of length 3, and only 6 of them are arrangements. The other 21 strings, such as $AAB$ or $CCC$, repeat a letter.

::: pitfall pit:pmn-repeats-allowed (Repeats are not allowed)
Lan counts the orders of three guests on three chairs as $3 \cdot 3 \cdot 3 = 27$, with 3 options for each chair. But a guest who sits on the first chair cannot also sit on the second chair. After each chair, the number of options goes down by one. Ask "how many options are left?" at each step.
:::

::: check chk:pmn-orders
1. List the arrangements of $\{1, 2, 3\}$ in dictionary order.
2. In how many orders can 6 runners finish a race with no ties?
3. How many arrangements of the letters of PLANET end with T?
4. How many strings of length 4 from $\{a, b, c, d\}$ are not arrangements of this set?
:::
