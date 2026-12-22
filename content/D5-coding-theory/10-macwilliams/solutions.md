---
title: Solutions
---

## Check yourself

::: answer chk:macw-opening
1. The words are $000, 110, 101, 011$, so $W = x^3 + 3xy^2$.
2. Only $\{0\}$. For $0 < p < 1$ every nonzero codeword arrives as an error with a positive probability.
3. A nonzero codeword of weight $i \ge d$ is the error with probability $p^i (1 - p)^{n-i} \le p^d$, and there are $|C| - 1$ of them.
:::

::: answer chk:macw-characters
1. $\chi(4) = \omega^{8} = \omega^3$. From $2x = 1$ in $\mathbb{F}_5$ we get $x = 3$.
2. There are 8, and all values are 1 or $-1$, since $p = 2$.
3. The word 110 is in the dual code, so the sum is 2. For 100 it is $1 - 1 = 0$.
:::

::: answer chk:macw-identity
1. $W_{C^{\perp}} = \frac{1}{2}((x + y)^n + (x - y)^n)$. These are the terms of $(x + y)^n$ with an even power of $y$, so $C^{\perp}$ is the code of all words of even weight.
2. $W_C = (x^2 + y^2)^2$, and the identity gives $\frac{1}{4}(2x^2 + 2y^2)^2$, the same polynomial. Here $C$ must be self-dual: it is $\{0000, a, a + 1111, 1111\}$ with $\operatorname{wt}(a) = 2$, and all products of these words are 0.
3. In @prop:macw-code-sum: for $v \notin C^{\perp}$ the products $u \cdot v$ take all values equally often.
:::

::: answer chk:macw-krawtchouk
1. No. We have $K_1(0) = 4$ and $K_1(3) = -2$, so $A'_1 = (4 - 6)/4$, which is negative.
2. For $i = n/2$. So $A'_1 = K_1(0)/2 = n/2$. These are the words of weight 1 at the $n/2$ positions where $u$ is 0.
3. Here $d = 3$, so $A_3 = 4(q - 1)$ and $A_4 = (q^2 - 1) - 4(q - 1) = (q - 1)(q - 3)$.
:::

::: answer chk:macw-gleason
1. Here $m = 0$, so $W = \varphi^2$.
2. $d \le 4 \cdot 1 + 4 = 8$.
3. $W = x^2 + y^2$, and $\tau$ changes it to $x^2 - y^2$. The substitution $\sigma$ does not change it.
:::

::: answer chk:macw-lp
1. The distances of the three pairs are 1, 2 and 1. Each pair counts twice, so the distribution is $(1, \frac{4}{3}, \frac{2}{3}, 0)$.
2. $\beta = 1 + K_1/(2d - n)$, as in @ex:macw-plotkin. Its value at 0 is $1 + n/(2d - n)$.
3. Nothing yet, because a certificate needs $\beta_k \ge 0$. One must first find a correct $\beta$ in exact fractions.
:::

## Exercises

::: solution exr:macw-repetition
Over $\mathbb{F}_2$ we have $W = x^3 + y^3$. The dual code has $\frac{1}{2}((x + y)^3 + (x - y)^3) = x^3 + 3xy^2$, and its words are $000, 110, 101, 011$. Over $\mathbb{F}_3$ we have $W = x^3 + 2y^3$. The dual code has $\frac{1}{3}((x + 2y)^3 + 2(x - y)^3) = x^3 + 6xy^2 + 2y^3$.
:::

::: solution exr:macw-even-four
There are 6 words of weight 2 and one of weight 4, so $P_{\mathrm{ud}} = 6p^2(1 - p)^2 + p^4$. For $p = 1/2$ this is $7/16$.
:::

::: solution exr:macw-k2
Here $K_2(X) = \frac{1}{2}((4 - 2X)^2 - 4)$, with the values $6, 0, -2, 0, 6$. The code has $A_0 = A_4 = 1$, so $A'_2 = (6 + 6)/2 = 6$.
:::

::: solution exr:macw-undetected-dual
The identity for the code $C^{\perp}$ is $W_C(x, y) = |C^{\perp}|^{-1} W_{C^{\perp}}(x + y, x - y)$. Put $x = 1 - p$ and $y = p$, so that $x + y = 1$ and $x - y = 1 - 2p$. Then @eq:macw-undetected gives the formula.

The dual of the Hamming code is the simplex code, with 127 words of weight 64. So
$$ P_{\mathrm{ud}} = \frac{1 + 127(1 - 2p)^{64}}{128} - (1 - p)^{127} . $$
For $p = 0.001$ this is about $2.43 \cdot 10^{-6}$. A block arrives wrong with probability about $0.119$.
:::

::: solution exr:macw-dual-sum
Since $\operatorname{Tr}(ax) = \operatorname{Tr}(xa)$, we have $\chi_a(x) = \chi_x(a)$. So the sum is $\sum_a \chi_x(a)$, and @prop:macw-character-sum gives $q$ if $\chi_x$ is trivial, that is, if $x = 0$. Otherwise it is 0.
:::

::: solution exr:macw-coset
Let $f(w) = x^{n - \operatorname{wt}(w)} y^{\operatorname{wt}(w)}$, and compute $S = \sum_{v \in C^{\perp}} \sum_w (-1)^{b \cdot v} (-1)^{v \cdot w} f(w)$ in two ways. The sum over $v$ of $(-1)^{v \cdot (b + w)}$ is $|C^{\perp}|$ if $b + w \in C$, and 0 otherwise, by @prop:macw-code-sum for the code $C^{\perp}$. So $S$ is $|C^{\perp}|$ times the left side. The sum over $w$ is given by @eq:macw-word-transform, and this makes $S$ the sum on the right side.
:::

::: solution exr:macw-symmetry
For $i = n$ the right side of @eq:macw-generating is $(1 - z)^n$, which gives $K_k(n)$. For $q = 2$ the right side for $n - i$ is $(1 + z)^i (1 - z)^{n-i}$. This is the right side for $i$ with $-z$ in place of $z$.

If $C$ contains $11\dots1$, then adding this word shows $A_i = A_{n-i}$. So $\sum_i A_i K_k(i) = \sum_i A_i K_k(n - i) = (-1)^k \sum_i A_i K_k(i)$. For odd $k$ the sum is 0, and $A'_k = 0$.
:::

::: solution exr:macw-lean
```lean
import Mathlib.Algebra.Group.AddChar
import Mathlib.Analysis.Complex.Basic

theorem sum_character {F : Type*} [Field F] [Fintype F]
    (ψ : AddChar F ℂ) (h : ψ ≠ 0) : ∑ x, ψ x = 0 :=
  AddChar.sum_eq_zero_iff_ne_zero.2 h
```

Mathlib writes the group of the additive characters with addition, so its neutral element, the trivial character, is 0.
:::

::: solution exr:macw-mds-length
Since $k \ge 2$, $d + 1 = n - k + 2 \le n$. By @eq:macw-mds
$$ A_{d+1} = \binom{n}{d+1} \bigl( (q^2 - 1) - (d + 1)(q - 1) \bigr) = \binom{n}{d+1} (q - 1)(q - d) . $$
No $A_i$ is negative, so $d \le q$. With $d = n - k + 1$ this says $n \le q + k - 1$.

The dual code is an MDS code of dimension $n - k$ (@prop:cbd-mds-dual). If $n - k \ge 2$, the same result gives $n \le q + (n - k) - 1$, that is, $k \le q - 1$.
:::

::: solution exr:macw-constant-weight
Put $M = |C|$ and $N = (q - 1)n$. Here $A'_1 = A'_2 = 0$, so @eq:macw-power-moments gives
$$ w(M - 1) = \frac{MN}{q} , \qquad w^2 (M - 1) = \frac{MN(N + 1)}{q^2} . $$
Divide the second equation by the first: $w = (N + 1)/q$. Put this into the first: $(N + 1)(M - 1) = MN$, so $M = N + 1$.

Let $M = q^r$. A check matrix of $C^{\perp}$ has $r$ rows and $n = (q^r - 1)/(q - 1)$ columns. Since the minimum distance is at least 3, no column is a multiple of another. So there is one column from each line through 0 in $\mathbb{F}_q^r$, and $C^{\perp}$ is a Hamming code.
:::

::: solution exr:macw-ternary
Follow the proof of @thm:macw-mallows-sloane. Let $N = n/4 = 3m + v$ with $v \in \{0, 1, 2\}$, and suppose $d > 3m + 3$, so $d \ge 3m + 6$. Put $x = 1$, $z = y^3$, $f = 1 + 8z$ and $h = z(1 - z)^3/f^3$. Then $W_C = f^N \sum_{j \le m} c_j h^j = 1 + O(z^{m+2})$, so the coefficient of $h^{m+1}$ in $f^{-N}$ is 0. By Lagrange inversion with $\phi = f^3 (1 - z)^{-3}$ it is
$$ -\frac{N}{m + 1} [z^m] \, 8 f^{2-v} (1 - z)^{-3m-3} . $$
All coefficients of the factors are nonnegative, and the coefficient of $z^m$ in the last one is positive. So the number is negative, a contradiction. The code $\mathcal{G}_{12}$ has $n = 12$ and $d = 6$, so it has equality.
:::

::: solution exr:macw-half
For $n = 2d$ we have $K_1 = 2(d - X)$ and $K_2 = \frac{1}{2}((2d - 2X)^2 - 2d) = 2(X - d)^2 - d$. So
$$ \beta = 2(d - X) + \tfrac{2}{d} (X - d)^2 = \tfrac{2}{d} (X - d)(X - 2d) . $$
This is at most 0 for $d \le X \le 2d$, and the numbers $\beta_1 = 1$ and $\beta_2 = 1/d$ are positive. So @thm:macw-lp gives $A_2(2d, d) \le \beta(0) = 4d$. For $d = 4$ the extended Hamming code $[8, 4, 4]$ has $16 = 4d$ words.
:::

::: solution exr:macw-golay-punctured
1. Deleting the last letter of $\mathcal{G}_{24}$ gives $\mathcal{G}_{23}$. So $x \in \mathcal{G}_{23}^{\perp}$ exactly when $(x, 0)$ is orthogonal to $\mathcal{G}_{24}$, that is, when $(x, 0) \in \mathcal{G}_{24}$. The nonzero weights are among 8, 12 and 16, and there are $2^{11} - 1 = 2047$ nonzero words. The dual code $\mathcal{G}_{23}$ has no words of weight 1 or 2. With $K_1$ and $K_2$ for $n = 23$ this gives
$$ \begin{aligned} A_8 + A_{12} + A_{16} &= 2047 , \\ 23 + 7A_8 - A_{12} - 9A_{16} &= 0 , \\ 253 + 13A_8 - 11A_{12} + 29A_{16} &= 0 . \end{aligned} $$
The solution is $A_8 = 506$, $A_{12} = 1288$ and $A_{16} = 253$.

2. If $(x, 0) \in \mathcal{G}_{24}$, then $x \in \mathcal{G}_{23}$. So $\mathcal{G}_{23}$ contains the $2^{11}$ words of part 1. It also contains $11\dots1$, which has odd weight, so it contains their complements. These are all $2^{12}$ words. The weights $0, 7, 8, 11, 12, 15, 16, 23$ occur $1, 253, 506, 1288, 1288, 506, 253, 1$ times.

3. In the same way $\mathcal{G}_{11}^{\perp}$ has $3^5$ words with the weights 0, 6 and 9. Here $A_6 + A_9 = 242$ and $22 + 4A_6 - 5A_9 = 0$, so $A_6 = 132$ and $A_9 = 110$. The transform gives $\mathcal{G}_{11}$: the weights $0, 5, 6, 8, 9, 11$ occur $1, 132, 132, 330, 110, 24$ times.
:::

::: solution exr:macw-lloyd
1. The sum of $\chi(v \cdot w)$ over all $w$ is 0, by @prop:macw-code-sum for the code $\mathbb{F}_q^n$. Since $C$ is perfect, each $w$ is $c + e$ with exactly one $c \in C$ and one $e$ of weight at most $t$. Since $\chi(v \cdot c) = 1$, @eq:macw-sphere-sum gives
$$ 0 = \sum_{c \in C} \; \sum_{\operatorname{wt}(e) \le t} \chi(v \cdot (c + e)) = |C| \, L_t(\operatorname{wt}(v)) . $$

2. The polynomial $L_t$ has degree $t$, so it has at most $t$ zeros. For the code $[90, 78, 5]$ the balls of radius 2 have $1 + 90 + 4005 = 2^{12}$ words, so it would be perfect. But $L_2(X) = 2(X^2 - 91X + 2048)$, and $91^2 - 4 \cdot 2048 = 89$ is not a square. So $L_2$ has no integer zero, but $C^{\perp}$ has nonzero words.
:::

::: solution exr:macw-compute
Our program (@alg:macw-lp in the package `weights`) gives these integer parts.

| $d$ | $n$ | integer part of the bound for $n$, $n + 1$, $\dots$ |
|:--|:--|:--|
| 4 | 4 to 24 | 2, 2, 4, 8, 16, 25, 42, 85, 170, 292, 512, 1024, 2048, 3640, 6553, 13107, 26214, 47662, 87381, 174762, 349525 |
| 6 | 6 to 24 | 2, 2, 3, 4, 6, 12, 24, 40, 64, 128, 256, 425, 682, 1289, 2373, 4443, 7723, 13775, 24107 |
| 8 | 8 to 24 | 2, 2, 2, 3, 4, 5, 8, 16, 32, 50, 81, 145, 290, 571, 1024, 2048, 4096 |

For $d = 4$ and $n \le 9$ only $n = 9$ differs from @fig:cbd-opening, with 25 in place of 20. The table of Brouwer starts at $n = 6$. There the bound equals the best upper bound for $d = 4$ and $n = 6, 7, 8, 14, 15, 16$, for $d = 6$ and $n = 6, 7, 9, 10, 11, 12, 14, 15, 16$, and for $d = 8$ and $n = 8, 9, 10, 12, 14, 15, 16, 22, 23, 24$.
:::

::: hint exr:macw-paper
For part 1, $C_T$ is the intersection of $C$ with the space of all words that are 0 on $T$. Use $(U \cap V)^{\perp} = U^{\perp} + V^{\perp}$ and dimensions. For part 2, sum $|C_T|$ and $|D_T|$ over all $T$ with $r$ elements. A word of weight $i$ is in $C_T$ for $\binom{n-i}{r}$ sets $T$. For part 3, multiply by $t^r$ and sum over $r$. The left side becomes $W_C(1 + t, 1)$, and the right side becomes $|C^{\perp}|^{-1} W_{C^{\perp}}(q + t, t)$. This is the identity for the code $C^{\perp}$ at $y = 1$.
:::
