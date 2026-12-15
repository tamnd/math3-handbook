---
title: Other famous expansions
---

The expansions of quadratic irrationals repeat. Other numbers can have a clear pattern, no known pattern, or the pattern of a typical number.

## The number $e$

Euler found the expansion of $e$ in the same paper of 1737 in which he studied periodic expansions [@euler1744]:
$$
e = [2; 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, \dots] ,
$$
with the partial quotients $1, 2k, 1$ for $k = 1, 2, 3, \dots$. We state it without proof. The expansion is infinite, so $e$ is irrational. It is not periodic, so by @prop:cfr-euler-periodic and @thm:cfr-lagrange-periodic, $e$ is not a quadratic irrational either. Its convergents $2, 3, \frac83, \frac{11}{4}, \frac{19}{7}, \frac{87}{32}, \dots$ approach $e = 2.71828\dots$ quickly.

## The number $\pi$

No pattern is known in $\pi = [3; 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, \dots]$. The Go tests compute these terms from a 50-digit value of $\pi$. A value with 50 correct digits fixes the first few dozen partial quotients, since the error of $p_n/q_n$ falls like $1/q_n^2$.

The first proof that $\pi$ is irrational also used continued fractions, though not simple ones. In a paper to the Berlin Academy of 1768, Lambert expanded $\tan x$ as a continued fraction. He proved from it that $\tan x$ is irrational for each rational $x \neq 0$ [@oconnor2004l]. Since $\tan(\pi/4) = 1$ is rational, $\pi/4$ is irrational, and so is $\pi$. Niven gave a short proof of one page in 1947 (@exr:cfr-niven).

## A typical number

What do the partial quotients of a typical number look like? @fig:cfr-gauss-kuzmin counts them for 10 000 numbers drawn at random, 20 partial quotients each. About 41 percent are 1, about 17 percent are 2, and large values are rare.

::: figure fig:cfr-gauss-kuzmin {fig=t1-cfr-gauss-kuzmin width=0.95}
The share of partial quotients equal to $k$ among the first 20 partial quotients of 10 000 random numbers (bars), and the Gauss-Kuzmin law $\log_2\bigl(1 + \frac{1}{k(k + 2)}\bigr)$ (dots), for $k = 1, \dots, 10$.
:::

The bars follow a law that Gauss found in 1800. He stated it in a letter to Laplace in 1812 [@knuth1997], and Kuzmin proved it in 1928 [@kuzmin1932].

::: proposition prop:cfr-gauss-kuzmin (The Gauss-Kuzmin law)
For a random $x$ drawn uniformly from $(0, 1)$, the probability that $a_n = k$ tends to $\log_2\bigl(1 + \frac{1}{k(k + 2)}\bigr)$ as $n \to \infty$.
:::

The values are $0.415$ for $k = 1$, $0.170$ for $k = 2$ and $0.093$ for $k = 3$. They sum to 1, since the sum over $k \leq K$ telescopes to $\log_2 \frac{2(K + 1)}{K + 2}$. The law holds for almost all $x$, but not for the quadratic irrationals, whose partial quotients are bounded, nor for $e$. For $\pi$ nobody knows.

::: check chk:cfr-famous
1. Compute the convergents of $e$ up to $\frac{87}{32}$ from the expansion.
2. Why does the expansion of $e$ show that $e$ is not a root of $A x^2 + B x + C$ with integers $A, B, C$, not all 0?
3. Check that the Gauss-Kuzmin values for $k = 1, 2, 3$ sum to $\log_2 \frac{8}{5}$.
:::
