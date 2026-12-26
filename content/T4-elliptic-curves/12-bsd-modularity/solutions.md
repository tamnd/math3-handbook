---
title: Solutions
---

## Check yourself

::: answer chk:bsdm-heuristic
1. $N_{13} = 13 + 1 - (-2) = 16$, so the factor is $16/13 \approx 1.231$. 2. Hasse's bound gives $|N_2 - 3| \le 2\sqrt{2} \approx 2.83$, and $N_2 \ge 1$ because of $O$. So $N_2 \in \{1, 2, 3, 4, 5\}$, and the factor is $1/2$, $1$, $3/2$, $2$ or $5/2$. 3. From $10^3$ to $10^6$ the number $\log X$ doubles, so $(\log X)^2$ grows by the factor 4. The prediction is about $5 \cdot 4 = 20$.
:::

::: answer chk:bsdm-l-function
1. At the good prime 5, $a_{25} = a_5a_5 - 5a_1 = 4 - 5 = -1$. At 3, $a_{27} = a_3a_9 - 3a_3 = (-3)(6) - 3(-3) = -18 + 9 = -9$. 2. The curve 11a3 has $\Delta = -11$ and $c_4 = 16$. Since $11 \nmid 16$, the reduction at 11 is multiplicative, so $N = 11$ and the curve is semistable. The curve $y^2 = x^3 - x$ has additive reduction at 2, so it is not. 3. The first term is $a_1e^{-2\pi t/\sqrt{N}}$ with $a_1 = 1$. The rest is $e^{-2\pi t/\sqrt{N}}\sum_{n \ge 2} a_n e^{-2\pi(n - 1)t/\sqrt{N}}$, and since $|a_n| \le n^2$ this sum tends to 0 as $t \to \infty$.
:::

::: answer chk:bsdm-conjecture
1. Here $r_{\mathrm{an}} = 0$, so the weak form predicts rank 0: $E(\mathbb{Q})$ is finite. 2. $6.3460465214/25 = 0.2538418609$, the value of $L(E, 1)$ in the table to ten places. 3. Each term carries the factor $e^{-2\pi n/\sqrt{N}}$, and the ratio $e^{-2\pi/\sqrt{N}}$ of consecutive factors is small when $N$ is small. For $N = 11$ it is $0.15$.
:::

::: answer chk:bsdm-modular
1. Yes: its determinant is $12 - 11 = 1$, and $11 \mid 11$. For $\begin{pmatrix} 2 & 1 \\ 3 & 2 \end{pmatrix}$ the bottom row gives $(3 : 2) = (1 : 2 \cdot 3^{-1}) = (1 : 8) = (1 : -3)$ in $\mathbb{P}^1(\mathbb{F}_{11})$, since $3^{-1} = 4$. So the representative is $ST^{-3}$. 2. $37 + 1 = 38$. 3. $b_2^2 - 2 = 4 - 2 = 2 = b_4$, and $b_2b_3 = (-2)(-1) = 2 = b_6$.
:::

::: answer chk:bsdm-fermat
1. $\Delta = 16(3 \cdot 5 \cdot 8)^2 = 16 \cdot 14400 = 230400$ and $c_4 = 16(9 + 15 + 25) = 784$. 2. The three numbers are pairwise coprime, so at most one is even. If all three were odd, $a^p + b^p$ would be even and $c^p$ odd. 3. The contradiction would disappear. One would need more information about the form that Ribet's theorem gives, such as its coefficients, to rule it out.
:::

::: answer chk:bsdm-known
1. @thm:bsdm-gross-zagier-kolyvagin. The root number is $-1$ and $L'(E, 1) = 0.306 \ne 0$, with the error bound of @prop:bsdm-37-check, so $r_{\mathrm{an}} = 1$. 2. Its analytic rank is even and nonzero, so at least 2. The theorem says nothing about it. 3. The strong form assumes that Ш$(E)$ is finite, which has no refereed proof for any curve with $r_{\mathrm{an}} \ge 2$. So the existence of $m$ is not proved here, and the formula only predicts it.
:::

## Exercises

::: solution exr:bsdm-traces-37
Modulo 2, $x^3 - x$ is 0 at $x = 0$ and $x = 1$, and $y^2 + y = 0$ has the two roots $0$ and $1$. With $O$ there are 5 points, and $a_2 = 3 - 5 = -2$. Modulo 3, $x^3 - x = 0$ for every $x$ by Fermat's little theorem, and $y^2 + y = 0$ has the roots $0$ and $2$. That gives 6 points and $O$, so $a_3 = 4 - 7 = -3$. Modulo 5, $x^3 - x$ takes the values $0, 0, 1, 4, 0$ at $x = 0, \dots, 4$. The equation $y^2 + y = 0$ has the roots $0$ and $4$. The equation $y^2 + y = 1$ has discriminant $5 \equiv 0$ and the one root $y = 2$. The equation $y^2 + y = 4$ has discriminant $17 \equiv 2$, not a square, so no root. That gives $3 \cdot 2 + 1 = 7$ points and $O$, so $a_5 = 6 - 8 = -2$. These are the values of Chapter 6. The factors $N_p/p$ are $5/2$, $7/3$ and $8/5$.
:::

::: solution exr:bsdm-conductor-32
(a) For $y^2 = x^3 + ax + b$, $\Delta = -16(4a^3 + 27b^2)$ and $c_4 = -48a$. With $a = -1$, $b = 0$ this gives $\Delta = 64 = 2^6$ and $c_4 = 48$. The only prime factor of $\Delta$ is 2. (b) A change of variables with $u = 2$ would give an integral equation with discriminant $2^{-12}\Delta = 1/64$, which is not an integer. So the equation is minimal at 2. (c) Section 12.2 found that modulo 2 the curve becomes $(y + X)^2 = X^3$ with $x = X + 1$, which has a cusp. So the reduction is additive, and $E$ is not semistable. (d) Additive reduction at $p = 2$, where $f_2$ comes from Tate's algorithm, here $f_2 = 5$.
:::

::: solution exr:bsdm-frey-odd
$\Delta = 16(3 \cdot 5 \cdot 8)^2 = 230400 = 2^{10} \cdot 3^2 \cdot 5^2$ and $c_4 = 16(3^2 + 3 \cdot 5 + 5^2) = 16 \cdot 49 = 784$. The odd bad primes are 3 and 5. Neither divides $784 = 2^4 \cdot 7^2$. So the equation is minimal at 3 and 5, and the reduction there is multiplicative. This matches part (b): $3 \mid A$ gives $A^2 + AB + B^2 \equiv B^2 = 25 \equiv 1 \pmod 3$, and $5 \mid B$ gives $\equiv A^2 = 9 \equiv 4 \pmod 5$.
:::

::: solution exr:bsdm-lean-flt-four
The term `fermatLastTheoremFour` has type `FermatLastTheoremFor 4`, which unfolds to the statement for nonzero natural numbers. Applied to $a$, $b$, $c$ and the three hypotheses, it gives the first claim. The lemma `fermatLastTheoremFor_iff_int` turns the statement over $\mathbb{N}$ into the one over $\mathbb{Z}$. This covers the exponent 4 in the proof of @thm:bsdm-flt, and so every exponent divisible by 4.

```lean
import Mathlib.NumberTheory.FLT.Four

example (a b c : ℕ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    a ^ 4 + b ^ 4 ≠ c ^ 4 :=
  fermatLastTheoremFour a b c ha hb hc

example (a b c : ℤ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    a ^ 4 + b ^ 4 ≠ c ^ 4 :=
  fermatLastTheoremFor_iff_int.mp fermatLastTheoremFour a b c ha hb hc
```
:::

::: solution exr:bsdm-gamma0-cosets
(a) By the argument of Section 12.4 with $p = 2$, the cosets match the three points $(0 : 1)$, $(1 : 0)$, $(1 : 1)$ of $\mathbb{P}^1(\mathbb{F}_2)$. The matrices $I$, $S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $ST = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}$ have the bottom rows $(0, 1)$, $(1, 0)$ and $(1, 1)$. (b) The bottom row $(4, 1)$ gives $(4 : 1) = (1 : 4^{-1}) = (1 : 3)$, since $4 \cdot 3 = 12 \equiv 1 \pmod{11}$. So the representative is $ST^3$. As a check, $\begin{pmatrix} 1 & 0 \\ 4 & 1 \end{pmatrix}(ST^3)^{-1} = \begin{pmatrix} 1 & 0 \\ 4 & 1 \end{pmatrix}\begin{pmatrix} 3 & 1 \\ -1 & 0 \end{pmatrix} = \begin{pmatrix} 3 & 1 \\ 11 & 4 \end{pmatrix}$, which lies in $\Gamma_0(11)$.
:::

::: solution exr:bsdm-parity
At $s = 1$ the functional equation reads $\Lambda(E, 1) = -\Lambda(E, 1)$, so $\Lambda(E, 1) = 0$. Since $\Lambda(E, 1) = (\sqrt{N}/2\pi)\Gamma(1)L(E, 1)$ and $\Gamma(1) = 1$, $L(E, 1) = 0$. So $r_{\mathrm{an}} \ge 1$, and the weak form predicts that the rank is at least 1. Then $E(\mathbb{Q})$ is infinite.
:::

::: solution exr:bsdm-local-37
(a) The prime 37 is bad with $a_{37} = -1$ by @eq:bsdm-bad-ap, so the factor is $1/(1 - a_{37}37^{-s}) = 1/(1 + 37^{-s})$, and $a_{37^k} = a_{37}^k = (-1)^k$. (b) By multiplicativity, $a_{74} = a_2a_{37} = (-2)(-1) = 2$ and $a_{111} = a_3a_{37} = (-3)(-1) = 3$. (c) In the nonsplit case the nonsingular points form a group with $p + 1 = 38$ elements, $O$ included. Adding the node gives 39 points, and indeed $37 + 1 - a_{37} = 39$.
:::

::: solution exr:bsdm-level-eleven-ten
(a) Work modulo $q^{10}$ and multiply $\prod_{n \le 9}(1 - q^n)$ step by step:

- $(1 - q)(1 - q^2) = 1 - q - q^2 + q^3$.
- Times $1 - q^3$: $1 - q - q^2 + q^4 + q^5 - q^6$.
- Times $1 - q^4$: $1 - q - q^2 + 2q^5 - q^8 - q^9$.
- Times $1 - q^5$: $1 - q - q^2 + q^5 + q^6 + q^7 - q^8 - q^9$.
- Times $1 - q^6$: $1 - q - q^2 + q^5 + 2q^7 - q^9$.
- Times $1 - q^7$: $1 - q - q^2 + q^5 + q^7 + q^8$.
- Times $1 - q^8$: $1 - q - q^2 + q^5 + q^7 + q^9$.
- Times $1 - q^9$: $P = 1 - q - q^2 + q^5 + q^7$.

Now square $P$. The coefficients of $q^0, \dots, q^9$ in $P^2$ are $1$, $-2$, $1 - 2 = -1$, $2$, $1$, $2$, $-2$, $2 - 2 = 0$, $-2$, $-2$. Multiplying by $q$ shifts them to $b_1, \dots, b_{10}$, as claimed.

(b) $a_4 = a_2^2 - 2 = 2$, $a_6 = a_2a_3 = 2$, $a_8 = a_2a_4 - 2a_2 = -4 + 4 = 0$, $a_9 = a_3^2 - 3 = -2$, $a_{10} = a_2a_5 = -2$. With $a_1 = 1$ the list is $1, -2, -1, 2, 1, 2, -2, 0, -2, -2$, the same as (a).
:::

::: solution exr:bsdm-frey-disc
Here $a_1 = a_3 = a_6 = 0$, $a_2 = B - A$ and $a_4 = -AB$. So $b_2 = 4a_2 = 4(B - A)$, $b_4 = 2a_4 = -2AB$, $b_6 = 4a_6 = 0$ and $b_8 = 4a_2a_6 - a_4^2 = -A^2B^2$. Then
$$ \Delta = 16(B - A)^2A^2B^2 + 64A^3B^3 = 16A^2B^2\bigl((B - A)^2 + 4AB\bigr) = 16A^2B^2(A + B)^2 . $$
With $A + B = C$ and $ABC = (abc)^p$, this is $16(abc)^{2p}$.
:::

::: solution exr:bsdm-root-number-six
(a) $(-3)^3 - 36(-3) = -27 + 108 = 81 = 9^2$. The tangent slope is $\lambda = (3 \cdot 9 - 36)/(2 \cdot 9) = -1/2$, so $x(2P) = \lambda^2 - 2(-3) = 1/4 + 6 = 25/4$. By the Nagell-Lutz theorem (@thm:tors-nagell-lutz) a point of finite order has integer coordinates. So $2P$ has infinite order, and so does $P$. (b) The weak form gives $r_{\mathrm{an}} = 1$, and @eq:bsdm-parity gives $w = (-1)^1 = -1$. (c) Yes. The program's $w = -1$ agrees, and $L'(E_6, 1) \ne 0$ shows $r_{\mathrm{an}} = 1$, the rank. Since $6 \equiv 6 \pmod 8$, @thm:cnum-parity also gives the root number $-1$.
:::

::: solution exr:bsdm-compute
Call `Partial` once per curve with the 61 bounds, take logarithms, and use the slope formula $\sum(u_i - \bar{u})(v_i - \bar{v})/\sum(u_i - \bar{u})^2$ with $u_i = \log\log X_i$ and $v_i = \log P_E(X_i)$. On $10^3 \le X \le 10^6$ the slopes are $-0.027$, $1.042$, $1.970$ and $3.089$. On the 9 bounds from 10 to $10^3$, with the values of @fig:bsdm-opening, they are $0.093$, $1.129$, $2.440$ and $3.839$. The larger range gives slopes closer to the ranks. For small $X$ the first few factors dominate, and the constant $C_E$ blurs the slope.
:::

::: solution exr:bsdm-l-eleven
Put $x = 0.1504008$. The terms $2(a_n/n)x^n$ for $n = 1, \dots, 7$ are $0.3008016$, $-0.0452408$, $-0.0022681$, $0.0005117$, $0.0000308$, $0.0000077$ and $-0.0000010$. The partial sums are $0.3008016$, $0.2555608$, $0.2532927$, $0.2538044$, $0.2538352$, $0.2538429$ and $0.2538419$. The last one agrees with $\Omega_E/25 = 0.2538419$ to six decimal places, and the sixth does not, so seven terms are needed. The term $n = 8$ is 0, since $a_8 = 0$.
:::

::: solution exr:bsdm-convergence-product
(a) Only finitely many $p$ have $|x_p| \ge 1/2$. For $|x| < 1/2$ the series of $\log(1 + x)$ gives $|\log(1 + x)| \le |x| + |x|^2 + \dots \le 2|x|$. So $\sum_p \log(1 + x_p)$, over the $p$ with $|x_p| < 1/2$, converges absolutely to some $\ell$. The partial products over these $p$ are $\exp$ of the partial sums, so they tend to $e^\ell \ne 0$. The finitely many other factors are nonzero, since $x_p \ne -1$.

(b) The local factor is $\sum_{k \ge 0} a_{p^k}p^{-ks}$, so $x_p(s) = \sum_{k \ge 1} a_{p^k}p^{-ks}$. Put $u = p^{1/2 - \sigma}$, so $u < p^{-1} \le 1/2$. At a good prime the bound of @prop:bsdm-local-factor gives
$$ |x_p(s)| \le \sum_{k \ge 1}(k + 1)u^k = \frac{1}{(1 - u)^2} - 1 = \frac{u(2 - u)}{(1 - u)^2} \le \frac{2u}{1/4} = 8u . $$
At a bad prime $|x_p(s)| \le \sum_{k \ge 1}p^{-k\sigma} \le 2p^{-\sigma} \le 8u$. Each factor is nonzero, so $x_p \ne -1$. Since $1/2 - \sigma < -1$, $\sum_p 8p^{1/2 - \sigma} < \infty$. By (a) the product converges. Its limit is $L(E, s)$ by @prop:bsdm-convergence.

(c) By (a) the limit is not 0.
:::

::: solution exr:bsdm-frey-two
(a) With $x = 4X$ and $y = 8Y + 4X$, the left side is $64Y^2 + 64XY + 16X^2$ and the right side is $64X^3 + 16(B - A)X^2 - 4ABX$. Dividing by 64 and moving $X^2/4$ to the right gives the stated equation. Since $A \equiv 3$ and $B \equiv 0 \pmod 4$, $B - A - 1 \equiv 0 \pmod 4$. Since $32 \mid B$, $16 \mid AB$. So the coefficients are integers.

(b) The change has $u = 2$, so $\Delta' = 2^{-12}\Delta = 2^{-12} \cdot 16(abc)^{2p} = (abc)^{2p}/2^8$ and $c_4' = 2^{-4}c_4 = A^2 + AB + B^2$, by @prop:glaw-delta-scale and the same rule for $c_4$. Here $v_2(\Delta') = 2p\,v_2(b) - 8 \ge 10 - 8 = 2$, so $\Delta'$ is an integer divisible by 4.

(c) $c_4' = A^2 + AB + B^2$ is odd, since $A$ is odd and $B$ even. The new equation has integer coefficients, $2 \mid \Delta'$ and $2 \nmid c_4'$. So it is minimal at 2, as in part (b) of the proposition, and the reduction at 2 is multiplicative. With part (b), every bad prime divides $abc$ and has exponent 1, and every prime that divides $abc$ is bad, since $2 \mid b$. So $N = \prod_{q \mid abc} q$.
:::

::: solution exr:bsdm-local-factor-roots
(a) Comparing coefficients, $\alpha + \beta = a_p$ and $\alpha\beta = p$. They are the roots of $z^2 - a_pz + p$, whose discriminant $a_p^2 - 4p$ is negative by Hasse's bound, since $4p$ is not a square. So they are complex conjugates, and $|\alpha|^2 = \alpha\bar{\alpha} = \alpha\beta = p$.

(b) $\frac{1}{(1 - \alpha T)(1 - \beta T)} = \sum_i \alpha^iT^i \cdot \sum_j \beta^jT^j$. The coefficient of $T^k$ is $\sum_{i + j = k}\alpha^i\beta^j$, and by @eq:bsdm-local-factor it is $a_{p^k}$. The sum has $k + 1$ terms, each of absolute value $p^{k/2}$.

(c) Since $\alpha \ne \beta$, the geometric sum gives $\sum_{i = 0}^{k}\alpha^i\beta^{k - i} = (\alpha^{k + 1} - \beta^{k + 1})/(\alpha - \beta)$. Write $\alpha = \sqrt{p}e^{i\theta}$ and $\beta = \sqrt{p}e^{-i\theta}$, with $\cos\theta = a_p/(2\sqrt{p})$. Then $a_{p^k} = p^{k/2}\sin((k + 1)\theta)/\sin\theta$, the formula in the proof of @prop:bsdm-local-factor.
:::

::: solution exr:bsdm-deduce-flt
(a) Let $g = \gcd(x, y, z)$. Then $(x/g, y/g, z/g)$ is again a solution. If a prime $q$ divides two of its terms, then $q^p$ divides the $p$-th power of the third, so $q$ divides all three, which is impossible. So the terms are pairwise coprime, and at most one is even. If all were odd, $x^p + y^p$ would be even and $z^p$ odd. So exactly one is even.

(b) Since $p$ is odd, $(-z)^p = -z^p$ and $x^p + y^p + (-z)^p = 0$. Order $x$, $y$, $-z$ as $u_1, u_2, u_3$ with $u_2$ even. Then $u_1^p + u_2^p = (-u_3)^p$, so $(a, b, c) = (u_1, u_2, -u_3)$ is a solution with $b$ even. If $a \equiv 1 \pmod 4$, replace $(a, b, c)$ by $(-a, -b, -c)$, which is again a solution since $p$ is odd. Now $a \equiv 3 \pmod 4$. Then $A = a^p \equiv a \equiv 3 \pmod 4$, since $a^2 \equiv 1 \pmod 8$, and $2^5 \mid b^5 \mid B$.

(c) The proof of @prop:bsdm-frey-discriminant uses only $A + B = C$, the coprimality, $A \equiv 3 \pmod 4$ and $32 \mid B$. The discriminant is a square times 16, and divisibility does not see signs.

(d) Solution, then normalized solution by (a) and (b). Then the Frey curve, semistable of conductor $\prod_{q \mid abc} q$ by @prop:bsdm-frey-discriminant. It is modular by @thm:bsdm-modularity, in the semistable case of [@wiles1995] and [@taylorwiles1995]. Then a nonzero form of level 2 exists by @thm:bsdm-ribet, from [@ribet1990]. But $S_2(\Gamma_0(2)) = 0$ by @eq:bsdm-small-levels, from [@diamond2005]. The cases $n = 4$ and $p = 3$ come from @prop:dio-flt4 and [@euler1770].
:::

::: solution exr:bsdm-birch1965
(a) For $p \equiv 3 \pmod 4$, $-1$ is not a square modulo $p$, so $\left(\frac{-1}{p}\right) = -1$. Write $f(x) = x^3 - Dx$, an odd function. The point count gives $N_p = 1 + \sum_x\bigl(1 + \bigl(\frac{f(x)}{p}\bigr)\bigr) = p + 1 + \sum_x\bigl(\frac{f(x)}{p}\bigr)$. For $x \ne 0$, $\bigl(\frac{f(-x)}{p}\bigr) = \bigl(\frac{-1}{p}\bigr)\bigl(\frac{f(x)}{p}\bigr) = -\bigl(\frac{f(x)}{p}\bigr)$, so the terms for $x$ and $-x$ cancel. The term for $x = 0$ is 0. So $N_p = p + 1$. (b) Then $N_p/p = 1 + 1/p$, which does not depend on $D$. (c) $0.6555143886/5.2441151086 = 0.1250000$, so $L(E, 1)/\Omega_E = 1/8$. Here $r = 0$, $R_E = 1$ and $N = 32$, so @eq:bsdm-strong reads $L(E, 1)/\Omega_E = m \cdot c_2/4^2 = m/8$. It predicts $m = 1$: Ш is trivial.
:::

::: solution exr:bsdm-frey1986
(a) Here $A \equiv 3 \pmod 4$ and $32 \mid B$, so @exr:bsdm-frey-two applies with $ABC$ in place of $(abc)^p$. It gives $\Delta' = (3 \cdot 32 \cdot 35)^2/2^8 = 3360^2/256 = 210^2 = 44100$ and $c_4' = 9 + 96 + 1024 = 1129$. Since $1129$ is odd and leaves the remainders 1, 4, 2 modulo 3, 5, 7, the reduction is multiplicative at 2, 3, 5 and 7. So $N = 210$, and $\log|\Delta'|/\log N = \log(210^2)/\log 210 = 2$.

(b) Take positive $x$, $y$, $z$ with $x^p + y^p = z^p$. If $x = 1$, then $z > y \ge 1$ and $z^p - y^p \ge z^p - (z - 1)^p \ge z^{p - 1} \ge 2$, a contradiction. So $x$, $y$, $z \ge 2$, pairwise coprime, and $|abc| = xyz \ge 2 \cdot 3 \cdot 5 = 30$. Put $\ell = \log|abc|$. Then $\log|\Delta'| = 2p\ell - 8\log 2$ and $\log N \le \ell$, since $N = \prod_{q \mid abc} q \le |abc|$. So $\log|\Delta'|/\log N \ge 2p - 8\log 2/\ell \ge 2p - 8\log 2/\log 6$.

(c) Take $\varepsilon = 1$. The bound $8\log 2/\log 6$ is about $3.1$, so (b) gives $|\Delta'| \ge N^{2p - 3.1}$, while Szpiro's bound gives $|\Delta'| \le C_1N^7$. Hence $N^{2p - 10.1} \le C_1$. Since $x, y, z \ge 2$ are pairwise coprime, $abc$ has at least three prime factors, so $N \ge 2 \cdot 3 \cdot 5 = 30$, and this fails once $p$ is large. So solutions for infinitely many $p$ would contradict the conjecture.
:::
