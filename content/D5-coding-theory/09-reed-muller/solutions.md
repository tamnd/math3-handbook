---
title: Solutions
---

## Check yourself

::: answer chk:rmc-opening
1. The points in order are $00, 10, 01, 11$, so the word is $x_1 + x_2$.
2. There are $2^{32}$ functions, and 64 of them are words of the figure.
3. At $2^{5-3} = 4$ points.
:::

::: answer chk:rmc-definition
1. $k = 1 + 6 + 15 = 22$, and the rate is $22/64 = 11/32$.
2. No. The letters 1 are at the points 110 and 111, so the word is $x_1 x_2$, of degree 2.
3. $5 \cdot 2^4 = 80$.
:::

::: answer chk:rmc-plotkin
1. $k = 1 + 7 + 21 + 35 = 64$, so $[128, 64, 16]$. The code is self-dual, since $7 = 2 \cdot 3 + 1$.
2. $[48, 13, 16]$, since $\min(2 \cdot 8, 24) = 16$.
3. The dual code of $\operatorname{RM}(r, 4)$ is $\operatorname{RM}(3 - r, 4)$, so $r \le 3 - r$. These are $\operatorname{RM}(0, 4)$ and $\operatorname{RM}(1, 4)$, and also the zero code $\operatorname{RM}(-1, 4)$.
:::

::: answer chk:rmc-zeros
1. It has at most $3 \cdot 7 = 21$ zeros among the 49 points.
2. $4 = 1 \cdot 3 + 1$, so $a = b = 1$ and $d = (4 - 1) \cdot 4^0 = 3$.
3. The polynomial $x_1^2 - x_1$ is not zero, but it is 0 at all points of $\{0, 1\}^m$.
:::

::: answer chk:rmc-majority
1. Each $x_i$ has 8 votes of 2 points each. The theorem allows $2^{4-1-1} - 1 = 3$ errors.
2. The terms $x_1 x_2$, $x_1 x_3$ and $x_1 x_4$ can be present. Then the sum over $\{b, b + e_1\}$ depends on $b$, and @prop:rmc-votes does not apply.
3. There are 4 votes for $S = \{1, 2\}$. Two errors in different squares, such as the points with the numbers 0 and 4, spoil two of them.
:::

::: answer chk:rmc-hadamard
1. $F = (1, 1, -1, 1)$ and $\widehat{F} = (2, -2, 2, 2)$. All four values have size 2, so there are four nearest words, at distance $(4 - 2)/2 = 1$.
2. The distance is 32, so it corrects 15 errors. Then the size is at least $64 - 30 = 34$.
3. Two letters give a chosen bit of the message with probability at least $0.8$.
:::

::: answer chk:rmc-limits
1. $9 = 2 \cdot 4 + 1$, so the rate is $1/2$. The relative distance is $2^{-4} = 1/16$.
2. For all $R < 0.6$.
3. The sum of the squares is $4^m$ by @eq:rmc-parseval, and each such square is at least $4^m/16$. So there are at most 16.
:::

## Exercises

::: solution exr:rmc-dim-24
$k = 1 + 4 + 6 = 11$ and $d = 4$, so $[16, 11, 4]$, which corrects 1 error. The dual code $\operatorname{RM}(1, 4)$ is $[16, 5, 8]$ and corrects 3.
:::

::: solution exr:rmc-extended-743
The rows of the monomials $1, x_1, x_2, x_3$ are $11111111$, $01010101$, $00110011$ and $00001111$. The code of the example contains $11111111$, $00011110$, $00101101$ and $01001011$, and these four words are independent. Read the last three as the coordinates $x_1, x_2, x_3$ of the eight positions. This gives the points $000, 001, 010, 100, 111, 110, 101, 011$, all different. So this order of the points turns $\operatorname{RM}(1, 3)$ into the code of the example.
:::

::: solution exr:rmc-transform-and
The list $(1, 1, 1, -1)$ becomes $(2, 0, 0, 2)$ and then $(2, 2, 2, -2)$. All sizes are 2, so there are four nearest words at distance 1: those of $0$, $x_1$, $x_2$ and $x_1 + x_2 + 1$.
:::

::: solution exr:rmc-hadamard-12
Two different rows are at distance 6, and so are a row and the negative of another row. A row and its own negative have distance 12. So the 24 words have distance $d = 6$ and length $2d$, and by @prop:cbd-plotkin-2d there are at most $4d = 24$. The first letter of the 12 rows is always 0. Without it we get 12 words of length 11 and distance 6. By @thm:cbd-plotkin there are at most $6/(6 - 11/2) = 12$.
:::

::: solution exr:rmc-dim-q
The function $\prod_i (1 - (x_i - b_i)^{q-1})$ is 1 at $b$ and 0 at all other points, and its degree in each variable is $q - 1$. So every function on $\mathbb{F}_q^m$ is a polynomial of the given kind. There are $q^{q^m}$ functions and as many polynomials, so each function comes from one polynomial.

So the dimension is the number of exponent vectors with entries in $\{0, \dots, q - 1\}$ and sum at most $r$. For $q = 3$ and $m = 2$ this is 6 for $r = 2$. For $r = 3$ the vectors $(2, 1)$ and $(1, 2)$ are new, which gives 8.
:::

::: solution exr:rmc-uuv-dual
The product $(a - b) \cdot u + b \cdot (u + v) = a \cdot u + b \cdot v$ is 0, so these words lie in the dual code. The map $(a, b) \mapsto (a - b, b)$ is one to one, so they form a space of dimension $(n - k_1) + (n - k_2)$. This is the dimension of the dual code.

For $r = m$ the dual code is $\{0\}$, and for $r = 0$ it is the even weight code. Let $1 \le r \le m - 1$. By the induction hypothesis $a$ runs through $\operatorname{RM}(m - r - 2, m - 1)$ and $b$ through $\operatorname{RM}(m - r - 1, m - 1)$, and the first code lies in the second. Put $u = a + b$. The words are $(u, u + a)$, and $u$ also runs through $\operatorname{RM}(m - r - 1, m - 1)$. For $r \le m - 2$ this is $\operatorname{RM}(m - r - 1, m)$ by @prop:rmc-recursion. For $r = m - 1$ we have $a = 0$ and $u$ constant, which gives $\operatorname{RM}(0, m)$.
:::

::: solution exr:rmc-flats
The set $b + V$ is given by $r$ independent linear equations. Write each one as $\ell_i(x) = 1$, with $\ell_i$ of degree 1. The word is that of $\ell_1 \cdots \ell_r$, so it lies in $\operatorname{RM}(r, m)$. Its weight is $2^{m-r}$, the minimum distance.

There are $2^r$ translates of each $V$. For $\operatorname{RM}(2, 4)$ there are 35 subspaces of dimension 2, which gives 140 words. For $\operatorname{RM}(2, 5)$ there are 155 subspaces of dimension 3, which gives 620.

For $r = 1$ a word of weight $2^{m-1}$ is $a \cdot x + b$ with $a \ne 0$, and it is 1 on a translate of the subspace $a \cdot x = 0$. For $r = m - 1$ the weight is 2, and two points $p \ne p'$ form the set $p + \{0, p + p'\}$.
:::

::: solution exr:rmc-grid
Use induction on $m$. For $m = 1$ the polynomial has at most $d_1$ roots. Let $m \ge 2$ and $f = \sum_{j \le t} h_j x_m^j$ with $h_t \ne 0$ and $t \le d_m$. By the induction hypothesis $h_t$ is nonzero at $\prod_{i < m} (|A_i| - d_i)$ or more points $x'$. For each of them $f(x', x_m)$ has degree $t$, so it is nonzero for $|A_m| - d_m$ or more values $x_m \in A_m$.

For $x_1^2 x_2^2$ over $\mathbb{F}_5$ this gives $3 \cdot 3 = 9$ points or more. The proposition with $d = 4$ gives at most 20 zeros, so 5 points or more. The true number is 16.
:::

::: solution exr:rmc-bent
By @eq:rmc-parseval the $2^m$ squares $\widehat{F}(a)^2$ have the sum $4^m$. So one of them is at least $2^m$, and $|\widehat{F}(a)| \ge 2^{m/2}$. Then @eq:rmc-nearest gives the distance $2^{m-1} - 2^{m/2-1}$ or less.

For $x_1 x_2 + x_3 x_4$ the sum @eq:rmc-wht is a product of a sum over $(x_1, x_2)$ and one over $(x_3, x_4)$. By @exr:rmc-transform-and each factor is $2$ or $-2$. So all $\widehat{F}(a)$ are $4$ or $-4$, and the distance is $(16 - 4)/2 = 6 = 2^3 - 2$.
:::

::: solution exr:rmc-lean
```lean
import Mathlib.Algebra.MvPolynomial.SchwartzZippel

open MvPolynomial Finset

theorem card_zeros_le {F : Type*} [Field F] [Fintype F] [DecidableEq F] {m : ℕ}
    {f : MvPolynomial (Fin m) F} (hf : f ≠ 0) :
    #{x : Fin m → F | eval x f = 0} * Fintype.card F ≤
      f.totalDegree * Fintype.card F ^ m := by
  have h := schwartz_zippel_totalDegree hf (univ : Finset F)
  have hq : (0 : ℚ≥0) < Fintype.card F := by exact_mod_cast Fintype.card_pos
  rw [Fintype.piFinset_univ, card_univ, div_le_div_iff₀ (pow_pos hq m) hq] at h
  exact_mod_cast h
```
The factor $|F|$ on the left avoids the exponent $m - 1$, which is negative for $m = 0$. In that case $f$ is a nonzero constant, and both sides are 0.
:::

::: solution exr:rmc-cyclic
1. Each coordinate of $Mx + b$ is a polynomial of degree at most 1 in $x$. So a monomial of degree at most $r$ becomes a product of at most $r$ such factors. After the reduction $x_i^2 = x_i$ its degree is still at most $r$.
2. Multiplication by $\alpha$ is an invertible linear map of $\mathbb{F}_2^m$. By part 1 the word $x \mapsto c(\alpha x)$ lies in the code. Its letters at $1, \alpha, \dots$ are $c(\alpha), c(\alpha^2), \dots, c(1)$, since $\alpha^{2^m - 1} = 1$. This is a cyclic shift.
3. By the proof of @prop:rmc-extended-hamming the words without the letter at 0 are all $c$ with $\sum_{j} c(\alpha^j) \alpha^j = 0$. So a word lies in the code exactly when its polynomial has the root $\alpha$. The zeros are $\alpha$ and its conjugates $\alpha^2, \alpha^4, \dots, \alpha^{2^{m-1}}$.
:::

::: solution exr:rmc-vote-erasures
Let $|S| = j \le r$, and suppose that all coefficients of larger sets are right. There are $2^{m-j} \ge 2^{m-r}$ votes. At most $s$ are not cast, so $2^{m-r} - s > 2e$ or more are cast. At most $e$ of these are wrong, which is less than half. So the majority is $a_S$. Go on with the next degree, as in the proof of @thm:rmc-majority. The erased letters stay erased when we subtract.
:::

::: solution exr:rmc-beyond
Let $c$ be the word of $x_1 \cdots x_r$, which has $2^{m-r}$ letters 1. Let $y$ have a 1 at half of these positions and 0 elsewhere. Then $y$ has the distance $2^{m-r-1}$ from both $0$ and $c$. A decoder returns one word for $y$, so it fails for one of the two.

For $r = 0$ the word $c$ is constant 1, and $y$ has as many letters 1 as 0. Each letter is one vote for $a_{\varnothing}$, so there is a tie, and the algorithm returns 0.
:::

::: solution exr:rmc-local-r
Choose $x \in \mathbb{F}_2^m$ uniformly. Add the $2^r$ letters of $y$ at the points that agree with $x$ outside $S$. Without errors the sum is $a_S$ by @prop:rmc-votes. Each point that we read is uniform, so its letter is wrong with probability at most $\delta$. So some letter is wrong with probability at most $2^r \delta$.

This is better than a coin toss for $\delta < 2^{-r-1}$, that is, for fewer than $2^{m-r-1}$ errors. This is the same limit as in @thm:rmc-majority.
:::

::: solution exr:rmc-compute
By @thm:rmc-distance the distance is 16, so 7 errors are always corrected, and an error of the decoder would be a fault of the program. Our run gave no wrong result for 7 errors. The other counts, with the first $a$ of largest size in a tie, are:

| errors | wrong results | ties |
| --- | --- | --- |
| 8 | 375 | 737 |
| 9 | 2435 | 4207 |
| 10 | 6603 | 7778 |

These are counts of one run, and another generator gives other numbers.
:::

::: hint exr:rmc-paper
1. The word $g$ is a codeword. Use the minimum distance for the first claim. For the second one, suppose that the sent word has at most $2^{m-r-1} - 1$ errors, and use @thm:rmc-majority.
2. A sum of $w$ letters needs $w - 1$ additions. There are 10 coefficients of degree 2, each with 8 votes of 4 letters, and 5 coefficients of degree 1, each with 16 votes of 2 letters. This gives $240 + 80 = 320$.
3. Compare the description with @prop:rmc-votes and the rule for ties with @alg:rmc-majority.
:::
