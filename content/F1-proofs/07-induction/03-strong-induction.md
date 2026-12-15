---
title: Strong induction
---

A post office sells stamps of 4 cents and 5 cents. Which amounts of postage can you pay exactly? Try the first few: 8 is $4 + 4$, 9 is $4 + 5$, 10 is $5 + 5$, 12 is $4 + 4 + 4$, 13 is $4 + 4 + 5$, and so on. The amounts 11 cents, 7 cents and 6 cents are not possible. From 12 on, every amount seems to work.

Try to prove this by induction. To pay $k + 1$ cents, the amount $k$ cents does not help much: you cannot add one cent. But the amount $k - 3$ helps: pay $k - 3$ cents, and add one stamp of 4 cents. So the proof of the claim for $k + 1$ wants the claim for $k - 3$, an earlier number, but not the one before it. Ordinary induction gives you only $P(k)$. This section shows that you may assume $P$ for all the earlier numbers at once.

## The principle

::: theorem thm:strong-induction (Strong induction)
Let $P(n)$ be a statement about a natural number $n$. Assume:

1. $P(0)$ is true, and
2. for each $k \in \mathbb{N}$, if $P(0), P(1), \dots, P(k)$ are all true, then $P(k + 1)$ is true.

Then $P(n)$ is true for each $n \in \mathbb{N}$.
:::

::: lean thm:strong-induction
:::

The hypothesis in the second condition, "$P(j)$ for each $j \leq k$", is the induction hypothesis of a **strong induction**. It is longer than the hypothesis "$P(k)$" of ordinary induction, so it gives you more to work with. @fig:strong-induction-ladder shows the difference: in ordinary induction each step leans on the one step before it, and in strong induction a step can lean on any of the steps before it.

::: figure fig:strong-induction-ladder {fig=f1-strong-induction-ladder width=1.0}
(a) Ordinary induction: $P(k)$ gives $P(k + 1)$. (b) Strong induction: all of $P(0), \dots, P(k)$ together give $P(k + 1)$; here $k = 5$.
:::

The name "strong" can mislead. Strong induction does not prove more than ordinary induction. We prove it from ordinary induction, with a trick that packs the long hypothesis into one statement.

::: proof
Let $Q(n)$ be the statement "$P(j)$ is true for each $j \in \mathbb{N}$ with $j \leq n$". We prove $Q(n)$ for each $n$ by ordinary induction (@thm:induction).

Base case. $Q(0)$ says that $P(0)$ is true, which is the first assumption.

Inductive step. Let $k \in \mathbb{N}$, and assume $Q(k)$, that is, $P(0), \dots, P(k)$ are all true. By the second assumption, $P(k + 1)$ is true. So $P(0), \dots, P(k + 1)$ are all true, which is $Q(k + 1)$.

By induction, $Q(n)$ is true for each $n$. Since $Q(n)$ includes $P(n)$, the statement $P(n)$ is true for each $n$.
:::

As with ordinary induction, the start can be any natural number $m$ in place of 0. Then the induction hypothesis is "$P(j)$ for each $j$ with $m \leq j \leq k$". The proof is the same, with @cor:ind-start-at-m in place of @thm:induction.

## Products of primes

A natural number $p \geq 2$ is prime if its only divisors in $\mathbb{N}$ are 1 and $p$. Chapter 9 studies primes. Here we prove the first half of the fundamental fact about them.

::: proposition prop:ind-prime-product (Products of primes)
Each natural number $n \geq 2$ is a product of one or more primes.
:::

Some examples: $12 = 2 \cdot 2 \cdot 3$, $35 = 5 \cdot 7$, and $13 = 13$ is a product of one prime.

::: proof
We use strong induction from $n = 2$. Let $P(n)$ say that $n$ is a product of primes.

Base case. $P(2)$ holds because 2 is prime.

Inductive step. Let $k \geq 2$, and assume $P(j)$ for each $j$ with $2 \leq j \leq k$. Look at $n = k + 1$. If $n$ is prime, it is a product of one prime. If $n$ is not prime, then $n = ab$ with natural numbers $a$ and $b$ that are not 1 or $n$, so $2 \leq a < n$ and $2 \leq b < n$. Both $a$ and $b$ are at most $k$, so by the induction hypothesis each is a product of primes. Then $n = ab$ is a product of primes too.
:::

Ordinary induction cannot give this proof. Knowing that $k$ is a product of primes says nothing about $k + 1$: the factors of $k + 1$ are smaller numbers, but we do not know which ones. Strong induction lets us use whichever smaller numbers appear.

## Stamps and several base cases

We return to the stamps.

::: example ex:ind-stamps (Stamps of 4 and 5 cents)
We prove: for each $n \geq 12$, there are $a, b \in \mathbb{N}$ with $n = 4a + 5b$.

Base cases. $12 = 4 \cdot 3$, $13 = 4 \cdot 2 + 5$, $14 = 4 + 5 \cdot 2$ and $15 = 5 \cdot 3$.

Inductive step. Let $k \geq 15$, and assume the claim for each $j$ with $12 \leq j \leq k$. Then $k + 1 - 4 = k - 3$ is at least 12 and at most $k$, so $k - 3 = 4a + 5b$ for some $a, b \in \mathbb{N}$. Then $k + 1 = 4(a + 1) + 5b$.

By strong induction, the claim holds for each $n \geq 12$.
:::

Why four base cases? The inductive step reaches back 4 places, to $k - 3$. For $k + 1 = 13$ it would need $k - 3 = 9$, which is below 12, outside the range of the claim. So the step works only for $k + 1 \geq 16$, and the cases 12, 13, 14 and 15 need their own proofs. In a strong induction, the number of base cases is set by how far back the step reaches.

::: pitfall pit:ind-few-base-cases
Here is a false proof that each $n \geq 1$ is a sum of 2s. "First, $2 = 2$. For $k + 1 \geq 3$, write $k + 1 = (k - 1) + 2$, where $k - 1$ is a sum of 2s by the induction hypothesis." The step reaches back 2 places, so it needs two base cases, $n = 1$ and $n = 2$. The case $n = 1$ is false, and with it every odd number. Before you write the inductive step, find the earliest $j$ it uses, and check that $j$ is in the range of the claim for each $k$ where you use the step. Prove each case that the step cannot reach as a base case.
:::

## Binary representation

The last example shows that each natural number has a binary form. Chapter 8 treats bases in general.

::: example ex:ind-powers-of-two (Sums of distinct powers of two)
We prove that each $n \geq 1$ is a sum of distinct powers of 2. For example, $13 = 8 + 4 + 1$ and $22 = 16 + 4 + 2$.

We use strong induction from $n = 1$. Base case: $1 = 2^0$.

Inductive step. Let $k \geq 1$, assume the claim for $1, \dots, k$, and let $n = k + 1$. If $n$ is even, then $n = 2m$ with $1 \leq m \leq k$, and $m$ is a sum of distinct powers of 2. Doubling each power gives distinct powers of 2 with sum $n$. If $n$ is odd, then $n \geq 3$, so $n - 1 = 2m$ with $1 \leq m \leq k$, and $m$ is a sum of distinct powers $2^{e_1}, \dots, 2^{e_r}$, and
$$ n = 2^{e_1 + 1} + \dots + 2^{e_r + 1} + 2^0 . $$
The powers $2^{e_i + 1}$ are at least 2, so $2^0$ is different from them.
:::

The proof is a recipe: halve the number, write the half, and double it back. It is the method that a computer uses to write a number in base 2, one bit at a time.

::: check chk:ind-strong
1. Which step of the proof of @thm:strong-induction uses the second assumption?
2. Stamps of 3 and 5 cents pay each amount from which number on? How many base cases does the proof need?
3. Find the error in this proof that $2^n = 1$ for each $n$: "$2^0 = 1$. Assume $2^j = 1$ for $j \leq k$. Then $2^{k+1} = 2^k \cdot 2^k / 2^{k-1} = 1 \cdot 1 / 1 = 1$."
:::
