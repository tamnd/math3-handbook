---
title: ML-DSA
---

FIPS 204 gives the signature scheme ML-DSA, built from the candidate CRYSTALS-Dilithium [@fips204]. In the words of the standard, ML-DSA "uses the Fiat-Shamir With Aborts construction". Aside from the rejection step, its signing is similar in structure to Schnorr signatures (@def:dsig-schnorr). This section is about that step and about the scheme around it. We show why a signer of this kind must sometimes throw its answer away, and we prove that the answers that it keeps tell nothing about the key. Then we give the scheme of the standard, prove that its signatures pass the check, and derive its number of tries and its sizes.

## An answer that leaks

In Schnorr's protocol the answer is $s = k + e x \bmod q$ with a uniform nonce $k \in \mathbb{Z}/q\mathbb{Z}$. For fixed $x$ and $e$, the map $k \mapsto k + e x$ is a bijection of $\mathbb{Z}/q\mathbb{Z}$. So $s$ is uniform, whatever the key is. The answer hides the key fully, and only a repeated nonce gives it away (@eq:dsig-extract).

ML-DSA works in the ring $R_q$ of @def:pqcs-ring with $n = 256$ and $q = 8380417$. Its key $s$ has small coefficients, and its challenge $c$ has coefficients in $\{-1, 0, 1\}$. The nonce $y$ is drawn with coefficients in a range far smaller than $q$, and the checker accepts only an answer with small coefficients (FIPS 204, Section 3). The answer is $z = y + c s$. Its coefficients are integers of moderate size, and the sum never wraps around modulo $q$. So the argument for Schnorr's protocol fails here. The nonce is uniform only on a box, and $z$ is uniform on that box moved by $c s$. The standard says that the answer "will be biased in a direction related to the private value". One coefficient already shows the effect.

::: example ex:pqcs-aborts-one (The rejection step in one dimension)
Let the nonce $y$ be uniform on $\{-8, \dots, 8\}$, a set of 17 integers. Let the challenge be $c = 1$, and compare the keys $s = 2$ and $s = -1$. Then $\lvert c s \rvert \le 2$, so we put $\beta = 2$.

Without a check, the answer $z = y + c s$ is uniform on $\{-6, \dots, 10\}$ for $s = 2$ and on $\{-9, \dots, 7\}$ for $s = -1$. The answers $8$, $9$ and $10$ occur only for $s = 2$, and the answers $-9$, $-8$ and $-7$ only for $s = -1$. Also, $y$ has the mean $0$, so $z$ has the mean $c s$. A listener who averages many answers with known challenges learns the key.

Now let the signer keep $z$ only when $\lvert z \rvert \le 8 - 2 = 6$. For either key, a kept answer $z$ comes from exactly one nonce, $y = z - c s$, and this nonce lies in $\{-8, \dots, 8\}$. So 13 of the 17 nonces pass, and each kept answer has the probability $\frac{1}{13}$. The kept answer is uniform on $\{-6, \dots, 6\}$ for both keys. A try passes with the probability $\frac{13}{17}$, and the mean number of tries is $\frac{17}{13} \approx 1.31$. @fig:pqcs-aborts shows the four laws.
:::

::: figure fig:pqcs-aborts {fig=c9-pqcs-aborts width=1.0}
The law of the answer $z = y + c s$ of @ex:pqcs-aborts-one, with $y$ uniform on $\{-8, \dots, 8\}$ and $c = 1$. Left: without a check, the laws for the keys $s = 2$ and $s = -1$ are shifted copies of each other; the light bars lie outside the band $\lvert z \rvert \le 6$. Right: the kept answers have the same uniform law on $\{-6, \dots, 6\}$ for both keys.
:::

## Rejection hides the key

The example is a case of a general fact. The proof follows the idea of @thm:rejection-correct, for a finite set in place of a density.

::: theorem thm:pqcs-aborts (Rejection hides the key)
Let $Y$ and $S$ be nonempty finite subsets of $\mathbb{Z}^m$, and let $V \subseteq \mathbb{Z}^m$ be a set of shifts such that $z - v \in Y$ for all $z \in S$ and $v \in V$. Fix $v \in V$. A try draws $y$ uniformly from $Y$, independent of all earlier tries, and puts $z = y + v$. It passes if $z \in S$. Repeat the tries up to the first pass, and let $Z$ be the answer of that try and $N$ the number of tries. Then:

1. Each try passes with the probability $p = \lvert S \rvert / \lvert Y \rvert$, and $N$ is geometric with the parameter $p$. So $\mathbb{E}[N] = \lvert Y \rvert / \lvert S \rvert$.
2. $Z$ is uniform on $S$.
3. $Z$ and $N$ are independent.

So the joint law of $(Z, N)$ is the same for every shift $v \in V$.
:::

::: proof
Take one try. For $z \in S$, the answer is $z$ exactly when $y = z - v$, and $z - v \in Y$ by the condition on $S$. So
$$ \Pr[\text{the try passes with the answer } z] = \Pr[y = z - v] = \frac{1}{\lvert Y \rvert} \quad \text{for each } z \in S . $$ {#eq:pqcs-abort-one-try}
Distinct $z$ give distinct nonces, so the events are disjoint. Their sum over $z \in S$ gives the probability $p = \lvert S \rvert / \lvert Y \rvert$ that the try passes.

The tries use independent nonces, so they are independent trials, each a success with the probability $p$. The number $N$ of the first success is geometric with the parameter $p$ (@def:geometric), with the mean $1/p$ (@prop:dl-geometric-mean-variance). This is part 1.

For $n \ge 1$ and $z \in S$, the event $\{N = n, Z = z\}$ says that tries $1$ to $n - 1$ fail and try $n$ passes with the answer $z$. By independence and @eq:pqcs-abort-one-try,
$$ \Pr[N = n, \ Z = z] = (1 - p)^{n-1} \cdot \frac{1}{\lvert Y \rvert} = (1 - p)^{n-1} p \cdot \frac{1}{\lvert S \rvert} . $$
Sum over $n$: $\Pr[Z = z] = 1/\lvert S \rvert$, which is part 2. The joint probability is the product of $\Pr[N = n]$ and $\Pr[Z = z]$, which is part 3. Neither $p$ nor the law of $Z$ contains $v$, which gives the last claim.
:::

In the terms of @def:rejection-sampler, the target is the uniform law on $S$, the proposal is the law of $y + v$, and $M = \lvert Y \rvert / \lvert S \rvert$. The ratio $f / (M g)$ is $1$ on $S$ and $0$ off $S$. So the test needs no extra coin: it only asks whether $z \in S$.

The usual choice of sets is a pair of boxes. Let $Y = \{-\gamma, \dots, \gamma\}^m$, let $V$ be the set of $v$ with $\lVert v \rVert_\infty \le \beta$, where $\beta < \gamma$, and let $S = \{-(\gamma - \beta), \dots, \gamma - \beta\}^m$. If $\lvert z_i \rvert \le \gamma - \beta$ and $\lvert v_i \rvert \le \beta$, then $\lvert z_i - v_i \rvert \le \gamma$, so the condition holds. A try passes with the probability
$$ p = \Big( \frac{2(\gamma - \beta) + 1}{2\gamma + 1} \Big)^m = (1 - x)^m , \qquad x = \frac{2\beta}{2\gamma + 1} . $$ {#eq:pqcs-abort-box}
The exponent $m$ makes this small unless $\gamma$ is large next to $m \beta$. By Bernoulli's inequality $(1 - x)^m \ge 1 - m x$. If $\gamma \ge 2 m \beta$, then $x < \beta / \gamma \le 1/(2m)$, so $p > \frac12$ and $\mathbb{E}[N] < 2$. The price is a larger answer: its coefficients reach $\gamma - \beta$, which is far more than the coefficients $\beta$ of $c s$.

FIPS 204 uses sets of this kind. It draws the coefficients of $y$ from $\{-\gamma_1 + 1, \dots, \gamma_1\}$, and it rejects when $\lVert z \rVert_\infty \ge \gamma_1 - \beta$ (Algorithm 7, line 23). Here $\beta = \tau \eta$ bounds the coefficients of $c s$; it is $78$, $196$ and $120$ for the three parameter sets. The set $S$ of answers with $\lVert z \rVert_\infty < \gamma_1 - \beta$ satisfies the condition of @thm:pqcs-aborts. The loop of the standard also checks other values in the same try (Algorithm 7, lines 23 and 28).

## Fiat-Shamir with aborts

Lyubashevsky made this idea into a method for signatures [@lyubashevsky2009]. Start from an identification scheme (@def:dsig-identification) whose prover may refuse to answer after it sees the challenge. A refusal ends the run, and a new run starts with a new commitment. The checker sees only the runs that end with an answer. **Fiat-Shamir with aborts** is the signature scheme that one gets from such a protocol by the method of Fiat and Shamir, with the challenge computed as a hash of the commitment and the message. With a key $s$, a public map $y \mapsto w$ for the commitment and a hash function $H$, signing a message $\mu$ goes as follows.

1. Draw a fresh nonce $y$ uniformly from $Y$, and compute the commitment $w$ from $y$.
2. Compute the challenge $c = H(w, \mu)$.
3. Compute $z = y + c s$. If $z \notin S$, throw away $y$, $w$, $c$ and $z$, and go back to step 1.
4. Output the signature, made of $z$ and of $c$ or $w$.

In the interactive protocol, the checker draws $c$ independently of $y$. Then @thm:pqcs-aborts applies for each fixed $c$, with $v = c s$. In the signature, $c = H(w, \mu)$ is computed from $y$. Model $H$ as a random oracle (@def:hmsg-random-oracle). If the point $(w, \mu)$ was not asked before, then $c$ is uniform and independent of $y$, and the theorem applies again for each value of $c$.

Three rules follow from the theorem and from Chapter 8.

- A rejected answer must never leave the signer. Kept and rejected answers together have the shifted law of @ex:pqcs-aborts-one, and that law shows the key.
- Each try needs a fresh nonce. Two answers $z = y + c s$ and $z' = y + c' s$ with one nonce give $z - z' = (c - c') s$. This is the fault of @eq:dsig-extract. FIPS 204 says that "the signer starts over from a new value of" $y$.
- The number of tries may be visible, for instance in the time that signing takes. Each try passes with the probability $\lvert S \rvert / \lvert Y \rvert$ whatever the challenge and the key are. So the law of $N$ shows nothing about $s$, and by part 3 of the theorem, $N$ shows nothing about the kept answer either.

Lyubashevsky later used normal laws in place of the uniform box [@lyubashevsky2012]. Then the ratio $f / (M g)$ takes values between $0$ and $1$ and not only these two, so the test needs the extra coin of @def:rejection-sampler. ML-DSA keeps the uniform box, for which the test is a comparison of integers.

## The scheme of FIPS 204

**ML-DSA** is the signature scheme of FIPS 204. It is Fiat-Shamir with aborts over the ring $R_q$ with $n = 256$ and the prime $q = 8380417 = 2^{23} - 2^{13} + 1$, with module-LWE for the key [@fips204, Section 3.2]. Since 512 divides $q - 1$, products in $R_q$ use the full transform of @sec:pqcs-ntt.

We write vectors as rows, as in @sec:pqcs-ml-kem. A seed $\rho$ gives the public matrix $A \in R_q^{\ell \times k}$. The private key holds $s_1 \in R^{\ell}$ and $s_2 \in R^k$ with coefficients in $\{-\eta, \dots, \eta\}$, and $t = s_1 A + s_2$. So $(A, t)$ is an instance of @def:pqcs-module-lwe with small secret and small errors. FIPS 204 writes $t = A s_1 + s_2$ with columns, so its matrix is our $A^{\mathsf T}$.

Two ideas make the scheme shorter than the plain method of the last section. First, the public key does not hold all of $t$. Each coefficient is split as $t = t_1 2^d + t_0$ with $d = 13$ and $\lvert t_0 \rvert \le 2^{12}$, and the public key holds only $t_1$. Second, the signature does not hold the commitment $w = y A$. The hash sees only the high part $w_1$ of $w$, and the checker computes $w_1$ again from $z$, $c$, $t_1$ and a short hint.

The maps for these steps act on each coefficient of each polynomial. For $x \in \mathbb{Z}_q$ we write $\lvert x \rvert$ for the absolute value of its representative in $\{-(q-1)/2, \dots, (q-1)/2\}$, and $\lVert v \rVert_\infty$ for the largest $\lvert x \rvert$ over the coefficients $x$ of $v$. For $r \in \mathbb{Z}_q$ let $r^+$ be its representative in $\{0, \dots, q - 1\}$.

- Power2Round$(r) = (r_1, r_0)$, where $r_0 \equiv r^+ \pmod{2^d}$ with $-2^{d-1} < r_0 \le 2^{d-1}$, and $r_1 = (r^+ - r_0)/2^d$ [@fips204, Algorithm 35].
- Let $\alpha = 2 \gamma_2$, which divides $q - 1$, and put $m = (q - 1)/\alpha$. Let $r_0 \equiv r^+ \pmod \alpha$ with $-\gamma_2 < r_0 \le \gamma_2$. Decompose$(r)$ is $(0, r_0 - 1)$ if $r^+ - r_0 = q - 1$, and $((r^+ - r_0)/\alpha, r_0)$ otherwise [@fips204, Algorithm 36]. HighBits and LowBits are its first and its second part.
- MakeHint$(z, r)$ is $1$ if $\mathrm{HighBits}(r + z) \ne \mathrm{HighBits}(r)$, and $0$ otherwise. With $(r_1, r_0) = \mathrm{Decompose}(r)$, UseHint$(h, r)$ is $(r_1 + 1) \bmod m$ if $h = 1$ and $r_0 > 0$, $(r_1 - 1) \bmod m$ if $h = 1$ and $r_0 \le 0$, and $r_1$ if $h = 0$ [@fips204, Algorithms 39 and 40].

Here $m = 44$ for ML-DSA-44 and $m = 16$ for the two other sets. In all cases $r \equiv r_1 \alpha + r_0 \pmod q$ with $0 \le r_1 < m$ and $\lvert r_0 \rvert \le \gamma_2$. The exception in Decompose is for $r^+$ near $q - 1$. There the plain rule would give $r_1 = m$, and since $m \alpha = q - 1 \equiv -1$, these $r$ get $r_1 = 0$ and a low part smaller by 1.

::: proposition prop:pqcs-rounding (High bits under small changes)
Let $r, s, z \in \mathbb{Z}_q$, and let $0 \le \beta < \gamma_2$.

1. If $\lvert s \rvert \le \beta$ and $\lvert \mathrm{LowBits}(r) \rvert < \gamma_2 - \beta$, then $\mathrm{HighBits}(r + s) = \mathrm{HighBits}(r)$.
2. If $\lvert z \rvert \le \gamma_2$, then $\mathrm{UseHint}(\mathrm{MakeHint}(z, r), r) = \mathrm{HighBits}(r + z)$.
:::

::: proof
Let $O_0 = \{-\gamma_2, \dots, \gamma_2\}$, and let $O_j = \{-\gamma_2 + 1, \dots, \gamma_2\}$ for $1 \le j < m$. We first show the following fact.

(\*) For $0 \le j < m$ and an integer $e$: if $r \equiv j \alpha + e \pmod q$ and $e \in O_j$, then $\mathrm{Decompose}(r) = (j, e)$. Also, $\mathrm{LowBits}(r) \in O_{\mathrm{HighBits}(r)}$ for every $r$.

If $j \ge 1$ or $e \ge 0$, then $0 \le j \alpha + e \le (m - 1)\alpha + \gamma_2 = q - 1 - \gamma_2$. So $r^+ = j \alpha + e$, and $r_0 = e$ since $-\gamma_2 < e \le \gamma_2$. Then $r^+ - r_0 = j \alpha < q - 1$, and Decompose gives $(j, e)$. If $j = 0$ and $e < 0$, then $r^+ = q + e = m \alpha + 1 + e$ with $-\gamma_2 < 1 + e \le 0$. So $r_0 = 1 + e$ and $r^+ - r_0 = m \alpha = q - 1$, and Decompose gives $(0, e)$. For the last claim, the second part of Decompose$(r)$ lies in $\{-\gamma_2 + 1, \dots, \gamma_2\}$ outside the exception. In the exception it is $r^+ - q$ with $q - 1 - \gamma_2 < r^+ \le q - 1$, so it lies in $\{-\gamma_2, \dots, -1\}$, and the first part is $0$.

Part 1. Let $(j, e) = \mathrm{Decompose}(r)$. Then $r + s \equiv j \alpha + (e + s)$ and $\lvert e + s \rvert < \gamma_2$, so $e + s \in O_j$. By (\*), $\mathrm{HighBits}(r + s) = j$.

Part 2. Let $(j, e) = \mathrm{Decompose}(r)$, so $e \in O_j$, and take the representative of $z$ with $\lvert z \rvert \le \gamma_2$. Then $r + z \equiv j \alpha + (e + z)$. If $e + z \in O_j$, then $\mathrm{HighBits}(r + z) = j$ by (\*). So the hint is $0$, and UseHint gives $j$. Now let $e + z \notin O_j$.

If $e > 0$, then $1 - \gamma_2 \le e + z \le 2 \gamma_2$, so $e + z > \gamma_2$. Put $e' = e + z - \alpha$, so that $-\gamma_2 < e' \le 0$ and $r + z \equiv (j + 1)\alpha + e'$. If $j + 1 < m$, then $e' \in O_{j+1}$, and $\mathrm{HighBits}(r + z) = j + 1$ by (\*). If $j + 1 = m$, then $(j + 1)\alpha = q - 1 \equiv -1$, so $r + z \equiv e' - 1$ with $e' - 1 \in O_0$, and $\mathrm{HighBits}(r + z) = 0$. In both cases $\mathrm{HighBits}(r + z) = (j + 1) \bmod m$.

If $e \le 0$, then $-2 \gamma_2 \le e + z \le \gamma_2$. For $j \ge 1$ this gives $e + z \le -\gamma_2$. Then $r + z \equiv (j - 1)\alpha + (e + z + \alpha)$ with $0 \le e + z + \alpha \le \gamma_2$, so $\mathrm{HighBits}(r + z) = j - 1$ by (\*). For $j = 0$ it gives $e + z < -\gamma_2$. Since $(m - 1)\alpha = q - 1 - \alpha \equiv -\alpha - 1$, we get $r + z \equiv (m - 1)\alpha + (e + z + \alpha + 1)$ with $1 \le e + z + \alpha + 1 \le \gamma_2$. So $\mathrm{HighBits}(r + z) = m - 1$. In both cases $\mathrm{HighBits}(r + z) = (j - 1) \bmod m$.

Since $m \ge 2$, in these two cases $\mathrm{HighBits}(r + z) \ne j$. So the hint is $1$, and UseHint gives $(j + 1) \bmod m$ for $e > 0$ and $(j - 1) \bmod m$ for $e \le 0$. This is $\mathrm{HighBits}(r + z)$.
:::

Part 1 is Lemma 2 and part 2 is a part of Lemma 1 of the specification of Dilithium [@dilithiumspec2021, Section 2.4]. Now the scheme. Its parameters are in the table after it. Here $H$ is SHAKE256 with the stated number of bytes [@fips204, Section 3.7], and $\beta = \tau \eta$.

::: algorithm alg:pqcs-ml-dsa (ML-DSA)
Key generation, with no input.

1. Draw $\xi \in \mathbb{B}^{32}$. Let $\rho$, $\rho'$ and $K$ be the 32, 64 and 32 bytes of $H(\xi \,\|\, k \,\|\, \ell)$, where $k$ and $\ell$ are one byte each.
2. For $0 \le i < \ell$ and $0 \le j < k$, let $a_{ij} \in R_q$ be the uniform polynomial made by SHAKE128 from $\rho \,\|\, i \,\|\, j$. Draw $s_1$ and $s_2$ with coefficients in $\{-\eta, \dots, \eta\}$ with the bits of SHAKE256 on $\rho'$ and a counter.
3. Compute $t = s_1 A + s_2$ and $(t_1, t_0) = \mathrm{Power2Round}(t)$.
4. Put $pk = (\rho, t_1)$ and $tr = H(pk)$ with 64 bytes. Return $pk$ and $sk = (\rho, K, tr, s_1, s_2, t_0)$.

Signing of a message $M$ with $sk$.

5. Put $\mu = H(tr \,\|\, M)$ and $\rho'' = H(K \,\|\, rnd \,\|\, \mu)$, both with 64 bytes, where $rnd$ is 32 fresh random bytes, or 32 zero bytes for signing without randomness.
6. Draw $y \in R^{\ell}$ with coefficients in $\{-\gamma_1 + 1, \dots, \gamma_1\}$ with the bits of SHAKE256 on $\rho''$ and a counter that grows in each try. Compute $w = y A$ and $w_1 = \mathrm{HighBits}(w)$.
7. Put $\tilde c = H(\mu \,\|\, w_1)$ with $\lambda/4$ bytes. Let $c \in R$ be the polynomial made from $\tilde c$ with exactly $\tau$ coefficients in $\{-1, 1\}$ and all others $0$.
8. Compute $z = y + c s_1$ and $r_0 = \mathrm{LowBits}(w - c s_2)$. If $\lVert z \rVert_\infty \ge \gamma_1 - \beta$ or $\lVert r_0 \rVert_\infty \ge \gamma_2 - \beta$, go back to step 6.
9. Compute $h = \mathrm{MakeHint}(-c t_0, w - c s_2 + c t_0)$. If $\lVert c t_0 \rVert_\infty \ge \gamma_2$ or $h$ has more than $\omega$ ones, go back to step 6.
10. Return $\sigma = (\tilde c, z, h)$.

Verification of $\sigma = (\tilde c, z, h)$ on $M$ with $pk$.

11. If $\lVert z \rVert_\infty \ge \gamma_1 - \beta$ or $h$ has more than $\omega$ ones, reject. Put $\mu = H(H(pk) \,\|\, M)$, and make $c$ from $\tilde c$ as in step 7.
12. Compute $w_1' = \mathrm{UseHint}(h, z A - c t_1 2^d)$.
13. Accept if $\tilde c = H(\mu \,\|\, w_1')$, and reject otherwise.
:::

This follows Algorithms 6, 7 and 8 of FIPS 204 in our notation [@fips204]. In step 2 the standard calls the entry $\hat A[j, i]$ of its matrix and makes it in the transformed domain. The maps of steps 2, 6 and 7 are its ExpandA, ExpandS, ExpandMask and SampleInBall, and the encodings of $pk$, $sk$ and $\sigma$ are those of its Section 7.2. Before it signs or checks, the standard puts a byte $0$, the length of a context string and that string in front of $M$ [@fips204, Algorithms 2 and 3].

| Set | $(k, \ell)$ | $\eta$ | $\tau$ | $\beta$ | $\gamma_1$ | $\gamma_2$ | $\omega$ | $\lambda$ |
|---|---|---|---|---|---|---|---|---|
| ML-DSA-44 | $(4, 4)$ | 2 | 39 | 78 | $2^{17}$ | $(q-1)/88$ | 80 | 128 |
| ML-DSA-65 | $(6, 5)$ | 4 | 49 | 196 | $2^{19}$ | $(q-1)/32$ | 55 | 192 |
| ML-DSA-87 | $(8, 7)$ | 2 | 60 | 120 | $2^{19}$ | $(q-1)/32$ | 75 | 256 |

These are the values of Table 1 of FIPS 204, with $d = 13$ for all three [@fips204]. The standard places the sets in the Categories 2, 3 and 5 of @sec:pqcs-opening [@fips204, Section 4].

::: proposition prop:pqcs-ml-dsa-correct (Honest signatures pass)
A signature that step 10 of @alg:pqcs-ml-dsa returns on $M$ passes steps 11 to 13 with $pk$ and $M$.
:::

::: proof
Step 11 passes, since step 8 and step 9 tested the same bounds, and the verifier makes the same $\mu$ and $c$, since $tr = H(pk)$. For step 12, put $u = w - c s_2$. With $z = y + c s_1$, $w = y A$ and $t = s_1 A + s_2 = t_1 2^d + t_0$,
$$ z A - c t_1 2^d = y A + c s_1 A - c (t - t_0) = w - c s_2 + c t_0 = u + c t_0 . $$
Step 9 gives $\lVert c t_0 \rVert_\infty < \gamma_2$. By part 2 of @prop:pqcs-rounding with $r = u + c t_0$ and the change $-c t_0$, each coefficient of $w_1'$ is the high part of the coefficient of $u$, so $w_1' = \mathrm{HighBits}(u)$. The challenge $c$ has $\tau$ coefficients $\pm 1$, and $X^n \equiv -1$ in $R$. So each coefficient of $c s_2$ is a sum of $\tau$ coefficients of $s_2$, each with a sign, and $\lVert c s_2 \rVert_\infty \le \tau \eta = \beta$. Step 8 gives $\lVert \mathrm{LowBits}(u) \rVert_\infty < \gamma_2 - \beta$. By part 1 with $r = u$ and $s = c s_2$, $\mathrm{HighBits}(w) = \mathrm{HighBits}(u + c s_2) = \mathrm{HighBits}(u)$. So $w_1' = w_1$, and step 13 accepts.
:::

The check on $z$ in step 8 is the rejection of @thm:pqcs-aborts. For a fixed $c$, take $Y = \{-\gamma_1 + 1, \dots, \gamma_1\}^{n\ell}$, let $V$ be the vectors with $\lVert v \rVert_\infty \le \beta$, and let $S$ be those with $\lVert z \rVert_\infty \le \gamma_1 - \beta - 1$. For $z \in S$ and $v \in V$ the coefficients of $z - v$ lie in $\{-\gamma_1 + 1, \dots, \gamma_1 - 1\}$, so the condition of the theorem holds with $v = c s_1$. The other checks look at $w - c s_2$ and $c t_0$. Since $w - c s_2 = z A - c t$, they depend only on $z$, $c$, $t$ and $t_0$. The security of Dilithium does not rest on $t_0$ being secret [@dilithiumspec2021, Appendix B], so these checks add no new dependence on $s_1$ and $s_2$. The standard bases the security of ML-DSA on module-LWE and on SelfTargetMSIS, a variant of SIS (@def:latw-sis) over modules [@fips204, Section 3.2]. We do not prove it here.

## The expected number of tries

A try of step 8 passes the check on $z$ with the probability $\lvert S \rvert / \lvert Y \rvert$ of @thm:pqcs-aborts. Each of the $n \ell$ coefficients has $2(\gamma_1 - \beta) - 1$ good values out of $2 \gamma_1$, so
$$ p_z = \Big( \frac{2(\gamma_1 - \beta) - 1}{2 \gamma_1} \Big)^{n \ell} . $$
This value is exact and the same for all keys. For the check on $r_0$, the specification of Dilithium assumes that the coefficients of $\mathrm{LowBits}(w - c s_2)$ are uniform modulo $2\gamma_2$ [@dilithiumspec2021, Section 3.4]. Each of the $n k$ coefficients then has $2(\gamma_2 - \beta) - 1$ good values out of $2 \gamma_2$, so
$$ p_r = \Big( \frac{2(\gamma_2 - \beta) - 1}{2 \gamma_2} \Big)^{n k} . $$
This is a model, not a theorem. By the same specification, the parameters make the check of step 9 fail in 1 to 2 percent of the cases, again by a heuristic, and we leave it out. Under this model a try passes with the probability $p_z p_r$, and the number of tries is geometric with the mean $1/(p_z p_r)$. With $1 - x \approx e^{-x}$ and $(2\beta + 1)/(2\gamma_i) \approx \beta / \gamma_i$, the specification gets
$$ \frac{1}{p_z p_r} \approx e^{n \beta (\ell / \gamma_1 + k / \gamma_2)} , $$ {#eq:pqcs-tries}
its eq. (5).

::: example ex:pqcs-tries-44 (The tries of ML-DSA-44)
Here $n = 256$, $k = \ell = 4$, $\beta = 39 \cdot 2 = 78$, $\gamma_1 = 2^{17} = 131072$ and $\gamma_2 = 95232$. Then
$$ p_z = \Big( \frac{261987}{262144} \Big)^{1024} \approx 0.5415 , \qquad p_r = \Big( \frac{190307}{190464} \Big)^{1024} \approx 0.4298 . $$
So $1/(p_z p_r) \approx 4.297$. The exponent in @eq:pqcs-tries is $256 \cdot 78 \cdot (4/131072 + 4/95232) \approx 1.4481$, and $e^{1.4481} \approx 4.255$.
:::

For all three sets:

| Set | $p_z$ | $p_r$ | $1/(p_z p_r)$ | by @eq:pqcs-tries | FIPS 204 |
|---|---|---|---|---|---|
| ML-DSA-44 | 0.5415 | 0.4298 | 4.297 | 4.255 | 4.25 |
| ML-DSA-65 | 0.6189 | 0.3157 | 5.118 | 5.094 | 5.1 |
| ML-DSA-87 | 0.6624 | 0.3896 | 3.875 | 3.852 | 3.85 |

The last column is the line "repetitions" of Table 1 of FIPS 204, which the standard takes from eq. (5) of the specification of Dilithium [@fips204]. It is @eq:pqcs-tries, rounded. The products $1/(p_z p_r)$ are higher by about 0.5 to 1 percent, since $1 - x < e^{-x}$ and $(2\beta + 1)/(2\gamma_i) > \beta / \gamma_i$. An implementation may stop the loop after a fixed number of tries, at least 814 [@fips204, Appendix C]. The standard takes the mean 5.1, so that more than 814 tries occur with a probability of at most $(4.1/5.1)^{814} < 2^{-256}$. With the mean $5.118$ of the table the same bound is about $2^{-255.3}$.

A program in Go for the algorithm is in `examples/C9/postquantum/mldsa.go`. It keeps the steps of @alg:pqcs-ml-dsa but not the byte formats, and with $n = 64$, $k = \ell = 2$, $\eta = 2$, $\tau = 16$, $d = 8$, $\omega = 20$, $\gamma_1 = 2^{13}$ and $\gamma_2 = 2^{12}$ it protects nothing. Then $1/(p_z p_r) \approx 4.611$. Under one key it made 10000 signatures with 45929 tries in all, so 4.593 tries in the mean, 0.4 percent below the model. Every signature passed the check.

## Sizes and parameters

The sizes in bytes follow from the encodings of FIPS 204, where $\mathrm{bitlen}(x)$ is the number of bits of $x$ [@fips204, Algorithms 1 to 3 and Section 7.2]:
$$ \lvert pk \rvert = 32 + 32 k (23 - d), \qquad \lvert \sigma \rvert = \frac{\lambda}{4} + 32 \ell \, (1 + \mathrm{bitlen}(\gamma_1 - 1)) + \omega + k , $$
$$ \lvert sk \rvert = 32 + 32 + 64 + 32 \big( (k + \ell) \, \mathrm{bitlen}(2 \eta) + d k \big) . $$
In $pk$, the seed $\rho$ has 32 bytes, and each of the $256 k$ coefficients of $t_1$ has $23 - d = 10$ bits. In $\sigma$, each coefficient of $z$ has $1 + \mathrm{bitlen}(\gamma_1 - 1)$ bits. The hint takes $\omega + k$ bytes: the places of its at most $\omega$ ones, and for each of the $k$ polynomials the number of ones so far.

::: example ex:pqcs-ml-dsa-44-bytes (The bytes of ML-DSA-44)
For ML-DSA-44, $k = \ell = 4$, $\eta = 2$, $\gamma_1 = 2^{17}$, $\omega = 80$ and $\lambda = 128$.

- Public key: $32 + 32 \cdot 4 \cdot 10 = 1312$ bytes. With all of $t$, at 23 bits a coefficient, it would have $32 + 32 \cdot 4 \cdot 23 = 2976$ bytes.
- Signature: $\tilde c$ has $128/4 = 32$ bytes. A coefficient of $z$ takes $1 + 17 = 18$ bits, so $z$ takes $32 \cdot 4 \cdot 18 = 2304$ bytes. The hint takes $80 + 4 = 84$ bytes. In all, $2420$ bytes.
- Private key: $\mathrm{bitlen}(4) = 3$, so $128 + 32 \, (8 \cdot 3 + 13 \cdot 4) = 2560$ bytes.
:::

The same formulas give $1952$, $3309$ and $4032$ bytes for ML-DSA-65 and $2592$, $4627$ and $4896$ bytes for ML-DSA-87. These are the values of Table 2 of FIPS 204 [@fips204], and @fig:pqcs-sizes of @sec:pqcs-next compares them with the other schemes.

The parameters pull in different directions. The answer $z$ must hide $c s_1$, and by @eq:pqcs-abort-box the share of good tries $p_z$ is about $e^{-n \ell \beta / \gamma_1}$. So $\gamma_1$ must not be small next to $n \ell \beta$. A large $\gamma_1$ makes $z$ longer, and it makes forgeries easier, since a forger has to find a short vector, and a larger bound is easier to meet. The specification of Dilithium gives the trade-off [@dilithiumspec2021, Section 6.5]. If $k$ and $\ell$ both grow by 1, the public key grows by about 300 bytes, the signature by about 700 bytes, and the security by about 30 bits. If one halves both $\gamma_1$ and $\gamma_2$, the exponent in @eq:pqcs-tries doubles, so the mean number of tries is squared. So the standard raises $(k, \ell)$ from set to set. It raises $\gamma_1$ and $\gamma_2$ only once, from ML-DSA-44 to ML-DSA-65.

::: check chk:pqcs-ml-dsa
1. In @ex:pqcs-aborts-one, replace the nonce set by $\{-20, \dots, 20\}$ and take $\beta = 5$. Which answers does the signer keep? With what probability does a try pass?
2. In the same example without a check, the signer publishes 1000 answers for the key $s = 2$ and the challenge $c = 1$. What is the expected value of their mean?
3. Why does the condition $z - v \in Y$ for all $z \in S$ and $v \in V$ fail for $S = \{-7, \dots, 7\}$ in @ex:pqcs-aborts-one?
4. How many bytes has a public key of ML-DSA-65? How many of them would it have with all of $t$, at 23 bits a coefficient?
:::
