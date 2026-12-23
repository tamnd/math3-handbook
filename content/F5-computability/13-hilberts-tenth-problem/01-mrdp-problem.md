---
title: The problem
---

This section states Hilbert's problem, fixes the unknowns to range over $\mathbb{N}$, and defines the sets that polynomial equations describe.

## Hilbert's question

The tenth of the problems that Hilbert posed in Paris in 1900 concerns a Diophantine equation with any number of unknowns and integer coefficients [@hilbert1902b]. Hilbert asked for "a process according to which it can be determined by a finite number of operations whether the equation is solvable in rational integers". In our words, he wanted an algorithm that takes a polynomial $p(x_1, \dots, x_k)$ with integer coefficients and decides whether $p = 0$ has a solution in $\mathbb{Z}^k$. Hilbert expected a positive answer, and a negative one needed the notion of algorithm of Chapters 1 to 6.

In this chapter every polynomial has integer coefficients, and the unknowns range over $\mathbb{N}$ unless we say otherwise. The two versions of the problem are equivalent. The equation $p = 0$ has a solution in $\mathbb{Z}$ exactly when the product of the $2^k$ polynomials $p(\pm x_1, \dots, \pm x_k)$ has a zero in $\mathbb{N}$. Conversely, $p = 0$ has a solution in $\mathbb{N}$ exactly when $p(y_1^2 + z_1^2 + u_1^2 + v_1^2, \dots) = 0$ has one in $\mathbb{Z}$, since the sums of four squares are the natural numbers (@thm:sqs-four-squares). So a method for one version gives a method for the other.

## Diophantine sets

::: definition def:mrdp-diophantine (Diophantine set)
A set $S \subseteq \mathbb{N}^n$ is a **Diophantine set** if there is a polynomial $p(a_1, \dots, a_n, x_1, \dots, x_k)$ with integer coefficients such that for every $a \in \mathbb{N}^n$
$$ a \in S \iff p(a, x) = 0 \text{ for some } x \in \mathbb{N}^k . $$
For $n \ge 2$ we also say Diophantine relation. The $a_i$ are the parameters and the $x_j$ the unknowns.
:::

::: lean def:mrdp-diophantine
:::

Four examples, with unknowns in $\mathbb{N}$:

1. $a$ is composite if and only if $a = (x_1 + 2)(x_2 + 2)$ for some $x_1, x_2$.
2. $a \le b$ if and only if $a + x_1 = b$, and $a < b$ if and only if $a + x_1 + 1 = b$, for some $x_1$.
3. $a \mid b$ if and only if $b = a x_1$ for some $x_1$.
4. $a$ is not a square if and only if $x_1^2 < a < (x_1 + 1)^2$ for some $x_1$, that is, $a = x_1^2 + x_2 + 1$ and $(x_1 + 1)^2 = a + x_3 + 1$ for some $x_1, x_2, x_3$.

The last example uses two equations. Over $\mathbb{N}$, as over $\mathbb{Z}$, $p = 0$ and $q = 0$ hold together exactly when $p^2 + q^2 = 0$. @fig:mrdp-examples shows the first example.

::: figure fig:mrdp-examples {fig=f5-mrdp-examples width=1.0}
The composites as the values of $(x_1 + 2)(x_2 + 2)$. Left: the value at each point $(x_1, x_2)$ with $x_1, x_2 \le 6$. Right: the numbers up to $40$, with the values at the points with $x_1, x_2 \le 18$ marked. They are exactly the composites, since a composite up to $40$ has a factor pair with both factors from $2$ to $20$.
:::

::: proposition prop:mrdp-closure (Closure properties)
1. If $R, S \subseteq \mathbb{N}^n$ are Diophantine, so are $R \cap S$ and $R \cup S$.
2. If $R \subseteq \mathbb{N}^{n + 1}$ is Diophantine, so is its projection $\{ a : (a, y) \in R \text{ for some } y \}$.
3. If $R \subseteq \mathbb{N}^m$ is Diophantine and $q_1, \dots, q_m$ are polynomials in $a_1, \dots, a_n$ with natural coefficients, then $\{ a : (q_1(a), \dots, q_m(a)) \in R \}$ is Diophantine.
:::

::: proof
Let $R$ be defined by $p(a, x) = 0$ and $S$ by $q(a, z) = 0$, with disjoint unknowns. Then $p^2 + q^2 = 0$ defines $R \cap S$, since a sum of squares is $0$ only when each square is, and $pq = 0$ defines $R \cup S$. For part 2, make $y$ an unknown. For part 3, put $q_i(a)$ in place of the $i$-th parameter of $p$.
:::

::: lean prop:mrdp-closure
:::

So a list of equations and conditions such as $a < b$ and $a \mid b$, joined by "and" and "or", with "for some" in front, defines a Diophantine relation.

## One equation of degree four

The degree can be made at most $4$. Write $p = p^+ - p^-$, with $p^+$ and $p^-$ of natural coefficients. Compute $p^+$ and $p^-$ step by step with $+$ and $\cdot$, and give each intermediate value a new unknown $u$, with an equation $u = v + w$, $u = v w$ or $u = c$ of degree at most $2$. Add the equation that the two final unknowns are equal. These equations hold exactly when the new unknowns have their intended values and $p = 0$. The sum of their squares has degree at most $4$.

::: check chk:mrdp-problem
1. Write the even numbers and the numbers $a \equiv 1 \pmod 3$ as Diophantine sets.
2. Show that $\{ (a, b) : a \ne b \}$ is Diophantine.
3. Why does the first example use $x_1 + 2$ and not $x_1$?
:::
