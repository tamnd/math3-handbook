---
title: Exercises
---

::: exercise exr:tfm-state-matrices {level=1}
1. Write the transfer matrix of the words in 0 and 1 that have no factor 00, and count those of length 3.
2. Write the transfer matrix of the words in $a$, $b$ and $c$ in which $a$ is never followed by $b$, with the last letter as the state. Count those of length 3 by the matrix, and again by removing the words that contain $ab$.
:::

::: exercise exr:tfm-pay-twenty {level=1 compute=true}
1. Find the number of ways to pay 20 with coins of 1, 2 and 5 from @eq:tfm-coins, by counting the ways with $j$ coins of 5 for $j = 0, \dots, 4$.
2. Compare with the integer nearest to $(n + 4)^2/20$, as in @sec:tfm-rational.
:::

::: exercise exr:tfm-domino-two-six {level=1}
1. How many domino tilings does the $2 \times 6$ strip have?
2. How many of them have exactly two upright dominoes?
3. Write the walk of states of the tiling with two flat dominoes on the left and the rest upright.
:::

::: exercise exr:tfm-no-three-ones {level=2 lean=true}
Let $b_n$ be the number of words of length $n$ in 0 and 1 with no three adjacent ones.

1. Use the states 0, 1 and 2, the number of ones at the end of the word, to write a transfer matrix.
2. Show that $\sum_n b_n x^n = (1 + x + x^2)/(1 - x - x^2 - x^3)$, and compute $b_n$ for $n \le 7$.
:::

::: exercise exr:tfm-cyclic-words {level=2}
A cyclic word of length $n$ is a word $a_1 \cdots a_n$ in which $a_n$ also counts as adjacent to $a_1$.

1. Show that the number of cyclic words of length $n$ in 0 and 1 with no two adjacent ones is $\operatorname{tr}(A^n)$ for the matrix of @fig:tfm-state-graph.
2. Use @thm:tfm-cycle-trace to show that this number is the Lucas number $L_n = \varphi^n + (-1/\varphi)^n$, with $L_1 = 1$ and $L_2 = 3$.
:::

::: exercise exr:tfm-multiples-of-three {level=2 lean=true}
Read a word in 0 and 1 as a number in base 2, with the first letter as the highest digit.

1. Build a finite automaton with the states 0, 1 and 2, the remainder modulo 3 of the number read so far, that accepts the multiples of 3.
2. Show that the number of words of length $n$ that it accepts is $(2^n + 2)/3$ for even $n$ and $(2^n + 1)/3$ for odd $n$.
:::

::: lean exr:tfm-multiples-of-three
:::

::: exercise exr:tfm-short-patterns {level=2}
1. Find the correlation polynomials of 010 and 011.
2. Find the generating functions of the binary words that avoid each, and their first eight coefficients.
3. Show that the words of length $n$ that avoid 011 are $F_{n+3} - 1$ in number.
:::

::: exercise exr:tfm-path-walks {level=2}
Let $A$ be the adjacency matrix of the path with the vertices 1, 2 and 3.

1. Compute $\det(I - xA)$ and the entry $(1, 3)$ of $(I - xA)^{-1}$ by @prop:tfm-cramer-entries.
2. Deduce the number of walks of length $n$ from 1 to 3.
:::

::: exercise exr:tfm-kasteleyn-small {level=2 compute=true}
1. Evaluate @eq:tfm-kasteleyn for the $3 \times 4$ and $4 \times 4$ boards.
2. Run `Domino` of `examples/D2/transfer` for the same boards and for the $6 \times 6$ board, and compare with @eq:tfm-kasteleyn.
:::

::: exercise exr:tfm-converse {level=3}
Let $f$ be a quasipolynomial of period $N$ and degree $d$.

1. Show that $\sum_n n^j y^n$ is a quotient of polynomials with the denominator $(1 - y)^{j+1}$.
2. Put $y = x^N$ and deduce that $\sum_n f(n) x^n = P(x)/(1 - x^N)^{d+1}$ with $\deg P < N(d + 1)$.
:::

::: exercise exr:tfm-domino-three-formula {level=3 compute=true}
1. Use @eq:tfm-domino-3n to show that the number of tilings of the $3 \times 2k$ strip is
$$ t_{2k} = \frac{(3 + \sqrt 3)(2 + \sqrt 3)^k + (3 - \sqrt 3)(2 - \sqrt 3)^k}{6} . $$
2. Deduce that $t_{2k}$ is the integer nearest to $(3 + \sqrt 3)(2 + \sqrt 3)^k / 6$, and check this for $k \le 5$.
:::

::: exercise exr:tfm-waiting-bounds {level=3}
1. Show that the mean waiting time of @prop:tfm-waiting-time for a binary pattern of length $k$ lies between $2^k$ and $2^{k+1} - 2$.
2. Which patterns attain each bound?
3. List the waiting times of the eight patterns of length 3, and find the even number between the bounds that is not attained.
:::

::: exercise exr:tfm-frobenius {level=3}
Let $a$ and $b$ be positive integers with $\gcd(a, b) = 1$.

1. Show that each integer $n$ can be written as $n = ia + jb$ with $0 \le i < b$ in one way.
2. Deduce that $n$ can be paid with coins $a$ and $b$ exactly when $j \ge 0$ in that form.
3. Show that $ab - a - b$ cannot be paid and that each larger integer can.
:::

::: exercise exr:tfm-penney-replies {level=3 compute=true}
1. Use @cor:tfm-penney to find the odds of the reply $\bar b a b$ against each pattern $abc$ of length 3.
2. Show that no pattern of length 3 beats all the others, and that the odds of the best reply are always at least $2 : 1$.
:::

::: exercise exr:tfm-overlaps {level=4 source=guibasodlyzko1981}
Guibas and Odlyzko compared the numbers of words that avoid two patterns of the same length.

1. Show that two patterns with the same correlation polynomial are avoided by the same number of words of each length.
2. Read the correlation polynomial $c_w$ at $x = 1/2$ as a binary number. Show that if $c_u(1/2) > c_v(1/2)$, then for large $n$ more words of length $n$ avoid $u$ than $v$.
:::

::: exercise exr:tfm-kasteleyn-entropy {level=4 source=kasteleyn1961}
Let $T_n$ be the number of domino tilings of the $2n \times 2n$ board.

1. Write $\log T_n$ from @eq:tfm-kasteleyn as a double sum, and show that $(\log T_n)/(4n^2)$ tends to $\frac{1}{\pi^2} \int_0^{\pi/2} \int_0^{\pi/2} \log(4 \cos^2 s + 4 \cos^2 t) \, ds \, dt$.
2. Use the value $G/\pi$ of the integral, with Catalan's constant $G$, to compare $T_4^{1/64}$ with $e^{G/\pi}$.
:::

::: exercise exr:tfm-cospectral {level=4 source=stanley2012}
1. Show that two graphs whose adjacency matrices have the same characteristic polynomial have the same number of closed walks of each length.
2. Show that the star $K_{1,4}$ and the cycle $C_4$ with an extra isolated vertex have the same characteristic polynomial, though they are not isomorphic.
3. Do they have the same number of walks of length $n$ in total?
:::
