---
title: Sequences and families
---

The list $1, \tfrac12, \tfrac13, \tfrac14, \dots$ goes on without end. It has a first term, a second term, a third term, and so on. To know the list is to know its term number $n$ for each $n$, and that is a function. This section reads sequences, finite lists and the indexed families of Chapter 4 as functions, and it counts the functions between two finite sets.

## Sequences

::: definition def:sequence (Sequence)
A **sequence** in a set $A$ is a function $a \colon \mathbb{N} \to A$. We write $a_n$ for the value $a(n)$, the term with index $n$, and we write the sequence as $(a_n)$ or $(a_n)_{n \in \mathbb{N}}$.
:::

::: lean def:sequence
:::

In this book $\mathbb{N} = \{0, 1, 2, \dots\}$ starts at 0. Some sequences start at index 1, as $(\tfrac1n)_{n \geq 1}$. Such a sequence is a function on $\{1, 2, 3, \dots\}$, and nothing else changes.

::: example ex:fun-sequences (Sequences as functions)
1. The sequence $a_n = \tfrac{1}{n + 1}$ is the function $n \mapsto \tfrac{1}{n + 1}$ from $\mathbb{N}$ to $\mathbb{R}$. Its terms are $1$, $\tfrac12$, $\tfrac13$ and so on.
2. The sequence $b_n = (-1)^n$ is a function from $\mathbb{N}$ to $\{-1, 1\}$. Its terms are $1, -1, 1, -1, \dots$, and its range has only two elements.
3. The Fibonacci sequence has $F_0 = 0$, $F_1 = 1$ and $F_{n+2} = F_{n+1} + F_n$. Its terms are $0, 1, 1, 2, 3, 5, 8$ and so on. The rule gives each term from the two terms before it. Chapter 7 shows that such a rule defines exactly one function on $\mathbb{N}$.
:::

The graph of a sequence is a set of separate points $(n, a_n)$, one above each natural number. @fig:sequence-function shows it for the first example. There is no curve between the points: the function has no value at $n = \tfrac12$.

::: figure fig:sequence-function {fig=f1-sequence-function width=0.65}
The sequence $a_n = \tfrac{1}{n + 1}$ as a function on $\mathbb{N}$. Its graph is the set of the points $(n, a_n)$, and the values fall toward 0 as $n$ grows.
:::

A sequence can repeat values, as $(-1)^n$ does. So a sequence differs from its set of values. The sequences $1, 2, 1, 2, \dots$ and $2, 1, 2, 1, \dots$ have the same set of values $\{1, 2\}$, but they are different functions, since their terms with index 0 differ.

## Finite lists and families

A list $(x_1, x_2, \dots, x_n)$ of length $n$ in a set $A$ is a function from $\{1, 2, \dots, n\}$ to $A$, with $x_i$ the value at $i$. Two lists are equal when they have the same length and the same entry at each place, and this is the rule of @prop:fun-equal-functions for functions with the domain $\{1, \dots, n\}$. In particular an ordered pair $(a, b)$ is a function on $\{1, 2\}$, and the Cartesian product $A^n$ is the set of functions from $\{1, \dots, n\}$ to $A$.

The indexed families of @def:indexed-union are functions too. A family $(A_i)_{i \in I}$ of sets assigns a set $A_i$ to each index $i$ of the index set $I$. So it is a function with domain $I$, whose values are sets. The index set need not be $\mathbb{N}$ or a set of numbers. For example, we can index the capital cities by the countries.

## Counting functions

How many functions are there from a finite set $A$ to a finite set $B$? Take $A = \{1, 2, 3\}$ and $B = \{a, b\}$. A function chooses a value for 1, a value for 2 and a value for 3, and each choice is $a$ or $b$. So there are $2 \cdot 2 \cdot 2 = 8$ functions. The same counting gives the general rule.

::: proposition prop:fun-count-functions (The number of functions)
If $\lvert A \rvert = m$ and $\lvert B \rvert = n$, then there are $n^m$ functions from $A$ to $B$.
:::

::: proof
Write $A = \{a_1, \dots, a_m\}$ with the $a_i$ all different. A function $f \colon A \to B$ is the same thing as the list $(f(a_1), \dots, f(a_m))$ of its values, by @prop:fun-equal-functions. Each of the $m$ entries of the list is one of the $n$ elements of $B$. So there are $n \cdot n \cdots n = n^m$ lists, and $n^m$ functions.
:::

::: lean prop:fun-count-functions
:::

For this reason the set of all functions from $A$ to $B$ is often written $B^A$. The case $m = 0$ gives $n^0 = 1$: there is exactly one function from the empty set to $B$, the empty function, whose graph is the empty set. For each $a \in A$ there is nothing to check.

The rule also explains the count of subsets in @prop:sets-power-set-size. A subset $S$ of $A$ gives the function $\chi_S \colon A \to \{0, 1\}$ with $\chi_S(a) = 1$ for $a \in S$ and $\chi_S(a) = 0$ for $a \notin S$. This is the characteristic function of $S$. Different subsets give different functions, and each function $\chi \colon A \to \{0, 1\}$ comes from the subset $\chi^{-1}(\{1\})$. So the rule $S \mapsto \chi_S$ is a bijection from $\mathcal{P}(A)$ to the set of functions from $A$ to $\{0, 1\}$. That set has $2^m$ elements, and so $\mathcal{P}(A)$ has $2^m$ elements. The corners of the cube in @fig:power-set-cube are these functions, written as lists of their values.

We can also count the injections. An injection from $\{a_1, \dots, a_m\}$ to $B$ has $n$ choices for $f(a_1)$, then $n - 1$ choices for $f(a_2)$, since it must avoid $f(a_1)$, and so on. So there are $n (n - 1) \cdots (n - m + 1)$ injections, and none when $m > n$, by the pigeonhole principle.

::: check chk:fun-sequences
1. Write the first five terms of the sequence $c_n = n^2 - n$, and decide whether the function $n \mapsto n^2 - n$ from $\mathbb{N}$ to $\mathbb{N}$ is injective.
2. How many functions are there from $\{1, 2\}$ to $\{a, b, c\}$? How many of them are injective? How many are surjective?
3. Which subset of $\{1, 2, 3, 4\}$ has the characteristic function with the list of values $(0, 1, 1, 0)$?
:::
