---
title: For all and there exists
---

A predicate becomes a statement when you put a value in place of its letter. There are two more ways to make a statement from it, without choosing a value. Take the predicate "$x$ is prime" on the whole numbers from 1 to 24 of @fig:quant-truth-set. The sentence "each of these numbers is prime" is a statement, and it is false: 1 is not prime. The sentence "at least one of these numbers is prime" is a statement too, and it is true: 2 is prime. The two sentences speak about the whole domain at once.

::: definition def:universal-quantifier (Universal quantifier)
Let $P(x)$ be a predicate on a domain $D$. The statement $\forall x \, P(x)$, read "for all $x$, $P(x)$", is true when $P(a)$ is true for each object $a$ of $D$, and false otherwise. The symbol $\forall$ is the **universal quantifier**.
:::

::: lean def:universal-quantifier
:::

::: definition def:existential-quantifier (Existential quantifier)
Let $P(x)$ be a predicate on a domain $D$. The statement $\exists x \, P(x)$, read "there exists $x$ with $P(x)$", is true when $P(a)$ is true for at least one object $a$ of $D$, and false otherwise. The symbol $\exists$ is the **existential quantifier**.
:::

::: lean def:existential-quantifier
:::

The symbol $\forall$ is an A upside down, for "all". The symbol $\exists$ is an E backwards, for "exists". In terms of the truth set: $\forall x \, P(x)$ says that the truth set is the whole domain, and $\exists x \, P(x)$ says that the truth set is not empty.

When the domain is not clear from the context, we write it after the letter: $\forall x \in \mathbb{R}, \; x^2 \ge 0$ and $\exists n \in \mathbb{N}, \; n^2 = 49$. Read $x \in \mathbb{R}$ as "$x$ in $\mathbb{R}$". English has many words for each quantifier, and the table below lists some of them.

| Symbol | In words |
| --- | --- |
| $\forall x \, P(x)$ | for all $x$, $P(x)$; for each $x$; for every $x$; for any $x$; $P(x)$ for all $x$; each $x$ has $P$ |
| $\exists x \, P(x)$ | there exists $x$ with $P(x)$; there is an $x$ such that $P(x)$; for some $x$; at least one $x$ has $P$ |

::: example ex:quant-number-statements (Quantified statements about numbers)
1. $\forall x \in \mathbb{R}, \; x^2 \ge 0$. True: the square of a real number is never negative.
2. $\exists x \in \mathbb{R}, \; 2x = 1$. True: take $x = \tfrac12$.
3. $\exists x \in \mathbb{Z}, \; 2x = 1$. False: $2x$ is even for each integer $x$.
4. $\forall n \in \mathbb{N}, \; n^2 \ge n$. True: for $n = 0$ both sides are 0, and for $n \ge 1$ we get $n^2 = n \cdot n \ge n \cdot 1 = n$.
5. $\forall x \in \mathbb{R}, \; x^2 \ge x$. False: for $x = \tfrac12$ we get $x^2 = \tfrac14$, and $\tfrac14 < \tfrac12$.
:::

Items 4 and 5 have the same sentence on two domains, and they have different truth values. The domain is part of the statement.

## A long "and" and a long "or"

On a small domain the quantifiers are connectives of Chapter 1. Let the domain be the numbers 1, 2, 3. Then
$$ \forall x \, P(x) \equiv P(1) \wedge P(2) \wedge P(3), \qquad \exists x \, P(x) \equiv P(1) \vee P(2) \vee P(3) . $$
For all $x$ means: for 1 and for 2 and for 3. There is an $x$ means: 1 works or 2 works or 3 works. On an infinite domain such as $\mathbb{N}$ we cannot write the "and" out, because it never ends. The quantifiers are the tools that let us say it anyway.

## Bound letters

In the statement $\forall x \in \mathbb{R}, \; x^2 \ge 0$ the letter $x$ does not stand for one number. You cannot ask "what is $x$?", in the same way as you cannot ask which number the letter $i$ is in $\sum_{i=1}^{3} i = 6$. We say that the quantifier binds the letter, and we call $x$ a **bound variable**. You can change its name: $\forall t \in \mathbb{R}, \; t^2 \ge 0$ is the same statement.

A letter that no quantifier binds keeps the sentence open. In "$\exists y \in \mathbb{Z}, \; x = 2y$" the letter $y$ is bound and the letter $x$ is not. So the sentence is a predicate of $x$, and it says "$x$ is even". Its truth set on $\mathbb{Z}$ is the even integers.

## Quantifiers with a condition

Often a statement speaks only about part of the domain. "Each prime number greater than 2 is odd" speaks about the integers, but only about the primes greater than 2. In symbols we put the condition into an implication:
$$ \forall n \in \mathbb{Z}, \; \bigl( n \text{ is prime} \wedge n > 2 \bigr) \Rightarrow n \text{ is odd} . $$
For the numbers $n$ that do not meet the condition, the hypothesis is false, so the implication is true, and these $n$ do no harm. "There is" works with "and" in place of "implies". "Some prime number is even" is
$$ \exists n \in \mathbb{Z}, \; n \text{ is prime} \wedge n \text{ is even} . $$
We often shorten such statements. We write $\forall x > 0, \; P(x)$ for $\forall x, \; x > 0 \Rightarrow P(x)$, and $\exists x > 0, \; P(x)$ for $\exists x, \; x > 0 \wedge P(x)$.

::: pitfall pit:quant-wrong-connective (The wrong connective with a condition)
"Some prime is even" is not $\exists n, \; n \text{ is prime} \Rightarrow n \text{ is even}$. That statement is true for a silly reason: take $n = 9$. Then "9 is prime" is false, so the implication is true. In the same way, "each prime is odd" is not $\forall n, \; n \text{ is prime} \wedge n \text{ is odd}$, which says that each integer is a prime and odd. Use "implies" with $\forall$ and "and" with $\exists$.
:::

## How to prove a quantified statement

The definitions tell you what a proof of each kind of statement must do.

1. To prove $\exists x \, P(x)$, find one object $a$ of the domain and show that $P(a)$ is true. We call $a$ a witness. For $\exists n \in \mathbb{N}, \; n^2 = 49$ the witness is 7.
2. To prove $\forall x \, P(x)$ on an infinite domain, you cannot check the objects one by one. You take an arbitrary object $a$ of the domain, that is, an object about which you assume nothing more than that it is in the domain. Then you prove $P(a)$ with reasons that work for each such $a$. Item 4 of @ex:quant-number-statements is a proof of this kind.
3. To show that $\forall x \, P(x)$ is false, give one object $a$ with $P(a)$ false. Such an $a$ is a counterexample, as in school algebra. Item 5 of @ex:quant-number-statements used the counterexample $\tfrac12$.
4. To show that $\exists x \, P(x)$ is false, you must show that $P(a)$ is false for each $a$. This is a statement with "for all", and @sec:negating-quantifiers explains why.

Examples, however many, never prove a statement with "for all" on an infinite domain. The polynomial $n^2 + n + 41$ gives a prime for $n = 0, 1, 2, \dots, 39$, but not for $n = 40$, and Chapter 3 tells this story.

::: check chk:quant-for-all-exists
1. Give the truth value of each statement. (a) $\forall n \in \mathbb{N}, \; n + 1 > n$. (b) $\exists x \in \mathbb{Z}, \; x^2 = 2$. (c) $\forall x \in \mathbb{R}, \; x^3 \ge x$. (d) $\exists x \in \mathbb{Q}, \; 3x = 2$.
2. On the domain 1, 2, 3, 4, write $\exists x, \; x^2 = x + 2$ as an "or" of four statements, and decide whether it is true.
3. Write "each square of an odd integer is odd" in symbols, with a condition in the right connective.
4. Which letters are bound and which are not in $\forall y \in \mathbb{R}, \; x + y > y$? For which $x$ is the sentence true?
:::
