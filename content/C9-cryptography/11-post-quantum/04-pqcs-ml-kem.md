---
title: ML-KEM
---

FIPS 203 builds its mechanism in two layers. The inner layer is an encryption scheme, K-PKE, secure under chosen plaintexts. It is Regev's scheme over $R_q$, in the form that Lyubashevsky, Peikert and Regev gave for rings [@lpr2013]. The outer layer is the variant of the Fujisaki-Okamoto transform that @sec:pqcs-fo treats. This section gives the inner layer, its failures, its security and its sizes, and then the whole mechanism.

## The encryption scheme

Fix $n = 256$ and $q = 3329$, as in FIPS 203, and write $R_q$ for the ring of @def:pqcs-ring. Three tools turn Regev's scheme into the scheme of the standard.

The first is a small law. For an integer $\eta \ge 1$, the centred binomial law $B_\eta$ is the law of $\sum_{i=1}^{\eta} (a_i - b_i)$, where the $a_i$ and $b_i$ are independent uniform bits. It takes the values $-\eta, \dots, \eta$, and the value $x$ has probability $\binom{2\eta}{\eta + x}/4^\eta$. An element of $R$ from $B_\eta$ has $n$ independent coefficients with this law. FIPS 203 draws such elements from bits that a hash function makes [@fips203, Algorithm 8].

The second is rounding. For $1 \le d < 12$ and $x \in \mathbb{Z}_q$ taken in $\{0, \dots, q - 1\}$, put
$$ \mathrm{Compress}_d(x) = \Big\lceil \tfrac{2^d}{q} x \Big\rfloor \bmod 2^d , \qquad \mathrm{Decompress}_d(y) = \Big\lceil \tfrac{q}{2^d} y \Big\rfloor , $$ {#eq:pqcs-compress}
where $\lceil z \rfloor = \lfloor z + \frac12 \rfloor$ is the nearest integer, with halves rounded up [@fips203, Section 4.2.1]. Compression keeps the top $d$ bits of $x$, in a sense, and decompression returns a point of $\mathbb{Z}_q$ near $x$. Both act on each coefficient of a polynomial. For $d = 1$, $\mathrm{Decompress}_1(1) = \lceil q/2 \rfloor = 1665$, and $\mathrm{Compress}_1(x) = 1$ exactly when $q/4 \le x < 3q/4$.

The third is a message of $n$ bits. A string $m \in \{0, 1\}^{256}$ is the polynomial $m(X) = \sum_i m_i X^i$, and the scheme hides $\lceil q/2 \rfloor m$, one bit in each coefficient.

::: definition def:pqcs-k-pke (The scheme K-PKE)
Let $k$, $\eta_1$, $\eta_2$, $d_u$ and $d_v$ be positive integers with $d_u, d_v < 12$. Vectors in $R_q^k$ are rows. The scheme K-PKE has three algorithms.

1. Key generation: draw $A \in R_q^{k \times k}$ uniformly, and $s, e \in R^k$ with entries from $B_{\eta_1}$. Put $t = sA + e \bmod q$. The public key is $(A, t)$ and the secret key is $s$.
2. Encryption of $m \in \{0, 1\}^{256}$: draw $y \in R^k$ with entries from $B_{\eta_1}$, $e_1 \in R^k$ with entries from $B_{\eta_2}$, and $e_2 \in R$ from $B_{\eta_2}$. Put
$$ u = y A^{\mathsf T} + e_1 , \qquad v = y t^{\mathsf T} + e_2 + \lceil q/2 \rfloor m , $$ {#eq:pqcs-kpke-enc}
both modulo $q$. The ciphertext is $(c_1, c_2) = (\mathrm{Compress}_{d_u}(u), \mathrm{Compress}_{d_v}(v))$.
3. Decryption of $(c_1, c_2)$: put $u' = \mathrm{Decompress}_{d_u}(c_1)$ and $v' = \mathrm{Decompress}_{d_v}(c_2)$, compute $w = v' - s u'^{\mathsf T}$, and return $\mathrm{Compress}_1(w)$.
:::

Here $y t^{\mathsf T} = \sum_j y_j t_j$ and $s u'^{\mathsf T} = \sum_i s_i u'_i$ are sums of products in $R_q$. FIPS 203 writes vectors as columns, $t = \hat A s + e$ in its notation, so its matrix is our $A^{\mathsf T}$. Its three sets are ML-KEM-512, ML-KEM-768 and ML-KEM-1024:

| Set | $k$ | $\eta_1$ | $\eta_2$ | $d_u$ | $d_v$ |
|---|---|---|---|---|---|
| ML-KEM-512 | 2 | 3 | 2 | 10 | 4 |
| ML-KEM-768 | 3 | 2 | 2 | 10 | 4 |
| ML-KEM-1024 | 4 | 2 | 2 | 11 | 5 |

These are the values of Table 2 of FIPS 203 [@fips203]. The scheme differs from Regev's scheme (@def:latw-regev) in three ways. The entries live in $R_q$, so one ciphertext carries 256 bits. The vector $x \in \{0, 1\}^m$ becomes the small $y$, with new errors $e_1$ and $e_2$, so the matrix is square and the proof below uses module-LWE twice instead of the leftover hash lemma. And the ciphertext is rounded, which saves bytes at the price of more noise.

## Correct decryption

Let $c_u = u' - u$ and $c_v = v' - v$ be the rounding errors, with coefficients taken between $-q/2$ and $q/2$. Since $t = sA + e$, we have $y t^{\mathsf T} = y A^{\mathsf T} s^{\mathsf T} + y e^{\mathsf T}$ and $s u^{\mathsf T} = s A y^{\mathsf T} + s e_1^{\mathsf T}$. The two products with $A$ are the same element of $R_q$, because $R_q$ is commutative. So
$$ w = v' - s u'^{\mathsf T} = \lceil q/2 \rfloor m + N , \qquad N = e y^{\mathsf T} - s (e_1 + c_u)^{\mathsf T} + e_2 + c_v . $$ {#eq:pqcs-noise}
The noise $N$ is a sum of products of small polynomials and rounding errors.

::: proposition prop:pqcs-correctness (Correct decryption of K-PKE)
(a) Let $q$ be odd. If each coefficient $N_i$ of the noise of @eq:pqcs-noise, taken between $-q/2$ and $q/2$, satisfies $\lvert N_i \rvert < q/4 - \frac12$, then decryption returns $m$. For $q = 3329$ the condition is $\lvert N_i \rvert \le 831$.

(b) For ML-KEM-512, ML-KEM-768 and ML-KEM-1024, the probability that a decapsulation fails is $2^{-138.8}$, $2^{-164.8}$ and $2^{-174.8}$ [@fips203, Table 1]. These values hold over the random choices of the keys and the encapsulation, under the heuristic that the hash functions behave like random functions.
:::

::: proof
(a) Coefficient $i$ of $w$ is $x = \lceil q/2 \rfloor m_i + N_i \bmod q$, and $\lceil q/2 \rfloor = (q + 1)/2$ since $q$ is odd. Take $x$ in $\{0, \dots, q - 1\}$. Then $\mathrm{Compress}_1(x) = \lfloor 2x/q + \frac12 \rfloor \bmod 2$, which is $1$ when $q/4 \le x < 3q/4$ and $0$ otherwise, since $2x/q + \frac12 < \frac52$.

Let $m_i = 0$. If $N_i \ge 0$, then $x = N_i < q/4$. If $N_i < 0$, then $x = q + N_i > 3q/4$. In both cases the output is $0$.

Let $m_i = 1$. Then $x = (q + 1)/2 + N_i$, and the bounds on $N_i$ give $q/4 < x < 3q/4$, so the output is $1$. For $q = 3329$, $q/4 - \frac12 = 831.75$.

(b) This is the computation of FIPS 203 and its sources, which we do not repeat in full. The text after this proof gives its method.
:::

The method behind (b) is a convolution of small laws. Fix one coefficient of $N$. A coefficient of $e y^{\mathsf T}$ is a sum of $kn$ products $\pm e_{j,a} y_{j,b}$, and in it each coefficient of $e$ and of $y$ appears once. So it is a sum of $kn$ independent products of two values of $B_{\eta_1}$. The same holds for $s(e_1 + c_u)^{\mathsf T}$ if we treat the rounding errors as independent of all else. That is the heuristic: $u$ and $v$ are close to uniform, and then $c_u$ and $c_v$ have the law of $\mathrm{Decompress}_d(\mathrm{Compress}_d(x)) - x$ for a uniform $x \in \mathbb{Z}_q$. The law of one coefficient of $N$ is then the convolution of these laws. A decryption fails only if some coefficient has $\lvert N_i \rvert \ge 832$, so 256 times the tail of the law bounds the failure probability. @fig:pqcs-noise shows the law for ML-KEM-768, and @exr:pqcs-failure-convolution asks for the computation.

::: figure fig:pqcs-noise {fig=c9-pqcs-noise width=1.0}
The law of one coefficient $N_i$ of the noise of @eq:pqcs-noise for ML-KEM-768, on a logarithmic scale, computed by convolution under the heuristic above. The shaded bands are the values $\lvert N_i \rvert \ge 832$ that can make the decryption fail. The program finds that 256 times their mass is $2^{-164.8}$, the value of FIPS 203.
:::

The rounding errors dominate. For $d_v = 4$ the error $c_v$ takes values up to $104$ in absolute value, while the product terms are sums of many small numbers whose spread is near $\sqrt{kn}$ times their own size. The parameters $d_u$ and $d_v$ trade bytes against noise.

::: example ex:pqcs-toy-kpke (A toy K-PKE with $n = 4$)
Take $n = 4$, $q = 97$, $k = 2$, $\eta_1 = \eta_2 = 1$, $d_u = 4$ and $d_v = 2$. We write $(c_0, c_1, c_2, c_3)$ for $c_0 + c_1 X + c_2 X^2 + c_3 X^3$. The matrix $A$ has the entries $a_{11} = (30, 38, 13, 92)$, $a_{12} = (50, 61, 19, 11)$, $a_{21} = (8, 2, 51, 70)$ and $a_{22} = (37, 7, 28, 66)$.

Key: $s = (-X^3, -X^2)$ and $e = (0, -X^2)$. Then $t_1 = s_1 a_{11} + s_2 a_{21} + e_1$. Here $-X^3 a_{11} = 38 + 13X + 92X^2 - 30X^3$ and $-X^2 a_{21} = 51 + 70X - 8X^2 - 2X^3$, so $t_1 = (89, 83, 84, 65)$ modulo 97. In the same way $t_2 = (89, 85, 70, 40)$.

Encryption of $m = (1, 0, 1, 1)$, with $\lceil 97/2 \rfloor = 49$: draw $y = (1, 1 - X^2)$, $e_1 = (-1, 1 + X + X^3)$ and $e_2 = 1$. Then $u_1 = (1, 13, 79, 42)$, $u_2 = (74, 76, 42, 33)$ and $v = (7, 14, 17, 69)$. Compression with $d_u = 4$ and $d_v = 2$ gives $c_1 = ((0, 2, 13, 7), (12, 13, 7, 5))$ and $c_2 = (0, 1, 1, 3)$, in all $32 + 8 = 40$ bits.

Decryption: $u'_1 = (0, 12, 79, 42)$, $u'_2 = (73, 79, 42, 30)$ and $v' = (0, 24, 24, 73)$. Then $s_1 u'_1 + s_2 u'_2 = (54, 109, -31, -79)$, and $w = v' - (54, 109, -31, -79) = (43, 12, 55, 55)$ modulo 97. The values from 25 to 72 give the bit 1, so the output is $(1, 0, 1, 1) = m$.

The noise is $N = w - 49m = (-6, 12, 6, 6)$, well inside $\lvert N_i \rvert \le 23$. Its parts are $e y^{\mathsf T} = (-1, 0, -1, 0)$, $s(e_1 + c_u)^{\mathsf T} = (-1, -2, 0, -2)$, $e_2 = (1, 0, 0, 0)$ and $c_v = (-7, 10, 7, 4)$, so the rounding of $v$ gives the largest part. With these tiny parameters the method of @fig:pqcs-noise gives a failure probability near $0.0018$ for each message.
:::

## Security under chosen plaintexts

The game is that of @def:rsac-pke-security, with messages in $\{0, 1\}^{256}$. Two instances of module-LWE (@def:pqcs-module-lwe) enter, both with small secrets. The first is $\mathrm{MLWE}_{n, k, q, \psi, \chi, m}$ with $\psi = \chi = B_{\eta_1}$ and $m = k$ samples. The second has the secret law $\psi = B_{\eta_1}$, the error law $\chi = B_{\eta_2}$ and $m = k + 1$ samples.

::: theorem thm:pqcs-pke-secure (K-PKE hides the message)
For every adversary $\mathcal{A}$ against K-PKE under chosen plaintexts there are algorithms $\mathcal{B}_0$ for the first instance and $\mathcal{B}_1$ for the second, each running $\mathcal{A}$ once and doing $O(k^2 n^2)$ further operations modulo $q$, such that
$$ \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{B}_0) + \mathrm{Adv}(\mathcal{B}_1) . $$
:::

::: proof
Consider three games. Each draws $\beta \leftarrow \{0, 1\}$, gives a public key to $\mathcal{A}$, gets $m_0$ and $m_1$, gives a challenge, and gets the answer $\beta'$. Let $p_i$ be the probability of $\beta' = \beta$ in game $i$.

- Game 0 is the real game. The key is $(A, t)$ with $t = sA + e$, and the challenge is the ciphertext of $m_\beta$.
- Game 1 is the same, but $t$ is uniform in $R_q^k$, independent of $A$.
- Game 2 is the same as game 1, but $u$ and $v$ are uniform in $R_q^k$ and $R_q$, and the challenge is $(\mathrm{Compress}_{d_u}(u), \mathrm{Compress}_{d_v}(v))$.

From game 0 to game 1. The algorithm $\mathcal{B}_0$ gets $(A, b)$, an instance of the first kind with $b \in R_q^k$. It gives $(A, b)$ to $\mathcal{A}$ as the public key. It draws $\beta$, encrypts $m_\beta$ under $(A, b)$ by @def:pqcs-k-pke, and returns $1$ if $\mathcal{A}$ answers $\beta$. If $b = sA + e$ with $s$ and $e$ from $B_{\eta_1}$, then $\mathcal{A}$ sees game 0. If $b$ is uniform, it sees game 1. So $\lvert p_0 - p_1 \rvert = \mathrm{Adv}(\mathcal{B}_0)$.

From game 1 to game 2. The algorithm $\mathcal{B}_1$ gets $(A', b')$ with $A' \in R_q^{k \times (k+1)}$ and $b' \in R_q^{k+1}$, an instance of the second kind. It lets $A^{\mathsf T}$ be the first $k$ columns of $A'$ and $t^{\mathsf T}$ the last column, and gives $(A, t)$ to $\mathcal{A}$. Since $A'$ is uniform, $A$ and $t$ are uniform and independent, as in game 1. It draws $\beta$, splits $b' = (u, v_0)$ with $u \in R_q^k$, and puts $v = v_0 + \lceil q/2 \rfloor m_\beta$. The challenge is $(\mathrm{Compress}_{d_u}(u), \mathrm{Compress}_{d_v}(v))$, and $\mathcal{B}_1$ returns $1$ if $\mathcal{A}$ answers $\beta$.

If $b' = y A' + (e_1, e_2)$ with $y$ from $B_{\eta_1}$ and $e_1$, $e_2$ from $B_{\eta_2}$, then $u = y A^{\mathsf T} + e_1$ and $v_0 = y t^{\mathsf T} + e_2$. These are the values of @eq:pqcs-kpke-enc, so $\mathcal{A}$ sees game 1. If $b'$ is uniform, then $u$ is uniform, and $v$ is uniform since adding a fixed value keeps the uniform law on $R_q$. So $\mathcal{A}$ sees game 2, and $\lvert p_1 - p_2 \rvert = \mathrm{Adv}(\mathcal{B}_1)$.

In game 2 nothing that $\mathcal{A}$ sees depends on $\beta$: the key is uniform and the challenge is a function of uniform $u$ and $v$ that were drawn without $\beta$. So $p_2 = \frac12$. Then
$$ \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{A}) = \Big\lvert p_0 - \tfrac12 \Big\rvert \le \lvert p_0 - p_1 \rvert + \lvert p_1 - p_2 \rvert = \mathrm{Adv}(\mathcal{B}_0) + \mathrm{Adv}(\mathcal{B}_1) . $$
Each $\mathcal{B}_j$ computes at most $k^2 + k$ products in $R_q$, each with $n^2$ products in $\mathbb{Z}_q$ by @eq:pqcs-negacyclic, and two roundings.
:::

The proof is the proof of @thm:latw-regev-secure with the leftover lemma replaced by a second use of the assumption. Lyubashevsky, Peikert and Regev gave it in this form for $k = 1$, as "two easy applications of the pseudorandomness of ring-LWE" [@lpr2013]. The rounding plays no part in the security. It is a public function of the ciphertext, so any adversary against the rounded scheme is one against the scheme without rounding.

FIPS 203 does not draw $A$, $s$, $e$, $y$, $e_1$ and $e_2$ directly. It expands $A$ from a public seed $\rho$ of 32 bytes with SHAKE128, and the small elements from secret seeds with SHAKE256. The theorem then needs these functions to behave like random functions. The designers state the bound with this assumption and one more term for the pseudorandom function [@kyberspec2021, Theorem 1].

::: pitfall pit:pqcs-k-pke-cca (K-PKE needs the transform)
K-PKE is malleable, like Regev's scheme (@pit:latw-regev-malleable). Adding $2^{d_v - 1}$ modulo $2^{d_v}$ to coefficient $i$ of $c_2$ moves $v'$ there by about $q/2$, and this flips bit $i$ of the message, except with a very small probability. Worse, a reply that tells whether a changed ciphertext still decrypts to the same message leaks the key bit by bit, as @prop:pqcs-reaction-attack shows for a toy scheme. FIPS 203 says that K-PKE "shall not be used as a stand-alone cryptographic scheme" [@fips203, Section 3.3]. It is approved only inside ML-KEM.
:::

## The mechanism

The **ML-KEM** of FIPS 203 is K-PKE with seeds, a fixed byte format, and the transform of @sec:pqcs-fo. Write $\mathbb{B}$ for the set of bytes. The hash functions are SHA3-256 for $H$, SHA3-512 for $G$ with its output split into two halves of 32 bytes, and the first 32 bytes of SHAKE256 on $x$ for $J(x)$ [@fips203, Section 4.1]. All products in $R_q$ are done in the transformed domain of @sec:pqcs-ntt, and $\mathrm{NTT}$ is the map of @prop:pqcs-kyber-split.

::: algorithm alg:pqcs-ml-kem (ML-KEM)
Key generation, with no input.

1. Draw $d, z \in \mathbb{B}^{32}$. Put $(\rho, \sigma) = G(d \,\|\, k)$, where $k$ is one byte.
2. For $0 \le i, j < k$, let $\hat a_{ij}$ be the output of SampleNTT$(\rho \,\|\, i \,\|\, j)$, the transform of a uniform element of $R_q$ made by SHAKE128 [@fips203, Algorithm 7].
3. Draw $s$ and $e$ from $B_{\eta_1}$ with the bits SHAKE256$(\sigma \,\|\, N)$ for $N = 0, 1, \dots, 2k - 1$. Compute $\hat t = \mathrm{NTT}(sA + e)$ in the transformed domain.
4. Put $ek = \mathrm{ByteEncode}_{12}(\hat t) \,\|\, \rho$ and $dk = \mathrm{ByteEncode}_{12}(\mathrm{NTT}(s)) \,\|\, ek \,\|\, H(ek) \,\|\, z$. Return $(ek, dk)$.

Encapsulation of $ek$.

5. Check that $ek$ has $384k + 32$ bytes and that its numbers are less than $q$.
6. Draw $m \in \mathbb{B}^{32}$. Put $(K, r) = G(m \,\|\, H(ek))$.
7. Encrypt $m$ under $ek$ by @def:pqcs-k-pke, with $A$ from $\rho$ as in step 2 and with $y$, $e_1$, $e_2$ drawn with the bits SHAKE256$(r \,\|\, N)$ for $N = 0, \dots, 2k$. Write the result as $c = \mathrm{ByteEncode}_{d_u}(c_1) \,\|\, \mathrm{ByteEncode}_{d_v}(c_2)$. Return $(K, c)$.

Decapsulation of $c$ with $dk$.

8. Check the lengths of $c$ and $dk$, and that the copy of $H(ek)$ in $dk$ is right.
9. Decrypt $c$ to $m'$. Put $(K', r') = G(m' \,\|\, H(ek))$ and $\bar K = J(z \,\|\, c)$.
10. Encrypt $m'$ again with the coins $r'$, which gives $c'$. If $c' \ne c$, return $\bar K$. Otherwise return $K'$.
:::

This follows Algorithms 13 to 21 of FIPS 203 in our notation [@fips203]. In step 2 the standard calls the entry $\hat A[j, i]$ of its matrix, since its matrix is our $A^{\mathsf T}$. The map $\mathrm{ByteEncode}_d$ writes each of the 256 coefficients of a polynomial with $d$ bits, the lowest bit first, so a polynomial takes $32d$ bytes. Steps 9 and 10 are the second encryption and the refusal without telling of @def:pqcs-fo. The one hash $G$ gives both the key and the coins, where @def:pqcs-fo uses two hashes $H$ and $G$. The standard asks that the result of the comparison in step 10 stays secret [@fips203, Section 6.3]. A program in Go for the algorithm is in `examples/C9/postquantum/mlkem.go`. For ML-KEM-768 and ML-KEM-1024 it gives the same keys, ciphertexts and shared keys from the same seeds as the package `crypto/mlkem` of the Go library.

::: example ex:pqcs-ml-kem-768-bytes (The bytes of ML-KEM-768)
For ML-KEM-768, $k = 3$, $d_u = 10$ and $d_v = 4$. A number modulo $q = 3329$ takes 12 bits.

- Encapsulation key: $\hat t$ has $3 \cdot 256 = 768$ numbers of 12 bits, so $768 \cdot 12/8 = 1152$ bytes. With the seed $\rho$ of 32 bytes the key has $1184$ bytes.
- Ciphertext: $c_1$ has $768$ numbers of $d_u = 10$ bits, so $960$ bytes. The part $c_2$ has $256$ numbers of $d_v = 4$ bits, so $128$ bytes. The ciphertext has $1088$ bytes.
- Decapsulation key: $\mathrm{NTT}(s)$ takes $1152$ bytes, and then come $ek$, $H(ek)$ and $z$, so $1152 + 1184 + 32 + 32 = 2400$ bytes.
- The shared key $K$ has $32$ bytes.

In general $\lvert ek \rvert = 384k + 32$, $\lvert c \rvert = 32(d_u k + d_v)$ and $\lvert dk \rvert = 768k + 96$. These are the values of Table 3 of FIPS 203 [@fips203]. Without rounding, the ciphertext would hold $1024$ numbers of 12 bits, so $1536$ bytes.
:::

::: check chk:pqcs-ml-kem
1. Count the bytes of a ciphertext of ML-KEM-512 from its parameters.
2. In @ex:pqcs-toy-kpke, which bit does $\mathrm{Compress}_1$ give to the values 24 and 25?
3. In the proof of @thm:pqcs-pke-secure, why can $\mathcal{B}_1$ make the challenge without the secret $y$?
:::
