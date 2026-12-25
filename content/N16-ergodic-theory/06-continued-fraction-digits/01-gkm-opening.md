---
title: The digits of π
---

Take $x = \pi - 3 = 0.141593$. The whole part of $\frac1x$ is $7$, and the rest is $\frac1x - 7 = 0.062513$. Do the same with the rest, and so on. So the numbers $7, 15, 1, 292, \dots$ are read from the orbit of a map.

::: definition def:gkm-map (Gauss map)
The **Gauss map of continued fractions** is $G : [0, 1) \to [0, 1)$ with $G(0) = 0$ and
$$ Gx = \frac1x - \Big\lfloor \frac1x \Big\rfloor \qquad (0 < x < 1) . $$ {#eq:gkm-map}
For $0 < x < 1$ the first digit of $x$ is $a_1(x) = \lfloor 1/x \rfloor$. The digit $n$ is $a_n(x) = a_1(G^{n-1}x)$, as long as $G^{n-1}x \ne 0$.
:::

By @eq:gkm-map we have $x = \frac{1}{a_1 + Gx}$. We put this into itself again and again and get
$$ x = \cfrac{1}{a_1 + \cfrac{1}{a_2 + \cfrac{1}{\ddots + \cfrac{1}{a_n + G^n x}}}} . $$ {#eq:gkm-expansion}
This is the continued fraction of $x$, and we write $x = [0; a_1, a_2, a_3, \dots]$. The numbers $a_n$ are also called partial quotients. We say digits, since the map $G$ shifts them:
$$ G[0; a_1, a_2, a_3, \dots] = [0; a_2, a_3, a_4, \dots] . $$ {#eq:gkm-shift}

::: example ex:gkm-pi (The first digits of pi)
Start with $x = \pi - 3$. The orbit and the digits are:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $G^{n-1}x$ | 0.141593 | 0.062513 | 0.996594 | 0.003417 | 0.634591 |
| $a_n$ | 7 | 15 | 1 | 292 | 1 |

We count the digits of $\pi$ after the $3$, so $a_1 = 7$.
:::

## Which points have digits?

If $x$ is irrational, then so is $Gx$. The orbit never comes to $0$, and $x$ has infinitely many digits. If $x = \frac bd$ with whole numbers $0 < b < d$, then $Gx = \frac rb$, where $r$ is the rest of $d$ after the division by $b$. This is a step of Euclid's algorithm. The denominators get smaller, so some $G^n x$ is $0$ and the digits stop.

Let $X$ be the set of the irrational numbers in $(0, 1)$. The rational numbers are countable, so $m(X) = 1$. The map $G$ sends $X$ onto $X$, since $y \in X$ has the preimages $\frac{1}{k + y}$ with $k = 1, 2, \dots$ in $X$. Each sequence of positive integers belongs to exactly one $x \in X$ (@prop:gkm-expansion). So on $X$ the map $G$ is the shift @eq:gkm-shift on the sequences of digits.

## The questions

The first digit is $k$ for the $x$ in $(\frac{1}{k+1}, \frac1k]$, for $k = 1$ without the point $1$. So for a random $x$ the first digit is $1$ with the probability $\frac12$. But the share of the digit $1$ in @fig:gkm-opening is near $0.415$, not near $0.5$. The reason is that $G$ does not keep the length.

In 1812 Gauss gave the limit law of $G^n x$ in a letter to Laplace [@shallit1992]. Three questions follow from it. Which numbers have the shares of the law? How fast does the law of $G^n x$ come to its limit? How large do the digits get? The ergodic theorem answers the first question with "almost all".

The law does not hold for all numbers. The number $e$ is $[2; 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, \dots]$, and two thirds of its digits are $1$ [@euler1744].

::: check chk:gkm-opening
1. Compute the digits of $\frac{5}{13}$ with the map $G$. What happens at the end?
2. Let $a_1(x) = 3$. Between which numbers is $x$?
3. Find an $x$ with $Gx = x$ and $a_1(x) = 1$.
:::
