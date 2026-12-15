---
title: The integers and division
---

Share 23 sweets among 5 children, the same number for each child. Each child gets 4 sweets, and 3 sweets are left over. You learned this in school as "23 divided by 5 is 4, remainder 3", and you wrote it as $23 = 4 \cdot 5 + 3$. The remainder 3 is less than 5, because with 5 sweets left over each child could get one more. This small fact, division with a remainder, is the tool of this chapter. With it we find the largest number that divides two given numbers, we solve equations such as $3x + 5y = 1$ in integers, and we write numbers in base 2 or in any other base. @fig:division-line shows division with a remainder on the number line.

::: figure fig:division-line {fig=f1-division-line width=0.85}
Division by 5 with remainder. The arcs are steps of 5 from 0 to the largest multiple of 5 that is at most $a$. The thick piece from that multiple to $a$ is the remainder $r$, with $0 \leq r < 5$. (a) $a = 23$. (b) $a = -7$: the remainder is 3, not $-2$.
:::

You used division with a remainder in Chapter 3 and in Chapter 6 as a fact from school. Here we prove it. A proof needs a starting point, so the chapter starts with a list of the rules of the integers that the book takes as given. From these rules and the well-ordering principle of Chapter 7 we prove everything else: the division algorithm, Euclid's algorithm for the greatest common divisor, Bézout's identity, and the representation of numbers in a base. Two algorithms of this chapter are more than two thousand years old, and both are still in use in each computer that checks a secure web page.

## Goals

After this chapter you can:

- state the rules of arithmetic and order of the integers, and prove simple consequences from them;
- prove facts about divisibility from the definition;
- state and prove the division algorithm, with a remainder that is never negative;
- compute the greatest common divisor of two integers with Euclid's algorithm, and explain why the algorithm stops and gives the right answer;
- find integers $x$ and $y$ with $ax + by = \gcd(a, b)$ with the extended algorithm, and decide when $ax + by = c$ has integer solutions;
- compute least common multiples, and use $\gcd(a, b) \operatorname{lcm}(a, b) = ab$;
- write a natural number in any base $b \geq 2$, and prove that its digits are unique.

## Prerequisites

You need the logic and the proof methods of Chapters 1 to 3, and the meaning of "$a$ divides $b$" that Chapter 3 used. From Chapter 6 you need partial orders and their Hasse diagrams (@def:hasse-diagram), for one figure and some exercises. From Chapter 7 you need proofs by induction (@thm:induction), strong induction (@thm:strong-induction), the well-ordering principle (@thm:well-ordering) and the Fibonacci numbers (@def:fibonacci).
