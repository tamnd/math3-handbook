---
title: Exercises
---

::: exercise exr:bwd-hand {level=1}
The word $y = (3, 5, 1, 1, 6, 0)$ comes from $\operatorname{RS}_7[6, 2]$ with the points $1, 3, 2, 6, 4, 5$. It has one error. Find $E$ of degree 1, $N$ of degree at most 2, the message and the wrong position. Then describe all solutions of @eq:bwd-welch with $t = 2$.
:::

::: exercise exr:bwd-lc-one {level=1}
Show that the sequence $0, 0, 0, 1$ has linear complexity 4 over every field. How many registers of length 4 generate it over $\mathbb{F}_q$? What is the complexity of $0, 0, 0, 1, 0$?
:::

::: exercise exr:bwd-one-error {level=1}
Let $w = 1$. Express $X_1$ and $Y_1$ by $S_1$ and $S_2$, and check Forney's formula. What are the location and the value for $S_1 = 1$, $S_2 = 2$ over $\mathbb{F}_7$?
:::

::: exercise exr:bwd-homogeneous {level=2}
Replace the condition on $E$ in @eq:bwd-welch by $\deg E \le t$. Now $(0, 0)$ is a solution.

1. Let $n - k$ be even. Prove that for every word $y$ there is a solution other than $(0, 0)$.
2. Let $w \le t$. Prove that every solution other than $(0, 0)$ has $E \ne 0$ and $N = fE$.
:::

::: exercise exr:bwd-too-many {level=2}
Let $q \ge 5$ be prime, and take $\operatorname{RS}_q[3, 1]$ with the points $1, 2, 3$. Show that @eq:bwd-welch has no solution for $y = (1, 2, 3)$. Show that for $y_i = \alpha_i^{-1}$ there is a solution, but $E$ does not divide $N$. Why does this not contradict @thm:bwd-welch?
:::

::: exercise exr:bwd-start {level=2}
A cyclic code has the zeros $\alpha^b, \dots, \alpha^{b+2t-1}$ for some $b \in \mathbb{Z}$. Put $S_j = y(\alpha^{b+j-1})$ and define $S(x)$ as before. Which $\Lambda$ and $\Omega$ satisfy the key equation? Prove that the error values are $-X_l^{1-b} \, \Omega(X_l^{-1})/\Lambda'(X_l^{-1})$.
:::

::: exercise exr:bwd-two-errors {level=2}
A binary BCH code with $\delta = 5$ has $t = 2$. Prove that $S_1 \ne 0$ and $\Lambda = 1 + S_1 x + (S_3/S_1 + S_1^2) x^2$ for one or two errors. How does the receiver see that only one bit is wrong?
:::

::: exercise exr:bwd-transform {level=2}
Take $\Lambda = 1 + 5x^2$ and $S_1, \dots, S_4 = 1, 1, 2, 2$ from @ex:bwd-key. Compute $S_5$ and $S_6 = S_0$ by the recurrence, and find the error $e$ by the inverse transform.
:::

::: exercise exr:bwd-erasures-sharp {level=2}
Let $1 \le k \le n$, $0 \le s \le n$ and $e \ge 0$ with $2e + s > n - k$. Prove that no decoder for $\operatorname{RS}_q[n, k]$ corrects every pattern of $s$ erasures and at most $e$ errors.
:::

::: exercise exr:bwd-lean {level=2 lean=true}
In Lean 4 with Mathlib, let $F$ be a field and let $a, b \in F[x]$. Prove that there are $s$ and $t$ with $as + bt = \gcd(a, b)$, by `EuclideanDomain.gcd_eq_gcd_ab`. Which rows of @eq:ffc-euclid does a decoder need that this statement does not mention?
:::

::: exercise exr:bwd-rank {level=3}
Let $w \le t$. Prove that the rank of $H_\nu$ is $w$ for $w \le \nu \le t$. Find two errors over some field for which $H_1$ is singular.
:::

::: exercise exr:bwd-euclid-points {level=3}
Let $n - k = 2t$ and $y \ne 0$. Let $P = \prod_i (x - \alpha_i)$, and let $R$ be the polynomial of degree less than $n$ with $R(\alpha_i) = y_i$ for all $i$. Run Euclid's algorithm on $r_0 = P$ and $r_1 = R$, and stop at the first $r_i$ of degree less than $t + k$. Prove that $f = r_i / t_i$ if $w \le t$. How many operations does this decoder take?
:::

::: exercise exr:bwd-erasure-locator {level=3}
Let $y$ have $s \le 2t$ erasures, filled with 0, at the locations $Z_1, \dots, Z_s$, and $e$ errors elsewhere, with $2e + s \le 2t$. Let $\Gamma = \prod_i (1 - Z_i x)$ and $T = \Gamma S \bmod x^{2t}$. Let $\Lambda$ be the locator of the $e$ errors, without the erasures.

1. Prove that $\Lambda T \equiv \Omega \pmod{x^{2t}}$ with some $\Omega$ of degree less than $e + s$ that has no common zero with $\Lambda$.
2. Let $u = \lfloor (2t - s)/2 \rfloor$. Prove that every pair $(A, B)$ with $AT \equiv B \pmod{x^{2t}}$, $\deg A \le u$ and $\deg B < u + s$ has the form $(h\Lambda, h\Omega)$.
:::

::: exercise exr:bwd-count {level=3}
Let $A_M(L)$ be the number of sequences of length $M$ over $\mathbb{F}_q$ with linear complexity $L$. Prove that $A_M(0) = 1$ and
$$ A_M(L) = (q - 1) \, q^{\min(2L - 1, \, 2M - 2L)} \qquad (1 \le L \le M) . $$
:::

::: exercise exr:bwd-compute {level=3 compute=true}
Decode 1000 random words of $\operatorname{RS}_{256}[255, 223]$ with 16 random errors by the four decoders (seed 1), and check that they agree. Then use 17 errors, and count the wrong codewords and the failures. Compare with @ex:bwd-balls. Repeat both for $\operatorname{RS}_{16}[15, 11]$ with 2 and 3 errors.
:::

::: exercise exr:bwd-paper {level=4 source=massey1969}
Let $s_0, \dots, s_{M-1}$ have linear complexity $L$ with $2L > M$ and $L \le M$, and suppose that not all terms are 0. Let $C$, $B$ and $m$ be the values at the end of @alg:bwd-massey.

1. Prove that the $q^{2L-M}$ polynomials $C + Q x^m B$ with $\deg Q < 2L - M$ all belong to shortest registers over $\mathbb{F}_q$.
2. Prove that the $M - L$ equations @eq:bwd-register for the $L$ unknowns $c_1, \dots, c_L$ are independent. Deduce that part 1 gives all shortest registers.
3. Find the corresponding theorem in the paper, and find the section that connects the registers with the decoding of BCH codes.
:::
