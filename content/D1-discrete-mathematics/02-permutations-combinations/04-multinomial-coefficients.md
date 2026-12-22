---
title: Multinomial coefficients
---

The word MATHS has 120 anagrams, one for each permutation of its 5 different letters. The word BOOK has fewer than $4! = 24$, since swapping the two letters O gives the same word. This section counts words with repeated letters, and the count leads to the multinomial coefficients.

## Anagrams

Mark the two letters O as O$_1$ and O$_2$. The 4 letters B, O$_1$, O$_2$, K are then different, so they have $4! = 24$ arrangements. Erase the marks: each anagram of BOOK comes from exactly 2 arrangements, one with O$_1$ before O$_2$ and one with O$_2$ first, as in @fig:anagrams. So BOOK has $24 / 2 = 12$ anagrams. The same idea works with any number of repeated letters.

::: figure fig:anagrams {fig=d1-anagrams width=0.9}
The $4! = 24$ arrangements of B, O$_1$, O$_2$, K, with the two letters O marked apart, fall into 12 pairs. Each pair differs only by the swap of O$_1$ and O$_2$, and gives one of the 12 anagrams of BOOK.
:::

::: definition def:multinomial-coefficient (Multinomial coefficient)
Let $k_1, \dots, k_m \ge 0$ be integers with sum $n$. The **multinomial coefficient** is
$$ \binom{n}{k_1, k_2, \dots, k_m} = \frac{n!}{k_1! \, k_2! \cdots k_m!} . $$
:::

::: lean def:multinomial-coefficient
:::

For $m = 2$ the multinomial coefficient $\binom{n}{k, n - k}$ is the binomial coefficient $\binom{n}{k}$. The definition does not show that the quotient is an integer. The next theorem shows it, since a count is always an integer.

::: theorem thm:multinomial-count (Counting words with given letter counts)
Let $k_1, \dots, k_m \ge 0$ with sum $n$. The number of words of length $n$ over the letters $a_1, \dots, a_m$ in which $a_i$ appears exactly $k_i$ times is $\binom{n}{k_1, \dots, k_m}$. The same number counts the ways to place $n$ different objects into $m$ labelled boxes so that box $i$ holds $k_i$ objects.
:::

::: proof
We use the product rule. A word is determined by the set of the $k_1$ places that hold $a_1$, then the set of the $k_2$ places that hold $a_2$ among the $n - k_1$ places that remain, and so on. Step $i$ chooses $k_i$ places among the $n - k_1 - \cdots - k_{i-1}$ free places, and the number of options does not depend on the earlier steps. So the count is
$$ \binom{n}{k_1} \binom{n - k_1}{k_2} \binom{n - k_1 - k_2}{k_3} \cdots \binom{k_m}{k_m} . $$
Write each factor as $\frac{(n - k_1 - \cdots - k_{i-1})!}{k_i! \, (n - k_1 - \cdots - k_i)!}$. The denominator of factor $i$ cancels the numerator of factor $i + 1$, and the last denominator has $0! = 1$. What remains is $n! / (k_1! \cdots k_m!)$. For the boxes, number the objects $1, \dots, n$ and write the word whose letter $j$ is $a_i$ when object $j$ goes into box $i$. This is a bijection between placements and words.
:::

::: lean thm:multinomial-count
:::

The marking argument for BOOK gives a second proof, by double counting. Mark the copies of each letter apart, so that all $n$ letters are different. Each word with $k_i$ copies of $a_i$ comes from $k_1! \cdots k_m!$ marked arrangements, one for each way to order the marks of each letter, by the product rule. The $n!$ marked arrangements fall into classes of this common size, so there are $n! / (k_1! \cdots k_m!)$ words.

::: example ex:sel-mississippi (MISSISSIPPI)
The word MISSISSIPPI has 11 letters: one M, four I, four S and two P. It has
$$ \binom{11}{1, 4, 4, 2} = \frac{11!}{1! \, 4! \, 4! \, 2!} = \frac{39\,916\,800}{1152} = 34\,650 $$
anagrams. In the product form, place the M in 11 ways and the four I among the other 10 places in $\binom{10}{4} = 210$ ways. Then place the four S in $\binom{6}{4} = 15$ ways, and the two P go into the last 2 places. Indeed $11 \cdot 210 \cdot 15 = 34\,650$.
:::

::: example ex:sel-teams (Teams with names)
Twelve students split into a team of 5 for the play, a team of 4 for the music and a team of 3 for the stage. There are $\binom{12}{5, 4, 3} = \frac{12!}{5! \, 4! \, 3!} = 27\,720$ splits. If instead the 12 students form three teams of 4 with no names, each split into unnamed teams comes from $3! = 6$ splits into named teams, so there are $\binom{12}{4, 4, 4} / 6 = 34\,650 / 6 = 5775$ splits.
:::

The last example divides by $3!$, and here division is correct. The three teams of a split are different sets, since they have no member in common and none is empty. So the $3!$ ways to give the names play, music and stage to them give $3!$ different named splits.

## The multinomial theorem

::: theorem thm:sel-multinomial-theorem (The multinomial theorem)
For numbers $x_1, \dots, x_m$ and an integer $n \ge 0$,
$$ (x_1 + x_2 + \cdots + x_m)^n = \sum \binom{n}{k_1, \dots, k_m} x_1^{k_1} x_2^{k_2} \cdots x_m^{k_m} , $$
where the sum is over all lists $(k_1, \dots, k_m)$ of nonnegative integers with sum $n$.
:::

::: proof
Expand the product of the $n$ factors $(x_1 + \cdots + x_m)$ without collecting terms. Each term of the expansion picks one variable from each factor. So the terms correspond to the words of length $n$ over $\{x_1, \dots, x_m\}$, and the word $w$ gives the term that is the product of its letters. That term is $x_1^{k_1} \cdots x_m^{k_m}$, where $k_i$ is the number of times $x_i$ appears in $w$. By @thm:multinomial-count, exactly $\binom{n}{k_1, \dots, k_m}$ words give this term.
:::

::: lean thm:sel-multinomial-theorem
:::

For example, the coefficient of $a^2 b c$ in $(a + b + c)^4$ is $\binom{4}{2, 1, 1} = 12$, the number of anagrams of AABC. The sum of all coefficients is the value at $x_1 = \cdots = x_m = 1$, which is $m^n$: each word of length $n$ over $m$ letters has some list of letter counts. The case $m = 2$ is the binomial theorem, which Chapter 3 studies.

::: pitfall pit:sel-divide-equal-classes (Divide only by equal class sizes)
The rule "divide by the number of orders" is safe only when each outcome comes from the same number of arrangements. For the anagrams of BOOK, each word comes from exactly 2 marked arrangements. For three plain dice in Section 3, the results come from 1, 3 or 6 coloured throws, and division by 6 gives a wrong answer. Check the class sizes before you divide.
:::

::: check chk:sel-multinomial
1. How many anagrams does the word LEVEL have?
2. What is the coefficient of $x^2 y^3 z$ in $(x + y + z)^6$?
3. In how many ways can 9 different books go to 3 students so that each gets 3?
:::
