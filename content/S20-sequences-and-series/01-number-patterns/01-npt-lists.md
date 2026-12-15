---
title: "Lists in order"
---

In S8 you continued patterns of numbers, such as 5, 8, 11, 14. You found the next number with a [[step-rule]], and a far number with a [[general-rule]]. In this book we study such lists for their own sake. We give them a name, a notation and an exact meaning.

## Sequences and terms

The square numbers 1, 4, 9, 16, 25 come in a fixed order. The first one is 1, the second one is 4, and the fifth one is 25. A list of numbers in a fixed order, with a first number, a second number, and so on, is a **sequence**. The numbers in the list are the **terms of a sequence**.

::: definition def:npt-sequence (Sequence)
A sequence is a list of numbers in a fixed order: a first term, a second term, a third term, and so on. We write $a_1$ for the first term, $a_2$ for the second term, and $a_n$ for the term at the position $n$. The number $n$ is the index of the term. We write the whole sequence as $(a_n)$, or as $a_1, a_2, a_3, \dots$.
:::

Read $a_n$ as "a sub n". Other sequences use other letters, as $b_n$ or $c_n$. The index tells the position, and the term is the number at that position. For the squares, $a_5 = 25$: the index is 5 and the term is 25.

A sequence can stop, or it can go on for ever. The sequence 2, 4, 6, 8, 10 has five terms and stops. It is a finite sequence. The sequence 2, 4, 6, 8, ... of all even numbers has no last term. It is an infinite sequence. The three dots mean "and so on in the same way", and the reader must know the way. For an infinite sequence we need a rule that gives every term.

The order of the terms is a part of the sequence. The sequences 1, 2, 3 and 3, 2, 1 have the same numbers, but they are different sequences, because their first terms are different. A number can also come back. The sequence 1, 0, 1, 0, 1, 0, ... has infinitely many terms, but only two different numbers.

::: example ex:npt-kinds (Sequences of many kinds)
1. The odd numbers 1, 3, 5, 7, 9, ... are an infinite sequence with $a_1 = 1$ and $a_4 = 7$.
2. The decimal digits of $\frac17 = 0.142857142857\ldots$ make the sequence 1, 4, 2, 8, 5, 7, 1, 4, 2, ... Here $a_7 = a_1 = 1$, and the six digits come back again and again.
3. Sara writes the highest temperature of each day of one week: 21, 23, 22, 19, 18, 20, 24. This is a finite sequence of 7 terms. It has no rule, but it is still a sequence.
4. The prime numbers 2, 3, 5, 7, 11, 13, ... make an infinite sequence. Nobody knows a simple formula for its terms, but each term is fixed: $a_6 = 13$, and $a_{100} = 541$.
:::

## Sequences from patterns

Many sequences come from a [[growing-pattern]]. Each figure of the pattern gives one term: the number of dots, tiles or sticks in it. @fig:npt-triangles shows the [[triangle-number|triangle numbers]] of S8. Pattern $n$ has $n$ rows, with 1, 2, ..., $n$ dots, and the counts make the sequence 1, 3, 6, 10, 15, ...

::: figure fig:npt-triangles {fig=s20-npt-triangles width=0.8}
The triangle numbers. Each pattern has one more row than the pattern before it, and the new row is one dot longer than the old bottom row. The counts are 1, 3, 6, 10 and 15.
:::

The picture gives a step rule at once. Pattern $n + 1$ is pattern $n$ with a new row of $n + 1$ dots, so $a_{n+1} = a_n + (n + 1)$. With this rule, $a_6 = 15 + 6 = 21$ and $a_7 = 21 + 7 = 28$. Chapter 3 finds a formula for $a_n$ that needs no earlier terms (@prop:gau-first-n).

## A sequence is a function

@fig:npt-arrows draws the squares as arrows from the positions to the terms. Each position $n = 1, 2, 3, \dots$ gets exactly one term $a_n$. This is the condition of a [[function-machine|function]] in S17 (@def:dom-function): one output for each input.

::: figure fig:npt-arrows {fig=s20-npt-arrows width=0.8}
The sequence of the squares as a function. Each position $n$ in the top row sends an arrow to its term $a_n = n^2$ in the bottom row.
:::

So an infinite sequence is a function whose domain is the set of the whole numbers $1, 2, 3, \dots$. The term $a_n$ is the value of this function at $n$. We write $a_n$ and not $a(n)$, but the meaning is the same. A finite sequence of $k$ terms is a function with the domain $1, 2, \dots, k$.

Some sequences are easier to write with an index that starts at 0. The powers of 2 are $1, 2, 4, 8, \dots$, and with $a_0 = 1$ we get $a_n = 2^n$. With $a_1 = 1$ we get $a_n = 2^{n-1}$. Both are correct. Always say where the index starts.

::: pitfall pit:npt-index (The index and the term)
Tom reads "$a_3 = 10$" as "the term 3 is at the position 10". This is the wrong way round. The small number is the position, and the number after the sign $=$ is the term: the third term is 10. In the same way, $a_{n+1}$ is the term after $a_n$, and $a_{2n}$ is the term at the position $2n$.
:::

::: check chk:npt-lists
1. Write the first five terms of the sequence of the multiples of 7. What is $a_4$?
2. In the sequence of the prime numbers, for which $n$ is $a_n = 11$?
3. Are 1, 2, 3, 4 and 4, 3, 2, 1 the same sequence? Give the reason.
4. The powers of 3 are $1, 3, 9, 27, \dots$. Write a formula for the term at the position $n$, first with the index from 0, then with the index from 1.
:::
