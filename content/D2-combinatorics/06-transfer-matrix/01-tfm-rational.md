---
title: Rational generating functions
---

A generating function is rational when it is a quotient $P(x)/Q(x)$ of two polynomials with $Q(0) \ne 0$. D1 proved that these are exactly the generating functions of the sequences that satisfy a linear recurrence with constant coefficients from some point on. This section recalls the result and studies the case where the roots of $Q$ are roots of unity. Then the coefficients are polynomials in $n$ that change with the residue of $n$, as in the count of the ways to pay an amount with coins.

## Recurrences and fractions

By @thm:gf-rational, a sequence $(a_n)$ satisfies $a_n = c_1 a_{n-1} + \dots + c_k a_{n-k}$ for $n \ge k$ exactly when its generating function is $P(x)/Q(x)$ with $Q(x) = 1 - c_1 x - \dots - c_k x^k$ and $\deg P < k$. If the rule holds only for $n \ge k + d$, the same proof gives $\deg P < k + d$. With partial fractions (@rem:gf-partial-fractions), D1 then wrote $a_n$ as a sum of terms $q_i(n) r_i^n$, one for each root $1/r_i$ of $Q$, where $q_i$ is a polynomial of degree less than the multiplicity of the root.

Two facts follow, and we use them throughout the chapter. The denominator $Q(x)$ gives the recurrence, so it is enough to know $Q$ and the first few terms. And the term with the largest $|r_i|$ decides the growth of $a_n$. The rest of the chapter finds $Q$ as a determinant, without writing the recurrence first.

## Quasipolynomials

Some counts are polynomials in $n$ that depend on the residue of $n$. The number of partitions of $n$ into at most two parts is $\lfloor n/2 \rfloor + 1$, which is $n/2 + 1$ for even $n$ and $n/2 + 1/2$ for odd $n$.

::: definition def:tfm-quasipolynomial (Quasipolynomial)
A function $f$ from the integers $n \ge 0$ to the complex numbers is a **quasipolynomial** if there are an integer $N \ge 1$ and polynomials $f_0, \dots, f_{N-1}$ with $f(n) = f_i(n)$ whenever $n \equiv i \pmod N$. The number $N$ is a period of $f$, and the largest degree of the $f_i$ is the degree of $f$.
:::

::: lean def:tfm-quasipolynomial
:::

A periodic function, such as $(-1)^n$ or $\zeta^n$ for a root of unity $\zeta$, is a quasipolynomial of degree 0. So are its products with polynomials, as $n (-1)^n$, and the sums of such products. The next theorem says that these are all the examples that a rational function can give.

::: theorem thm:tfm-quasipolynomial (Quasipolynomials and roots of unity) {lean="none: partial fractions over roots of unity, long"}
Let $A(x) = \sum_n a_n x^n = P(x)/Q(x)$, where $\deg P < \deg Q$ and each root of $Q$ is a root of unity. Then $a_n$ is a quasipolynomial. If $\zeta^N = 1$ for each root $\zeta$ of $Q$, then $N$ is a period. The degree is less than the largest multiplicity of a root of $Q$.
:::

::: proof
Since $Q(0) \ne 0$, each root of $Q$ is a number $1/r$, and $1/r$ is a root of unity exactly when $r$ is one. By @rem:gf-partial-fractions, $P/Q$ is a sum of terms $b/(1 - r x)^j$ with $j$ at most the multiplicity of the root $1/r$. By @eq:gf-negative-powers,
$$ [x^n] \frac{b}{(1 - r x)^j} = b \binom{n + j - 1}{j - 1} r^n . $$
Here $\binom{n + j - 1}{j - 1}$ is a polynomial in $n$ of degree $j - 1$, and $r^n$ depends only on $n$ modulo $N$, since $r^N = 1$. So each term, and hence $a_n$, is a quasipolynomial of period $N$ and degree less than the largest $j$.
:::

The converse holds as well: the generating function of a quasipolynomial of period $N$ and degree $d$ is $P(x)/(1 - x^N)^{d+1}$ with $\deg P < N(d + 1)$. @exr:tfm-converse asks for the proof.

## Paying with coins

By @prop:gf-change, the number of ways to pay $n$ with coins of the values $v_1, \dots, v_s$ is
$$ c(n) = [x^n] \frac{1}{(1 - x^{v_1}) (1 - x^{v_2}) \cdots (1 - x^{v_s})} . $$ {#eq:tfm-coins}
Each factor $1 - x^{v}$ has the roots $\zeta$ with $\zeta^v = 1$. So the roots of the denominator are roots of unity, and $N = \operatorname{lcm}(v_1, \dots, v_s)$ is a period by @thm:tfm-quasipolynomial. The root 1 is a root of each factor, so it has the multiplicity $s$, and no other root has more.

::: proposition prop:tfm-coin-problem (The coin problem) {lean="none: rests on the quasipolynomial theorem"}
The number $c(n)$ of ways to pay $n$ with coins of the values $v_1, \dots, v_s$ is a quasipolynomial in $n$ of period $\operatorname{lcm}(v_1, \dots, v_s)$ and degree at most $s - 1$. If the greatest common divisor of the values is 1, then
$$ c(n) = \frac{n^{s-1}}{(s - 1)! \, v_1 v_2 \cdots v_s} + (\text{a quasipolynomial of degree at most } s - 2) . $$ {#eq:tfm-coin-leading}
:::

::: proof
The first claim is @thm:tfm-quasipolynomial for @eq:tfm-coins. Let the values have the greatest common divisor 1, and let $\zeta \ne 1$ be a root of the denominator. If $\zeta^{v_i} = 1$ for each $i$, then $\zeta^g = 1$ for $g = \gcd(v_1, \dots, v_s) = 1$, since $g$ is a sum of integer multiples of the $v_i$, and $\zeta = 1$. So some factor does not vanish at $\zeta$, and $\zeta$ has a multiplicity at most $s - 1$. Its terms in the partial fractions have degree at most $s - 2$ in $n$. The root 1 gives the terms $b_j/(1 - x)^j$ for $j \le s$. Multiply the partial fractions by $(1 - x)^s$ and put $x = 1$: all terms but $b_s$ vanish. Since $1 - x^v = (1 - x)(1 + x + \dots + x^{v-1})$,
$$ b_s = \prod_{i=1}^{s} \frac{1}{1 + x + \dots + x^{v_i - 1}} \bigg|_{x = 1} = \frac{1}{v_1 \cdots v_s} , $$
and $[x^n] (1 - x)^{-s} = \binom{n + s - 1}{s - 1} = n^{s-1}/(s - 1)! + (\text{lower powers of } n)$.
:::

With the coins 1, 2 and 5 the leading term is $n^2/20$. @fig:tfm-coins draws the 10 ways to pay 10 as points of the plane. A way to pay is fixed by the numbers $e_2$ and $e_5$ of coins of 2 and 5, with $2e_2 + 5e_5 \le n$, and the rest is paid with coins of 1. So $c(n)$ counts the points of the integer lattice in a triangle of area $n^2/20$. In fact $c(n)$ is the integer nearest to $(n + 4)^2/20$ for each $n \ge 0$.

::: figure fig:tfm-coins {fig=d2-tfm-coins width=0.85}
The ways to pay 10 with coins of 1, 2 and 5, as the points $(e_2, e_5)$ with $2e_2 + 5e_5 \le 10$. The 10 points are coloured by the number of coins of 1 they leave, and the line $2e_2 + 5e_5 = 10$ bounds the triangle of area $10^2/20 = 5$.
:::

When the coins have a common divisor $g > 1$, only the multiples of $g$ can be paid, and $c(n)$ is 0 for the others. When $\gcd = 1$, @eq:tfm-coin-leading shows that $c(n) > 0$ for all large $n$. The largest amount that cannot be paid is the Frobenius number of the coins. For two coins $a$ and $b$ with $\gcd(a, b) = 1$ it is $ab - a - b$, so with coins of 3 and 5 every amount from 8 on can be paid, and 7 cannot. @exr:tfm-frobenius asks for the proof.

## Partitions into at most three parts

By conjugation, the partitions of $n$ into at most three parts are as many as the partitions of $n$ into parts 1, 2 and 3, the ways to pay $n$ with these three coins. Let $p_3(n)$ be their number. The denominator $(1 - x)(1 - x^2)(1 - x^3)$ has the root 1 three times, the root $-1$ once, and the two cube roots $\omega, \omega^2$ of unity other than 1 once each. The partial fractions give
$$ p_3(n) = \frac{6n^2 + 36n + 47}{72} + \frac{(-1)^n}{8} + \frac{2}{9} \cos \frac{2\pi n}{3} . $$ {#eq:tfm-three-parts}
This is a quasipolynomial of period 6 and degree 2, with the leading term $n^2/12$ of @eq:tfm-coin-leading. The first term is $(n + 3)^2/12 - 7/72$, and $7/72 + 1/8 + 2/9 = 32/72 < 1/2$. So $p_3(n)$ is the integer nearest to $(n + 3)^2/12$. For $n = 6$ this is $81/12 = 6.75$, rounded to 7: the partitions are $6$, $5 + 1$, $4 + 2$, $3 + 3$, $4 + 1 + 1$, $3 + 2 + 1$ and $2 + 2 + 2$.

::: check chk:tfm-rational
1. Which of $n^2 (-1)^n$, $2^n$ and $\lfloor n/3 \rfloor$ are quasipolynomials? Give a period of each one that is.
2. In how many ways can you pay 12 with coins of 1, 2 and 5? Compare with the integer nearest to $(12 + 4)^2/20$.
3. Find $p_3(9)$ from @eq:tfm-three-parts, and list the partitions.
:::
