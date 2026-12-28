---
title: Solutions
---

## Check yourself

::: answer chk:rsac-opening
1. Since $10^3 = 1000 < N$, the ciphertext is $c = 1000$, and $1000^{171703} \bmod N = 10$. Here the integer cube root of $c$ gives the message too.
2. The proposition does not apply as stated, since $\mathrm{Enc}$ draws $r$. But $r$ does not touch the message. The adversary compares the second part of $c^*$ with $m_0^e \bmod N$, and has the advantage $\frac12$. So the scheme is not CPA-secure.
3. It gives $0.2/4 = 0.05$.
:::

::: answer chk:rsac-hybrid
1. Both parts. $\mathrm{Encaps}$ makes new random choices, so $c_1$ and the key $k$ change, and $c_2$ is an encryption under the new key.
2. If the query comes after the challenge, then $c_2 \ne c_2^*$, since $(c_1^*, c_2) \ne (c_1^*, c_2^*)$, so the query is allowed in @def:symc-cca. If it comes before the challenge, it is allowed too, since that definition allows decryption queries at any time.
3. It gives $2 \cdot 2^{-60} + 2^{-60} = 3 \cdot 2^{-60}$.
:::

::: answer chk:rsac-assumption
1. $\lambda_C(253) = \operatorname{lcm}(10, 22) = 110$, and $3 \cdot 37 = 111$, so the inverse is $37$. Modulo $\varphi(N) = 220$ the inverse is $147$, since $3 \cdot 147 = 441 = 2 \cdot 220 + 1$. They differ, but $147 \equiv 37 \pmod{110}$.
2. The exponent $t$ is odd, so $a^t = (-1)^t = N - 1$, and its square is 1. The term before the first 1 is $N - 1$, which step 9 excludes. In the proof, $u_p = u_q = 1$.
3. Eight, by @prop:qres-mod-n-count with three primes: $x \equiv \pm 1$ modulo 3, 5 and 7 by itself. For example $71 \equiv (-1, 1, 1)$ and $76 \equiv (1, 1, -1)$, with $71^2 = 5041 = 48 \cdot 105 + 1$ and $76^2 = 5776 = 55 \cdot 105 + 1$.
:::

::: answer chk:rsac-textbook
1. $343000 = 70^3 < N$, so the message is the integer cube root, $70$.
2. It gets $5 m_b \bmod N$, and multiplies by $5^{-1} \bmod N = 412899$.
3. The proof needs $m^3 < M$. For larger $m$ the residue $X$ is only $m^3 \bmod M$, and its cube root is not $m$. Also, the message space of the first user is $\mathbb{Z}/N_1\mathbb{Z}$, so this user cannot receive $m \ge N_1$ at all.
:::

::: answer chk:rsac-small-exponents
1. $N^{1/4}/3 \approx 10.62$, so $d = 9$ and $d = 10$ satisfy it, and $d = 11$ does not.
2. $\varphi(N) = N - (p + q - 1) < N$, and $1177389 > N$.
3. About a third of the bits, $2048/3 \approx 682$, a little less for $\epsilon > 0$.
:::

::: answer chk:rsac-padding
1. The point $4048$ is not $2024$, so in the model $H(4048)$ is a uniform string, independent of $H(2024)$. To use the relation $4048 = 2 \cdot 2024$, the adversary must know the root $2024$ of $c^*$, and its query $H(2024)$ is the event $Q$ of the proof.
2. It answers $T[c]$, and it draws this entry if it is new. A later query $u$ with $u \equiv c^d$ gets $T[u^e \bmod N] = T[c]$, the same entry.
3. $n = 2048 - 256 - 256 = 1536$ bits. The term is $2^{40}/2^{256} = 2^{-216}$.
:::

::: answer chk:rsac-rabin
1. The units $2$, $5$, $16$ and $19$. The pair $2, 5$ is not of the form $x, -x$, and $\gcd(5 - 2, 21) = 3$.
2. $1048565 = N - 2024 \equiv -2024$, and $(-x)^2 = x^2$.
3. By @exr:rsac-gm-xor the product $792560$ encrypts $0 \oplus 1 = 1$. Indeed $792560^{509} \bmod 1019 = 1018 = -1$.
:::

::: answer chk:rsac-factoring
1. $N \equiv 2 \pmod{13}$, and 2 is no square modulo 13, since $13 \equiv 5 \pmod 8$. So $(N/13) = -1$, and 13 divides no value $Q(x)$.
2. The relation at $1006$: $6237 = 3^4 \cdot 7 \cdot 11$, and the exponent 4 of 3 is even.
3. Yes. The 2-exponents of the orders are 1 for $1018 = 2 \cdot 509$ and 0 for $253$, and they differ.
:::

## Exercises

::: solution exr:rsac-running-key
1. $c = 123456^3 \bmod 1032247 = 767038$.
2. $c \bmod 1019 = 750$ and $c \bmod 1013 = 197$. Then $m_1 = 750^{679} \bmod 1019 = 157$ and $m_2 = 197^{675} \bmod 1013 = 883$. Next $h = 849 \cdot (157 - 883) \bmod 1019 = 121$, and $m = 883 + 121 \cdot 1013 = 123456$.
3. $686811$ is the inverse of 3 modulo $\varphi(N)$, a multiple of $\lambda_C(N)$, so $3 \cdot 686811 \equiv 1 \pmod{\lambda_C(N)}$ and @lem:rsac-carmichael applies. With squaring and multiplying, $171703$ (18 bits, 12 ones) costs $17 + 11 = 28$ products, and $686811$ (20 bits, 13 ones) costs $19 + 12 = 31$.
:::

::: solution exr:rsac-broadcast-numbers
Start with $x = 221436$. The step for $N_2$ gives $v = (814763 - 221436) \cdot N_1^{-1} \bmod N_2 = 7892$ and $x = 221436 + 7892 \cdot 1050589 = 8291469824$. The step for $N_3$ gives $v = 0$, so $X = 8291469824$, with $M = 1407096829288957333$. The integer cube root of $X$ is $2024$, and $2024^3 = X$ exactly. So the message is $2024$. Only $c_1$ and $c_2$ were needed, since $2024^3 < N_1 N_2 = 1169294000521$, and the step for $N_3$ changed nothing.
:::

::: solution exr:rsac-roots-of-one
A root is $x = b + 1013 h$ with $b = x \bmod 1013$ and $h = 849 (a - b) \bmod 1019$, where $a = x \bmod 1019$. The four pairs $(a, b) = (\pm 1, \pm 1)$ give:

- $(1, 1)$: $x = 1$, and $\gcd(0, N) = N$.
- $(1, -1)$: $b = 1012$, $h = 678$, $x = 687826$, and $\gcd(687825, N) = 1019$.
- $(-1, 1)$: $b = 1$, $h = 340$, $x = 344421$, and $\gcd(344420, N) = 1013$.
- $(-1, -1)$: $x = 1032246$, and $\gcd(1032245, N) = 1$.

These are the four corners of @fig:rsac-square-roots. The roots $\pm 1$ give only trivial divisors.
:::

::: solution exr:rsac-oaep-invert
1. Define $\Psi(s, t) = (s \oplus G(t \oplus H(s)),\ t \oplus H(s))$. Start from $(M, r)$, so $s = M \oplus G(r)$ and $t = r \oplus H(s)$. Then $t \oplus H(s) = r$, and $s \oplus G(r) = M$, so $\Psi(s, t) = (M, r)$. Start from $(s, t)$ and put $(M, r) = \Psi(s, t)$, so $r = t \oplus H(s)$ and $M = s \oplus G(r)$. Then $M \oplus G(r) = s$, and $r \oplus H(s) = t$, so the map sends $(M, r)$ to $(s, t)$. The two maps are inverse to each other, so both are bijections. No property of $G$ and $H$ was used, as in @prop:owfn-feistel: each step adds a function of the other part, and the same function removes it.

2. A message has $n = 10 - 4 - 2 = 4$ bits, so there are $16$ messages. A string $s \,\|\, t$ passes the check exactly when $\Psi(s, t) = (M, r)$ has a block $M$ that ends with two zeros. There are $2^4$ such $M$ and $2^4$ values of $r$, and the bijection of part 1 gives $2^8 = 256$ strings that pass. That is $256/1024 = 1/4 = 2^{-k_1}$ of all strings. The program that draws @fig:rsac-oaep checks this count for 20 random pairs $G$, $H$.
:::

::: solution exr:rsac-one-message
For $0 \le i \le t$ let $H_i$ be the following game. $\mathcal{A}$ gets $pk$. It sends pairs one at a time, and the pair number $j$ gets the answer $\mathrm{Enc}(pk, m_1^j)$ if $j \le i$ and $\mathrm{Enc}(pk, m_0^j)$ if $j > i$, with new random choices for each answer. In the form with chosen ciphertexts, the queries get $\mathrm{Dec}(sk, c)$. Let $\pi_i$ be the probability that $\mathcal{A}$ outputs 1 in $H_i$. The game with $t$ pairs is $H_t$ when $b = 1$ and $H_0$ when $b = 0$, so $\mathrm{Adv}(\mathcal{A}) = \frac12 |\pi_t - \pi_0|$ by @prop:secd-two-forms.

$\mathcal{B}$ gets $pk$, draws $I$ uniformly from $\{1, \ldots, t\}$, and runs $\mathcal{A}$ with $pk$. It answers the pair number $j$ when $\mathcal{A}$ sends it: for $j < I$ with $\mathrm{Enc}(pk, m_1^j)$, for $j > I$ with $\mathrm{Enc}(pk, m_0^j)$, both computed with $pk$, and for $j = I$ it sends $(m_0^I, m_1^I)$ to its challenger and passes on $c^*$. If $\mathcal{A}$ stops before it sends the pair number $I$, then $\mathcal{B}$ sends a pair $(m, m)$ of one message to its challenger and ignores the answer. In the end $\mathcal{B}$ outputs the bit of $\mathcal{A}$. It runs $\mathcal{A}$ one time and computes at most $t - 1$ encryptions.

Each answer is made at the moment that $\mathcal{A}$ asks, with new random choices, and its law depends only on $j$ and on the messages of the pair. So if the bit of the challenger of $\mathcal{B}$ is 1, the view of $\mathcal{A}$ has the law of $H_I$, and if the bit is 0, the law of $H_{I-1}$. If $\mathcal{A}$ stops early, then $H_I$ and $H_{I-1}$ give the same answers to all pairs that it sent, so this still holds. By part 2 of @thm:secd-hybrid,
$$ \Pr[\mathcal{B} \text{ outputs } 1 \mid \text{bit } 1] - \Pr[\mathcal{B} \text{ outputs } 1 \mid \text{bit } 0] = \frac1t \sum_{i=1}^t (\pi_i - \pi_{i-1}) = \frac{\pi_t - \pi_0}{t} , $$
and @prop:secd-two-forms gives $\mathrm{Adv}(\mathcal{B}) = \frac12 |\pi_t - \pi_0|/t = \mathrm{Adv}(\mathcal{A})/t$.

With chosen ciphertexts, $\mathcal{B}$ sends each query of $\mathcal{A}$ to its own oracle, which answers with $\mathrm{Dec}(sk, \cdot)$, as in $H_i$. A query of $\mathcal{A}$ is never a ciphertext that $\mathcal{A}$ got as an answer to a pair. After the challenge, $c^*$ is such a ciphertext, so $\mathcal{B}$ never asks for $c^*$, and all its queries are allowed. For polynomial $t$, a negligible $\mathrm{Adv}(\mathcal{B})$ gives a negligible $\mathrm{Adv}(\mathcal{A}) = t \, \mathrm{Adv}(\mathcal{B})$.
:::

::: solution exr:rsac-broadcast-general
1. By @thm:zn-crt-map, applied $e - 1$ times, there is exactly one $X$ with $0 \le X < M$ and $X \equiv c_i \pmod{N_i}$ for all $i$, and $e - 1$ steps of @alg:zn-crt compute it. The integer $m^e$ satisfies the same congruences, and $0 \le m^e < N_1 \cdots N_e = M$ since $m < N_i$ for each $i$. So $X = m^e$ as integers. Bisection on $[0, N_1)$ finds the integer $e$-th root with about $\log_2 N_1$ tests $y^e \le X$. Each test costs at most $2 \log_2 e$ products of numbers below $M$, if it stops as soon as a power passes $X$. All steps are polynomial in $\log M$ and $e$.
2. Take $e = 3$, $N_1 = 1032247$, $N_2 = 1081519$ and $m = 10^6$. Then $m < N_1, N_2$, but $m^3 = 10^{18} > N_1 N_2 = 1116394743193$. The residue $X < N_1 N_2$ is not $m^3$, and its cube root is below $10^{4.1}$, far from $m$.
3. It needs 65537 users who get the same message. This is why @pit:rsac-small-e says that the exponent is not the fault: the attack works for each $e$ given enough users, and only a random choice in each encryption stops it.
:::

::: solution exr:rsac-common-modulus
1. Since $\gcd(e_1, e_2) = 1$, the extended Euclidean algorithm gives integers $a$ and $b$ with $a e_1 + b e_2 = 1$, and one of them is negative, say $b < 0$. The ciphertext $c_2$ is a unit, since $m$ is. Then $c_1^a (c_2^{-1})^{-b} \equiv m^{a e_1 + b e_2} = m \pmod N$. Everything costs a polynomial number of products in $\log N$.
2. Here $2 \cdot 3 - 1 \cdot 5 = 1$, so $m = c_1^2 c_2^{-1} \bmod N$. With $c_2^{-1} = 65750$ this gives $m = 461920^2 \cdot 65750 \bmod N = 2024$.
3. No. If $m \ne 0$ is not a unit, then the inverse of $c_2$ does not exist, but $\gcd(c_2, N) = \gcd(m, N)$ is $p$ or $q$. Then the adversary has the factors and decrypts directly.
:::

::: solution exr:rsac-multiplicative
1. $c' = 777777 \cdot 27 \bmod N = 355039$. The answer is $c'^d = (c^*)^d \cdot 3^{ed} \equiv 3 m_b \pmod N$. So $m_b = 819837 \cdot 3^{-1} \bmod N = 819837 \cdot 688165 \bmod N = 273279$, and indeed $273279^3 \bmod N = 777777$.
2. By @lem:rsac-carmichael, $r \mapsto r^e$ is a permutation of the units, so $r^e$ is a uniform unit. For each unit $c^*$, the map $u \mapsto c^* u$ is a permutation of the units too. So $c^* r^e$ is uniform for each value of $c^*$, and it is independent of $c^*$. The encryption of a uniform unit is also a uniform unit, so the query looks like an honest ciphertext of an unknown message.
3. No. The map $x \mapsto N - x$ sends the units below $N/2$ to the units above it, so exactly half of the units are below $N/2$. The adversary draws $r$ until $c^* r^e \bmod N < N/2$, which by part 2 takes 2 tries on average.
:::

::: solution exr:rsac-gm-xor
1. Write $c_i = z^{b_i} x_i^2$. Then $c_1 c_2 = z^{b_1 + b_2} (x_1 x_2)^2$. If $b_1 + b_2 \le 1$, this is $z^{b_1 \oplus b_2} w^2$ with $w = x_1 x_2$. If $b_1 = b_2 = 1$, it is $z^0 w^2$ with $w = z x_1 x_2$. In both cases $w$ is a fixed unit times $x_1$, and $x_1$ is uniform and independent of the rest. So $w$ is a uniform unit, and $c_1 c_2$ has the law of a fresh encryption of $b_1 \oplus b_2$.
2. Multiply $c$ by $x^2$ for a new uniform unit $x$. This is the product with an encryption of 0, so by part 1 it is a fresh encryption of the same bit. It needs only $N$.
3. The adversary sends $m_0 = 0$ and $m_1 = 1$ and gets $c^*$. It asks for the decryption of $c' = 4 c^* \bmod N$, the product with $2^2$. Since $c^*$ is a unit and $4 \not\equiv 1 \pmod N$, the query is not $c^*$, so it is allowed. If $c^* = z^b x^2$, then $c' = z^b (2x)^2$, and $2x$ is a unit since $N$ is odd. So the answer is the bit $b$, and the adversary is always right.
4. $1000000 \cdot 967753 \bmod N = 792560$ encrypts $0 \oplus 1 = 1$. Euler's criterion agrees: $792560^{509} \bmod 1019 = 1018 = -1$, so it is no square modulo 1019.
:::

::: solution exr:rsac-wiener-hand
1. The Euclidean algorithm on $e/N = 826163/1300547$ gives
$$ \begin{aligned} 826163 &= 0 \cdot 1300547 + 826163, & 1300547 &= 1 \cdot 826163 + 474384, \\ 826163 &= 1 \cdot 474384 + 351779, & 474384 &= 1 \cdot 351779 + 122605, \\ 351779 &= 2 \cdot 122605 + 106569, & 122605 &= 1 \cdot 106569 + 16036 . \end{aligned} $$
So $a_0, \ldots, a_5 = 0, 1, 1, 1, 2, 1$. The recurrence $k_i = a_i k_{i-1} + k_{i-2}$ and $d_i = a_i d_{i-1} + d_{i-2}$, with $k_{-1} = 1$, $d_{-1} = 0$, $k_{-2} = 0$ and $d_{-2} = 1$, gives the convergents $0/1$, $1/1$, $1/2$, $2/3$, $5/8$ and $7/11$.

2. The tests of @alg:rsac-wiener:

- $0/1$ is skipped, since $k_0 = 0$.
- $1/1$: $\varphi' = 826162$, $s = 474386$ and $D = 225036874808$. Since $474380^2 = 225036384400$ and $474381^2 = 225037333161$, the number $D$ lies strictly between two squares, so it is not a square.
- $1/2$: $\varphi' = 2e - 1 = 1652325$, which is larger than $N$, so it is not $\varphi(N)$. The test confirms this: $s = -351777$, and $D = 123741855541$ is not a square.
- $2/3$: $\varphi' = (3e - 1)/2 = 1239244$, $s = 61304$ and $D = 3752978228$. It lies between $61261^2 = 3752910121$ and $61262^2 = 3753032644$, so it is not a square.
- $5/8$: $8e - 1 = 6609303 \equiv 3 \pmod 5$, so $k_4 = 5$ does not divide $e d_4 - 1$.
- $7/11$: $\varphi' = (11e - 1)/7 = 9087792/7 = 1298256$, $s = 1300547 - 1298256 + 1 = 2292$ and $D = 2292^2 - 4N = 5253264 - 5202188 = 51076 = 226^2$. So $r = 226$, $P = (2292 + 226)/2 = 1259$ and $Q = (2292 - 226)/2 = 1033$.

Since $1259 \cdot 1033 = 1300547$, the attack returns $d = 11$, $p = 1259$ and $q = 1033$, with $\varphi(N) = 1258 \cdot 1032 = 1298256$ and $k = 7$.

3. $N^{1/4} \approx 33.77$, so $N^{1/4}/3 \approx 11.26 > 11$. Without decimals: $d < N^{1/4}/3$ means $81 d^4 < N$, and $81 \cdot 11^4 = 1185921 < 1300547$. The key lies inside the bound of @thm:rsac-wiener, close to its edge. Then $kN - ed = 9103829 - 9087793 = 16036$, and
$$ \left| \frac{e}{N} - \frac{k}{d} \right| = \frac{kN - ed}{dN} = \frac{16036}{14306017} \approx 0.00112 , $$
below $1/(2 \cdot 11^2) = 1/242 \approx 0.00413$, as the proof of @thm:rsac-wiener predicts.
:::

::: solution exr:rsac-kem-plain-hash
1. Both $c'$ and $c^*$ lie in $\{0, \ldots, N - 1\}$. If they were equal, then $(2x^*)^e \equiv x^{*e}$, and since the power is a permutation (@lem:rsac-carmichael), $2x^* \equiv x^*$, so $x^* \equiv 0$, which is not a unit. So $c' \ne c^*$, and the query is allowed. Its answer is $H(c'^d \bmod N)$, and $c'^d \equiv (2x^*)^{ed} \equiv 2x^*$, so $k' = (2x^* \bmod N) \bmod 2^\ell$. For the running key, $c' = 8 \cdot 461920 \bmod N = 598619$, as in @ex:rsac-rsa-kem, and $k' = 4048 \bmod 256 = 208$.

2. Let $w = 2x^* \bmod N$. If $2x^* < N$, then $w = 2x^*$ is even. Otherwise $w = 2x^* - N$ is odd, since $N$ is odd. Since $\ell \ge 1$, $k' = w \bmod 2^\ell$ has the parity of $w$, so the parity of $k'$ tells which case holds. If $k'$ is even, then $k' = 2x^* \bmod 2^\ell = 2(x^* \bmod 2^{\ell - 1})$, and $x^* \bmod 2^{\ell - 1} = k'/2$. If $k'$ is odd, then $2x^* = w + N \equiv k' + N \pmod{2^\ell}$, the number $(k' + N) \bmod 2^\ell$ is even, and $x^* \bmod 2^{\ell - 1} = ((k' + N) \bmod 2^\ell)/2$. In the example $k' = 208$ is even, and $x^* \bmod 128 = 104$. Indeed $2024 = 15 \cdot 128 + 104$.

3. The adversary gets $c^*$ and $k_\beta$, sends $c'$, and computes $v = x^* \bmod 2^{\ell - 1}$ by part 2. It outputs $\beta' = 0$ if $k_\beta \bmod 2^{\ell - 1} = v$, and $\beta' = 1$ otherwise. If $\beta = 0$, then $k_0 = x^* \bmod 2^\ell$, so the test holds and $\beta' = 0$. If $\beta = 1$, then $k_1$ is uniform, and the test holds with probability $2^{1 - \ell}$. So
$$ \Pr[\beta' = \beta] = \tfrac12 \cdot 1 + \tfrac12 (1 - 2^{1 - \ell}) = 1 - 2^{-\ell} , $$
and the advantage is $\frac12 - 2^{-\ell}$.

4. Step 1 fails. It replaces $H(x^*)$ by a fresh string $h^*$ and claims that only the query $x^*$ to $H$ can show the change. This uses fact 1 of @sec:hmsg-random-oracle: a value that nobody asked for is uniform and independent of all else. For $x \bmod 2^\ell$ the value $H(2x^*)$, which the decapsulation query reveals, fixes $\ell - 1$ bits of $H(x^*)$. Step 3 fails too, since the adversary computes $H$ itself and $\mathcal{B}$ sees no queries.
:::

::: solution exr:rsac-rabin-redundancy
1. $c \bmod 1091 = 1054$ and $c \bmod 1103 = 278$. With $(1091 + 1)/4 = 273$ and $(1103 + 1)/4 = 276$, the roots are $1054^{273} \bmod 1091 = 713$ and $278^{276} \bmod 1103 = 553$. A check: $713^2 \equiv 1054 \pmod{1091}$ and $553^2 \equiv 278 \pmod{1103}$. The other roots are $1091 - 713 = 378$ and $1103 - 553 = 550$.

2. Since $1103 \equiv 12 \pmod{1091}$ and $12 \cdot 91 = 1092$, the inverse of $1103$ modulo $1091$ is $91$. For $a = x \bmod 1091$ and $b = x \bmod 1103$, put $h = 91(a - b) \bmod 1091$ and $x = b + 1103 h$.

- $(a, b) = (713, 553)$: $h = 91 \cdot 160 \bmod 1091 = 377$ and $x = 416384$.
- $(a, b) = (378, 553)$: $h = 91 \cdot (-175) \bmod 1091 = 440$ and $x = 485873$.
- $(a, b) = (713, 550)$: $h = 91 \cdot 163 \bmod 1091 = 650$ and $x = 717500$.
- $(a, b) = (378, 550)$: $h = 91 \cdot (-172) \bmod 1091 = 713$ and $x = 786989$.

Each of the four squares to $873854$ modulo $N$. The pairs $\pm x$ are $416384 + 786989 = N$ and $485873 + 717500 = N$.

3. Write a root as $x = 1024 u + v$ with $0 \le v < 1024$. A message has $x < 2^{20}$ and $u = v$. The roots give
$$ \begin{aligned} 416384 &= 1024 \cdot 406 + 640, & 485873 &= 1024 \cdot 474 + 497, \\ 717500 &= 1024 \cdot 700 + 700, & 786989 &= 1024 \cdot 768 + 557 . \end{aligned} $$
All four are below $2^{20} = 1048576$, but only $717500$ has equal halves. So $m = 717500$ and $m_0 = 700$. With $x = 717500$: the root $416384$ has the same residue $713$ modulo $1091$, so $\gcd(717500 - 416384, N) = \gcd(301116, N) = 1091$. The root $786989$ has the same residue $550$ modulo $1103$, so $\gcd(717500 - 786989, N) = 1103$. The root $485873 = N - 717500$ gives $\gcd(485873 - 717500, N) = \gcd(231627, N) = 1$, a trivial divisor. This is the rule after @thm:rsac-rabin: two roots that are not in one pair $\pm x$ give the factors.

4. The messages are the numbers $1025 m_0$ with $0 \le m_0 < 1024$, so there are $1024$ of them, all below $N$. A uniform number modulo $N$ has the form with probability $1024/N \approx 1/1175$, and by the union bound, at least one of three such numbers has it with probability at most $3 \cdot 1024/N \approx 0.0026$. This is a heuristic, since the three wrong roots are not uniform and not independent: $m$ and the factors fix them. For some $N$ there may be messages whose wrong roots also have the form, and then the receiver cannot decide. The rule only makes this rare. With a pattern of $t$ bits in place of 10, the same heuristic gives about $3 \cdot 2^{-t}$.
:::

::: solution exr:rsac-phi-factoring
1. Since $\varphi(N) = N - p - q + 1$, the sum is $s = p + q = N - \varphi(N) + 1$, and $p$ and $q$ are the roots of $X^2 - sX + N$. With $D = s^2 - 4N = (p - q)^2$, they are $(s \pm \sqrt D)/2$. For the example $s = 1032247 - 1030216 + 1 = 2032$, $D = 4129024 - 4128988 = 36$, and the roots are $(2032 \pm 6)/2 = 1019$ and $1013$.
2. Run the algorithm for $\varphi(N)$, apply part 1 to its answer, and check that the two numbers multiply to $N$. This factors $N$ whenever the answer is right, so with probability $\varepsilon$, at the extra cost of part 1. Conversely, from $p$ and $q$ comes $\varphi(N) = (p - 1)(q - 1)$. So computing $\varphi(N)$ and factoring $N$ are equally hard, which is not known for the RSA problem.
3. Run @alg:rsac-factor-from-d with $L = \lambda_C(N)$ in place of $ed - 1$, written as $2^s t$. The proof of @thm:rsac-factor-from-d uses only that $p - 1$ and $q - 1$ divide $2^s t$, and this holds for each multiple of $\lambda_C(N)$. So each round succeeds with probability at least $\frac12$. Part 1 does not apply directly, since $\lambda_C(N) = \varphi(N)/g$ with $g = \gcd(p - 1, q - 1)$, which is unknown. For the running key $g = 2$, but in general $g$ can be large.
:::

::: solution exr:rsac-order-bound
1. Use the notation of the proof of @prop:rsac-order-factoring. There, $a$ fails exactly when $v_1 = \cdots = v_k$, and the $a_i$ are independent uniform units. The group of units modulo $p_i^{e_i}$ is cyclic of even order $2^{s_i} t_i$, and half of its elements have $v_i = s_i$. So each value of $v_i$ has probability at most $\frac12$. Fix $a_1$, and so $v_1 = w$. Then the events $v_i = w$ for $i = 2, \ldots, k$ are independent, each of probability at most $\frac12$. So $\Pr[\text{fail} \mid a_1] \le 2^{-(k-1)}$, and the average over $a_1$ gives $2^{1-k}$.
2. If $p_i \equiv 3 \pmod 4$ and $e_i = 1$, then $p_i - 1 = 2 t_i$ with $t_i$ odd, so $v_i$ is 0 or 1, each with probability exactly $\frac12$. Then $a$ fails exactly when all $v_i$ are 0 or all are 1, with probability $2 \cdot 2^{-k} = 2^{1-k}$.
3. The group of units modulo $p^2$ is cyclic by @prop:ord-lift-prime-power, so $-1$ is its only element of order 2. If $r$ is even, $a^{r/2}$ has order 2, so it is $-1$. So every unit fails, and the bound $1 - 2^{1-k} = 0$ says the same.
:::

::: solution exr:rsac-crt-fault
1. $h = 849 \cdot (1005 - 1010) \bmod 1019 = 850$, and $m' = 1010 + 850 \cdot 1013 = 862060$.
2. $m'^3 \bmod N = 286652$, and $\gcd(461920 - 286652, N) = \gcd(175268, N) = 1019$. In general $m'^e \equiv m^e \equiv c \pmod p$. Modulo $q$, the map $x \mapsto x^e$ is a permutation, since $\gcd(e, q - 1) = 1$, so $m' \not\equiv m$ gives $m'^e \not\equiv c \pmod q$. So $p$ divides $m'^e - c$ and $q$ does not, and the gcd is $p$. The adversary needs only $c$, $m'$ and the public key.
3. Before the answer, the receiver checks that $m'^e \equiv c \pmod N$, and it sends nothing if the check fails. This costs one power with the exponent $e$, two products for $e = 3$ and 17 for $e = 65537$, far less than the two powers of the decryption.
:::

::: solution exr:rsac-self-reduction
1. Repeat $t$ times: draw a uniform unit $r$, put $y' = y r^e \bmod N$, and get $x' = \mathcal{A}(y')$. If $x'^e \equiv y'$, return $x = x' r^{-1} \bmod N$. Then $x^e = x'^e r^{-e} \equiv y' r^{-e} = y$, so each return is right. By @exr:rsac-multiplicative, part 2, each $y'$ is a uniform unit, and the rounds are independent. A round succeeds when $y' \in G$, with probability at least $\varepsilon$. So all $t$ rounds fail with probability at most $(1 - \varepsilon)^t$.
2. Since $1 - \varepsilon \le e^{-\varepsilon}$, the error is at most $e^{-\varepsilon t}$, which is below $\delta$ for $t \ge \ln(1/\delta)/\varepsilon$.
3. If an efficient $\mathcal{A}$ solves a fraction $\varepsilon \ge 1/\mathrm{poly}(\lambda)$ of the $y$ for a key, then $t = \lambda/\varepsilon$ rounds solve every $y$ for this key, except with probability $e^{-\lambda}$, in polynomial time. So either every efficient algorithm solves only a negligible fraction of the $y$, or all $y$ are easy. The uniform $y$ of @def:rsac-rsa-problem loses nothing against the worst $y$ for a fixed key. The argument does not move between keys.
:::

::: solution exr:rsac-sieve-step
1. The prime 2 is always in the factor base. For an odd prime $p$, the symbol $(N/p)$ is 1 when $N \bmod p$ is a nonzero square modulo $p$. Here $N \equiv 1 \pmod 3$, $N \equiv 4 = 2^2 \pmod 5$, $N \equiv 9 = 3^2 \pmod{11}$ and $N \equiv 9 = 3^2 \pmod{13}$, so these symbols are 1. But $N \equiv 3 \pmod 7$, and the squares modulo 7 are $1, 2, 4$, so $(N/7) = -1$. The factor base is $\{2, 3, 5, 11, 13\}$.

2. The factorizations and the vectors over $(2, 3, 5, 11, 13)$ are
$$ \begin{aligned} Q(1268) &= 495 = 3^2 \cdot 5 \cdot 11, & v_1 &= (0, 0, 1, 1, 0), \\ Q(1273) &= 13200 = 2^4 \cdot 3 \cdot 5^2 \cdot 11, & v_2 &= (0, 1, 0, 1, 0), \\ Q(1279) &= 28512 = 2^5 \cdot 3^4 \cdot 11, & v_3 &= (1, 0, 0, 1, 0), \\ Q(1313) &= 116640 = 2^5 \cdot 3^6 \cdot 5, & v_4 &= (1, 0, 1, 0, 0), \\ Q(1327) &= 153600 = 2^{11} \cdot 3 \cdot 5^2, & v_5 &= (1, 1, 0, 0, 0) . \end{aligned} $$

3. We look for $c_1, \ldots, c_5 \in \mathbb{F}_2$, not all zero, with $\sum c_i v_i = 0$. The coordinates give one equation each:
$$ c_3 + c_4 + c_5 = 0, \quad c_2 + c_5 = 0, \quad c_1 + c_4 = 0, \quad c_1 + c_2 + c_3 = 0 , $$
and the coordinate of 13 gives nothing. Elimination gives $c_4 = c_1$ and $c_5 = c_2$, then $c_3 = c_4 + c_5 = c_1 + c_2$, and the last equation becomes $c_1 + c_2 + c_1 + c_2 = 0$, which always holds. So $c_1$ and $c_2$ are free, the solutions form a space of dimension 2, and the three nonzero solutions are
$$ S_1 = \{1268, 1279, 1313\}, \quad S_2 = \{1273, 1279, 1327\}, \quad S_3 = \{1268, 1273, 1313, 1327\} . $$
Here $S_3$ is the sum of the first two: $1279$ occurs twice and drops out.

4. For $S_1$, the product of the values is $2^{10} \cdot 3^{12} \cdot 5^2 \cdot 11^2$, so $Y = 2^5 \cdot 3^6 \cdot 5 \cdot 11 = 1283040$. Then $1268 \cdot 1279 \equiv 14443$ and $14443 \cdot 1313 \equiv 1283040 \pmod N$, so $X = Y$ and $\gcd(X - Y, N) = N$. This set gives nothing, and step 9 tries another one.

For $S_2$, the product is $2^{20} \cdot 3^6 \cdot 5^4 \cdot 11^2$, so $Y = 2^{10} \cdot 3^3 \cdot 5^2 \cdot 11 = 7603200 \equiv 1173884 \pmod N$. Then $1273 \cdot 1279 \equiv 20838$ and $20838 \cdot 1327 \equiv 327433$, so $X = 327433$. Now $X - Y = -846451 = -821 \cdot 1031$, and $\gcd(X - Y, N) = 1031$. So $N = 1031 \cdot 1559$.

For $S_3$, the product is $2^{20} \cdot 3^{10} \cdot 5^6 \cdot 11^2$, so $Y = 2^{10} \cdot 3^5 \cdot 5^3 \cdot 11 = 342144000 \equiv 1390252$. The partial products are $6835$, $937710$ and $X = 268524$. Then $X - Y = -1121728 = -1088 \cdot 1031$, and the gcd is again $1031$.

So two of the three sets give the factor. This agrees with the remark after @alg:rsac-quadratic-sieve that a set gives a factor about half of the time.

5. The value $Q(1295) = 69696 = 264^2$ is a square by itself, and its vector is zero. With $S = \{1295\}$, $X = 1295$ and $Y = 264$. Then $N = 1295^2 - 264^2 = (1295 - 264)(1295 + 264) = 1031 \cdot 1559$, and $\gcd(X - Y, N) = 1031$. This is Fermat's method: a number $N = pq$ with $p < q$ is $x^2 - y^2$ with $x = (p + q)/2$ and $y = (q - p)/2$, and here $x = 1295$ is close to $\sqrt N$ because the two factors are close. Every $x > \sqrt N$ with $Q(x) = y^2$ gives a factorization $N = (x - y)(x + y)$, so for $N = pq$ the only such $x$ are $(p + q)/2$ and $(N + 1)/2$. When the factors are far apart, both lie far above the range of the sieve.
:::

::: solution exr:rsac-partial-message
1. Let $f(x) = (m_0 + x)^3 - c$, with its coefficients reduced modulo $N$. It is monic of degree 3, and $f(x_0) \equiv m^3 - c \equiv 0 \pmod N$. @prop:rsac-coppersmith with $\delta = 3$ and $X = N^{1/3 - \epsilon}$ finds all roots below $X$, among them $x_0$, with one run of LLL in dimension $O(\min(1/\epsilon, \log_2 N))$. The adversary tests each root by cubing $m_0 + x$. The time is polynomial in $\log N$ and $1/\epsilon$.
2. Now $f(x) = (A + 2^j x)^3 - c$ has the leading coefficient $2^{3j}$. Since $N$ is odd, $u = 2^{-3j} \bmod N$ exists, and $g(x) = u f(x)$, reduced modulo $N$, is monic with the same roots modulo $N$. Part 1 applies to $g$.
3. The RSA assumption is about a uniform unit. Here $m$ lies in a known set of fewer than $N^{1/3}$ elements, a fraction below $2N^{-2/3}$ of all units, since $\varphi(N) > N/2$, and this is negligible. The assumption says nothing about such a set.
4. The bound is $N^{1/65537} < 2^{2048/65537} < 2^{0.04}$, so only $|x_0| \le 1$, less than two bits. The method finds nothing of use for a large $e$.
:::

::: solution exr:rsac-bleichenbacher
1. The query is conforming only if $ms \bmod N$ lies in $\{2B, \ldots, 3B - 1\}$. Since $s \le N/(3B)$ and $m < 3B$, we have $ms < N$, so $ms \bmod N = ms$. Since $s \ge 2$ and $m \ge 2B$, we have $ms \ge 4B > 3B - 1$. So the query is not conforming.

2. By induction on $i$. The number $m$ lies in $[2B, 3B - 1]$, the only interval of $M_0$. Let $m$ lie in $[a, b]$ in $M_{i-1}$. The factor $s_i$ was accepted, so $c\,s_i^e \bmod N$ is conforming, and $(c\,s_i^e)^d \equiv m s_i$ by @lem:rsac-carmichael. So @eq:rsac-conforming holds with $s = s_i$. By @lem:rsac-bleichenbacher, some $r$ in @eq:rsac-bleichenbacher-r gives an interval @eq:rsac-bleichenbacher-interval that contains $m$. It is not empty, so it is in $M_i$. The algorithm stops only when $M_i$ is one interval $[a, a]$. This interval contains $m$, so $a = m$, and $s_0 = 1$.

3. An interval of $M_i$ lies in $[(2B + rN)/s_i, (3B - 1 + rN)/s_i]$, of length $(B - 1)/s_i$. A real interval of length $L$ holds at most $\lfloor L \rfloor + 1$ integers. In step 2c, $s_i \ge (2B + rN)/b$ and $rN \ge 2(b s_{i-1} - 2B)$. So $s_i \ge (2 b s_{i-1} - 2B)/b = 2 s_{i-1} - 2B/b$, and $2B/b \le 1$. Hence $s_i - 1 \ge 2(s_{i-1} - 1)$, and after $j$ such steps $s_{t+j} - 1 \ge 2^j (s_t - 1)$. An interval holds one number when $\lfloor (B-1)/s \rfloor = 0$, that is when $s \ge B$. This holds if $2^j (s_t - 1) \ge B - 1$. By part 1, $s_t \ge s_1 > N/(3B) > 85$, so $j = \lceil \log_2 ((B-1)/(s_t - 1)) \rceil$ steps are enough, fewer than $\log_2 B = 8(k-2)$. This says nothing about the number of intervals, but each of them is now one candidate.

4. By @eq:rsac-bleichenbacher-r, $r$ lies in a real interval of length
$$ \frac{(b s_i - 2B) - (a s_i - 3B + 1)}{N} = \frac{s_i (b - a) + B - 1}{N} , $$
which gives the count. For $i = 1$ we have $b - a = B - 1$, so there are at most $\lfloor (s_1 + 1)(B-1)/N \rfloor + 1$ values of $r$, about $s_1 B/N + 1$. Each gives at most one interval. So the first factor can split the set into many pieces when $s_1$ is large, and then step 2b is needed.

5. The block is well formed when the 8 bytes after $\texttt{00}\,\texttt{02}$ are not 0, and one of the other $k - 10$ bytes is 0. The bytes are independent and uniform, so the probability of the first event is $(255/256)^8$, that of the second is $1 - (255/256)^{k-10}$, and $p$ is their product. For $k = 32$, $p \approx 0.969 \cdot 0.0825 \approx 0.080$. For $k = 128$, $p \approx 0.969 \cdot 0.370 \approx 0.358$. In the model each query of step 2a is conforming with probability $q = pB/N$, so the number of queries has a geometric law with mean $1/q$. This is about $53164/0.080 \approx 665000$ in the first case and $65536/0.358 \approx 183000$ in the second. The probability of at most 61047 queries is $1 - (1 - q)^{61047} \approx 1 - e^{-61047/665000} \approx 0.09$. So the run was lucky, but not by a surprising amount.
:::

::: solution exr:rsac-order-compute
`Order(2, N, limit)` returns $r = 46828$, after $r - 1$ products, and `FactorWithOrder(2, N, limit)` returns $1019$ and $1013$, as in @ex:rsac-order-factoring. For $a = 3$ the order is $515108 = \lambda_C(N)$, after $515107$ products, and $y = 3^{257554} \bmod N = 687826$ gives $\gcd(y - 1, N) = 1019$ and $\gcd(y + 1, N) = 1013$. For $a = 6$ the order is $257554$, after $257553$ products, and $y = 6^{128777} \bmod N = 344421$ gives $\gcd(y - 1, N) = 1013$ and $\gcd(y + 1, N) = 1019$. The orders modulo $1019$ and $1013$ explain this. For $a = 3$ they are $509$ and $1012$, with 2-exponents 0 and 2, so $y \equiv 1 \pmod{1019}$. For $a = 6$ they are $1018$ and $253$, with 2-exponents 1 and 0, so $y \equiv 1 \pmod{1013}$. In each case $\gcd(y - 1, N)$ is the prime with the smaller 2-exponent. The test `TestExerciseNumbers` of the package checks these numbers.
:::

::: solution exr:rsac-lean
```lean
example (p : ℕ) [Fact p.Prime] (e d k : ℕ) (h : e * d = (p - 1) * k + 1) (x : ZMod p) :
    x ^ (e * d) = x := by
  rw [h]
  by_cases hx : x = 0
  · simp [hx]
  · rw [pow_succ, pow_mul, ZMod.pow_card_sub_one_eq_one hx, one_pow, one_mul]
```
After the rewrite with `h` the goal is $x^{(p-1)k + 1} = x$. For $x = 0$ both sides are 0, since the exponent is at least 1, and `simp` closes the goal. Otherwise $x^{(p-1)k+1} = (x^{p-1})^k \cdot x = 1^k \cdot x = x$, by `pow_succ`, `pow_mul` and Fermat's little theorem. This is the step modulo $p$ in the proof of @lem:rsac-carmichael. The proof was checked with Lean 4 and Mathlib.
:::
