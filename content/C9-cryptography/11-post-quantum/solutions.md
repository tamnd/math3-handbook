---
title: Solutions
---

## Check yourself

::: answer chk:pqcs-opening
1. Here $x = 10$ and $y = 5$, so there is a problem when $15 > z$, that is, for every $z$ below 15 years.
2. The check in 2025 took place when nobody could forge, so it showed then that the owner of the key signed. A later forger cannot change that past event. The ciphertext of 2025 is different: a copy kept since 2025 can be decrypted in 2040.
3. Category 3.
:::

::: answer chk:pqcs-module-lwe
1. $X^3 (1 + X) = X^3 + X^4 = -1 + X^3$, that is, $16 + X^3$.
2. The columns are the vectors of $a$, $Xa$, $X^2 a$ and $X^3 a = -2 + X^3$, so
$$ M_a = \begin{pmatrix} 1 & 0 & 0 & -2 \\ 2 & 1 & 0 & 0 \\ 0 & 2 & 1 & 0 \\ 0 & 0 & 2 & 1 \end{pmatrix} . $$
3. If $z^8 = -1$, then $z^{16} = 1$ and $z^8 \ne 1$, so the order of $z$ divides 16 and not 8, and it is 16. Conversely, if $z$ has order 16, then $z^8$ has order 2, so $z^8 = -1$. Both sets have 8 elements.
4. The matrix $A$ has $km = 4$ entries in $R_q$, and each is fixed by its $n = 4$ coefficients, so 16 numbers fix it. The matrix $\bar A$ has the size $kn \times mn = 8 \times 8$, so 64 entries.
:::

::: answer chk:pqcs-ntt
1. $X^{64} + 1$ is $\Phi_{128}$, and it splits into linear factors modulo $q$ exactly when $q \equiv 1 \pmod{128}$. The residues of 17, 97, 193 and 257 modulo 128 are 17, 97, 65 and 1. So only 257 works.
2. $(1024/2) \log_2 1024 = 512 \cdot 10 = 5120$.
3. For $j = 3$ the powers $\psi^{-6i}$ are $1, 4, 16, 13$. The sum is $4 \cdot 1 + 0 \cdot 4 + 15 \cdot 16 + 2 \cdot 13 = 270 \equiv 15$. The factor is $n^{-1} \psi^{-3} = 13 \cdot 9^3 \equiv 8$, and $8 \cdot 15 = 120 \equiv 1$. This is the coefficient of $X^3$ in $1 + 6X + X^3$.
:::

::: answer chk:pqcs-ml-kem
1. For ML-KEM-512, $k = 2$, $d_u = 10$ and $d_v = 4$. The part $c_1$ has $2 \cdot 256 = 512$ numbers of 10 bits, so 640 bytes, and $c_2$ has 256 numbers of 4 bits, so 128 bytes. The ciphertext has $768 = 32(10 \cdot 2 + 4)$ bytes.
2. $\mathrm{Compress}_1(24) = \lfloor 48/97 + \frac12 \rfloor \bmod 2 = 0$, since $48/97 + \frac12 < 1$. And $\mathrm{Compress}_1(25) = 1$, since $1 \le 50/97 + \frac12 < 2$. This agrees with the range from 25 to 72 in the example.
3. The instance gives $\mathcal{B}_1$ the values $u$ and $v_0$, and these already contain $y$. It only adds $\lceil q/2 \rfloor m_\beta$ and compresses, and both steps are public functions that need no secret.
:::

::: answer chk:pqcs-fo
1. The term $2Q\delta$ is there because the scheme may fail, and the term $Q/(\lvert \mathcal{M} \rvert - 1)$ because the set of messages may be small.
2. The pair is $(1925, 1150)$, the ciphertext of $530$ with the coins $458$. It decrypts to $1150 \cdot 1925^{-123} \equiv 530$. The second encryption gives $(1777, 930)$, which is different, so the decapsulation returns $H'(s, (1925, 1150))$.
3. About $2^{64}/2^{256} = 2^{-192}$.
:::

::: answer chk:pqcs-ml-dsa
1. The signer keeps $z$ when $\lvert z \rvert \le 20 - 5 = 15$, so the kept answers are uniform on $\{-15, \dots, 15\}$. A try passes with the probability $31/41$.
2. Each answer has the mean $c s = 2$, so their mean has the expected value 2.
3. The condition fails for $z = -7$ and $v = 2$, since $-9 \notin Y$. So the answer $-7$ never occurs for the key $s = 2$, and it occurs for $s = -1$, from the nonce $-6$. The kept answer would show which key is used.
4. Here $k = 6$, so the key has $32 + 32 \cdot 6 \cdot 10 = 1952$ bytes. With all of $t$ it would have $32 + 32 \cdot 6 \cdot 23 = 4448$ bytes.
:::

::: answer chk:pqcs-slh
1. Here $n = 32$, so $\mathrm{len} = 67$ chains, and a one-time signature has $67 \cdot 32 = 2144$ bytes.
2. Tree $2 \cdot 4 + 3 = 11$ of layer 0.
3. A FORS signature shows one secret value of each tree, out of $t$. A forgery needs the shown values to cover all $k$ numbers of a new message, which is unlikely after a few signatures. A second Winternitz signature on a new digest shows each chain at a second position. Every later step of a chain follows from the lower position, so the forger may sign each digest whose digits, the checksum included, are at least these minima. The checksum stops this only for one signature.
:::

::: answer chk:pqcs-next
1. The new scheme may fall to an attack with ordinary computers, as Rainbow and SIDH did. With both secrets in the derivation, the keys stay secret as long as one of the two exchanges holds.
2. $1216 + 1120 = 2336$ bytes, of which $32 + 32 = 64$ come from X25519.
3. Falcon is the signature scheme, built on structured lattices. HQC is a KEM, built on error-correcting codes.
:::

::: answer chk:pqcs-link-d5
1. $P^{-1}$ is a permutation matrix, so $e P^{-1}$ has the entries of $e$ in other positions. The number of ones does not change.
2. $y + g_1$, where $g_1$ is the first row of $G'$. It is $(m + (1, 0, \dots, 0)) G' + e$.
3. @prop:lcod-hard is a statement about the worst case, for a matrix that is part of the input. The scheme needs decoding to be hard for the matrix $G'$ of a hidden Goppa code and for random errors. It also needs $G'$ to look like a random matrix.
4. $sA = (4, 8, 12) \equiv (4, 1, 5)$, so $b = (5, 1, 4)$ modulo 7. Both rows of $H$ are orthogonal to $(1, 2, 3)$, since $5 + 2 = 7$ and $4 + 3 = 7$, and the last two columns of $H$ form the identity, so $H$ has rank 2. So $H$ is a parity check matrix of the $[3, 1]_7$ code $C_A$. Then $H b^{\mathsf T} = (26, 24)^{\mathsf T} \equiv (5, 3)^{\mathsf T}$, and $H e^{\mathsf T} = (5, 3)^{\mathsf T}$ as well. The error has the Hamming weight 2 out of 3, but its entries are small.
:::

## Exercises

::: solution exr:pqcs-multiply
1. The product in $\mathbb{Z}_{17}[X]$ is $3 + X + 12X^2 + 9X^3 + X^4 + 8X^5 + 2X^6$. With $X^4 = -1$, $X^5 = -X$ and $X^6 = -X^2$ this is $(3 - 1) + (1 - 8) X + (12 - 2) X^2 + 9X^3$, so $ab = 2 + 10X + 10X^2 + 9X^3$.
2. The entry in row $k$ and column $j$ is $a_{k-j}$ for $k \ge j$ and $-a_{4+k-j}$ for $k < j$, with $(a_0, a_1, a_2, a_3) = (3, 1, 0, 2)$:
$$ M_a = \begin{pmatrix} 3 & -2 & 0 & -1 \\ 1 & 3 & -2 & 0 \\ 0 & 1 & 3 & -2 \\ 2 & 0 & 1 & 3 \end{pmatrix}, \qquad M_a \begin{pmatrix} 1 \\ 0 \\ 4 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 \\ -7 \\ 10 \\ 9 \end{pmatrix} . $$
Since $-7 \equiv 10$, this is the vector of $ab$.
3. $X \cdot (-X^3) = -X^4 = 1$. So $X$ is a unit, with the inverse $-X^3 = 16 X^3$.
:::

::: solution exr:pqcs-transform
The values of $1 + X$ at $2, 8, 15, 9$ are $3, 9, 16, 10$, and those of $X$ are $2, 8, 15, 9$. By @thm:pqcs-ntt, $\mathrm{NTT}(X + X^2) = \mathrm{NTT}(1 + X) \odot \mathrm{NTT}(X) = (6, 72, 240, 90) \equiv (6, 4, 2, 5)$.

For the inverse, $n^{-1} = 13$, $\psi^{-1} = 9$ and $\psi^{-2} = 13$. For $j = 0, 1, 2, 3$ the powers $\psi^{-2ij}$, for $i = 0, \dots, 3$, are $(1, 1, 1, 1)$, $(1, 13, 16, 4)$, $(1, 16, 1, 16)$ and $(1, 4, 16, 13)$. The sums $\sum_i \hat a_i \psi^{-2ij}$ are $17$, $6 + 52 + 32 + 20 = 110$, $6 + 64 + 2 + 80 = 152$ and $6 + 16 + 32 + 65 = 119$. Modulo 17 they are $0, 8, 16, 0$. The factors $n^{-1} \psi^{-j}$ are $13, 15, 16, 8$. So the coefficients are $0$, $15 \cdot 8 = 120 \equiv 1$, $16 \cdot 16 = 256 \equiv 1$ and $0$, and the polynomial is $X + X^2$.
:::

::: solution exr:pqcs-ml-kem-1024-bytes
- Encapsulation key: $\hat t$ has $4 \cdot 256 = 1024$ numbers of 12 bits, so $1536$ bytes. With $\rho$ the key has $1568$ bytes.
- Ciphertext: $c_1$ has $1024$ numbers of $11$ bits, so $1408$ bytes, and $c_2$ has $256$ numbers of $5$ bits, so $160$ bytes. The ciphertext has $1568$ bytes.
- Decapsulation key: $1536 + 1568 + 32 + 32 = 3168$ bytes.

These are the values of Table 3 of FIPS 203 [@fips203]. With 12 bits a coefficient, $u$ and $v$ would take $5 \cdot 256 \cdot 12/8 = 1920$ bytes. So the compression saves $352$ bytes of the ciphertext.
:::

::: solution exr:pqcs-evaluation-at-one
1. Evaluation at 1 is a ring homomorphism from $\mathbb{Z}_q[X]$ onto $\mathbb{Z}_q$, onto since the constants map to themselves. Since $1^n - 1 = 0$, the ideal $(X^n - 1)$ is in its kernel. So $a(1)$ does not depend on the representative of $a$, and the map induces a homomorphism from $S_q$ onto $\mathbb{Z}_q$.
2. Apply the homomorphism to $b = sa + e$. The value $s(1)$ is the sum of the $n$ coefficients of $s$, as an integer before the reduction modulo $q$. Each coefficient is in $\{-1, 0, 1\}$, so $\lvert s(1) \rvert \le n$. The same holds for $e(1)$.
3. We may take $(2n + 1)^2 < q$, since otherwise the bound says nothing. Then $n < q/2$. For a pair $(a, sa + e)$ take $\sigma = s(1)$. Then $b(1) - \sigma a(1) = e(1)$ in $\mathbb{Z}_q$. Since $\lvert e(1) \rvert \le n < q/2$, the integer $e(1)$ is its own centered representative, and the test accepts. Now let $u$ be uniform. For fixed coefficients $u_1, \dots, u_{n-1}$, the value $u(1)$ is $u_0$ plus a constant, so it is uniform on $\mathbb{Z}_q$, and it is independent of $a$. Fix $a$. The test accepts exactly when $u(1)$ is in the set $\{\sigma a(1) + t : \lvert \sigma \rvert \le n, \lvert t \rvert \le n\}$, which has at most $(2n + 1)^2$ elements. So it accepts with a probability of at most $(2n + 1)^2/q$.
4. $(2n + 1)^2/q = 263169/8380417 \approx 0.0314$. The test accepts real pairs always, and uniform pairs with a probability of at most $0.0314$. So its advantage is at least $0.9686$, and it needs one evaluation and $2n + 1 = 513$ trials of $\sigma$. The same holds in every ring whose modulus has the factor $X - 1$.
5. The test needs $s(\psi)$ and $e(\psi)$ to be small. Now $e(\psi) = \sum_i e_i \psi^i$, and since $\psi$ has the order $2n$, the $n$ powers $\psi^0, \dots, \psi^{n-1}$ are distinct elements of $\mathbb{Z}_q$, spread over the whole of it. A program computed the law of $e(\psi)$ for $n = 256$, $q = 8380417$ and the root $\psi = 1753$ of FIPS 204 [@fips204, Section 2.5], as the convolution of the 256 laws of $e_i \psi^i$. It checked that $\psi^{256} = -1$. The law is uniform on $\mathbb{Z}_q$ as far as the program can see: it finds a distance of about $2 \cdot 10^{-16}$ from the uniform law, which is the error of the floating point numbers. The true distance is far smaller. Since $e$ is independent of $a$ and $s$, $b(\psi) = s(\psi) a(\psi) + e(\psi)$ is then uniform for each $a$. So no test that sees only $a(\psi)$ and $b(\psi)$ tells the two cases apart. In particular a real pair passes the test of part 3 with about the same small probability as a uniform pair.
:::

::: solution exr:pqcs-no-512
1. The group $\mathbb{Z}_{3329}^\times$ has $3328 = 2^8 \cdot 13$ elements. By Lagrange's theorem the order of each element divides 3328, and $512 = 2^9$ does not.
2. Let $x^2 = 17$. Then $x^{256} = 17^{128} = -1$ and $x^{512} = 17^{256} = 1$, by the squares in @sec:pqcs-ntt. So the order of $x$ divides 512 and not 256, and it is 512. This contradicts part 1.
3. The candidates are $1 + 512 j$. For $j = 1, \dots, 14$ they have small factors: $513 = 3^3 \cdot 19$, $1025 = 5^2 \cdot 41$, $1537 = 29 \cdot 53$, $2049 = 3 \cdot 683$, $2561 = 13 \cdot 197$, $3073 = 7 \cdot 439$, $3585 = 3 \cdot 5 \cdot 239$. Also $4097 = 17 \cdot 241$, $4609 = 11 \cdot 419$, $5121 = 3^2 \cdot 569$, $5633 = 43 \cdot 131$, $6145 = 5 \cdot 1229$, $6657 = 3 \cdot 7 \cdot 317$ and $7169 = 67 \cdot 107$. For $j = 15$, no prime up to 87 divides $7681$, and $88^2 > 7681$, so 7681 is prime. Since $7681 \equiv 1 \pmod{512}$, @eq:pqcs-linear-split splits $X^{256} + 1$ modulo 7681 into 256 distinct linear factors.
:::

::: solution exr:pqcs-kyber-split
The squares in @sec:pqcs-ntt give $\zeta^{128} = -1$ and $\zeta^{256} = 1$, so $\zeta$ has order 256. @exr:pqcs-no-512 shows that no element has order 512.

$\mathrm{BitRev}_7$ is a permutation of $\{0, \dots, 127\}$, so the exponents $2\,\mathrm{BitRev}_7(i) + 1$ run through the odd numbers $1, 3, \dots, 255$, each one time. Put $\gamma_i = \zeta^{2\,\mathrm{BitRev}_7(i) + 1}$. Then $\gamma_i^{128} = (\zeta^{128})^{2\,\mathrm{BitRev}_7(i) + 1} = -1$. The $\gamma_i$ are distinct, since $\zeta$ has order 256 and the exponents are distinct numbers below 256. So the 128 numbers $\gamma_i$ are roots of $Y^{128} + 1$, which has at most 128 roots in the field $\mathbb{Z}_q$, and
$$ Y^{128} + 1 = \prod_{i=0}^{127} (Y - \gamma_i) . $$
Put $Y = X^2$. This gives @eq:pqcs-kyber-split, and the factors $X^2 - \gamma_i$ are distinct because the $\gamma_i$ are.

A polynomial of degree 2 over a field is reducible exactly when it has a root. Let $x^2 = \gamma_i$. Then $x^{256} = \gamma_i^{128} = -1$ and $x^{512} = 1$, so $x$ has order 512, which is impossible. So each factor is irreducible.
:::

::: solution exr:pqcs-tries-one-coefficient
1. The value $y + v$ is uniform on the $2\gamma_1$ consecutive integers from $-\gamma_1 + 1 + v$ to $\gamma_1 + v$. The condition $\lvert y + v \rvert < \gamma_1 - \beta$ asks that $y + v$ is one of the $2(\gamma_1 - \beta) - 1$ integers from $-(\gamma_1 - \beta - 1)$ to $\gamma_1 - \beta - 1$. All of them are in the range of $y + v$, since $-\gamma_1 + 1 + v \le -(\gamma_1 - \beta - 1)$ and $\gamma_1 + v \ge \gamma_1 - \beta > \gamma_1 - \beta - 1$. So the probability is $(2(\gamma_1 - \beta) - 1)/(2\gamma_1)$, whatever $v$ is. All these integers are far below $q/2$, so the absolute value of $\mathbb{Z}_q$ is the one of $\mathbb{Z}$.
2. Fix $c$ and $s_1$. The challenge $c$ has $\tau$ coefficients $\pm 1$, and each coefficient of $s_1$ has the absolute value at most $\eta$. So each coefficient of $c s_1$ is a sum of $\tau$ terms of absolute value at most $\eta$, and it has the absolute value at most $\tau\eta = \beta$. The $n\ell$ coefficients of $y$ are independent and uniform. By part 1 each coefficient of $z = y + c s_1$ passes with the same probability, independently of the others. So $p_z = \big((2(\gamma_1 - \beta) - 1)/(2\gamma_1)\big)^{n\ell}$, and this holds for every $c$ and $s_1$. A program with exact fractions gives the means $1/p_z = 1.8468$, $1.6158$, $1.5097$ and $1/p_r = 2.3267$, $3.1674$, $2.5665$ for ML-DSA-44, ML-DSA-65 and ML-DSA-87. In all three sets the check on $r_0$ costs more tries than the check on $z$. The reason is that $\gamma_2 < \gamma_1$, and that $r_0$ has $nk$ coefficients with $k \ge \ell$.
3. The function $e^{-x}$ is convex, and $1 - x$ is its tangent at $0$. So $1 - x \le e^{-x}$ for all real $x$. For $0 \le x \le 1$ both sides are at least 0, and the $m$-th power gives $(1 - x)^m \le e^{-mx}$. Now $p_z = (1 - x_1)^{n\ell}$ with $x_1 = (2\beta + 1)/(2\gamma_1) \ge \beta/\gamma_1$, and $p_r = (1 - x_2)^{nk}$ with $x_2 = (2\beta + 1)/(2\gamma_2) \ge \beta/\gamma_2$. So $p_z \le e^{-n\ell\beta/\gamma_1}$ and $p_r \le e^{-nk\beta/\gamma_2}$, and $1/(p_z p_r) \ge e^{n\beta(\ell/\gamma_1 + k/\gamma_2)}$. Both steps of the approximation make the value smaller, so @eq:pqcs-tries is below the mean of the model, as the table of @sec:pqcs-ml-dsa shows.
:::

::: solution exr:pqcs-slh-sizes
A signature has three parts, as in @sec:pqcs-slh-dsa. The randomizer $R$ has $n$ bytes. The FORS signature has, for each of the $k$ trees, one secret value and a path of $a$ hashes, so $k(1 + a)\,n$ bytes. The hypertree signature has, for each of the $d$ layers, a one-time signature of $\mathrm{len}$ values and a path of $h'$ hashes. Since $d h' = h$, it has $(d \cdot \mathrm{len} + h)\,n$ bytes. Every value and every hash has $n$ bytes, and by @eq:pqcs-len, $\mathrm{len} = 2n + 3$. The sum is @eq:pqcs-slh-size.

For 128f: $n = 16$ and $\mathrm{len} = 35$, so $(1 + 33 \cdot 7 + 66 + 22 \cdot 35) \cdot 16 = (1 + 231 + 66 + 770) \cdot 16 = 1068 \cdot 16 = 17088$. For 256f: $n = 32$ and $\mathrm{len} = 67$, so $(1 + 35 \cdot 10 + 68 + 17 \cdot 67) \cdot 32 = (1 + 350 + 68 + 1139) \cdot 32 = 1558 \cdot 32 = 49856$. Both agree with the table. The test `TestSLHSizes` of the package `postquantum` checks all six sets.
:::

::: solution exr:pqcs-slh-work
1. A tree of height $h'$ has $2^{h'}$ leaves, and each leaf is the public key of a one-time key. The root of a tree needs all its leaves. A one-time public key has $\mathrm{len}$ chains, and by @alg:dsig-winternitz the end of a chain is $f^{15}(x_i)$, which takes 15 steps. So the $d$ trees cost $15 \, d \, 2^{h'} \mathrm{len}$ steps. The one-time signatures $f^{a_i}(x_i)$ lie on these chains and cost no more steps. A check of one one-time signature computes $f^{15 - a_i}(\sigma_i)$ for each chain, at most 15 steps each. With $d$ layers this is at most $15 \, d \, \mathrm{len}$ steps. The quotient of the two counts is $2^{h'}$.
2. A program gives these numbers. For 128s, with $d = 7$, $h' = 9$ and $\mathrm{len} = 35$: the signer takes $15 \cdot 7 \cdot 512 \cdot 35 = 1{,}881{,}600$ steps, a check at most $15 \cdot 7 \cdot 35 = 3675$, and there are $14 \cdot 2^{12} = 57{,}344$ FORS leaves. For 128f, with $d = 22$ and $h' = 3$: the signer takes $15 \cdot 22 \cdot 8 \cdot 35 = 92{,}400$ steps, a check at most $15 \cdot 22 \cdot 35 = 11{,}550$, and there are $33 \cdot 2^6 = 2112$ FORS leaves.
3. The set 128s has the shorter signatures, 7856 bytes against 17088. The set 128f has the faster signer: it takes about 20 times fewer chain steps, and 27 times fewer FORS leaves. The check is faster for 128s in this count, since it has 7 layers and not 22. The letter f stands for fast signing, and the price is the size.
:::

::: solution exr:pqcs-ntt-crt
1. For $i \ne j$, $(X - x_j) - (X - x_i) = x_i - x_j$ is a nonzero element of the field $\mathbb{Z}_q$, so it is a unit, and the two ideals are coprime. A product of principal ideals is generated by the product of the generators. So the product of the ideals is generated by $\prod_i (X - x_i) = X^n + 1$, by @eq:pqcs-linear-split.
2. Evaluation at $x$ is a ring homomorphism from $\mathbb{Z}_q[X]$ onto $\mathbb{Z}_q$, onto since the constants map to themselves. Division by $X - x$ gives $a = (X - x) h + a(x)$, so $a(x) = 0$ exactly when $X - x$ divides $a$. The kernel is $(X - x)$, and @thm:rquo-first-isomorphism gives the isomorphism.
3. By part 1 and @thm:rcrt-crt, the map $a \mapsto (a \bmod (X - x_i))_i$ is an isomorphism from $R_q$ onto $\prod_i \mathbb{Z}_q[X]/(X - x_i)$. By part 2 each factor is $\mathbb{Z}_q$, and the composite map is $a \mapsto (a(x_0), \dots, a(x_{n-1})) = \mathrm{NTT}(a)$.
4. Put $e_i = n^{-1} \sum_{l=0}^{n-1} x_i^{-l} X^l$. Then $e_i(x_i) = n^{-1} \cdot n = 1$. For $j \ne i$, $e_i(x_j) = n^{-1} \sum_l \omega^{(j-i)l}$ with $\omega = \psi^2$, and $\omega^{j-i} \ne 1$, so the sum is the $S_{j-i} = 0$ of the proof of @thm:pqcs-ntt. Two such elements of degree less than $n$ differ by a multiple of $X^n + 1$, so $e_i$ is the only one. The element $a = \sum_i \hat a_i e_i$ has $a(x_j) = \hat a_j$ for all $j$, so $a = \mathrm{NTT}^{-1}(\hat a)$. Its coefficient of $X^l$ is $n^{-1} \sum_i \hat a_i x_i^{-l} = n^{-1} \psi^{-l} \sum_i \hat a_i \psi^{-2il}$, which is @eq:pqcs-intt.
:::

::: solution exr:pqcs-reaction-attack
1. By @def:dlgc-elgamal, $c^* = (u, v) = (g^r, m^* h^r)$ with $r = G(m^*)$. Then $c' = (ug, vh) = (g^{r+1}, m^* h^{r+1})$, the ciphertext of $m^*$ with the coins $r + 1$. Since $g \ne 1$, $ug \ne u$, so $c' \ne c^*$. Decryption gives $(vh)(ug)^{-a} = v u^{-a} \cdot h g^{-a} = m^*$, since $h = g^a$. So $\mathrm{FO}^-[\mathrm{PKE}]$ answers $H(m^*) = K_0$.
2. If $b = 0$, the answer equals $K_b = K_0$, and the adversary returns 0, which is right. If $b = 1$, it returns 0 exactly when $K_1 = K_0$. $K_1$ is uniform and independent of $K_0$, so this has the probability $1/\lvert \mathcal{K} \rvert$. So $\Pr[b' = b] = \frac12 + \frac12 (1 - 1/\lvert \mathcal{K} \rvert)$, and the advantage is $\frac12 - 1/(2 \lvert \mathcal{K} \rvert)$. In $\mathrm{FO}[\mathrm{PKE}]$, the second encryption of $m^*$ with the coins $G(m^*)$ gives $c^* \ne c'$, so the answer is $H'(s, c')$.
3. The coins are $457 = 456 + 1$. Indeed $4^{457} \equiv 991$ and $530 \cdot 572^{457} \equiv 1820$ modulo 2039. The check computes $\mathrm{Enc}(pk, 530; G(530)) = (1777, 930)$. This is not $c'$, so it refuses.
4. No. The pair $(u, vg)$ decrypts to $m^* g \ne m^*$, which is $530 \cdot 4 \equiv 81$ in the toy. The answer $H(m^* g)$ is a value of the random oracle at a point other than $m^*$. So it is independent of $K_0$ and $K_1$, unless the adversary has asked $H$ at $m^* g$, and it does not know $m^*$. The rule of part 2 then guesses right with the probability $\frac12$.
:::

::: solution exr:pqcs-fo-tight
1. The adversary sends two messages $m_0 \ne m_1$, computes $\mathrm{Enc}(pk, m_0)$ itself, and returns 0 exactly when this equals the challenge. It is always right, since $\mathrm{Enc}(pk, m_1)$ decrypts to $m_1$ and so differs from $\mathrm{Enc}(pk, m_0)$. Its advantage is $\frac12$. So the assumption of the last claim of @thm:pqcs-fujisaki-okamoto never holds for such a scheme.
2. Fix a key pair. Step 3 costs $Q_{H'}/\lvert \mathcal{S} \rvert$. Here $\delta_0 = 0$, so $\mathrm{Good}(m) = \mathcal{R}$ for every $m$, and Steps 4 and 7 cost nothing. Step 5 holds as it stands: $\mathrm{PKE}_1 = \mathrm{Enc}(pk, \cdot)$ is injective. Step 6 gives $\lvert \Pr_3[b' = b] - \frac12 \rvert \le \Pr_4[E]$, where $E$ is the event that $\mathcal{A}$ queries $H$ at $m^*$. Now let $\mathcal{B}_1$ get $pk$ and $c^* = \mathrm{Enc}(pk, m^*)$, and run $\mathcal{A}$ as in Step 8. For each query $H(m)$ it computes $c = \mathrm{Enc}(pk, m)$, which it needs anyway for the answer $L(c)$. If $c = c^*$, then $m = m^*$ by injectivity, and $\mathcal{B}_1$ stops and returns $m$. Up to the event $E$, $\mathcal{A}$ sees the same law as in $\mathsf{G}_4$, so $\Pr[\mathcal{B}_1 \text{ wins}] \ge \Pr_4[E]$. The mean over the key pairs gives the bound. The running time is that of $\mathcal{A}$, $Q_H$ encryptions and the tables. The factor $Q$ came from the guess in Step 8, and the second encryption replaces the guess by a test. The factor 2 came from Step 1, which is not needed here.
3. With coins, the challenge is $\mathrm{Enc}(pk, m^*; r^*)$ with coins $r^*$ of the challenger. To test a candidate $m$, the adversary would have to compute $\mathrm{Enc}(pk, m; r^*)$, and it does not know $r^*$. In the simulation $r^*$ plays the part of $G(m^*)$, and nothing tells $\mathcal{B}_1$ which query is $m^*$.
:::

::: solution exr:pqcs-fors-count
1. Fix $i$ and the new number $b_i$. Each of the $r$ earlier numbers of tree $i$ differs from $b_i$ with the probability $1 - 1/t$, independently. So $b_i$ was shown with the probability $1 - (1 - 1/t)^r$. All the numbers are independent, so the $k$ trees give the product $p_r$.
2. By Bernoulli's inequality, $(1 - 1/t)^r \ge 1 - r/t$. So $1 - (1 - 1/t)^r \le r/t$, and $p_r \le (r/t)^k$.
3. Here $t = 4096$. A program gives $\log_2 p_{175} = -64.11$ and $\log_2 p_{176} = -64.00$, a little above $-64$, so the first answer is $r = 176$. It also gives $\log_2 p_{12410} = -1.00007$ and $\log_2 p_{12411} = -0.9998$, so the second answer is $r = 12411$. The bound of part 2 is close for small $r$, as $\log_2 p_8 = -126.02$ shows.
4. Each try wins with the probability $p_8$. By the union bound, $2^{64}$ tries win with the probability at most $2^{64} p_8 \le 2^{64} \cdot 2^{-126} = 2^{-62}$. A FORS key of SLH-DSA is used at most about twice on the mean, far below these numbers of signatures.
:::

::: solution exr:pqcs-hybrid-oracle
1. Since $b$ is a fair coin, $\Pr[b' = b] = \frac12 \Pr[b' = 1 \mid b = 1] + \frac12 \Pr[b' = 0 \mid b = 0]$. So $\Pr[b' = b] - \frac12 = \frac12 \big(\Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0]\big)$.

   Put both games on one probability space. Draw $S_1$, $S_2$, $T$, the coins of $\mathcal{A}$, a random function $F$ and an independent uniform string $U$ of 32 bytes. Let $x^* = (S_1, S_2, T)$, and let $F'$ be $F$ with its value at $x^*$ replaced by $U$. Then $F'$ is again a uniform random function, independent of $S_1$, $S_2$ and $T$, and $F'(x^*) = U$. So the game with $b = 1$ is the run of $\mathcal{A}$ on $(S_1, T, U)$ with the oracle $F'$. The game with $b = 0$ is the run on $(S_1, T, U)$ with the oracle $F$, since $U$ is uniform and independent of $F$.

   The functions $F$ and $F'$ agree outside $x^*$. So the two runs are the same up to the first query at $x^*$, and this query comes at the same step in both. Let $E$ be the event that $\mathcal{A}$ asks $F$ at $x^*$ in the second run; it is also the event for the first run. Then $\{b' = 1\}$ in the two runs differs only on $E$, and @lem:secd-difference gives $\lvert \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \rvert \le \Pr[E]$.

   In the second run, $S_2$ is used nowhere. The run is a function of $S_1$, $T$, $U$, $F$ and the coins, and all these are independent of $S_2$. So each query is independent of $S_2$, and its second part equals $S_2$ with the probability $1/N$. By the union bound over the at most $q$ queries, $\Pr[E] \le q/N$. Together, $\lvert \Pr[b' = b] - \frac12 \rvert \le q/(2N)$.

   In a real exchange $T$ holds the ciphertext, which fixes $S_2$. Then the independence is not true, and the security of the second exchange must take its place, as in @sec:pqcs-next.

2. $q/(2N) = 2^{64}/2^{257} = 2^{-193}$.
3. With the key $F(S_1, T)$, the adversary asks $F$ at $(S_1, T)$ and outputs 1 exactly when the answer equals $Z$. If $b = 1$ it is always right. If $b = 0$ it is wrong only when the uniform $Z$ equals the answer, with the probability $2^{-256}$. So $\Pr[b' = b] = \frac12 + \frac12 (1 - 2^{-256})$, and the advantage is $\frac12 - 2^{-257}$. With the key $S_1 \| S_2$, the adversary outputs 1 exactly when the first 32 bytes of $Z$ equal $S_1$. It needs no query, and the same count gives the advantage $\frac12 - 2^{-257}$. In both cases a break of the first exchange breaks the session key, and this is why the derivation takes both secrets and hashes them.
:::

::: solution exr:pqcs-gauss-reject
1. $f(z)/g_v(z) = \exp\big((z - v)^2/(2\sigma^2) - z^2/(2\sigma^2)\big) = \exp\big((v^2 - 2zv)/(2\sigma^2)\big)$. For $v \ne 0$ this tends to infinity when $z v \to -\infty$.
2. If $v = 0$, then $f = g_v$ and $B$ is empty, since $M > 1$. Let $v \ne 0$ and $z \in B$. Then $v^2 - 2zv > 2kT\sigma + T^2$, and $v^2 \le T^2$, so $-zv > kT\sigma$. Divide by $\lvert v \rvert \le T$: $-z \,\mathrm{sign}(v) > k\sigma T/\lvert v \rvert \ge k\sigma$. Under $f$, $z = \sigma X$, and $-X$ has the law of $X$. So $\int_B f \le \Pr[X > k] = \eta$.
3. A round draws $z$ with the density $g_v$ and accepts it with the probability $\min(1, f(z)/(M g_v(z)))$. So it accepts and returns a point of $A$ with the probability $\int_A u$, where $u = \min(g_v, f/M)$. As in the proof of @thm:rejection-correct, the rounds are independent, so the output is in $A$ with the probability $\int_A u / P$, where $P = \int u$.
Now $f/M - u$ is $f/M - g_v$ on $B$ and 0 elsewhere. Put $\varepsilon_A = \int_A (f/M - u)$. Then $0 \le \varepsilon_A \le \int_B f/M \le \eta/M$. So $P = 1/M - \varepsilon$ with $\varepsilon = \varepsilon_{\mathbb{R}}$, and $(1 - \eta)/M \le P \le 1/M$. Write $F = \int_A f$. Then
$$ \frac{\int_A u}{P} - F = \frac{F - M\varepsilon_A}{1 - M\varepsilon} - F = \frac{F M \varepsilon - M \varepsilon_A}{1 - M\varepsilon} . $$
Both $F M \varepsilon$ and $M \varepsilon_A$ lie in $[0, \eta]$, and $1 - M\varepsilon \ge 1 - \eta$. So the difference is at most $\eta/(1 - \eta)$ in absolute value.
4. For $x \ge k$, $1 \le x/k$, and $\varphi_1'(x) = -x \varphi_1(x)$. So $\eta = \int_k^\infty \varphi_1(x)\,dx \le \int_k^\infty (x/k)\,\varphi_1(x)\,dx = \varphi_1(k)/k$. For $k = 12$ and $\sigma = 12T$, $M = \exp(1 + 1/288) \approx 2.728$. The bound is $e^{-72}/(12\sqrt{2\pi}) \approx 2^{-108.8}$. So the mean number of rounds is at most $M/(1 - \eta) \approx 2.73$. The law of the answer differs from $f$, which does not depend on $v$, by less than $2^{-108}$ on every event.
In $\mathbb{R}^m$ with $\lVert v \rVert \le T$ the same proof works, with $\langle z, v \rangle$ in place of $zv$. Under $f$, $\langle z, v \rangle$ is normal with the standard deviation $\sigma \lVert v \rVert$. So $M$ does not grow with $m$, while the box of @eq:pqcs-abort-box had to grow with $m$.
:::

::: solution exr:pqcs-quantum-queries
1. Step 3 counts the queries to $H'$ and bounds the chance that one of them is at $s$ by $1/\lvert \mathcal{S} \rvert$ each. Steps 4 and 7 draw the coins of $G$ at each new point when it is asked, and they count these points to get $Q\delta_0$. Step 6 uses the event $E$ that $\mathcal{A}$ asks $H$ at $m^*$. Step 8 keeps the list of the points sent to $G$ and to $H$, and it returns one of them.
2. A quantum query sends a state $\sum_x \alpha_x \lvert x, y \rangle$ to $\sum_x \alpha_x \lvert x, y \oplus H(x) \rangle$. One query can touch every point at once. So a query has no single point, there is no list of points, and the event "$\mathcal{A}$ asks $H$ at $m^*$" is not defined. To read a point, the reduction must measure the state, and a measurement changes the state and may change what $\mathcal{A}$ does next. Coins that are drawn only when a point is first asked are not possible either. The cost of Steps 4 and 7 would then count all points with bad coins, not $Q$ of them. So Steps 3, 4, 6, 7 and 8 fail as they stand.
3. Step 1 uses no oracle, and Step 2 only fixes the key pair. Step 5 changes how the oracles are defined, but the new functions have the same joint law as the old ones. Then every algorithm, with any kind of access, sees the same law, so Step 5 holds without change. A proof for quantum queries must replace the other steps by other tools, and [@hhk2017] gives such proofs.
:::

::: solution exr:pqcs-failure-convolution
We ran a Python program with exact integers for the rounding maps and the convolution of numpy for the sums. The laws $B_\eta$ are those of FIPS 203, and the parameters are $(k, \eta_1, \eta_2, d_u, d_v) = (2, 3, 2, 10, 4)$, $(3, 2, 2, 10, 4)$ and $(4, 2, 2, 11, 5)$ [@fips203, Table 2].

1. For $d = 10$ the error takes the values $-2, \dots, 2$, with the variance $0.9240$. For $d = 4$ it takes the values $-104, \dots, 104$, with the variance $3607.665$. The means are $0.0006$ and $0.0312$, not 0, since $q$ is odd. For ML-KEM-1024, $d = 11$ gives the values $-1, 0, 1$ and the variance $0.3848$, and $d = 5$ gives $-52, \dots, 52$ and the variance $902.04$.
2. $B_\eta$ has the variance $\eta/2$, so 1 for $\eta = 2$. For ML-KEM-768 the three parts have the variances $768 \cdot 1 \cdot 1 = 768$, then $768 \cdot 1 \cdot (1 + 0.9240) = 1477.63$, and $1 + 3607.665 = 3608.66$. The sum is $5854.30$, with the standard deviation $76.513$. The convolution has the standard deviation $76.513$ too. This agrees since the parts are independent, with means close to 0.
3. For ML-KEM-768, $\log_2(256 \Pr[\lvert N_i \rvert \ge 832]) = -164.81$, which rounds to the $-164.8$ of FIPS 203. For ML-KEM-512 the program gives $-138.77$, with the standard deviation $78.98$, and for ML-KEM-1024 it gives $-174.76$, with the standard deviation $57.84$. These round to $-138.8$ and $-174.8$, the values of @prop:pqcs-correctness.
4. A bit $m_i$ gives $x = \mathrm{Decompress}_1(m_i) + N_i$, with $\mathrm{Decompress}_1(0) = 0$ and $\mathrm{Decompress}_1(1) = 1665$. By the proof of @prop:pqcs-correctness, $\mathrm{Compress}_1(x) = 1$ exactly for $833 \le x \le 2496$. So a bit 0 decodes correctly for $-832 \le N_i \le 832$, and a bit 1 for $-832 \le N_i \le 831$. Both decode for the 1664 values $-832 \le N_i \le 831$, which the program also checks. So a coefficient with $\lvert N_i \rvert \le 831$ is always correct, and a failure needs $\lvert N_i \rvert \ge 832$. The union bound over the 256 coefficients gives the factor 256. The bound counts a little too much, since $N_i = -832$ never fails and $N_i = 832$ fails only for a bit 1.
:::

::: solution exr:pqcs-lean
```lean
example : orderOf (17 : ZMod 3329) = 256 := by
  have h : orderOf (17 : ZMod 3329) = 2 ^ (7 + 1) :=
    orderOf_eq_prime_pow (by decide) (by decide)
  simpa using h
```
The prime is $p = 2$ and the exponent is $n = 7$. Lean takes both from the type $2^{7+1}$, and Mathlib knows that 2 is prime. The first `decide` computes $17^{128} = 3328 \ne 1$ in `ZMod 3329`, and the second computes $17^{256} = 1$. Then `simpa` turns $2^{7+1}$ into 256. These are the two facts of @sec:pqcs-ntt, and the lemma replaces the argument that the order divides 256 and not 128.
:::
