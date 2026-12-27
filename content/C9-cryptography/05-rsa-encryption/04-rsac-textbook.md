---
title: Textbook RSA fails
---

The map $m \mapsto m^e \bmod N$ is hard to invert under the RSA assumption. Used directly as encryption, it is still insecure. This section collects the reasons. Each attack works on toy numbers in a few lines, and each one shows a property that a secure scheme must not have.

Textbook RSA is the scheme of @ex:rsac-running-key: $pk = (N, e)$, $sk = (N, d)$, $\mathrm{Enc}(pk, m) = m^e \bmod N$ and $\mathrm{Dec}(sk, c) = c^d \bmod N$, with messages in $\mathbb{Z}/N\mathbb{Z}$ and keys from $\mathrm{GenRSA}$. Two of its properties are fatal. It makes no random choice. And it respects products: for all $m_1, m_2$,
$$ \mathrm{Enc}(pk, m_1) \cdot \mathrm{Enc}(pk, m_2) = m_1^e m_2^e = (m_1 m_2)^e = \mathrm{Enc}(pk, m_1 m_2) \pmod N . $$ {#eq:rsac-multiplicative}

::: proposition prop:rsac-textbook-fails (Textbook RSA is not secure)
In textbook RSA:

1. An adversary that computes one encryption has the advantage $\frac12$ in the game with chosen plaintexts.
2. An adversary that computes no encryption has the advantage $\frac12$ in the same game: from $c = m^e \bmod N$ it finds the Jacobi symbol $\bigl(\frac{m}{N}\bigr)$.
3. An adversary with one decryption query has the advantage $\frac12$ in the game with chosen ciphertexts, for any pair of nonzero messages.
:::

::: proof
Part 1 is @prop:rsac-deterministic.

For part 2, the exponent $e$ is odd, since $\gcd(e, \lambda_C(N)) = 1$ and $\lambda_C(N) = \operatorname{lcm}(p - 1, q - 1)$ is even. By the rules of @prop:rcp-jacobi-rules,
$$ \Bigl(\frac{c}{N}\Bigr) = \Bigl(\frac{m^e}{N}\Bigr) = \Bigl(\frac{m}{N}\Bigr)^e = \Bigl(\frac{m}{N}\Bigr) $$
for every unit $m$, since $(\pm 1)^e = \pm 1$ for odd $e$. The adversary sends two units $m_0, m_1$ with $\bigl(\frac{m_0}{N}\bigr) = 1$ and $\bigl(\frac{m_1}{N}\bigr) = -1$. Such units exist: let $r$ be a quadratic nonresidue modulo $p$, and let $m_1$ be the unit with $m_1 \equiv r \pmod p$ and $m_1 \equiv 1 \pmod q$, by @thm:zn-crt-map. Then $\bigl(\frac{m_1}{N}\bigr) = \bigl(\frac{r}{p}\bigr)\bigl(\frac{1}{q}\bigr) = -1$, and $m_0 = 1$ works. In the game, the adversary computes $\bigl(\frac{c^*}{N}\bigr)$ with @alg:rcp-jacobi, which needs no factors, and answers $b' = 0$ if it is 1 and $b' = 1$ otherwise. It is always right.

For part 3, the adversary sends two different messages $m_0, m_1 \ne 0$ and gets $c^*$. It asks for the decryption of $c' = -c^* \bmod N$. This query is allowed: $c^* \ne 0$, since $m_b \ne 0$ and $x \mapsto x^e$ is a permutation, so $-c^* \ne c^*$ for odd $N$. Since $e$ is odd, $c' = (-1)^e c^* = (-1)^e m_b^e = (-m_b)^e$, so the answer is $-m_b \bmod N$. The adversary negates it, reads $m_b$, and is always right.
:::

Part 2 shows that a scheme can leak with no random choice at fault: the bit $\bigl(\frac{m}{N}\bigr)$ comes out of every ciphertext. Part 3 uses @eq:rsac-multiplicative with the factor $(-1)^e$. Any other factor $r^e$ works as well, and then the answer is $r m_b$.

::: example ex:rsac-textbook (The three attacks on the running key)
With the running key, $c^* = 461920$ is the encryption of $2024$. Part 1: whoever guesses $2024$ checks $2024^3 \bmod N = 461920$. Part 2: both $\bigl(\frac{2024}{N}\bigr)$ and $\bigl(\frac{461920}{N}\bigr)$ are 1, while $\bigl(\frac{3}{N}\bigr) = -1$, so $c^*$ is not the encryption of 3, and nobody had to decrypt. Part 3 with $r = 2$: the query $c' = 461920 \cdot 2^3 \bmod N = 598619$ decrypts to $4048 = 2 \cdot 2024$.
:::

## One message to three users

Small public exponents make encryption fast, and $e = 3$ was a common choice. Suppose that a sender encrypts the same message $m$ for three users with $e = 3$ and moduli $N_1, N_2, N_3$. The adversary sees $c_i = m^3 \bmod N_i$ and no secret key.

::: proposition prop:rsac-broadcast (One message, three moduli)
Let $N_1, N_2, N_3$ be pairwise coprime, let $0 \le m < \min_i N_i$, and let $c_i = m^3 \bmod N_i$. Then $m$ can be computed from $(N_i, c_i)_{i = 1, 2, 3}$ in time polynomial in $\log M$, where $M = N_1 N_2 N_3$.
:::

::: proof
By the Chinese remainder theorem (@thm:zn-crt-map, applied twice) there is exactly one $X$ with $0 \le X < M$ and $X \equiv c_i \pmod{N_i}$ for $i = 1, 2, 3$, and @alg:zn-crt computes it. The integer $m^3$ satisfies the same three congruences, and $0 \le m^3 < N_1 N_2 N_3 = M$ since $m < N_i$ for each $i$. By uniqueness $X = m^3$ as integers, not only modulo $M$. So $m$ is the integer cube root of $X$. Bisection on the interval $[0, N_1)$ finds it with about $\log_2 N_1$ cubes, each of a number below $N_1$. The steps of @alg:zn-crt are two inverses and a few products of numbers below $M$, so the whole cost is polynomial in $\log M$.
:::

The proof never uses $p$, $q$ or $d$, and it never breaks the RSA problem. Each single $c_i$ hides $m$ as well as RSA can. Together the three ciphertexts fix $m^3$ in a range where the reduction modulo $M$ does nothing. @exr:rsac-broadcast-general extends the proof to $e$ users with exponent $e$. If two of the moduli are different but not coprime, their gcd is a common prime, and both keys are broken, which is even worse. Equal moduli are the case of the shared modulus below.

::: example ex:rsac-broadcast (2024 to three users)
Let $N_1 = 1032247 = 1013 \cdot 1019$, $N_2 = 1081519 = 1031 \cdot 1049$ and $N_3 = 1157551 = 1061 \cdot 1091$, all with $e = 3$. The message 2024 gives
$$ c_1 = 461920, \qquad c_2 = 545170, \qquad c_3 = 1089562 . $$ {#eq:rsac-broadcast-cs}
@alg:zn-crt starts with $x = 461920$. The step for $N_2$ gives $v = (545170 - 461920) \cdot N_1^{-1} \bmod N_2 = 8032$ and $x = 461920 + 8032 \cdot 1032247 = 8291469824$. The step for $N_3$ gives $v = 0$, so $X = 8291469824$, and $M = 1292283851377800343$. The cube root of $X$ is $2024$ exactly. Here two moduli are enough, since $m^3 \approx 8.3 \cdot 10^{9}$ is already below $N_1 N_2 \approx 1.1 \cdot 10^{12}$. The proposition needs three because $m$ may be as large as $\min_i N_i$. @fig:rsac-broadcast shows the sizes.
:::

::: figure fig:rsac-broadcast {fig=c9-rsac-broadcast width=0.9}
The sizes in @ex:rsac-broadcast on a scale of $\log_{10}$: the message $m = 2024$, the three moduli $N_i$ near $10^6$, the cube $m^3 = 8291469824$, and the products $N_1 N_2$ and $M = N_1 N_2 N_3$. The cube lies below $M$, so the residue modulo $M$ that the Chinese remainder theorem gives is the cube itself.
:::

## Small messages and shared moduli

Three more faults follow from the same algebra.

- Small messages. If $m^e < N$, then $c = m^e$ as an integer, and the integer $e$-th root of $c$ is $m$. For the running key with $e = 3$ this holds for all $m \le 101$, since $101^3 = 1030301 < N < 102^3$. A key of 128 bits for a symmetric cipher, sent with $e = 3$ under a modulus of 2048 bits, has $m^3 < 2^{384} < N$ and comes out in one root.
- Few messages. If the message is one of a small known set, such as "yes" and "no", the adversary encrypts each candidate and compares. This is part 1 of @prop:rsac-textbook-fails in daily use.
- Shared moduli. If two users share $N$ and one of them knows his own $d$, he finds the factors by @thm:rsac-factor-from-d. And if one message goes to both under coprime exponents $e_1$ and $e_2$, anyone recovers it without any secret key (@exr:rsac-common-modulus).

Håstad extended the attack on three users to messages that are not equal but related, such as $m$ with a different header for each user [@hastad1988]. Then the moduli fix a polynomial equation in $m$, and lattice methods find its small root. @sec:rsac-small-exponents states the tool.

The cure for all of these faults is the same. The sender adds random bits to the message before the power, by an encoding that a standard fixes [@rfc8017, Section 7]. @sec:rsac-padding gives such an encoding, OAEP, and a mechanism with a proof in the random oracle model.

::: pitfall pit:rsac-small-e (A small exponent is not the fault)
The attacks of this section use $e = 3$, but the fault is the missing randomness. With the padding OAEP of @sec:rsac-padding, RSA is secure under chosen ciphertexts in the random oracle model for every $e$, $e = 3$ included, when the RSA problem is hard [@fujisaki2004]. The exponent $e = 65537 = 2^{16} + 1$ is also common. It costs 17 products for each encryption by @prop:zn-power-cost, and the plain attack of @prop:rsac-broadcast would need 65537 users.
:::

::: check chk:rsac-textbook
1. Under the running key, which message has the ciphertext $343000$? Find it without $d$.
2. The adversary of part 3 of @prop:rsac-textbook-fails queries $c' = c^* \cdot 5^3 \bmod N$. What does it get back, and how does it find $m_b$?
3. In @prop:rsac-broadcast, what goes wrong if $m \ge N_1$?
:::
