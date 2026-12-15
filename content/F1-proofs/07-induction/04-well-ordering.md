---
title: The well-ordering principle
---

Take any set of natural numbers that has at least one element. Examples are the set of the years in which you have seen snow, the set of the even numbers above 1000, and the set $\{14, 9, 3, 10, 6, 5\}$. Each of these sets has a smallest element. For the last set it is 3. This seems too plain to need a proof, but it fails for other number systems: the positive rational numbers have no smallest element, since $q / 2$ is smaller than $q$. This section proves that each nonempty set of natural numbers has a least element, and shows that this fact is induction in another form.

## Least elements

::: definition def:least-element
Let $S$ be a subset of $\mathbb{N}$. An element $m \in S$ is a **least element** of $S$ if $m \leq s$ for each $s \in S$.
:::

A set has at most one least element: if $m$ and $m'$ are both least elements, then $m \leq m'$ and $m' \leq m$, so $m = m'$. We write $\min S$ for the least element when it exists.

::: example ex:ind-least-elements
1. The set $\{14, 9, 3, 10, 6, 5\}$ has least element 3.
2. The set of the primes has least element 2.
3. The set $\{n \in \mathbb{N} : n^2 > 50\}$ has least element 8, since $7^2 = 49$ and $8^2 = 64$.
4. The empty set has no least element, since it has no elements at all.
:::

@fig:least-element shows a set with a least element, and a set of rational numbers without one.

::: figure fig:least-element {fig=f1-least-element width=1.0}
(a) A nonempty set of natural numbers has a least element. (b) The set $\{1, \tfrac12, \tfrac13, \dots\}$ of rational numbers has no least element: its elements crowd towards 0, which is not in the set.
:::

The set of @fig:least-element (b) is a non-example. It is a set of positive rational numbers, it is not empty, and for each element $1/n$ the element $1/(n + 1)$ is smaller. The integers $\mathbb{Z}$ have no least element either, since $z - 1 < z$.

::: theorem thm:well-ordering (The well-ordering principle)
Each nonempty subset of $\mathbb{N}$ has a least element.
:::

::: proof
Let $S \subseteq \mathbb{N}$, and assume that $S$ has no least element. We prove that $S$ is empty. Let $P(n)$ be the statement "$n \notin S$". We prove $P(n)$ for each $n$ by strong induction (@thm:strong-induction).

Base case. If $0 \in S$, then 0 is a least element of $S$, since $0 \leq s$ for each $s \in \mathbb{N}$. So $0 \notin S$.

Inductive step. Let $k \in \mathbb{N}$, and assume that $0, 1, \dots, k$ are not in $S$. If $k + 1 \in S$, then each element of $S$ is at least $k + 1$, so $k + 1$ is a least element of $S$. That is not possible, so $k + 1 \notin S$.

So no natural number is in $S$, and $S$ is empty. This is the contrapositive of the theorem.
:::

::: lean thm:well-ordering
:::

The name of the theorem comes from order theory: an order is a well-order when each nonempty subset has a least element. The **well-ordering principle** says that the order $\leq$ on $\mathbb{N}$ is a well-order.

## Well-ordering gives induction

We proved well-ordering from induction. The proof also runs the other way, so the two principles say the same thing about $\mathbb{N}$.

::: proposition prop:well-ordering-gives-induction (Well-ordering gives induction)
Assume that each nonempty subset of $\mathbb{N}$ has a least element. Let $P(n)$ be a statement with $P(0)$ true, and with $P(k) \Rightarrow P(k + 1)$ for each $k \in \mathbb{N}$. Then $P(n)$ is true for each $n \in \mathbb{N}$.
:::

::: proof
Let $C = \{n \in \mathbb{N} : P(n) \text{ is false}\}$, the set of counterexamples. Assume that $C$ is not empty. Then $C$ has a least element $m$. Since $P(0)$ is true, $m \neq 0$, so $m = k + 1$ for some $k \in \mathbb{N}$. Since $k < m$ and $m$ is the least counterexample, $k \notin C$, so $P(k)$ is true. Then $P(k + 1) = P(m)$ is true, so $m \notin C$. This is a contradiction, so $C$ is empty.
:::

## The least counterexample

The proof of @prop:well-ordering-gives-induction gives a method of proof. To prove that $P(n)$ holds for each $n$, assume that it fails, take the least $n$ where it fails, and find a smaller $n$ where it also fails. The contradiction shows that there is no counterexample. This is the method of the least counterexample. It is strong induction in a different coat, and some proofs read more naturally in it.

::: example ex:ind-sqrt-two (The square root of 2)
We prove that $\sqrt{2}$ is not a rational number. Assume that it is. Then the set
$$ D = \{ b \in \mathbb{N} : b \geq 1 \text{ and } b\sqrt{2} \in \mathbb{N} \} $$
of possible denominators is not empty. Let $b$ be its least element, and let $a = b\sqrt{2}$, so that $\sqrt{2} = a / b$ with $a \in \mathbb{N}$.

Since $1 < \sqrt{2} < 2$, we have $b < a < 2b$. Let $b' = a - b$. Then $0 < b' < b$. We compute
$$ b' \sqrt{2} = a\sqrt{2} - b\sqrt{2} = \frac{a^2}{b} - a = 2b - a , $$
since $a^2 = 2b^2$. The number $2b - a$ is a positive integer, since $a < 2b$. So $b' \in D$ and $b' < b$, which contradicts the choice of $b$ as the least element of $D$. So $\sqrt{2}$ is not rational.
:::

The proof of @thm:no-rational-square-two in Chapter 3 used even and odd numbers. It also wrote $\sqrt{2} = p/q$ with $p$ and $q$ not both even, by cancelling 2 until the cancelling stops; the well-ordering principle is the reason that it stops. The proof here never uses even and odd numbers. It takes a fraction for $\sqrt{2}$ and makes a fraction with a smaller denominator, and the well-ordering principle stops this from going on for ever. @exr:ind-sqrt-three uses the same idea for $\sqrt{3}$.

::: example ex:ind-prime-divisor (A prime divisor)
We prove that each $n \geq 2$ has a prime divisor. Assume not, and let $n$ be the least counterexample. Then $n$ is not prime, since a prime divides itself. So $n = ab$ with $2 \leq a < n$. Since $a < n$, the number $a$ is not a counterexample, so $a$ has a prime divisor $p$. Then $p$ divides $a$, and $a$ divides $n$, so $p$ divides $n$. This contradicts the choice of $n$.
:::

::: pitfall pit:ind-not-well-ordered
The well-ordering principle is a fact about $\mathbb{N}$, and about sets of integers that are bounded below, such as $\{n \in \mathbb{Z} : n \geq -5\}$. It is false for $\mathbb{Z}$, and for the positive rational or real numbers. A least counterexample argument over these sets proves nothing, because the least counterexample need not exist. Before you write "let $n$ be the least counterexample", check that the counterexamples form a nonempty set of natural numbers, or of integers above a fixed bound.
:::

::: check chk:ind-well-ordering
1. Find the least element of $\{n \in \mathbb{N} : 2^n > 1000\}$.
2. Does the set $\{x \in \mathbb{R} : x > 0\}$ have a least element? Does $\{x \in \mathbb{R} : x \geq 0\}$?
3. In @ex:ind-sqrt-two, take $\sqrt{2} \approx 1.4 = 7/5$. What are $b'$ and $2b - a$, and why do they not contradict the proof?
:::
