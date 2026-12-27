---
title: Solutions
---

## Check yourself

::: answer chk:dsig-opening
1. In the normal form it does not win, since $m$ was a query. In the strong form it wins, since the pair $(m, \sigma')$ is not one of the answers.
2. The message $2^3 = 8$. A value $\sigma$ is the signature on $m$ exactly when $\sigma^3 \equiv m \pmod N$.
3. The tag of a code is checked with the secret key, so an adversary cannot test its guesses, and a code for one message can make every guess equally likely to be right. A signature is checked with the public key. An adversary without a bound on time tries all strings $\sigma$ until the check passes.
:::

::: answer chk:dsig-one-time
1. $(x_{1,0}, x_{2,1}, x_{3,0}) = (233, 385, 130)$.
2. The largest checksum is $64 \cdot 15 = 960$. A hash with all digits $15$ has the checksum $0$, with the digits $(0, 0, 0)$. So it opens $f^{15}(x_i) = y_i$ for $i \le 64$, the public ends, and the starts $x_{65}, x_{66}, x_{67}$.
3. It signs $2^{10} = 1024$ messages, and a proof holds $10$ hashes.
:::

::: answer chk:dsig-fdh
1. So that $m^*$ is one of the queries $m_1, m_2, \ldots$. The reduction puts $y$ only into a hash query. If $H(m^*)$ were drawn after the forgery, no guess $j$ could hit it.
2. Here $Q = 2^{40} + 2^{20} + 1$, so $\mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) \ge \frac{1}{2Q}$, about $2^{-41}$.
3. The values below $2^{256}$ form a part of at most $2^{256}/2^{2047} = 2^{-1791}$ of $\mathbb{Z}/N$. The reduction must answer one query with $y$, a uniform unit, and the other queries with uniform units $r_i^e$. These values are almost never below $2^{256}$, so the answers do not have the law of the real hash, and the adversary need not behave as in the real game.
:::

::: answer chk:dsig-schnorr
1. $s = 77 + 123 = 200$. The check: $360 \cdot 572 = 205920 = 100 \cdot 2039 + 2020$, and $4^{200} \bmod 2039 = 2020$.
2. $x = (s_3 - s_2)/(3 - 2) = s_3 - s_2 \bmod q$. With $k = 77$ the answers are $323$ and $446$, and $446 - 323 = 123$.
3. The real checker draws $e$ after it gets $R$. A cheater who uses @eq:dsig-simulate must fix $e$ before $R$, and it passes only if the checker draws the same $e$, with probability $1/h$.
:::

::: answer chk:dsig-forking
1. Let $(R, s)$ be the signature on $m$. The check $g^s = R \, y^{H(R)}$ does not contain the message, so $(R, s)$ is valid on every message $m'$.
2. $0.5\,(0.5/10 - 1/1019) = 0.5\,(0.05 - 0.00098) \approx 0.0245$.
3. Without $x$ it can make a valid pair $(R, s)$ only for a challenge $e$ that it chose before $R$, by @eq:dsig-simulate. A real oracle would give some other value at $(R, m)$. So the simulator must set $H(R, m) = e$ itself.
:::

::: answer chk:dsig-dsa
1. $(r, -s \bmod N)$. It is the signature with the nonce $-k$: the point $-kG$ has the same first coordinate as $kG$, and $(-k)^{-1}(h + r d) = -s$.
2. $678 \cdot 32 = 21696 = 21 \cdot 1021 + 255$ and $100 + 252 \cdot 345 = 87040 = 85 \cdot 1021 + 255$.
3. The two signatures are equal. The observer learns that the message was signed two times, and nothing more: the two linear equations in $k$ and the key are the same equation.
:::

::: answer chk:dsig-bls
1. $\sigma_1 = 4P_0$, so $\hat e(\sigma_1, P_0) = z^4$. Also $H(\texttt{buy}) = 7P_0$ and $pk_1 = 3P_0$, so $\hat e(H(\texttt{buy}), pk_1) = z^{21} = z^4$, since $21 \equiv 4 \pmod{17}$.
2. The signatures are unique, because $u \mapsto \hat e(u, g)$ is one to one. So no new valid signature on an old message exists, and every forgery in the strong form is a forgery in the normal form.
3. $\sigma = h(m) \, pk_1$. This equals $h(m)\,x_1 P_0 = x_1 H(m)$, the signature.
:::

::: answer chk:dsig-certificates
1. Three signatures. It must know the root key, which signed $\mathit{cert}_1$.
2. $E$ does not change $g^a$ and $g^b$, so it sees only these two values, as a passive observer does. To learn $K = H(g^{ab})$ it must compute $g^{ab}$, which is the computational problem of @def:dlgc-cdh.
3. No. The session keys are encrypted under the long-term key. Whoever gets the secret RSA key later decrypts the recorded session keys.
:::

## Exercises

::: solution exr:dsig-rsa-running
1. Since $6 = 2 \cdot 3$, $12 = 2^2 \cdot 3$ and $18 = 2 \cdot 3^2$, part 2 of @prop:dsig-textbook-rsa gives
$$ \sigma_6 = \sigma_2 \sigma_3 \bmod N = 653618, \quad \sigma_{12} = \sigma_2^2 \sigma_3 \bmod N = 188708, \quad \sigma_{18} = \sigma_2 \sigma_3^2 \bmod N = 126129 . $$
For example $147521 \cdot 377886 = 55746120606 = 54004 \cdot 1032247 + 653618$. A program confirms $653618^3 \equiv 6$, $188708^3 \equiv 12$ and $126129^3 \equiv 18 \pmod N$, and that these are $6^d$, $12^d$ and $18^d$ modulo $N$.

2. $2^3 = 8$ and $10^3 = 1000$, so $2$ is valid on $8$ and $10$ is valid on $1000$. The signature on a message is unique, since $\sigma \mapsto \sigma^3$ is a permutation of $\mathbb{Z}/N$, so these are the signatures $8^d$ and $1000^d$. In general, $c$ is the signature on $c^3$ when $c^3 < N$. Since $101^3 = 1030301 < N < 102^3$, the cubes $c^3$ with $0 \le c \le 101$ have the signature $c$.
:::

::: solution exr:dsig-lamport-three
1. The bits $1, 1, 0$ open $x_{1,1}, x_{2,1}, x_{3,0}$, so $\sigma = (380, 385, 130)$.

2. $130 = 2^7 + 2^1$. The squares modulo 2039 are $4^{1} = 4$, $4^2 = 16$, $4^4 = 256$, $4^8 = 288$, $4^{16} = 1384$, $4^{32} = 835$, $4^{64} = 1926$, $4^{128} = 535$. For example $256^2 = 65536 = 32 \cdot 2039 + 288$. Then $4^{130} = 4^{128} \cdot 4^2 = 535 \cdot 16 = 8560 = 4 \cdot 2039 + 404$. This is $y_{3,0} = 404$.
:::

::: solution exr:dsig-check-692
$692 = 2^9 + 2^7 + 2^5 + 2^4 + 2^2$, in base 2 $1010110100$. The squares $4^{2^i} \bmod 2039$ for $i = 0, \ldots, 9$ are
$$ 4, \ 16, \ 256, \ 288, \ 1384, \ 835, \ 1926, \ 535, \ 765, \ 32 . $$
The products of the selected squares are $256$, then $256 \cdot 1384 \equiv 1557$, $1557 \cdot 835 \equiv 1252$, $1252 \cdot 535 \equiv 1028$ and $1028 \cdot 32 = 32896 = 16 \cdot 2039 + 272$. So $4^{692} \equiv 272$.

On the right, $572^2 = 327184 \equiv 944$, $944^2 = 891136 \equiv 93$, and $572^5 = 93 \cdot 572 = 53196 \equiv 182$. Then $360 \cdot 182 = 65520 = 32 \cdot 2039 + 272$. Both sides are $272$.
:::

::: solution exr:dsig-lamport-two
1. For $i \notin D$ both signatures hold $x_{i, m_i}$. For $i \in D$ the first holds $x_{i, m_i}$ and the second $x_{i, m'_i}$, the two values of column $i$. So for every $m''$ that agrees with $m$ outside $D$, the value $x_{i, m''_i}$ is known for every $i$, and $(x_{1, m''_1}, \ldots, x_{\ell, m''_\ell})$ is a valid signature on $m''$. There are $2^{|D|}$ such messages, and $2^{|D|} - 2$ of them differ from $m$ and $m'$.

2. If $|D| \ge 2$, then $2^{|D|} - 2 \ge 2$, and each of these messages, with its signature, is a forgery, since the message was not a query. If $|D| = 1$, the only messages of this form are $m$ and $m'$. The pairs of values then open no third message.

3. Ask for the signatures on $0^\ell$ and $1^\ell$. They differ in all $\ell$ places, so the adversary knows the whole secret key. It outputs the signature on $1 0^{\ell - 1}$, which is neither query when $\ell \ge 2$.

4. The two messages differ in all three places. The signature on $111$ is $(x_{1,1}, x_{2,1}, x_{3,1}) = (380, 385, 198)$: the first and third values come from the signature on $101$, the second from that on $010$.
:::

::: solution exr:dsig-winternitz
1. Each term $w - 1 - a_i$ lies between $0$ and $w - 1$, so $0 \le C \le L_1 (w - 1)$. Put $u = \log_2 (L_1 (w-1)) / \log_2 w$, so that $w^u = L_1 (w - 1)$. Then $L_2 = \lfloor u \rfloor + 1 > u$, so $w^{L_2} > L_1 (w - 1) \ge C$, and $C$ has at most $L_2$ digits in base $w$.

2. Let $a \ne a'$, and suppose that $v(a')_i \ge v(a)_i$ for all $i \le L$. Then $a'_i \ge a_i$ for $i \le L_1$, with $a'_i > a_i$ for at least one $i$, since $a' \ne a$. So
$$ C(a') = \sum_{i=1}^{L_1} (w - 1 - a'_i) < \sum_{i=1}^{L_1} (w - 1 - a_i) = C(a) . $$
On the other side, the checksum digits satisfy $c'_j \ge c_j$ for $j = 1, \ldots, L_2$, so $C(a') = \sum_j c'_j w^{L_2 - j} \ge \sum_j c_j w^{L_2 - j} = C(a)$. This is a contradiction. So $v(a')_i < v(a)_i$ for some $i$.

3. Take $a = (0, 0, \ldots, 0)$ and $a' = (1, 0, \ldots, 0)$. Then $C'(a) = 0$ and $C'(a') = 1$. Every digit of $v(a')$ is at least the digit of $v(a)$ in the same place, so a signature on $a$ gives a signature on $a'$ by steps forward.
:::

::: solution exr:dsig-textbook-rsa
1. Let $m = \sigma^e \bmod N$. Then $\sigma^e \equiv m$, so $\mathrm{Vrfy}$ accepts $(m, \sigma)$. The adversary made no query, so $m$ is new, and it wins with probability 1.

2. If $\sigma_1^e \equiv m_1$ and $\sigma_2^e \equiv m_2$, then $(\sigma_1 \sigma_2)^e = \sigma_1^e \sigma_2^e \equiv m_1 m_2$, so $\sigma_1 \sigma_2$ is valid on $m_1 m_2$. Let the target $m$ be a unit. Take a unit $r \notin \{1, m\}$; one exists, since $(\mathbb{Z}/N)^\times$ has $\varphi(N) \ge 3$ elements. Put $m_1 = r$ and $m_2 = m r^{-1}$. Then $m_1 \ne m$, and $m_2 \ne m$ since $r \ne 1$. The adversary asks for both, multiplies, and wins with probability 1.

If $m$ is not a unit, then $\gcd(m, N)$ is $p$, $q$ or $N$. If it is $N$, then $m = 0$ and $\sigma = 0$ is valid without a query. Otherwise the adversary finds $p$ and $q$ by Euclid's algorithm, computes $\lambda_C(N)$ and $d$, and signs $m$ itself.
:::

::: solution exr:dsig-linear-nonces
1. The answers are $s_1 = k_1 + e_1 x$ and $s_2 = a k_1 + b + e_2 x$ in $\mathbb{Z}/q\mathbb{Z}$. Then $s_2 - a s_1 = b + (e_2 - a e_1) x$, and if $e_2 - a e_1 \ne 0$, then $x = (s_2 - a s_1 - b)(e_2 - a e_1)^{-1}$.

2. $s_2 - 2 s_1 - 1 = 243 - 1384 - 1 = -1142$ and $e_2 - 2 e_1 = -1$. So $x \equiv 1142 \equiv 123 \pmod{1019}$. The nonce is $k_2 = 2 \cdot 77 + 1 = 155$, and indeed $s_2 = 155 + 9 \cdot 123 = 1262 \equiv 243$. A program gives $4^{155} \bmod 2039 = 494$.

3. From $s_i k_i = h_i + r_i d$ we get $k_i = s_i^{-1}(h_i + r_i d)$ modulo the order $N$. Put this into $k_2 = a k_1 + b$:
$$ d \left( r_2 s_2^{-1} - a r_1 s_1^{-1} \right) = a h_1 s_1^{-1} + b - h_2 s_2^{-1} . $$
So $d = (a h_1 s_1^{-1} + b - h_2 s_2^{-1})(r_2 s_2^{-1} - a r_1 s_1^{-1})^{-1}$ when $r_2 s_2^{-1} \ne a r_1 s_1^{-1}$ in $\mathbb{Z}/N$.
:::

::: solution exr:dsig-aggregate
First, $\hat e(uv, w) = \hat e(u, w)\,\hat e(v, w)$ for all $u, v, w$. Write $u = g^\alpha$, $v = g^\beta$ and $w = g^\gamma$, which is possible since $g$ generates $\mathbb{G}$. By bilinearity, $\hat e(g^{\alpha + \beta}, g^\gamma) = \hat e(g, g)^{(\alpha + \beta)\gamma} = \hat e(g, g)^{\alpha\gamma}\,\hat e(g, g)^{\beta\gamma} = \hat e(u, w)\,\hat e(v, w)$. By induction on $n$,
$$ \hat e(\sigma_1 \cdots \sigma_n, g) = \prod_{i=1}^n \hat e(\sigma_i, g) = \prod_{i=1}^n \hat e(H(m_i), pk_i) , $$
where the last step is the check of each valid $\sigma_i$. This is @eq:dsig-aggregate. If $\sigma'$ also satisfies it, then $\hat e(\sigma' \sigma^{-1}, g) = \hat e(\sigma', g)\,\hat e(\sigma, g)^{-1} = 1$. The map $u \mapsto \hat e(u, g)$ is one to one, so $\sigma' \sigma^{-1} = 1$ and $\sigma' = \sigma$.

The group is commutative, so $(\sigma_1 u)(\sigma_2 u^{-1}) = \sigma_1 \sigma_2$. But $\hat e(\sigma_1 u, g) = \hat e(H(m_1), pk_1)\,\hat e(u, g)$, and $\hat e(u, g) \ne 1$ because $u \ne 1$. So $\sigma_1 u$ is not a valid signature on $m_1$, and in the same way $\sigma_2 u^{-1}$ is not valid on $m_2$. The aggregate shows that the product of the parts is right. It does not show which parts were given, and nobody can split it into the individual signatures again. What it proves about the signers rests on the unforgeability of the scheme and on honest keys, as @exr:dsig-rogue-key shows.
:::

::: solution exr:dsig-hash-collision
1. The adversary asks for $\sigma = \mathrm{Sign}'_{sk'}(m) = \mathrm{Sign}_{sk}(H^s(m))$ and outputs $(m', \sigma)$. Then $\mathrm{Vrfy}'_{pk'}(m', \sigma) = \mathrm{Vrfy}_{pk}(H^s(m'), \sigma) = \mathrm{Vrfy}_{pk}(H^s(m), \sigma) = 1$ by the correctness of $\Pi$, and $m'$ was not a query. So for a scheme $\Pi$ that may be unforgeable, the advantage against $\Pi'$ can be 1, and only the collision explains it.

2. There are 17 values of $h$, so by the pigeonhole principle two of 18 messages $m \ne m'$ have $h(m) = h(m')$. Then $H(m) = H(m')$, and $H(m)^x = H(m')^x$ for every key $x$. A signature on $m$ is a signature on $m'$. There is no contradiction: @thm:dsig-bls speaks of groups whose order grows with $\lambda$. In a group of order 17, an algorithm finds $g^{ab}$ by trying all 17 exponents, so $\mathrm{Adv}_{\mathrm{CDH}} = 1$, and the bound says nothing.
:::

::: solution exr:dsig-message-nonce
1. The message $m$ and the function $G$ are public, so anybody computes $k = G(m)$ and then $x = (s - k) e^{-1} \bmod q$.

2. $x = (692 - 77) \cdot 5^{-1} = 615 \cdot 5^{-1} \equiv 123 \pmod{1019}$, since $5 \cdot 123 = 615$.

3. The proposition draws the nonce from $F_{k'}$ with a uniform secret key $k'$. Here there is no secret key, so an adversary computes the nonces itself, and $G$ is not pseudorandom: a distinguisher compares the answers of its oracle with $G$.
:::

::: solution exr:dsig-stateless
1. For $i < j$, the signatures $i$ and $j$ use the same leaf with probability $1/N$. There are $n(n-1)/2$ pairs, so the union bound (@thm:union-bound) gives $p(n) \le n(n-1)/(2N)$.

2. The leaves of the first $i$ signatures are distinct with some probability, and given that, the leaf $i + 1$ is new with probability $1 - i/N$. So
$$ 1 - p(n) = \prod_{i=1}^{n-1} \left( 1 - \frac{i}{N} \right) \le \prod_{i=1}^{n-1} e^{-i/N} = \exp\!\left( -\frac{n(n-1)}{2N} \right) . $$

3. For $N = 2^{20}$, the upper bound gives $p(1024) \le 1024 \cdot 1023 / 2^{21} < 1/2$. The lower bound gives $p(n) \ge 1/2$ as soon as $n(n-1) \ge 2 \ln 2 \cdot N \approx 1453635$, which first holds for $n = 1207$. So the first $n$ with $p(n) \ge 1/2$ lies between 1025 and 1207, and the program finds 1206. Both bounds are of the order $\sqrt{N} = 2^{h/2}$: the scheme without state survives about $2^{h/2}$ signatures, not $2^h$.

4. Two signatures with one leaf are two messages under one one-time key. For Lamport keys, @exr:dsig-lamport-two gives a forgery as soon as the two hashes differ in two places. The bound of part 1 is $2^{30}(2^{30} - 1)/2^{h+1}$. For $h = 89$ it is below $2^{60}/2^{90} = 2^{-30}$, and for $h = 88$ it is above $2^{-30}$. So $h$ must be at least 89, a tree far too large to build at once. Boneh and Shoup build such a tree level by level from a pseudorandom function, with keys at the inner nodes that sign many times, and they prove a bound with the same birthday term [@bonehshoup2023, Section 14.6.3].
:::

::: solution exr:dsig-forking-one
Let $X = (\mathit{in}, \rho)$ and $a(X) = \Pr[J = 1 \mid X]$, so that $\mathbb{E}[a(X)] = \mathrm{acc}$. Given $X$, the two runs use the independent uniform values $h_1$ and $h'_1$, so $\Pr[J = J' = 1 \mid X] = a(X)^2$. Also $h'_1$ is uniform and independent of the first run, so $\Pr[J = 1, \, h'_1 = h_1 \mid X] = a(X)/h$. Hence
$$ \mathrm{frk} = \mathbb{E}\left[ a(X)^2 - \frac{a(X)}{h} \right] \ge \mathbb{E}[a(X)]^2 - \frac{\mathrm{acc}}{h} = \mathrm{acc}\left( \mathrm{acc} - \frac{1}{h} \right) , $$
by Jensen's inequality (@thm:jensen). The first equality holds because, given $X$, the event $J = J' = 1$ is the disjoint union of the success of $F_{\mathcal{A}}$ and of the event $J = 1, \, h'_1 = h_1$; in the second event $J' = 1$ holds by itself.

For the algorithm with the set $S$, $a(X) = \varepsilon$ for every $X$, so Jensen's inequality is an equality. Directly: $\mathrm{frk} = \Pr[h_1 \in S, \, h'_1 \in S \setminus \{h_1\}] = \varepsilon \cdot (\varepsilon h - 1)/h = \varepsilon(\varepsilon - 1/h)$.
:::

::: solution exr:dsig-listener
The algorithm $\mathcal{B}$ gets $y$. It makes $n$ transcripts by @eq:dsig-simulate: it draws $e_t \in \mathcal{C}$ and $s_t \in \mathbb{Z}/q\mathbb{Z}$ and puts $R_t = g^{s_t} y^{-e_t}$. Section 8.4 showed that these transcripts have exactly the law of honest ones. It gives them to $\mathcal{A}$, which then sends a commitment $R$.

Now apply @exr:dsig-forking-one, or @lem:dsig-forking with $Q = 1$. The algorithm $\mathcal{A}^*$ of the lemma has the input $\mathit{in} = y$. Its coins $\rho$ are the coins of $\mathcal{A}$ and of the simulation. It gets one value $h_1 = e \in \mathcal{C}$ as the challenge, and it outputs $J = 1$ and $\mathit{out} = (R, e, s)$ if the checker accepts, and $J = 0$ otherwise. The view of $\mathcal{A}$ has the law of the real game, so $\mathrm{acc} = \varepsilon$. The forking algorithm runs $\mathcal{A}^*$ two times with the same coins. Both runs then send the same $R$, because $R$ comes before the challenge. With probability at least $\varepsilon(\varepsilon - 1/h)$ both runs pass with challenges $e \ne e'$. These are distinct integers below $h \le q$, so $e - e' \not\equiv 0 \pmod q$, and @eq:dsig-extract gives $x$. The time of $\mathcal{B}$ is that of two runs of $\mathcal{A}$, plus $2n$ powers for the transcripts.

Suppose that $\varepsilon$ is not negligible. Then there is a $c$ with $\varepsilon(\lambda) \ge \lambda^{-c}$ for infinitely many $\lambda$. Since $1/h$ is negligible, $1/h \le \lambda^{-c}/2$ for all large $\lambda$. For the infinitely many large $\lambda$ with $\varepsilon \ge \lambda^{-c}$ we get $\varepsilon(\varepsilon - 1/h) \ge \varepsilon \cdot \varepsilon/2 \ge \lambda^{-2c}/2$. So $\mathcal{B}$ finds discrete logarithms with a probability that is not negligible. If discrete logarithms are hard, every efficient listener passes with negligible probability.
:::

::: solution exr:dsig-rogue-key
1. $pk_E = 5P_0 - 3P_0 = 2P_0 = (48, 155)$. The false aggregate is $\sigma = t \, H(\texttt{buy}) = 35 P_0 = P_0 = (568, 136)$, since $35 \equiv 1 \pmod{17}$. The check: $\hat e(\sigma, P_0) = z$, and $\hat e(H(\texttt{buy}), pk_A + pk_E) = \hat e(7P_0, 5P_0) = z^{35} = z$. The tests of the package `signatures` check these points and the aggregate check.

2. The proof $\pi_E$ is valid, so
$$ \hat e(\pi_E, g) = \hat e(H'(pk_E), g^t pk_A^{-1}) = \hat e(H'(pk_E)^t, g) \, \hat e(H'(pk_E), pk_A)^{-1} . $$
Put $\sigma' = H'(pk_E)^t \, \pi_E^{-1}$. Then $\hat e(\sigma', g) = \hat e(H'(pk_E), pk_A)$, so $\sigma'$ is the BLS signature of $A$, with the hash $H'$, on the message $pk_E$, and $E$ computes it from $t$ and $\pi_E$. With the hash $H'$, the signer $A$ signs only its own key $pk_A$, in its proof of possession. So if $pk_E \ne pk_A$, then $(pk_E, \sigma')$ is a forgery against BLS with the hash $H'$, and the signatures of $A$ under $H$ do not help. In the proof of @thm:dsig-bls, $\mathcal{B}$ can answer every query to $H$ with $g^r$ for a known $r$ and sign it as $(g^a)^r$. So by that theorem, $E$ succeeds with small probability when the computational Diffie-Hellman problem is hard. If $pk_E = pk_A$, then $g^t = pk_A^2$, so $E$ knows the secret key $t/2 \bmod q$ of $A$: it has found a discrete logarithm.

3. If $H' = H$, the proof of possession $H(pk)^x$ is the signature on the message $pk$. Suppose that $A$ signs messages chosen by others. Then $E$ asks $A$ to sign the string $pk_E$ and gets $H(pk_E)^a$. It sets $\pi_E = H(pk_E)^t \, (H(pk_E)^a)^{-1}$, and the computation of part 2 shows that $\pi_E$ is a valid proof for $pk_E = g^t pk_A^{-1}$. The rogue key passes, and the attack of the section works again. This is the rule of @pit:hmsg-domains: the two uses of the key need hashes on separate domains.
:::

::: solution exr:dsig-fdh-coron
1. For each query, $r_i$ is a uniform unit, and $x \mapsto x^e$ is a permutation of the units by @lem:rsac-carmichael, so $r_i^e$ is a uniform unit. The unit $y$ times a uniform unit is also a uniform unit. So for either value of $c_i$, the hash value is a uniform unit, independent of $c_i$ and of the other values. A signing answer $r_i$ is the unique $e$-th root of the hash value, so it is a function of the hash value. Hence the view of $\mathcal{A}'$, until $\mathcal{B}$ stops, has the law of the game $G_1$ of the proof of @thm:dsig-fdh, and it does not depend on the coins.

2. For a signing query on $m_i$, $\mathcal{B}$ answers $r_i$ if $c_i = 1$, and it stops if $c_i = 0$. If $\mathcal{A}'$ outputs a forgery $(m_I, \sigma^*)$ with $c_I = 0$, then $(\sigma^*)^e \equiv y \, r_I^e$, so $(\sigma^* r_I^{-1})^e \equiv y$, and $\mathcal{B}$ outputs $\sigma^* r_I^{-1} \bmod N$. If $c_I = 1$, it fails.

3. Play $G_1$ with a signer that knows $d$, and draw the coins $c_i$ on the side; by part 1 they are independent of the view. Let $W$ be the event that $\mathcal{A}'$ wins, and let $E$ be the event that $c_i = 1$ for every signed message and $c_I = 0$ for the forged message. On $W \cap E$, the algorithm $\mathcal{B}$ never stops, $\mathcal{A}'$ sees the same values, and $\mathcal{B}$ succeeds. The view fixes the set of signed messages, with at most $q_S$ elements, and on $W$ it does not contain $m_I$. So $\Pr[E \mid \text{view}] \ge \rho^{q_S}(1 - \rho)$ on $W$, and $\Pr[\mathcal{B} \text{ succeeds}] \ge \Pr[W \cap E] \ge \rho^{q_S}(1 - \rho) \Pr_{G_1}[W]$.

4. With $\rho = q_S/(q_S + 1)$,
$$ \rho^{q_S}(1 - \rho) = \frac{1}{q_S + 1} \left( 1 + \frac{1}{q_S} \right)^{-q_S} \ge \frac{1}{\mathrm{e}\,(q_S + 1)} , $$
since $\ln(1 + t) \le t$ gives $(1 + 1/q_S)^{q_S} \le \mathrm{e}$. For $q_S = 0$ take $\rho = 0$, and the value is $1$. With the bound on $\Pr_{G_1}[W]$ from the proof of @thm:dsig-fdh,
$$ \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) \ge \frac{1}{\mathrm{e}\,(q_S + 1)} \left( \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) - \frac{Q\,(p + q - 1)}{N} \right) , $$
which is the claim. Since $\mathrm{e} < 3$, the loss is less than $3(q_S + 1)$. For $q_S = 2^{30}$ the loss drops from more than $2^{60}$ to less than $2^{32}$ when the adversary makes $2^{60}$ hash queries.
:::

::: solution exr:dsig-forking-general
1. Fix $j$, and let $X = (\mathit{in}, \rho, h_1, \ldots, h_{j-1})$ and $T = (h_{j+1}, \ldots, h_Q)$. Given $(X, T)$, the event $J = j$ depends only on $h_j$. Let $b(X, T)$ be its probability over $h_j$. Given $(X, T)$, the two runs use the independent uniform values $h_j$ and $h'_j$, so $\Pr[J = J' = j \mid X, T] = b(X, T)^2$. As before, $J = j$ and $h'_j = h_j$ together have probability $b(X, T)/h$. By Jensen's inequality, $\mathbb{E}[b(X, T)^2] \ge \mathbb{E}[b(X, T)]^2 = a_j^2$, where $a_j = \Pr[J = j]$. The rest of the proof of @lem:dsig-forking is unchanged.

2. $J = 0$ exactly when no $h_j$ lies in $S$, which has probability $(1 - p)^Q$. Suppose that the first run has $J = j$: then $h_1, \ldots, h_{j-1} \notin S$ and $h_j \in S$. The second run keeps $h_1, \ldots, h_{j-1}$, so $J' = j$ exactly when $h'_j \in S$. The fork succeeds when $h'_j \in S \setminus \{h_j\}$, with probability $(p h - 1)/h = p - 1/h$, independent of the first run. So $\mathrm{frk} = \mathrm{acc}\,(p - 1/h)$.

3. Let $f(t) = 1 - Qt + \binom{Q}{2} t^2 - (1 - t)^Q$ on $[0, 1]$. Then $f(0) = f'(0) = 0$ and $f''(t) = Q(Q-1)\big(1 - (1-t)^{Q-2}\big) \ge 0$, so $f \ge 0$. Hence $\mathrm{acc} = 1 - (1-p)^Q \ge Qp - \binom{Q}{2} p^2 = Qp\,(1 - (Q-1)p/2)$. If $Qp \le 1/5$, then $(Q - 1)p/2 \le 1/10$ and $\mathrm{acc} \ge 0.9\,Qp$, so $p \le \mathrm{acc}/(0.9\,Q)$. With part 2,
$$ \mathrm{frk} \le \mathrm{acc} \cdot p \le \frac{\mathrm{acc}^2}{0.9\,Q} . $$
A lemma of the form $\mathrm{frk} \ge c \cdot \mathrm{acc}^2/Q - \mathrm{acc}/h$ must hold for this $\mathcal{A}$ for every $h$, so $c \le 1/0.9$.
:::

::: solution exr:dsig-compute
The example below, from the tests of the package, prints `x = 123` and `k = 678  d = 345`; `go test` checks this output.

```go file=examples/C9/signatures/example_test.go region=compute
// The compute exercise: the key from two runs with one commitment, and the
// nonce and the key of an ECDSA signer who used one nonce two times.
func Example_compute() {
    x := signatures.Running.Extract(big.NewInt(5), big.NewInt(692), big.NewInt(9), big.NewInt(165))
    fmt.Println("x =", x)

    // (h1 - h2)/(s1 - s2) mod 1021 is Extract with the roles of the hashes
    // and the answers exchanged.
    n := big.NewInt(1021)
    mod := signatures.Group{P: n, Q: n, G: big.NewInt(1)}
    k := mod.Extract(big.NewInt(32), big.NewInt(100), big.NewInt(505), big.NewInt(200))
    d := new(big.Int).Mul(big.NewInt(32), k)
    d.Sub(d, big.NewInt(100))
    d.Mul(d, new(big.Int).ModInverse(big.NewInt(252), n))
    d.Mod(d, n)
    fmt.Println("k =", k, " d =", d)
    // Output:
    // x = 123
    // k = 678  d = 345
}
```

`Extract(e1, s1, e2, s2)` returns $(s_1 - s_2)(e_1 - e_2)^{-1} \bmod Q$. Called with the answers in the place of the challenges, it returns $(h_1 - h_2)(s_1 - s_2)^{-1} \bmod 1021$. This is $k$, since $s_1 k - s_2 k = h_1 - h_2$ when both signatures use $k$ and the same $r$. Then $d = (s_1 k - h_1) r^{-1}$.
:::

::: solution exr:dsig-lean
```lean
example (p : ℕ) [Fact p.Prime] (k x e e' s s' : ZMod p)
    (hs : s = k + e * x) (hs' : s' = k + e' * x) (he : e ≠ e') :
    x = (s - s') / (e - e') := by
  have h : e - e' ≠ 0 := sub_ne_zero.mpr he
  rw [hs, hs']
  field_simp
  ring
```
The hypothesis `h` is what `field_simp` needs to multiply out the denominator. After `rw`, the goal is $x = (k + ex - (k + e'x))/(e - e')$, and `field_simp` turns it into an equation without division, which `ring` closes. The instance `Fact p.Prime` makes `ZMod p` a field.
:::
