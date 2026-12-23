---
title: A new subset of ω
---

Somebody gives you a list $a_0, a_1, a_2, \dots$ of subsets of $\omega$. You want a set $b \subseteq \omega$ that is not in the list.

## Five sets and a sixth

Let the list start like this:
$$ a_0 = \emptyset, \quad a_1 = \omega, \quad a_2 = \{0, 2, 4, \dots\}, \quad a_3 = \{2, 3, 5, 7, \dots\}, \quad a_4 = \{0, 1, 4, 9, \dots\} . $$
We build $b$ from finite pieces. A *piece* is a finite set of decisions of the form "$k$ is in $b$" or "$k$ is not in $b$". We write it as a finite function $p$ with values 0 and 1. The value $p(k) = 1$ says that $k \in b$, and $p(k) = 0$ says that $k \notin b$. If $p$ has no value at $k$, then nothing is decided about $k$.

We start with the empty piece $p_0 = \emptyset$. Now we go through the list, and each time we decide as little as possible.

- $b \ne a_0$. We decide $0 \in b$. The piece is $p_1 = \{(0, 1)\}$.
- $b \ne a_1$. We decide $1 \notin b$. The piece is $p_2 = \{(0, 1), (1, 0)\}$.
- $b \ne a_2$. The set of the even numbers contains 0 and not 1, as our piece does. So we need a new decision, and we take $2 \notin b$. The piece is $p_3 = \{(0, 1), (1, 0), (2, 0)\}$.
- $b \ne a_3$. The number 0 is in $b$ and is not a prime. There is nothing to do.
- $b \ne a_4$. The number 1 is a square and is not in $b$. Again there is nothing to do.

These are the rows of @fig:fpos-opening. After five steps we know three values of $b$. Whatever we decide later about $3, 4, 5, \dots$, the set $b$ is different from the first five sets of the list. If we go on in this way, we meet the demand "$b \ne a_n$" for each $n$. The pieces grow, and together they give a set $b$ that is not in the list. (If some $k$ is never decided, then we put it outside $b$.)

This is Cantor's diagonal argument with more freedom. Cantor uses the number $n$ for the demand number $n$. We use any number that is free.

## What is a demand?

The method works for other demands too. For example:

- $b$ has an element that is larger than 1000;
- $b$ contains 100 numbers in a row;
- among the numbers less than $m$, more than 90 percent are in $b$, for some $m \ge 1000$.

Each of them can be met by a finite piece, and *it can be met from each piece that we have already*. Take the third demand and a piece that decides only numbers less than $k$. We put the undecided numbers below $k$ outside $b$, and then we decide $n \in b$ for $n = k, k + 1, \dots, m - 1$. The share of the elements of $b$ among the numbers less than $m$ is at least $(m - k)/m$. For $m = 10 k + 1000$ this is more than $9/10$.

Compare this with the wish "$0 \in b$". It can be met by a piece, but not from each piece: after the decision $0 \notin b$ it is lost. And the wish "$b$ is finite" is never met by a piece, since each piece can still grow. We do not call these two wishes demands. So a demand is given by a set $D$ of pieces with this property: each piece $p$ has an extension $q \supseteq p$ with $q \in D$. The set $b$ meets the demand $D$ if some finite part of $b$ is in $D$.

## How many demands?

If the demands form a list $D_0, D_1, D_2, \dots$, then one set $b$ meets them all. The step number $n$ takes care of $D_n$.

One set cannot meet *all* demands. Let $b$ be any set, and let $D_b$ be the set of the pieces that disagree with $b$ at some place. Each piece $p$ has an extension in $D_b$: take a number $k$ that $p$ does not decide, and decide it against $b$. So $D_b$ is a demand, and $b$ does not meet it. Each set fails at the demand to be different from itself.

Now let $M$ be a countable transitive model of ZFC, in the sense of Section 1.7. The demands that are elements of $M$ are countable in number, since $M$ is countable. So there is one set $b$ that meets each demand of $M$. For each $a \in M$ with $a \subseteq \omega$ the demand $D_a$ is in $M$, since $M$ can define it from $a$. So $b \ne a$, and $b$ is a set of natural numbers that is not in $M$.

What does $b$ look like? We cannot name one element of $b$, since the construction depends on a list of all demands of $M$. But we know a lot about it. The set $b$ contains 100 numbers in a row, and also a million numbers in a row, since these are demands of $M$. It misses a million numbers in a row, for the same reason. For infinitely many $m$, more than 99 percent of the numbers less than $m$ are in $b$. For infinitely many other $m$, less than 1 percent of them are in $b$. So $b$ does not look like the result of coin tosses, where you expect the share to come near to one half and to stay there. If $M$ can describe a property by a demand, then $b$ has the property. In this sense $b$ has no special features. The next sections replace the pieces by other objects, but these two ideas stay: a set of decisions that can grow, and demands that can be met from everywhere.

::: check chk:fpos-opening
1. Let $a_5 = \{0, 5, 10, \dots\}$ be the next set of the list. Does the piece $p_3$ meet the demand $b \ne a_5$? If not, give an extension that does.
2. Which of these wishes are demands: "$5 \notin b$"; "some multiple of 5 is not in $b$"; "$b$ contains more even than odd numbers less than some $m \ge 1$"?
3. Let $b$ meet each demand that is an element of $M$. Show that $b$ contains infinitely many primes.
:::
