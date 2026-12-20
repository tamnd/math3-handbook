---
title: Solutions
---

## Check yourself

::: answer chk:eccr-dlp
1. The slope is $(3 \cdot 0 + 1)/(2 \cdot 1) = 1/2 \equiv 51$, since $2 \cdot 51 = 102 \equiv 1$. Then $x = 51^2 = 2601 \equiv 76$ and $y = 51(0 - 76) - 1 = -3877 \equiv 62$. So $2(0, 1) = (76, 62)$, which is $5G = 2 \cdot 55G$.
2. Eve sees $E$, $G$, $A$ and $B$. She does not see $a$, $b$ or $K$.
3. She would compute $K = bA = 11(11, 38)$, the same point $66G = (32, 28)$ that Alice gets as $6B$.
:::

::: answer chk:eccr-scalar
1. $13 = 1101_2$, so the multiples are 1, 2, 3, 6, 12, 13. That is 3 doublings and 2 additions, as @prop:eccr-double-add-cost gives with $L = 4$ and $s = 3$.
2. The affine point is $(53/2^2, 62/2^3)$. Here $4^{-1} = 76$ and $8^{-1} = 38$ modulo 101, since $304 = 3 \cdot 101 + 1$. So $x = 53 \cdot 76 = 4028 \equiv 89$ and $y = 62 \cdot 38 = 2356 \equiv 33$.
3. $6 = 110_2$. The pairs are $(0, 1)$, then $(1, 2)$ for the digit 1, $(3, 4)$ for the digit 1 and $(6, 7)$ for the digit 0.
:::

::: answer chk:eccr-attacks
1. With $m = 2^{80}$ it stores about $2^{80}$ points and makes up to about $2^{81}$ group operations.
2. It solves 10 logarithms in a group of order 2, one for each digit of $k$ modulo $2^{10}$, and one in a group of order $q$.
3. The congruence $6k \equiv 72 \pmod{105}$ fixes $k$ only modulo 35, since $\gcd(6, 105) = 3$. A check of the three candidates picks the right one.
:::

::: answer chk:eccr-ecm
1. Modulo 599 the order of $P$ is $640 = 2^7 \cdot 5$. But $7! = 2^4 \cdot 3^2 \cdot 5 \cdot 7$ has only $2^4$, so $640 \nmid 7!$, and $7!P$ is not $O$ modulo 599.
2. The denominator would then be divisible by both primes, so its gcd with $n$ would be $n$. The method gains nothing and moves to the next curve.
3. $L_x[1, c] = \exp((c + o(1)) \ln x) = x^{c + o(1)}$, since $(\ln \ln x)^0 = 1$. And $L_x[0, c] = \exp((c + o(1)) \ln \ln x) = (\ln x)^{c + o(1)}$.
:::

::: answer chk:eccr-ecpp
1. $10631^{1/4} \approx 10.15$, so $(10631^{1/4} + 1)^2 \approx 124.4$. The prime 197 is larger, as the theorem needs.
2. The proof uses that $P' \bmod p$ has order exactly $q$, from $P' \bmod p \neq O$ and $q(P' \bmod p) = O$. For composite $q$ the order could be a small proper divisor of $q$.
3. The theorem checks its hypotheses by computations modulo $N$ that anyone can repeat. How $m$ was found plays no part in the proof.
:::

::: answer chk:eccr-ecdsa
1. $h + rd = 50 + 793 = 843 \equiv 42 \pmod{89}$. Then $49 \cdot 42 = 2058 = 23 \cdot 89 + 11$, so $s = 11$.
2. $w = s^{-1}$ would not exist. Also $s = 0$ means $h + rd \equiv 0$, which reveals $d = -h/r$, so the signer never sends it.
3. The same $r$ means that $kG$ has the same $x$-coordinate, so the nonce $k$ was used twice, up to sign. Then @prop:eccr-nonce-reuse gives the secret key, with $-s_2$ in place of $s_2$ if the second nonce was $-k$.
:::

::: answer chk:eccr-link-d12
1. Put $u = \ln x$. Then $\ln L_x[1/2, c] = c\sqrt{u \ln u}$. For fixed $k$ and $\epsilon > 0$, $c\sqrt{u \ln u}/(k \ln u) \to \infty$ and $c\sqrt{u \ln u}/(\epsilon u) \to 0$ as $u \to \infty$.
2. $n^{1/4} = 2^{\ell/4}$ for $\ell = \log_2 n$, so it is exponential in the size.
:::

## Exercises

::: solution exr:eccr-f5-five
For $2P$ the slope is $(3 \cdot 0 + 1)/2 = 3$, since $2 \cdot 3 = 6 \equiv 1$. Then $x = 9 \equiv 4$ and $y = 3(0 - 4) - 1 = -13 \equiv 2$, so $2P = (4, 2)$. For $4P$ the slope is $(3 \cdot 16 + 1)/4 = 49/4 \equiv 4/4 = 1$. Then $x = 1 - 8 \equiv 3$ and $y = 1 \cdot (4 - 3) - 2 \equiv 4$, so $4P = (3, 4)$. For $5P = 4P + P$ the slope is $(1 - 4)/(0 - 3) = 1$. Then $x = 1 - 3 - 0 \equiv 3$ and $y = 1 \cdot (3 - 3) - 4 \equiv 1$, so $5P = (3, 1)$. Check: $27 + 3 + 1 = 31 \equiv 1 = 1^2$.
:::

::: solution exr:eccr-binary-100
$100 = 1100100_2$. After the leading digit, $R = P$. The digits $1, 0, 0, 1, 0, 0$ give $2P, 3P$, then $6P$, then $12P$, then $24P, 25P$, then $50P$, then $100P$. That is 6 doublings and 2 additions. Here $L = 7$ and $s = 3$, so @prop:eccr-double-add-cost gives $L - 1 = 6$ and $s - 1 = 2$.
:::

::: solution exr:eccr-toy-exchange
$A = 2G = (4, 2)$ and $B = 4G = (3, 4)$, by @exr:eccr-f5-five. Alice computes $2B$: the slope is $(3 \cdot 9 + 1)/8 = 28/8 \equiv 3/3 = 1$, so $x = 1 - 6 \equiv 0$ and $y = 1 \cdot (3 - 0) - 4 \equiv 4$. The shared point is $(0, 4)$. Bob gets $4A = 8G$, and $8G = -G = (0, 4)$ since $G$ has order 9.
:::

::: solution exr:eccr-jacobian
With $X = 91$, $Y = 1$, $Z = 1$: $S = 4 \cdot 91 = 364 \equiv 61$ and $M = 3 \cdot 91^2 + 1 = 24844 \equiv 99$. Then $X' = 99^2 - 122 = 9679 \equiv 84$, $Y' = 99(61 - 84) - 8 = -2285 \equiv 38$ and $Z' = 2$. Now $2^{-1} = 51$, $51^2 \equiv 76$ and $51^3 \equiv 38$. So $x = 84 \cdot 76 = 6384 \equiv 21$ and $y = 38 \cdot 38 = 1444 \equiv 30$. This is $4G = (21, 30)$.
:::

::: solution exr:eccr-lean-gcd
The tactic `norm_num` has an extension that evaluates `Nat.gcd` on numerals.

```lean
import Mathlib.Tactic.NormNum.GCD

/-- The factor 599 of 455839 = 599 * 761, as a gcd. -/
example : Nat.gcd 455839 1198 = 599 := by norm_num
```

Here $1198 = 2 \cdot 599$ and $455839 = 599 \cdot 761$, so the gcd is 599, a proper factor. In @fig:eccr-ecm the denominator 315074 plays the part of 1198: it is $2 \cdot 263 \cdot 599$, and its gcd with $n$ is 599.
:::

::: solution exr:eccr-bsgs-101
$Q = (55, 65)$ is not among the baby steps. The giant step is $-11G = (93, 17)$. Then $Q - 11G = (50, 35)$, which is not stored, and $Q - 22G = (89, 33) = 3G$. So $k = 2 \cdot 11 + 3 = 25$.
:::

::: solution exr:eccr-ecm-1715
For $2P$: the slope is $4/2$, and $2^{-1} \equiv 858$, so $\lambda = 2$ and $2P = (4, 1706)$. For $3(2P)$, double $2P$: the numerator is $3 \cdot 16 + 4 = 52$ and the denominator is $2 \cdot 1706 \equiv 1697$, with inverse 1048. So $\lambda \equiv 1331$ and $4P = (1673, 1210)$. Add $2P$: the slope is $(1706 - 1210)/(4 - 1673) \equiv 496/46$, with $46^{-1} \equiv 261$, so $\lambda \equiv 831$ and $6P = (1169, 869)$.

For $4(6P)$, double twice. The first doubling has numerator 837 and denominator $1738 \equiv 23$, with inverse 522. So $\lambda \equiv 1304$ and $12P = (228, 1685)$. The second doubling has denominator $2 \cdot 1685 \equiv 1655$, and $\gcd(1655, 1715) = 5$. So $1715 = 5 \cdot 343$.

Modulo 5 the curve has 8 points and $P$ has order 8, which divides $4! = 24$. Modulo 7, $P$ has order 5, which does not divide 24. So $24P$ is $O$ modulo 5 but not modulo 7. Indeed $1685 \equiv 0 \pmod 5$: modulo 5, $12P$ is a point of order 2.
:::

::: solution exr:eccr-ladder-cost
The ladder makes one addition and one doubling for each of the 256 digits, so 512 operations, whatever $n$ is. In the first pass $R_0 = O$ and the digit is the leading 1, so the addition $R_0 + R_1 = P$ is trivial, but the doubling $2R_1 = 2P$ is not. So the ladder makes 511 real operations. Double-and-add makes 255 doublings and $s - 1$ additions. At best $s = 1$ and it makes 255 operations. On average $s - 1 \approx 127.5$, so about 383. At worst $s = 256$ and it makes 510. Double-and-add adds only at the digits 1, so its time reveals the number of digits 1, and the timing of each step reveals the digits. The ladder does the same work at every digit.
:::

::: solution exr:eccr-nonce-numbers
$h_2 + rd = 31 + 793 = 824 \equiv 23$, and $49 \cdot 23 = 1127 \equiv 59$. So the signature is $(61, 59)$. By @eq:eccr-nonce, $k \equiv (50 - 31)/(11 - 59) = 19/(-48) \equiv 19/41$. Here $41^{-1} \equiv 76$, since $41 \cdot 76 = 3116 = 35 \cdot 89 + 1$, so $k \equiv 19 \cdot 76 = 1444 \equiv 20$. Then $d \equiv (11 \cdot 20 - 50)/61 = 170/61 \equiv 81/61$. Here $61^{-1} \equiv 54$, so $d \equiv 81 \cdot 54 = 4374 \equiv 13$.
:::

::: solution exr:eccr-pohlig-numbers
$n = 105 = 3 \cdot 5 \cdot 7$. For $q = 3$: $35G = (28, 93)$ and $35Q = (28, 8) = -35G = 2 \cdot 35G$, so $k \equiv 2 \pmod 3$. For $q = 5$: $21G = (46, 76)$, $2 \cdot 21G = (86, 34) = 21Q$, so $k \equiv 2 \pmod 5$. For $q = 7$: $15G = (57, 44)$, and its multiples are $(3, 43)$, $(72, 96)$, $(72, 5)$, $(3, 58)$. The last is $5 \cdot 15G = 15Q$, so $k \equiv 5 \pmod 7$. Now $k \equiv 2 \pmod{15}$ gives 2, 17, 32, 47, and $47 \equiv 5 \pmod 7$. So $k = 47$.
:::

::: solution exr:eccr-running-times
With $u = \ln n$, $\log_2 L_n[1/3, c] = c\, u^{1/3} (\ln u)^{2/3} / \ln 2$ with $c \approx 1.923$. This gives about 86.8, 116.9, 138.7, 203.0 and 269.4 for the five moduli. The curves give 80, 112, 128, 192 and 256. The two columns grow at the same rate and differ by 5 to 13 bits. The dropped $o(1)$ and the constant factors of the sieve explain the gap, and the NIST table rounds to the curve sizes.
:::

::: solution exr:eccr-ecm-compute
`TestECMTwelveDigits` in `examples/T4/ecc` runs this. The curves $a = 1, \dots, 16$ fail: for each, the order of $P$ modulo $p$ and modulo $q$ has a prime factor above $10^4$. The curve $a = 17$ splits $n$ at $k = 6329$, after 17 curves, and gives $p$. Modulo $p$ the order of $P$ is
$$ 100000136674 = 2 \cdot 1399 \cdot 5647 \cdot 6329 , $$
which lies in the interval of @thm:ecff-hasse and so is $\#E(\mathbb{F}_p)$. Its largest prime is 6329, so $6329!P = O$ modulo $p$ but $6328!P$ is not. Modulo $q$ the order of $P$ is $2 \cdot 3 \cdot 13 \cdot 241 \cdot 26598541$, with a prime above $10^4$. So only $p$ divides the denominator.
:::

::: solution exr:eccr-ladder-proof
Before the first pass, $(R_0, R_1) = (O, P) = (m_LP, (m_L + 1)P)$. Suppose $R_0 = m_{i+1}P$ and $R_1 = (m_{i+1} + 1)P$ before the pass for $d_i$, and recall $m_i = 2m_{i+1} + d_i$. If $d_i = 0$, the pass gives $2R_0 = 2m_{i+1}P = m_iP$ and $R_0 + R_1 = (2m_{i+1} + 1)P = (m_i + 1)P$. If $d_i = 1$, it gives $R_0 + R_1 = (2m_{i+1} + 1)P = m_iP$ and $2R_1 = (2m_{i+1} + 2)P = (m_i + 1)P$. By induction the claim holds after every pass. After the last pass $R_0 = m_0P = nP$. Each of the $L$ passes makes one addition and one doubling.
:::

::: solution exr:eccr-pohlig-proof
$G$ has order $n$, so $H = (n/q)G$ has order $q$. Put $K_j = k_0 + k_1q + \dots + k_{j-1}q^{j-1}$. Since $k \equiv K_e \pmod{q^e}$ and $j + 1 \leq e$, we have $k - K_j = k_jq^j + uq^{j+1}$ for an integer $u$. Then
$$ \frac{n}{q^{j+1}}(Q - K_jG) = \frac{n}{q^{j+1}}(k - K_j)G = k_j \frac{n}{q}G + u\,nG = k_jH . $$
As $0 \leq k_j < q$ and $H$ has order $q$, the point $k_jH$ fixes $k_j$. So $k_0, k_1, \dots, k_{e-1}$ follow in turn, each from one logarithm in $\langle H \rangle$, and they give $k \bmod q^e$. The moduli $q^e$ for the primes $q \mid n$ are coprime with product $n$. So the Chinese remainder theorem gives $k \bmod n$.
:::

::: solution exr:eccr-ecm-proof
If an inverse fails, the denominator $d$ has $\gcd(d, n) > 1$, and the first case holds. Suppose that every inverse exists up to $k = B$, and that $Q$ never becomes $O$ modulo $n$ before. The curve modulo $p$ is an elliptic curve, as $p \nmid 4a^3 + 27b^2$. By the reduction argument of @sec:eccr-ecm, each step reduces modulo $p$ to the group law of $E(\mathbb{F}_p)$. So after the step for $k$, $Q$ reduces to $k!(P \bmod p)$. At $k = B$ this is $O$, since the order of $P \bmod p$ divides $B!$. An affine point modulo $n$ reduces to an affine point modulo $p$. So $Q = O$ modulo $n$, and the second case holds.
:::

::: solution exr:eccr-ecdsa-proof
Since $N$ is prime and $1 \leq s < N$, $s$ is invertible modulo $N$. From $s \equiv k^{-1}(h + rd)$, we get $k \equiv s^{-1}(h + rd) = wh + wrd \equiv u_1 + u_2d \pmod N$. As $G$ has order $N$,
$$ X = u_1G + u_2Q = u_1G + u_2dG = (u_1 + u_2d)G = kG . $$
Since $1 \leq k < N$ and $N$ is the order of $G$, $X = kG \neq O$, and $x(X) \bmod N = x(kG) \bmod N = r$. Also $1 \leq r, s < N$ by the signing step. So the signature passes.
:::

::: solution exr:eccr-supersingular
(a) $\mathbb{F}_q^\times$ is cyclic of order $q - 1 = 2^m - 1$. For odd $m$, $2^m \equiv 2 \pmod 3$, so $3 \nmid q - 1$. So cubing is a bijection of $\mathbb{F}_q^\times$, and it fixes 0.

(b) The map $y \mapsto y^2 + y$ is additive over $\mathbb{F}_2$, with kernel $\{0, 1\}$. So its image has $q/2$ elements, and each value in the image has two preimages. The trace satisfies $\operatorname{Tr}(y^2) = \operatorname{Tr}(y)$, so $\operatorname{Tr}(y^2 + y) = 0$ and the image lies in the kernel of $\operatorname{Tr}$. The trace is a nonzero polynomial of degree $2^{m-1} < q$, so it is not identically 0, and its kernel has $q/2$ elements. So the image is exactly the kernel.

(c) By (b), $x$ gives two points when $\operatorname{Tr}(x^3) = 0$ and none otherwise. By (a), $x^3$ runs over $\mathbb{F}_q$ as $x$ does. So there are $2 \cdot q/2 = q$ affine points, and $\#E(\mathbb{F}_q) = q + 1$. The curve is nonsingular, since the partial derivative in $y$ is $2y + 1 = 1 \neq 0$. Its trace of Frobenius is $q + 1 - \#E(\mathbb{F}_q) = 0$, and $2 \mid 0$, so $E$ is supersingular.

(d) The order $N$ of a base point divides $q + 1$, which divides $q^2 - 1$. So the Weil pairing maps the logarithm problem in $E(\mathbb{F}_q)$ into $\mathbb{F}_{q^2}^\times$ [@washington2008, Chapter 5]. There index calculus runs in subexponential time, so this curve gives far less security than its size suggests.
:::

::: solution exr:eccr-ecm-fixed-order
(a) By @prop:ecff-x3-minus-x, $\#E(\mathbb{F}_p) = p + 1$. The order of $P$ modulo $p$ divides the group order, so it divides $p + 1$ and hence $B!$. Here $4a^3 + 27b^2 = -4$, prime to $p$. So @thm:eccr-ecm-works applies: step 4 meets a denominator $d$ with $\gcd(d, n) > 1$, or it reaches $Q = O$ modulo $n$.

(b) On this curve the order of $P$ divides $p + 1$, so the method finds $p$ only when $p + 1$ is smooth enough. That is a fixed condition on $p$, like the condition on $p - 1$ in Pollard's method, and it fails for most $p$. Random curves give orders spread over the interval of @thm:ecff-hasse, so each new curve is a new chance at a smooth order.
:::
