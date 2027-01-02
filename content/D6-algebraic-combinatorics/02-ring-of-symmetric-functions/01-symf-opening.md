---
title: Powers of three roots
---

The polynomial $x^3 - x - 1$ has one real root $a \approx 1.3247$ and two complex roots $b, c \approx -0.6624 \pm 0.5623\, i$. None of them is a rational number. Now add their powers:

$$ p_k = a^k + b^k + c^k . $$

@fig:symf-roots shows the roots and the first ten numbers $p_k$. The table is

$$ \begin{array}{c|cccccccccc} k & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ \hline p_k & 0 & 2 & 3 & 2 & 5 & 5 & 7 & 10 & 12 & 17 \end{array} $$

All of them are integers. There is a short reason for this. Each root $r$ satisfies $r^3 = r + 1$, so $r^k = r^{k-2} + r^{k-3}$ for $k \ge 3$. We add this over the three roots and get $p_k = p_{k-2} + p_{k-3}$. The start is also integral. Compare coefficients in $x^3 - x - 1 = (x - a)(x - b)(x - c)$:

$$ a + b + c = 0 , \qquad ab + ac + bc = -1 , \qquad abc = 1 . $$

So $p_0 = 3$ and $p_1 = 0$. Also $p_2 = (a + b + c)^2 - 2(ab + ac + bc) = 2$.

Now look at the indices $k \ge 2$ that divide $p_k$. They are $k = 2, 3, 5, 7$ in the table, and the recursion adds $p_{11} = 22$ and $p_{13} = 39 = 3 \cdot 13$. The numbers $4, 6, 8, 9, 10$ fail: $p_8 = 10$ is not a multiple of $8$, and $p_9 = 12$ is not a multiple of $9$. It looks as if $k$ divides $p_k$ exactly when $k$ is prime.

Half of this is true. If $q$ is a prime, then $q$ divides $p_q$. A program finds the first exceptions to the other half. It computes $p_k$ modulo $k$ for each $k$ with $2 \le k < 271441 = 521^2$, and only primes give the remainder $0$. But $271441$ divides $p_{271441}$, and $271441$ is not prime. @sec:symf-power-sums proves the true half and checks the exception.

Two facts stand behind the true half. The first one: $p_k$ is a polynomial in $a, b, c$ with integer coefficients that does not change when we exchange $a$, $b$ and $c$. Each such polynomial is a polynomial with integer coefficients in $a + b + c$, $ab + ac + bc$ and $abc$. These are, up to sign, the coefficients of the cubic, so its value is an integer. This is the fundamental theorem of @sec:symf-elementary. The second fact: in the expansion of $(a + b + c)^q$ for a prime $q$, all terms except $a^q + b^q + c^q$ have a coefficient divisible by $q$. So

$$ (a + b + c)^q - p_q = q \cdot g(a, b, c) $$

for a symmetric polynomial $g$ with integer coefficients. The value $g(a, b, c)$ is an integer by the first fact, and $a + b + c = 0$. So $q$ divides $p_q$.

The argument works for each monic polynomial with integer coefficients, of any degree. If $s$ is the sum of its roots and $p_q$ is the sum of their $q$-th powers, then $q$ divides $s^q - p_q$. So we want to prove such identities once, for any number of variables. This chapter builds a ring in which they live: its elements are symmetric "polynomials" in infinitely many variables $x_1, x_2, x_3, \dots$. An identity in this ring holds in $n$ variables for every $n$, once we put $x_i = 0$ for $i > n$.

::: check chk:symf-opening
1. Compute $p_{12}$ and $p_{14}$ from the table. Does $12$ divide $p_{12}$?
2. Let $u, v$ be the roots of $x^2 - x - 1$. Compute $u^k + v^k$ for $k = 1, \dots, 7$. Which of these $k$ divide the number?
3. Write $a^2 b + a^2 c + b^2 a + b^2 c + c^2 a + c^2 b$ in terms of $a + b + c$, $ab + ac + bc$ and $abc$. Hint: multiply $a + b + c$ by $ab + ac + bc$.
:::
