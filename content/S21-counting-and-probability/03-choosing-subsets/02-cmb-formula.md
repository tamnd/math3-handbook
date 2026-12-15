---
title: "The number of combinations"
---

When the order does not matter, we choose a subset.

::: definition def:cmb-combination (Combination and binomial coefficient)
Let $S$ be a set of $n$ objects, and let $0 \le k \le n$. A combination of $k$ objects from $S$ is a subset of $S$ with $k$ elements. The number of these subsets is written $\binom{n}{k}$, read "$n$ choose $k$".
:::

A subset of $k$ elements of $S$ is a **combination** of $k$ objects from $S$. The number $\binom{n}{k}$ is a **binomial coefficient**. The name comes from Chapter 5, where these numbers are the coefficients of the powers of the binomial $a + b$ (@thm:bnt-binomial).

For example, the combinations of 2 objects from $\{A, B, C, D\}$ are
$$ \{A, B\}, \ \{A, C\}, \ \{A, D\}, \ \{B, C\}, \ \{B, D\}, \ \{C, D\}, $$
so $\binom{4}{2} = 6$. Some values are clear at once. There is one subset with no element, the empty set, so $\binom{n}{0} = 1$. There is one subset with all $n$ elements, so $\binom{n}{n} = 1$. There are $n$ subsets with one element, so $\binom{n}{1} = n$.

## The formula

::: theorem thm:cmb-formula (Number of combinations)
Let $0 \le k \le n$. Then
$$ \binom{n}{k} = \frac{n (n - 1) \cdots (n - k + 1)}{k!} = \frac{n!}{k! \, (n - k)!}. $$
:::

::: proof
Count the permutations of $k$ objects from $n$ objects in two ways. By @thm:pmn-some there are $\frac{n!}{(n - k)!}$ of them.

We can also make each permutation in two steps. First choose the set of its $k$ objects: there are $\binom{n}{k}$ ways. Then put the $k$ objects of this set in order: there are $k!$ ways, by @thm:pmn-orders. Each permutation comes from exactly one set and one order. By @thm:mpr-product there are $\binom{n}{k} \cdot k!$ permutations. So
$$ \binom{n}{k} \cdot k! = \frac{n!}{(n - k)!}. $$
Divide by $k!$. The first form of the theorem comes from the first form of @thm:pmn-some in the same way.
:::

For the first club of the chapter, $\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120$. To compute $\binom{n}{k}$ by hand, use the first form: write $k$ factors down from $n$ above the line and $k!$ below it, and cancel.

::: example ex:cmb-hands (Hands of cards)
A pack has 52 cards. A hand of 5 cards is a set of 5 cards, because the order in which you get the cards does not matter. So there are
$$ \binom{52}{5} = \frac{52 \cdot 51 \cdot 50 \cdot 49 \cdot 48}{5 \cdot 4 \cdot 3 \cdot 2 \cdot 1} = 2\,598\,960 $$
hands.
:::

::: example ex:cmb-lottery (A lottery)
In a lottery, a player marks 6 of the numbers from 1 to 45. The order of the marks does not matter. So there are $\binom{45}{6} = 8\,145\,060$ tickets with different marks. Only one of them has the 6 numbers that are drawn.
:::

## A second proof by a match

There is a second way to see the formula. Number the $n$ objects from 1 to $n$. For a subset, write a string of $n$ letters: the letter $j$ is Y if the object $j$ is in the subset, and N if it is not. This is the match of @sec:mpr-words. A subset of $k$ elements gives a string with $k$ letters Y and $n - k$ letters N, and each such string comes from exactly one subset.

For example, with 10 people, the committee of the people 2, 5 and 9 gives the string NYNNYNNNYN. So the committees of 3 people from 10 match the strings of three Y and seven N. By @thm:pmn-repeats there are $\frac{10!}{3! \, 7!} = 120$ such strings. In general this gives $\binom{n}{k} = \frac{n!}{k! \, (n - k)!}$ again.

The match also works the other way. A string of $n$ letters with $k$ letters Y is fixed when we know the $k$ places of the letters Y. There are $\binom{n}{k}$ ways to choose these places.

::: pitfall pit:cmb-no-cancel (Do not compute the large factorials)
To compute $\binom{52}{5}$, Sam types $52!$ into a calculator, and the calculator shows an error. The number $52!$ has 68 digits. The factorials $47!$ and $52!$ have the large factor $47!$ in common. Cancel it first, and use the first form of @thm:cmb-formula.
:::

::: check chk:cmb-formula
1. List the combinations of 3 objects from $\{A, B, C, D\}$. How many are there?
2. Compute $\binom{8}{3}$ and $\binom{12}{2}$.
3. In how many ways can a teacher choose 4 of the 20 students of a class for a trip?
4. Which subset of $\{1, 2, \dots, 6\}$ matches the string YNNYYN? Which string matches $\{2, 3\}$?
:::
