---
title: A set that is not there yet
---

You want to talk about a set that depends on a choice, and the choice is not made yet. What can you write down today?

## Pairs of an element and a condition

Take the forcing poset with the three conditions $\mathbb{1}$, $a$ and $b$, where $a$ and $b$ are incompatible (@ex:fpos-three-conditions). As always, $p \le q$ means that $p$ is the stronger condition: it says more. There are two generic filters,
$$ G_a = \{\mathbb{1}, a\} \qquad \text{and} \qquad G_b = \{\mathbb{1}, b\} . $$
The set that we want contains $\emptyset$ if the filter is $G_a$, and it is empty if the filter is $G_b$.

We write a list. Each entry is a pair: an element and a condition. The pair $(x, p)$ says "$x$ is an element if $p$ is in the filter". Our set gets the list $\tau = \{(\emptyset, a)\}$. For the filter $G_a$ the entry counts, and the result is $\{\emptyset\}$. For $G_b$ the entry does not count, and the result is $\emptyset$.

The elements of the new set can depend on the choice too. So the first part of an entry must again be such a list. We call the lists *names*: a name is a set of pairs of a name and a condition. This sounds like a circle, but it is a recursion. The empty set is a name, since it has no entries. With it we build the entry $(\emptyset, a)$, then names with this entry, then names of names.

@fig:fnam-opening shows the name $\sigma = \{(\emptyset, a), (\{(\emptyset, \mathbb{1})\}, b)\}$. Its two entries have the first parts $\emptyset$ and $\{(\emptyset, \mathbb{1})\}$. The second part of the picture needs one more word. The *value* of a name for a filter is the set that we get when only the entries with a condition in the filter count, at each level of the name.

## All names over the empty name

How many names have only the empty name in their entries? The possible entries are $(\emptyset, \mathbb{1})$, $(\emptyset, a)$ and $(\emptyset, b)$. So there are $2^3 = 8$ names. The value of each of them is $\emptyset$ or $\{\emptyset\}$. It is $\{\emptyset\}$ if at least one entry counts. Write $0 = \emptyset$ and $1 = \{\emptyset\}$.

| name | value for $G_a$ | value for $G_b$ |
|---|---|---|
| $\emptyset$ | 0 | 0 |
| $\{(\emptyset, a)\}$ | 1 | 0 |
| $\{(\emptyset, b)\}$ | 0 | 1 |
| $\{(\emptyset, a), (\emptyset, b)\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1})\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1}), (\emptyset, a)\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1}), (\emptyset, b)\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1}), (\emptyset, a), (\emptyset, b)\}$ | 1 | 1 |

One name has the value $0$ for both filters, one has the value $1$ for $G_a$ only, one for $G_b$ only, and five have the value $1$ for both. So different names can have the same value for each filter. There are 8 names here, but only 4 different behaviours.

## What the model can say

Now let $M$ be a countable transitive model of ZFC with these conditions in it. A person who lives in $M$ has all 8 names and can compute the whole table. The person does not know which filter we take, and does not need to know it.

For three conditions this is a game, since both filters are in $M$. Now take the poset $\operatorname{Fn}(\omega, 2)$ of the finite partial functions from $\omega$ to $2$. Its generic filters are *not* in $M$ (@prop:fpos-generic-function). Outside $M$ we take one of them, $G$. It gives a new real number that nobody in $M$ has seen. But the names are lists of pairs, and they are in $M$. So the person in $M$ can have a name for the new real and cannot compute its value.

What does the person know about a set of which only the name is there? The person can reason with conditions. "If the condition $\{(0, 1)\}$ is in the filter, then $0$ is an element of the new set." The aim of this chapter is to show that such sentences are enough. There are three questions.

1. All values of names together form a set $M[G]$. What is in it?
2. Which statements about $M[G]$ can the person in $M$ predict, and from which conditions?
3. Is $M[G]$ a model of ZFC?

The answer to the second question is the forcing theorem. The person in $M$ can predict *each* statement that is true in $M[G]$, from a condition that is in $G$. The third question then has the answer yes.

::: check chk:fnam-opening
1. Find the value of $\{(\{(\emptyset, a)\}, \mathbb{1})\}$ for $G_a$ and for $G_b$.
2. Write a name over $\{\mathbb{1}, a, b\}$ whose value is $\{1\}$ for $G_a$ and $\emptyset$ for $G_b$.
3. How many names over the empty name are there for the poset with only one condition $\mathbb{1}$? How many for a poset with $n$ conditions?
:::
