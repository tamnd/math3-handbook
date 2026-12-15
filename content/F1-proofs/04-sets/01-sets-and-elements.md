---
title: Sets and elements
---

We do not define the word "set" from simpler words. No simpler words are available: a set is one of the first ideas of mathematics, as a point is one of the first ideas of geometry. Instead we say what a set is for and how it behaves. The rules of this chapter are all that the rest of the book needs.

::: definition def:set (Set and element)
A **set** is a collection of objects, taken together as one object. The objects in the collection are the **elements** of the set. We write $x \in A$ when $x$ is an element of the set $A$, and $x \notin A$ when it is not.
:::

::: lean def:set
:::

You can read $x \in A$ as "$x$ is in $A$", "$x$ belongs to $A$" or "$A$ contains $x$". For each object $x$ and each set $A$, the statement $x \in A$ is true or false, and $x \notin A$ is its negation. A set has no other content: it is fixed by the answers to the questions "is $x$ in it?".

## Sets given by a list

The simplest way to give a set is to list its elements between braces. The set of the divisors of 12 is
$$ A = \{1, 2, 3, 4, 6, 12\} . $$
So $4 \in A$ and $5 \notin A$. The set of the vowels of the English alphabet is $\{a, e, i, o, u\}$. The elements of a set can be any objects: numbers, letters, points, people, and also other sets.

A list puts its elements in an order, and it can name an element twice. A set has neither of these features. The sets $\{1, 2, 3\}$, $\{3, 1, 2\}$ and $\{1, 1, 2, 3\}$ are the same set, because each number is an element of one of them exactly when it is an element of the others. @sec:subsets-and-equality makes this rule exact.

A set with a finite number of elements is a finite set, and $\lvert A \rvert$ is the number of its elements. So $\lvert \{a, e, i, o, u\} \rvert = 5$ and $\lvert \{1, 1, 2, 3\} \rvert = 3$. The same bars stand for the absolute value of a number. The context always tells you which meaning is used: inside the bars there is a set or a number.

## The number sets

Four infinite sets of numbers have their own symbols:
$$ \mathbb{N} = \{0, 1, 2, 3, \dots\}, \qquad \mathbb{Z} = \{\dots, -2, -1, 0, 1, 2, \dots\}, $$
the natural numbers and the integers; $\mathbb{Q}$, the rational numbers $p/q$ with $p, q \in \mathbb{Z}$ and $q \neq 0$; and $\mathbb{R}$, the real numbers, the points of the number line. In this book 0 is a natural number. Many books start $\mathbb{N}$ at 1, and Lean and its library Mathlib start it at 0, as we do. Chapter 7 builds $\mathbb{N}$ from its rules, and Chapter 11 goes from $\mathbb{N}$ to $\mathbb{Q}$. The dots in $\{0, 1, 2, 3, \dots\}$ are an informal promise that the pattern goes on. The next way to give a set avoids this promise.

## Sets given by a property

Most sets of mathematics are too large to list. We give them by a property of their elements. If $P(x)$ is a statement about $x$, as in Chapter 2, then
$$ \{x \in A \mid P(x)\} $$
is the set of the elements $x$ of $A$ for which $P(x)$ is true. Read it as "the set of $x$ in $A$ such that $P(x)$". So for each object $y$,
$$ y \in \{x \in A \mid P(x)\} \quad\text{if and only if}\quad y \in A \text{ and } P(y) . $$
This rule is all that you need to work with such a set. Some books write a colon in place of the bar, as $\{x \in A : P(x)\}$.

::: example ex:sets-builder (Sets given by a property)
1. $\{x \in \mathbb{Z} \mid x^2 < 10\} = \{-3, -2, -1, 0, 1, 2, 3\}$, since $3^2 = 9 < 10$ and $4^2 = 16 \geq 10$.
2. $\{x \in \mathbb{R} \mid x^2 - 5x + 6 = 0\} = \{2, 3\}$, the solution set of the equation, since $x^2 - 5x + 6 = (x - 2)(x - 3)$.
3. $\{x \in \mathbb{N} \mid x \text{ divides } 12\} = \{1, 2, 3, 4, 6, 12\}$, the set $A$ of @fig:sets-opening.
4. $\{x \in \mathbb{Z} \mid x = 2k \text{ for some } k \in \mathbb{Z}\}$ is the set of the even integers. We also write it as $\{2k \mid k \in \mathbb{Z}\}$: the set of all numbers of the form $2k$ with $k$ an integer.
:::

The letter $x$ in $\{x \in A \mid P(x)\}$ is a bound variable, like the $x$ in "for all $x$" of Chapter 2. It has no meaning outside the braces, and another letter gives the same set: $\{x \in \mathbb{Z} \mid x^2 < 10\} = \{t \in \mathbb{Z} \mid t^2 < 10\}$.

The intervals of the number line are sets given by a property. For real numbers $a < b$,
$$ [a, b] = \{x \in \mathbb{R} \mid a \leq x \leq b\}, \qquad (a, b) = \{x \in \mathbb{R} \mid a < x < b\}, $$
and in the same way $[a, b)$ and $(a, b]$, with one end in the interval and the other end not in it. A square bracket keeps its end, and a round bracket leaves it out. The interval $[a, \infty) = \{x \in \mathbb{R} \mid x \geq a\}$ has no right end, and $\infty$ is not a number but a sign for this.

## The empty set

Some properties hold for no object at all. No real number has $x^2 = -1$, so the set $\{x \in \mathbb{R} \mid x^2 = -1\}$ has no elements.

::: definition def:sets-empty (The empty set)
The **empty set** $\varnothing$ is the set with no elements: $x \notin \varnothing$ for each object $x$.
:::

We say "the" empty set, because there is only one. The next section proves this. So $\{x \in \mathbb{R} \mid x^2 = -1\} = \varnothing$ and $\{n \in \mathbb{N} \mid n < 0\} = \varnothing$, and $\lvert \varnothing \rvert = 0$.

## Sets of sets

A set can be an element of another set. The set $\{1, \{1, 2\}\}$ has two elements: the number 1 and the set $\{1, 2\}$. The number 2 is not one of them, although it is an element of an element. A box that holds a smaller box helps here. The smaller box counts as one thing in the large box, whatever the smaller box holds.

::: pitfall pit:sets-empty-in-set
The sets $\varnothing$ and $\{\varnothing\}$ are different. The first has no elements. The second has one element, the empty set: it is a box that holds an empty box. So $\lvert \varnothing \rvert = 0$ and $\lvert \{\varnothing\} \rvert = 1$. In the same way, $1$ and $\{1\}$ are different objects: the first is a number, the second is a set with one element.
:::

::: check chk:sets-elements
1. List the elements of $\{x \in \mathbb{Z} \mid -2 \leq x < 3\}$ and of $\{n^2 \mid n \in \{-2, -1, 0, 1, 2\}\}$.
2. How many elements do the sets $\{1, 2, 2, 1\}$, $\{\{1, 2\}\}$ and $\{\varnothing, \{\varnothing\}\}$ have?
3. Is $1$ an element of $\{\{1\}, 2\}$? Is $\{1\}$?
:::
