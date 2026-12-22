---
title: A curve without an ambient space
---

What is left of a projective curve when we forget the space around it? The points are left. The closed sets are left: they are the finite sets and the whole curve. And on each open set the regular functions are left. The claim of this chapter is that this is enough.

## The line, from two pages

Let $U_0$ and $U_1$ be the affine pieces $x_0 \ne 0$ and $x_1 \ne 0$ of $\mathbb{P}^1$, with the coordinates $t = x_1/x_0$ and $s = x_0/x_1$. Every point of $\mathbb{P}^1$ is on a page, and a point with $t \ne 0$ is on both pages, with $s = 1/t$. A regular function on $\mathbb{P}^1$ is a pair of polynomials $f(t)$ and $g(s)$ that agree on the overlap, so $f(t) = g(1/t)$. The left side has no negative powers of $t$, and the right side has no positive ones. So both are the same constant. We proved this in Chapter 3 with the forms of $\mathbb{P}^1$ (@cor:mrat-constant). This time we used the two pages and the rule $s = 1/t$, and nothing else.

::: example ex:vspc-origins (Two gluings of the line)
Take two copies $X_1$ and $X_2$ of $\mathbb{A}^1$ with the coordinates $t$ and $s$. In both copies let the open set be the line without its origin.

1. Glue by $s = 1/t$. A point $t \to 0$ on the first page is a point $s \to \infty$ on the second one. The two origins are far from each other, and the result is $\mathbb{P}^1$.
2. Glue by $s = t$. Each point $t \ne 0$ is on both pages at the same place, and only the two origins $o_1$ and $o_2$ are different. This is the *line with two origins*.

In the second space every open set that contains $o_1$ meets every open set that contains $o_2$. That is no surprise, since in the Zariski topology two nonempty open sets of a line always meet. But the regular functions cannot see the difference either. A function near $o_1$ is a quotient $a/b$ of polynomials with $b(0) \ne 0$. The same quotient is a function near $o_2$ with the same value. No function separates $o_1$ from $o_2$.
:::

On $\mathbb{P}^1$ any two different points are separated by a function that is regular at both. For the points $t = 0$ and $s = 0$ we can take $1/(1 + t) = s/(s + 1)$, with the values $1$ and $0$. A quasi-projective variety always has this property. Section 12.4 finds the condition on a gluing that excludes the second example.

::: check chk:vspc-opening
1. Glue two copies of $\mathbb{A}^1$ outside their origins by $s = 2/t$, for $\operatorname{char} k \ne 2$. Is the result isomorphic to $\mathbb{P}^1$?
2. Which pairs of polynomials $f(t)$, $g(s)$ agree on the overlap for the line with two origins?
3. The points of $\mathbb{P}^1$ with $t = 1$ and $t = 2$ are different. Find a function that is regular at both points and has different values there.
:::
