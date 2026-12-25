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
3. The adversary sends $m_0 = 0$ and $m_1 = 1$ and gets $c^*$. It asks for the decryption of $c' = 4 c^* \bmod N$, the product with $2^2$. Since $c^*$ is a unit and $4 \not\equiv 1 \pmod N$, the query is not $c^*$, so it is allowed. By part 2 the answer is the bit $b$, so the adversary is always right.
4. $1000000 \cdot 967753 \bmod N = 792560$ encrypts $0 \oplus 1 = 1$. Euler's criterion agrees: $792560^{509} \bmod 1019 = 1018 = -1$, so it is no square modulo 1019.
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

::: solution exr:rsac-partial-message
1. Let $f(x) = (m_0 + x)^3 - c$, with its coefficients reduced modulo $N$. It is monic of degree 3, and $f(x_0) \equiv m^3 - c \equiv 0 \pmod N$. @prop:rsac-coppersmith with $\delta = 3$ and $X = N^{1/3 - \epsilon}$ finds all roots below $X$, among them $x_0$, with one run of LLL in dimension $O(\min(1/\epsilon, \log_2 N))$. The adversary tests each root by cubing $m_0 + x$. The time is polynomial in $\log N$ and $1/\epsilon$.
2. Now $f(x) = (A + 2^j x)^3 - c$ has the leading coefficient $2^{3j}$. Since $N$ is odd, $u = 2^{-3j} \bmod N$ exists, and $g(x) = u f(x)$, reduced modulo $N$, is monic with the same roots modulo $N$. Part 1 applies to $g$.
3. The RSA assumption is about a uniform unit. Here $m$ lies in a known set of fewer than $N^{1/3}$ elements, a fraction below $N^{-2/3}$ of all units, which is negligible. The assumption says nothing about such a set.
4. The bound is $N^{1/65537} < 2^{2048/65537} < 2^{0.04}$, so only $|x_0| \le 1$, less than two bits. The method finds nothing of use for a large $e$.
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
