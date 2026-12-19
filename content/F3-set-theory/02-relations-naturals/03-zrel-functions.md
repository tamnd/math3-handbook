---
title: Functions as sets
---

F1 described a function $f \colon A \to B$ as a rule that assigns to each element of $A$ exactly one element of $B$ (@def:function), and it drew the graph of the rule as a set of pairs. In ZFC there are no rules apart from sets, so the function is its graph. This loses nothing: two functions with the same graph give the same value at each point, and so they were the same function in F1 too.

::: definition def:zrel-function (Function)
A *function* is a relation $f$ such that for each $x \in \operatorname{dom} f$ there is exactly one $y$ with $(x, y) \in f$. We write $f(x)$ for this $y$. A function from $A$ to $B$, written $f \colon A \to B$, is a function $f$ with $\operatorname{dom} f = A$ and $\operatorname{ran} f \subseteq B$.
:::

::: lean def:zrel-function
:::

The condition says that no two pairs of $f$ have the same first coordinate and different second coordinates. @fig:zrel-function-graph shows it for a small function: in the grid of $A \times B$, each column has exactly one point of $f$.

::: figure fig:zrel-function-graph {fig=f3-zrel-function-graph width=0.9}
A function as a set of pairs. Left: the function $f \colon \{1, 2, 3\} \to \{x, y\}$ with $f(1) = x$, $f(2) = y$ and $f(3) = x$, as arrows. Right: the same function as the set $f = \{(1, x), (2, y), (3, x)\}$, three of the six points of $A \times B$. Each column holds exactly one filled point, which is the condition of @def:zrel-function.
:::

The set $f$ fixes the domain $A$ but not the codomain $B$: the function above is also a function from $\{1, 2, 3\}$ to $\{x, y, z\}$. When the codomain matters, for example to say that $f$ is surjective, we name it with the function, as in "$f \colon A \to B$ is surjective".

Two functions $f$ and $g$ are equal when they are equal as sets. By extensionality this holds when they have the same domain and $f(x) = g(x)$ for each $x$ in it. The composition $g \circ f$, the inverse of a bijection and the restriction $f \restriction C$ of Section 2.2 are functions when $f$ and $g$ are, with the values of F1.

## The set of all functions

::: proposition prop:zrel-functions-set (The functions from A to B form a set)
For all sets $A$ and $B$ there is exactly one set $B^A$ whose elements are the functions from $A$ to $B$.
:::

::: proof
Each function $f \colon A \to B$ is a set of pairs $(x, y)$ with $x \in A$ and $y \in B$, so $f \subseteq A \times B$ and $f \in \mathcal{P}(A \times B)$. "$f$ is a function from $A$ to $B$" is a formula with the parameters $A$ and $B$. Separation gives
$$ B^A = \{f \in \mathcal{P}(A \times B) : f \text{ is a function from } A \text{ to } B\} . $$
Extensionality gives uniqueness.
:::

::: lean prop:zrel-functions-set
:::

::: example ex:zrel-small-exponents (Small sets of functions)
1. Let $A = B = \{0, 1\}$. There are four functions from $A$ to $B$: $\{(0, 0), (1, 0)\}$, $\{(0, 0), (1, 1)\}$, $\{(0, 1), (1, 0)\}$ and $\{(0, 1), (1, 1)\}$. So $B^A$ has $2^2 = 4$ elements.
2. For each $B$, the empty set is a function from $\emptyset$ to $B$: it is a set of pairs, its domain is $\emptyset$, and the condition on its elements holds since there are none. It is the only one, so $B^{\emptyset} = \{\emptyset\}$.
3. For $A \ne \emptyset$ there is no function from $A$ to $\emptyset$, since an element of $A$ has no value. So $\emptyset^A = \emptyset$.
:::

The notation $B^A$ fits the count of F1: if $A$ has $m$ elements and $B$ has $n$ elements, then $B^A$ has $n^m$ elements. With the natural numbers of Section 2.4, $2 = \{0, 1\}$, so $2^A$ is the set of the functions from $A$ to $\{0, 1\}$. Such a function is the indicator of the subset $\{x \in A : f(x) = 1\}$, which gives the bijection between $2^A$ and $\mathcal{P}(A)$ that F1 used to count subsets.

## Families, unions and products

An indexed family $(A_i)_{i \in I}$ of F1 is now a function $i \mapsto A_i$ with domain $I$. Its union is the union of the range of the function:
$$ \bigcup_{i \in I} A_i = \textstyle\bigcup \{A_i : i \in I\} , $$
which is a set by the axiom of union. Its product is the set of the functions that pick one element from each $A_i$:
$$ \prod_{i \in I} A_i = \{f \in (\textstyle\bigcup_{i \in I} A_i)^I : f(i) \in A_i \text{ for each } i \in I\} . $$
It is a set by @prop:zrel-functions-set and separation. For $I = \{0, 1\}$ the product is a set of functions $f$ with $f(0) \in A_0$ and $f(1) \in A_1$, and the map $f \mapsto (f(0), f(1))$ is a bijection onto $A_0 \times A_1$. So the two products agree up to this bijection. A sequence $(a_0, a_1, \dots)$ is a function with domain $\omega$, and a list of length $n$ is a function with domain $n = \{0, \dots, n - 1\}$.

Is the product of nonempty sets nonempty? For finitely many sets, yes: choose an element of each set, one at a time, and the axioms give the function. For an infinite family, an element of the product is a function that picks an element from each $A_i$ with no rule, and ZF cannot always prove that one exists. The axiom of choice (@def:zfc-choice) says that it does.

With choice the answer is yes. Let $\mathcal{F} = \{A_i : i \in I\}$, a set of nonempty sets. The axiom of choice gives a function $c$ with domain $\mathcal{F}$ and $c(X) \in X$ for each $X \in \mathcal{F}$. Then
$$ f = \{(i, y) \in I \times \textstyle\bigcup_{i \in I} A_i : y = c(A_i)\} $$
is a function with $f(i) = c(A_i) \in A_i$, so $f$ is an element of the product.

Chapter 7 proves the converse: if each product of nonempty sets is nonempty, then the axiom of choice holds. So "each product of nonempty sets is nonempty" is one more form of the axiom of choice.

## Functions given by formulas

In practice a function is often given by a formula: $f(x)$ is the one $y$ with $\psi(x, y)$. If we know a set $B$ that contains all the values, separation gives $f = \{(x, y) \in A \times B : \psi(x, y)\}$. If we know no such $B$, the axiom of replacement (@def:zfc-replacement) gives the set of the values, and then the same step works. This is why the recursions of Section 2.5 and of Chapter 4 need replacement when their values do not lie in one set given in advance.

::: check chk:zrel-functions
1. Is $\{(0, 1), (1, 1), (0, 0)\}$ a function? Is $\{(0, 1), (1, 1)\}$?
2. How many elements does $\{0, 1, 2\}^{\{0, 1\}}$ have? List two of them as sets of pairs.
3. Write the product $\prod_{i \in \{0, 1\}} A_i$ for $A_0 = \{0\}$ and $A_1 = \{0, 1\}$.
:::
