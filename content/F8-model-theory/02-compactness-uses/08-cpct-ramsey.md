---
title: Order in large sets
---

Color each pair of natural numbers red or blue. By @thm:club-ramsey there is an infinite set in which all pairs have the same color, whatever the rule of the coloring is. We need this theorem for larger subsets and for more colors, and we want to know what it says about finite sets.

## The infinite theorem

For a set $X$ and $k \geq 1$ let $[X]^k$ be the set of all subsets of $X$ with exactly $k$ elements. For a function $c$ on $[X]^k$, a set $H \subseteq X$ is *homogeneous* if $c$ is constant on $[H]^k$. The next theorem is the **infinite Ramsey theorem**.

::: theorem thm:cpct-infinite-ramsey (Ramsey's theorem for infinite sets)
Let $X$ be an infinite set, let $k, r \geq 1$, and let $c \colon [X]^k \to \{1, \dots, r\}$. Then $X$ has an infinite homogeneous subset.
:::

::: proof
We use induction on $k$. For $k = 1$ the function $c$ colors the elements of $X$. An infinite set is not the union of $r$ finite sets, so infinitely many elements have the same color.

Let the theorem hold for $k$, and let $c \colon [X]^{k + 1} \to \{1, \dots, r\}$. We choose elements $x_0, x_1, \dots$ and infinite sets $X = X_0 \supseteq X_1 \supseteq \cdots$. If $X_i$ is given, choose $x_i \in X_i$, and color the subsets $s$ of $X_i \setminus \{x_i\}$ with $k$ elements by
$$ c_i(s) = c(\{x_i\} \cup s) . $$
By the induction hypothesis there is an infinite set $X_{i + 1} \subseteq X_i \setminus \{x_i\}$ on which $c_i$ has one constant value $d_i$.

The $x_i$ are different, and $x_j \in X_{i + 1}$ for all $j > i$. One color $d$ is equal to $d_i$ for infinitely many $i$. Let $H = \{x_i : d_i = d\}$. Take $k + 1$ elements of $H$, and let $x_i$ be the one with the least index. The others form a set $s \subseteq X_{i + 1}$. So the color is $c_i(s) = d_i = d$.
:::

::: lean thm:cpct-infinite-ramsey
:::

::: example ex:cpct-divides (Divides, or does not divide)
Let $X = \{2, 3, 4, \dots\}$ and color a pair $x < y$ by the answer to the question "does $x$ divide $y$?". @fig:cpct-ramsey shows three steps of the proof. We take $x_0 = 2$. The multiples of 2 are infinitely many, and so are the odd numbers. We decide for the odd numbers, so $d_0$ is "no". Next we take the least number that is left and remove its multiples, and so on. This is the sieve of Eratosthenes, and $x_0, x_1, x_2, \dots$ are the prime numbers. No prime divides another one, so $H$ is the set of all primes. If we keep the multiples in each step, we get $2, 4, 8, 16, \dots$ and the color "yes". The theorem promises one of the colors, and here both occur.
:::

::: figure fig:cpct-ramsey {fig=f8-cpct-ramsey width=0.95}
Three steps with the coloring by "divides". Each row shows the part below 32 of an infinite set $X_i$. The first number of the row is $x_i$, in the circle. The numbers that it divides are removed in the next row. The number in a circle has the color "no" with all numbers in the rows below.
:::

## The finite theorem

::: corollary cor:cpct-finite-ramsey (Ramsey's theorem for finite sets)
For all $k, r, m \geq 1$ there is a number $n$ such that for each set $X$ with at least $n$ elements, each $c \colon [X]^k \to \{1, \dots, r\}$ has a homogeneous set with $m$ elements.
:::

::: proof
We can assume $m \geq k$, since a subset of a homogeneous set is homogeneous. Suppose that there is no such $n$. A set with a bad coloring has subsets of each smaller size, and the coloring is bad on these too. So for each $n$ there is a coloring of $[\{1, \dots, n\}]^k$ without a homogeneous set of $m$ elements.

*Step 1, the new symbols.* Take constants $a_1, a_2, \dots$ and predicates $P_1, \dots, P_r$ with $k$ places.

*Step 2, the sentences.* Let $\Sigma$ say that the $a_i$ are different, and that for all $i_1 < \dots < i_k$ exactly one of $P_1, \dots, P_r$ is true of $(a_{i_1}, \dots, a_{i_k})$. For all $i_1 < \dots < i_m$ and each color $j$ let it say that $P_j$ is not true of all increasing $k$-tuples from $a_{i_1}, \dots, a_{i_m}$.

*Step 3, a finite part.* It mentions only constants among $a_1, \dots, a_n$ for some $n$.

*Step 4, a model of the finite part.* Take the universe $\{1, \dots, n\}$, let $a_i$ be $i$, and read the $P_j$ from a coloring without a homogeneous set of $m$ elements.

By compactness $\Sigma$ has a model. It gives a coloring of $[\mathbb{N}_{\geq 1}]^k$ with $r$ colors: the color of $\{i_1 < \dots < i_k\}$ is the $j$ for which $P_j$ is true. It has no homogeneous set with $m$ elements, against @thm:cpct-infinite-ramsey.
:::

::: lean cor:cpct-finite-ramsey
:::

The proof shows that $n$ exists, but it gives no bound, not even for $k = r = 2$ and $m = 3$, where $n = 6$ is the least number. D4 proves bounds by a count. F13 studies a small change of the finite statement, due to Paris and Harrington, for which Peano arithmetic has no proof at all.

::: check chk:cpct-ramsey

1. Color a pair $x < y$ in $\mathbb{N}$ by the last binary digit of $x + y$. Find an infinite homogeneous set for each color for which there is one.
2. Where does the proof of @thm:cpct-infinite-ramsey use that there are finitely many colors?
3. Show that five points are not enough for $k = r = 2$ and $m = 3$.
:::
