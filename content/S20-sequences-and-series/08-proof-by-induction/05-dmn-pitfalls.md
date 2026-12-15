---
title: "Broken chains and stronger steps"
---

A proof by induction needs both parts. This section shows what goes wrong when one part is missing or false. Then it gives a stronger form of the step, with two examples: prime factors and the Fibonacci numbers.

## A step without a base

Let $P(n)$ be "$n^2 + n$ is odd". The step works. If $n^2 + n$ is odd, then
$$ (n + 1)^2 + (n + 1) = (n^2 + n) + 2(n + 1) $$
is an odd number plus an even number, so it is odd. But $P(1)$ says "2 is odd", which is false. In fact $n^2 + n = n(n + 1)$ is always even, because one of two neighbour numbers is even. This is panel (b) of @fig:dmn-dominoes: the row is ready, but no domino falls.

The opposite fault is a base without a step. Euler's $n^2 + n + 41$ from @sec:dmn-patterns has 40 true cases and no step, and the fall stops at $n = 40$.

## All horses have the same colour

Here is a famous false proof, with the groups of horses in @fig:dmn-horses. Find the mistake before you read on.

"Claim: in every group of $n \ge 1$ horses, all horses have the same colour. Base case: a group of one horse has one colour. Induction step: assume the claim for groups of $n$ horses, and take a group of $n + 1$ horses. Remove the last horse: the first $n$ horses have one colour, by the induction hypothesis. Remove the first horse: the last $n$ horses have one colour too. The horses in the middle belong to both groups, so both colours are the same, and all $n + 1$ horses have one colour."

::: figure fig:dmn-horses {fig=s20-dmn-horses width=1}
(a) For $n + 1 = 5$ horses, the first four and the last four share the three middle horses, so the two colours agree. (b) For $n + 1 = 2$ horses, the first group and the last group have no horse in common, and the argument breaks.
:::

::: pitfall pit:dmn-horses (The step must work for every n)
The step uses a horse that is in both groups. @fig:dmn-horses (b) shows that for $n = 1$ there is no such horse: the groups are the first horse and the second horse. So $P(1)$ does not imply $P(2)$, and the chain breaks at the first arrow. An induction step must work for every $n$ from the start value on, also for the smallest $n$.
:::

## A stronger step

Sometimes $P(n + 1)$ does not follow from $P(n)$, but it follows from earlier statements. For example, $360 = 8 \cdot 45$. To split 360 into primes, we split 8 and 45, and these are far from 359.

::: theorem thm:dmn-strong (Induction with all earlier cases)
Let $P(n)$ be a statement for each whole number $n \ge m$. Suppose that $P(m)$ is true, and that for every $n \ge m$, if $P(m), P(m + 1), \dots, P(n)$ are all true, then $P(n + 1)$ is true. Then $P(n)$ is true for every $n \ge m$.
:::

::: proof
Let $Q(n)$ be the statement "$P(m), P(m + 1), \dots, P(n)$ are all true". Then $Q(m)$ is $P(m)$, which is true. If $Q(n)$ is true, then $P(n + 1)$ is true by the assumption, so $Q(n + 1)$ is true. By @thm:dmn-from-m, $Q(n)$ is true for every $n \ge m$, and so is $P(n)$.
:::

This form is called strong induction. It is not stronger in what it proves, but its hypothesis gives more to use.

::: proposition prop:dmn-primes (Every number is a product of primes)
Every whole number $n \ge 2$ is a [[prime-number|prime]] or a product of primes.
:::

::: proof
We use @thm:dmn-strong with $m = 2$. Base case: 2 is a prime. Step: assume that every number from 2 to $n$ is a prime or a product of primes, and look at $n + 1$. If $n + 1$ is prime, we are done. If not, then $n + 1 = ab$ with whole numbers $a$ and $b$ from 2 to $n$. By the hypothesis, $a$ and $b$ are primes or products of primes, so $ab$ is a product of primes.
:::

@fig:dmn-primes shows the proof as a tree. Each number that is not prime splits into two smaller factors, and the leaves are primes. This proves that a [[factorization-into-primes|prime factorization]] exists. That it is unique is a harder theorem, which F1 Proofs proves.

::: figure fig:dmn-primes {fig=s20-dmn-primes width=0.55}
A factor tree for $360$. The number splits into $8 \cdot 45$, then $8 = 2 \cdot 4$, $4 = 2 \cdot 2$ and $45 = 5 \cdot 9$, $9 = 3 \cdot 3$. The leaves give $360 = 2 \cdot 2 \cdot 2 \cdot 3 \cdot 3 \cdot 5$.
:::

## Two base cases: the Fibonacci numbers

The [[fibonacci-sequence]] of Chapter 7 has the [[recursive-rule]] $F_1 = 1$, $F_2 = 1$ and $F_{n + 2} = F_{n + 1} + F_n$ (@def:rcs-fibonacci). Each term depends on the two terms before it. So a proof about $F_n$ often needs two base cases, $n = 1$ and $n = 2$, and a step that uses $P(n)$ and $P(n + 1)$ to prove $P(n + 2)$. This is a special case of @thm:dmn-strong.

Chapter 7 has already used induction without the name. The proof of @prop:rcs-same-start is a proof by induction: the base case is $a_1 = b_1$, and the step is "if $a_n = b_n$, then $a_{n + 1} = b_{n + 1}$". @sec:dmn-sums read the tower puzzle in this way. The proof of the formula of Binet in @thm:rcs-binet is an induction with two base cases. Its base cases are $G_1 = F_1$ and $G_2 = F_2$, and its step is $G_{n + 2} = G_{n + 1} + G_n = F_{n + 1} + F_n = F_{n + 2}$.

Chapter 7 checked the identity of Cassini in a table and left the proof to this chapter (@thm:rcs-cassini). With $F_0 = 0$, here is the proof.

::: theorem thm:dmn-cassini (The identity of Cassini)
For every whole number $n \ge 1$, $F_{n + 1} F_{n - 1} - F_n^2 = (-1)^n$.
:::

::: proof
Base case. For $n = 1$, $F_2 F_0 - F_1^2 = 1 \cdot 0 - 1 = -1$.

Induction step. Assume $F_{n + 1} F_{n - 1} - F_n^2 = (-1)^n$ for some $n \ge 1$. We must show $F_{n + 2} F_n - F_{n + 1}^2 = (-1)^{n + 1}$. Replace $F_{n + 2}$ with $F_{n + 1} + F_n$:
$$ F_{n + 2} F_n - F_{n + 1}^2 = F_{n + 1} F_n + F_n^2 - F_{n + 1}^2 = F_n^2 - F_{n + 1}(F_{n + 1} - F_n). $$
By the rule, $F_{n + 1} - F_n = F_{n - 1}$. So the left side is $F_n^2 - F_{n + 1} F_{n - 1} = -(-1)^n = (-1)^{n + 1}$, by the induction hypothesis.

By induction, the identity is true for every $n \ge 1$.
:::

The step turns the statement for $n$ into the statement for $n + 1$ with the opposite sign. That is why the sign changes in the table of Chapter 7.

::: check chk:dmn-pitfalls
1. Let $P(n)$ be "$n = n + 1$". Show that $P(n)$ implies $P(n + 1)$. Why is $P(n)$ false?
2. In the proof about horses, for which $n$ does the step work?
3. Draw a factor tree for 84.
4. Check the identity of Cassini for $n = 9$ with $F_8 = 21$, $F_9 = 34$ and $F_{10} = 55$.
:::
