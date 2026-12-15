---
title: The natural numbers and induction
---

Add the first few odd numbers and look at the totals:
$$ 1 = 1, \quad 1 + 3 = 4, \quad 1 + 3 + 5 = 9, \quad 1 + 3 + 5 + 7 = 16, \quad 1 + 3 + 5 + 7 + 9 = 25 . $$
The totals are the squares $1, 4, 9, 16, 25$. It seems that the sum of the first $n$ odd numbers is $n^2$ for every $n$. Five cases do not prove this, and a thousand cases would not prove it either. Patterns can stop. The numbers $n^2 + n + 41$ for $n = 0, 1, 2, \dots$ are $41, 43, 47, 53, 61, 71, \dots$, and each of them is prime up to $n = 39$. But for $n = 40$ the value is $1600 + 40 + 41 = 1681 = 41^2$, which is not prime, as @ex:pf-euler-fails showed. To prove a statement for all natural numbers, we need a method that covers all of them at once. This section gives the method, after we fix what the natural numbers are.

## The natural numbers

You know the natural numbers from counting: start at 0 and add 1 again and again. The facts below are the ones that the proofs of this book use. Chapter 11 starts from them and builds the arithmetic of $\mathbb{N}$.

::: definition def:natural-numbers (The natural numbers)
The **natural numbers** are the numbers $0, 1, 2, 3, \dots$, and $\mathbb{N}$ is the set of them. For each $n \in \mathbb{N}$ the number $n + 1$ is the **successor** of $n$. We use these properties.

1. $0 \in \mathbb{N}$, and if $n \in \mathbb{N}$, then $n + 1 \in \mathbb{N}$.
2. $0$ is not the successor of a natural number: $n + 1 \neq 0$ for each $n \in \mathbb{N}$.
3. Different numbers have different successors: if $n + 1 = m + 1$, then $n = m$.
4. If a set $S \subseteq \mathbb{N}$ contains 0 and contains $n + 1$ whenever it contains $n$, then $S = \mathbb{N}$.
:::

In this book, and in every volume of the series, the natural numbers start at 0. Many books start them at 1. Lean and its library Mathlib start them at 0, as we do. When a statement needs the positive numbers, we write $n \geq 1$.

Property 4 says that $\mathbb{N}$ has no extra elements. Start at 0 and take successors: you get 0, then 1, then 2, and so on, and each natural number turns up at some step. A set that contains 0 and is closed under the step "add 1" must contain each number that turns up, and that is all of $\mathbb{N}$. Here is a set where property 4 fails. Let $T$ be the set of the numbers $0, 1, 2, \dots$ together with the halves $\tfrac12, \tfrac32, \tfrac52, \dots$, with the successor $x + 1$ as before. Then $T$ has properties 1 to 3, with $T$ in place of $\mathbb{N}$. But its subset $\{0, 1, 2, \dots\}$ contains 0 and is closed under adding 1, and it is not all of $T$. The halves are extra elements that no chain of steps from 0 reaches, and property 4 is the rule that excludes them.

We also use the arithmetic and the order of $\mathbb{N}$ that you know from school: addition and multiplication with their rules, and $m \leq n$ when $n = m + k$ for some $k \in \mathbb{N}$.

## The principle of induction

Property 4 speaks about sets. Most of the time we want to prove a statement $P(n)$ for each $n$, such as "$1 + 3 + \dots + (2n - 1) = n^2$". The step from sets to statements is short: take the set of the numbers for which the statement holds.

::: theorem thm:induction (The principle of induction)
Let $P(n)$ be a statement about a natural number $n$. Suppose that

1. $P(0)$ is true, and
2. for each $k \in \mathbb{N}$, if $P(k)$ is true, then $P(k + 1)$ is true.

Then $P(n)$ is true for each $n \in \mathbb{N}$.
:::

::: proof
Let $S = \{n \in \mathbb{N} \mid P(n) \text{ is true}\}$. By the first hypothesis, $0 \in S$. Let $k \in S$. Then $P(k)$ is true, so $P(k + 1)$ is true by the second hypothesis, and $k + 1 \in S$. So $S$ contains 0 and contains $k + 1$ whenever it contains $k$. By property 4 of @def:natural-numbers, $S = \mathbb{N}$. So $P(n)$ is true for each $n \in \mathbb{N}$.
:::

::: lean thm:induction
:::

A proof that uses @thm:induction is a **proof by induction**. It has two parts. The **base case** is the proof of $P(0)$. The **inductive step** is the proof of the implication $P(k) \Rightarrow P(k + 1)$ for an arbitrary $k$. In the inductive step we assume $P(k)$ and deduce $P(k + 1)$. The assumption $P(k)$ is the **induction hypothesis**. It is not the claim that $P(k)$ is true for each $k$. It is the hypothesis of an implication, which we prove in the direct way of Chapter 3: assume the hypothesis, deduce the conclusion. These are the two pieces of @fig:dominoes: the push is the base case, and the spacing of the dominoes is the inductive step.

::: example ex:ind-first-proof (Powers of 2 grow)
We prove that $2^n \geq n + 1$ for each $n \in \mathbb{N}$. Let $P(n)$ be the statement $2^n \geq n + 1$.

Base case. $2^0 = 1 \geq 0 + 1$, so $P(0)$ is true.

Inductive step. Let $k \in \mathbb{N}$, and assume $P(k)$, that is, $2^k \geq k + 1$. Then
$$ 2^{k+1} = 2 \cdot 2^k \geq 2(k + 1) = 2k + 2 \geq k + 2 , $$
where the first inequality uses the induction hypothesis and the last one uses $k \geq 0$. So $2^{k+1} \geq (k + 1) + 1$, which is $P(k + 1)$.

By @thm:induction, $2^n \geq n + 1$ for each $n \in \mathbb{N}$.
:::

Read the inductive step again. It does not check one case. It proves, for an arbitrary $k$, that the inequality for $k$ gives the inequality for $k + 1$. Applied with $k = 0$ it gives $P(1)$ from $P(0)$, applied with $k = 1$ it gives $P(2)$ from $P(1)$, and so on along the row of dominoes.

## Starting at another number

Some statements are false for the first few numbers and true from some point on. The inequality $2^n > 2n$ fails for $n = 1$ and $n = 2$, and it holds for $n = 0$ and for each $n \geq 3$. Induction can start at any natural number.

::: corollary cor:ind-start-at-m (Induction from a starting number)
Let $m \in \mathbb{N}$, and let $P(n)$ be a statement about a natural number $n$. Suppose that $P(m)$ is true, and that for each $k \geq m$, if $P(k)$ is true, then $P(k + 1)$ is true. Then $P(n)$ is true for each $n \geq m$.
:::

::: proof
Let $Q(j)$ be the statement $P(m + j)$, for $j \in \mathbb{N}$. Then $Q(0)$ is $P(m)$, which is true. If $Q(j)$ is true, then $P(m + j)$ is true with $m + j \geq m$, so $P(m + j + 1)$ is true by the hypothesis, and this is $Q(j + 1)$. By @thm:induction, $Q(j)$ is true for each $j \in \mathbb{N}$. Each $n \geq m$ has the form $n = m + j$ with $j \in \mathbb{N}$, so $P(n)$ is true.
:::

::: example ex:ind-start-at-three (An inequality from 3 on)
We prove $2^n > 2n$ for each $n \geq 3$. Base case: $2^3 = 8 > 6$. Inductive step: let $k \geq 3$ with $2^k > 2k$. Then $2^{k+1} = 2 \cdot 2^k > 4k = 2k + 2k \geq 2k + 2$, since $2k \geq 6 \geq 2$. So $2^{k+1} > 2(k + 1)$. By @cor:ind-start-at-m the inequality holds for each $n \geq 3$.
:::

::: pitfall pit:ind-no-base-case
An inductive step without a base case proves nothing. Let $P(n)$ be the false statement $n = n + 1$. The inductive step works: if $k = k + 1$, then adding 1 to both sides gives $k + 1 = k + 2$, which is $P(k + 1)$. But $P(0)$ says $0 = 1$, which is false, so no domino ever falls. Check the base case every time, even when it looks too easy to need it.
:::

::: check chk:ind-principle
1. In the proof of @thm:induction, what is the set $S$, and which property of $\mathbb{N}$ shows that $S = \mathbb{N}$?
2. Prove by induction that $3^n \geq 2n + 1$ for each $n \in \mathbb{N}$.
3. A student proves $P(5)$ and proves $P(k) \Rightarrow P(k + 1)$ for each $k \geq 5$. For which $n$ does this prove $P(n)$?
:::
