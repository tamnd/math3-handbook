---
title: Functions as rules and as graphs
---

A vending machine takes a code, such as B4, and gives one product. Each code gives exactly one product, and the same code always gives the same product. Two codes may give the same product, and some products may not be in the machine at all. This is the idea of a function. In this section we make it precise in two ways: as a rule, and as a set of pairs.

## The definition

::: definition def:function (Function)
Let $A$ and $B$ be sets. A **function** $f$ from $A$ to $B$ is a rule that assigns to each element $a$ of $A$ exactly one element $f(a)$ of $B$. We write $f \colon A \to B$. The set $A$ is the **domain** of $f$, and the set $B$ is the **codomain** of $f$. The element $f(a)$ is the value of $f$ at $a$, or the image of $a$.
:::

::: lean def:function
:::

Two conditions hide in the words "to each element exactly one". Each element of $A$ must get a value: no input is left out. And each element of $A$ gets only one value: the rule never gives a choice. We also say that $f$ maps $a$ to $f(a)$, and we write $a \mapsto f(a)$. So the squaring rule of @fig:arrow-diagram is the function
$$ f \colon \{-2, -1, 0, 1, 2\} \to \{0, 1, 2, 3, 4\}, \qquad x \mapsto x^2 . $$
In this book the words **map** and mapping mean the same as "function".

::: example ex:fun-first-functions (Functions of many kinds)
1. $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 2x + 1$. Each real number $x$ gives one real number $2x + 1$.
2. $g \colon \mathbb{Z} \to \{0, 1\}$, where $g(n) = 0$ for even $n$ and $g(n) = 1$ for odd $n$. The rule is given in two cases, and the cases do not overlap.
3. $L \colon W \to \mathbb{N}$, where $W$ is the set of English words and $L(w)$ is the number of letters of $w$. So $L(\text{set}) = 3$.
4. $s \colon \mathcal{P}(\{1, 2, 3\}) \to \{0, 1, 2, 3\}$, $s(S) = \lvert S \rvert$. The inputs are sets, and the outputs are numbers.
5. $p \colon \mathbb{R}^2 \to \mathbb{R}$, $p(x, y) = x$. The inputs are points of the plane. We write $p(x, y)$ instead of $p((x, y))$.
:::

## When a rule is not a function

A formula does not make a function until we fix its domain and codomain. The same formula can fail in either of the two ways.

::: example ex:fun-not-functions (Rules that are not functions)
1. The rule $x \mapsto 1/x$ from $\mathbb{R}$ to $\mathbb{R}$ gives no value at $x = 0$. It is a function from $\mathbb{R} \setminus \{0\}$ to $\mathbb{R}$.
2. The rule $x \mapsto \sqrt{x}$ from $\mathbb{R}$ to $\mathbb{R}$ gives no value at $x = -1$. It is a function from $[0, \infty)$ to $\mathbb{R}$.
3. The rule $x \mapsto x - 5$ from $\mathbb{N}$ to $\mathbb{N}$ gives $-3 \notin \mathbb{N}$ at $x = 2$. The value must lie in the codomain, so this is not a function from $\mathbb{N}$ to $\mathbb{N}$. It is a function from $\mathbb{N}$ to $\mathbb{Z}$.
4. "Send $y$ to a number $x$ with $x^2 = y$" from $[0, \infty)$ to $\mathbb{R}$ gives two choices at $y = 4$, namely $2$ and $-2$. This rule does not say which one to take. If we say "the number $x \geq 0$ with $x^2 = y$", we get the function $y \mapsto \sqrt{y}$.
:::

@fig:not-a-function shows the two faults. In an arrow diagram, a function has exactly one arrow out of each element of the domain. Two arrows out of one element break the rule, and so does an element with no arrow.

::: figure fig:not-a-function {fig=f1-not-a-function width=0.95}
Three pictures that are not functions. (a) Two arrows leave the element 2. (b) No arrow leaves the element 3. (c) The circle $x^2 + y^2 = 1$ is not the graph of a function of $x$: the dashed vertical line $x = \tfrac12$ meets it twice.
:::

## The graph of a function

In school you drew a function as a curve in the plane. The curve is the set of the points $(x, f(x))$. We take this set as a second description of the function.

::: definition def:graph-of-function (Graph)
The **graph** of a function $f \colon A \to B$ is the set of pairs
$$ \Gamma_f = \{(a, f(a)) \mid a \in A\} , $$
a subset of the Cartesian product $A \times B$.
:::

::: lean def:graph-of-function
:::

A subset $G$ of $A \times B$ is the graph of a function from $A$ to $B$ exactly when each $a \in A$ is the first entry of exactly one pair in $G$. For $A = B = \mathbb{R}$ this is the vertical line test of school: each vertical line $x = a$ meets the curve exactly once. @fig:function-graph shows the test for $f(x) = x^2 - 1$, and part (c) of @fig:not-a-function shows a curve that fails it.

::: figure fig:function-graph {fig=f1-function-graph width=0.48}
The graph of $f(x) = x^2 - 1$ on $[-2, 2]$. The dashed vertical line $x = 1.5$ meets the graph at exactly one point, $(1.5, 1.25)$. Each vertical line over the domain does the same.
:::

The graph holds all the information of the function. If you know $\Gamma_f$ and an element $a$, then $f(a)$ is the second entry of the one pair in $\Gamma_f$ that starts with $a$. For this reason many books define a function from $A$ to $B$ as a subset of $A \times B$ with exactly one pair for each element of $A$. That definition uses only sets and pairs, and it answers the question "what is a rule?" without new words. In this book you can use either view: a rule when you compute, and a set of pairs when you prove.

## Equal functions

When are two functions the same? A function consists of its domain, its codomain and its values. So we agree on the following rule.

::: proposition prop:fun-equal-functions (Equal functions)
Two functions $f \colon A \to B$ and $g \colon A \to B$ with the same domain and the same codomain are equal if and only if $f(a) = g(a)$ for each $a \in A$.
:::

::: proof
If $f = g$, then $f$ and $g$ give the same value at each $a$. Conversely, suppose that $f(a) = g(a)$ for each $a \in A$. Then the pairs $(a, f(a))$ and $(a, g(a))$ are equal for each $a$, so $\Gamma_f = \Gamma_g$, and the two functions have the same graph. They also have the same domain and codomain, so they are the same function.
:::

::: lean prop:fun-equal-functions
:::

So the way we write a rule does not matter. The functions $f(x) = (x + 1)^2$ and $g(x) = x^2 + 2x + 1$ from $\mathbb{R}$ to $\mathbb{R}$ are equal, since the two formulas agree at each $x$. To prove that two functions are not equal, it is enough to find one $a$ with $f(a) \neq g(a)$. This is a counterexample, as in Chapter 3.

## The range

Not every element of the codomain needs to be a value. The squaring function of @fig:arrow-diagram never takes the values 2 and 3.

::: definition def:fun-range (Range)
The **range** of a function $f \colon A \to B$ is the set of its values,
$$ f(A) = \{f(a) \mid a \in A\} = \{b \in B \mid b = f(a) \text{ for some } a \in A\} . $$
It is a subset of the codomain $B$.
:::

::: lean def:fun-range
:::

To show that some $b$ lies in the range, you find an $a$ with $f(a) = b$. To show that $b$ is not in the range, you prove that no $a$ works.

::: example ex:fun-range-examples (Ranges)
1. For $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x^2 - 1$, the range is $[-1, \infty)$. Each value satisfies $x^2 - 1 \geq -1$, since $x^2 \geq 0$. Conversely, for $y \geq -1$ the number $x = \sqrt{y + 1}$ gives $f(x) = y$.
2. For $g \colon \mathbb{Z} \to \mathbb{Z}$, $g(n) = 2n$, the range is the set of even integers. The number 3 is not in the range: $2n = 3$ would give $n = \tfrac32 \notin \mathbb{Z}$.
3. For $s(S) = \lvert S \rvert$ on $\mathcal{P}(\{1, 2, 3\})$, the range is all of $\{0, 1, 2, 3\}$.
:::

The codomain is part of the function, while the range is computed from it. Two functions with the same rule and the same domain but with different codomains are different functions by our agreement. The difference matters in @sec:injective-surjective, where we ask whether the range fills the codomain.

::: check chk:fun-rules
1. Is $x \mapsto x^2$ a function from $\{-1, 0, 1\}$ to $\{0, 1\}$? Is $x \mapsto x + 1$ a function from $\{0, 1, 2\}$ to $\{0, 1, 2\}$?
2. Which of these subsets of $\{1, 2\} \times \{a, b\}$ is the graph of a function from $\{1, 2\}$ to $\{a, b\}$: $\{(1, a), (2, a)\}$, $\{(1, a), (1, b)\}$, $\{(1, b)\}$?
3. Find the range of $h \colon \mathbb{R} \to \mathbb{R}$, $h(x) = 3 - x^2$.
:::
