---
title: Regev's encryption scheme
---

A public key that looks random, and a ciphertext that looks random too: decision LWE gives the first, and a counting lemma gives the second. Regev put the two together in 2005 [@regev2009]. The result encrypts one bit at a time, and its security rests only on LWE. This section defines the scheme, proves that it decrypts correctly, and proves that it hides the bit.

## The scheme

The parameters are a dimension $n$, an odd modulus $q$, a number $m$ of samples in the public key, and the error law $\chi$. The bit $1$ is encoded as $\frac{q-1}{2}$, the integer nearest to $\frac q2$ from below.

::: definition def:latw-regev (Regev's encryption scheme)
**Regev's encryption scheme** consists of three algorithms.

1. Key generation: draw $s \in \mathbb{Z}_q^n$ and $A \in \mathbb{Z}_q^{n \times m}$ uniformly and $e \in \mathbb{Z}^m$ from $\chi^m$, and put $b = sA + e \bmod q$. The public key is $(A, b)$ and the secret key is $s$.
2. Encryption of a bit $\mu \in \{0, 1\}$: draw $x \in \{0, 1\}^m$ uniformly and output the ciphertext $(u, v)$ with $u = A x^{T} \bmod q$, a column of $n$ entries, and $v = \langle b, x \rangle + \mu \frac{q-1}{2} \bmod q$.
3. Decryption of $(u, v)$: compute $c = v - \langle s, u \rangle \bmod q$, taken in the range $-\frac{q-1}{2} \le c \le \frac{q-1}{2}$. Output $0$ if $\lvert c \rvert < \frac q4$, and $1$ otherwise.
:::

The ciphertext is a random subset sum of the samples in the public key. The vector $u$ is the sum of the columns $a_j$ with $x_j = 1$, and $v$ is the sum of the matching $b_j$, plus the message. The decryption works because
$$ c \equiv \langle b, x \rangle + \mu \tfrac{q-1}{2} - \langle s, A x^{T} \rangle = \langle e, x \rangle + \mu \tfrac{q-1}{2} \pmod q . $$ {#eq:latw-regev-dec}
The term $E = \langle e, x \rangle$, a sum of at most $m$ small errors, is the noise. If it is small, $c$ is near $0$ for $\mu = 0$ and near $\pm\frac q2$ for $\mu = 1$.

::: proposition prop:latw-regev-correct (Correct decryption)
If $\lvert E \rvert < \frac q4 - \frac12$, the decryption returns $\mu$. In particular, if every error lies in $\{-1, 0, 1\}$ and $m < \frac q4 - \frac12$, the scheme always decrypts correctly.
:::

The proof is @exr:latw-regev-correct. The bound is nearly sharp. With $q = 521$ and $E = -130$, the encryption of $1$ gives $c = 260 - 130 = 130$, and $4 \cdot 130 = 520 < 521$, so the decryption returns $0$. Since $\frac{521}{4} - \frac12 = 129.75$, the noise $\lvert E \rvert = 129$ is always safe.

::: example ex:latw-regev-small (One bit with n = 2)
Take $n = 2$, $q = 29$, $m = 4$ and $s = (5, 11)$. Let the columns of $A$ be $(3, 14)$, $(20, 7)$, $(9, 25)$, $(16, 2)$ and the errors $e = (1, -1, 0, 1)$. Then $sA = (24, 3, 1, 15)$ and $b = (25, 2, 1, 16)$.

To encrypt $\mu = 1$ with $x = (1, 0, 1, 1)$: $u = (3 + 9 + 16, 14 + 25 + 2) = (28, 12)$ modulo $29$, and $v = 25 + 1 + 16 + 14 = 56 \equiv 27$. To decrypt, $\langle s, u \rangle = 140 + 132 = 272 \equiv 11$, so $c = 27 - 11 = 16$, which is $-13$ in the range from $-14$ to $14$. Since $\lvert -13 \rvert \ge \frac{29}{4}$, the output is $1$. The noise is $E = 1 + 0 + 1 = 2$, below $\frac{29}{4} - \frac12 = 6.75$. With $\mu = 0$ the same $x$ gives $v = 13$ and $c = 2$.
:::

::: algorithm alg:latw-regev (Encrypt and decrypt one bit)
1. input: the public key $(A, b)$, a bit $\mu$, and for decryption the secret $s$
2. draw $x \in \{0, 1\}^m$ uniformly
3. $u := \sum_{j : x_j = 1} a_j \bmod q$ and $v := \sum_{j : x_j = 1} b_j + \mu \frac{q-1}{2} \bmod q$
4. to decrypt $(u, v)$: $c := v - \langle s, u \rangle \bmod q$, moved into $[-\frac{q-1}{2}, \frac{q-1}{2}]$
5. return $0$ if $4 \lvert c \rvert < q$, and $1$ otherwise
:::

```go file=examples/C9/lattices/regev.go region=regev
// RegevGen draws a secret s, a matrix A and errors e in {-1, 0, 1}, and
// returns the public key (A, b = sA + e) and the secret s.
func RegevGen(rng *rand.Rand, n, m int, q int64) (RegevKey, []int64) {
    s := make([]int64, n)
    for i := range s {
        s[i] = rng.Int64N(q)
    }
    a := make([][]int64, n)
    for i := range a {
        a[i] = make([]int64, m)
        for j := range a[i] {
            a[i][j] = rng.Int64N(q)
        }
    }
    b := make([]int64, m)
    for j := range b {
        sum := rng.Int64N(3) - 1 // the error e_j
        for i := range s {
            sum += s[i] * a[i][j]
        }
        b[j] = mod(sum, q)
    }
    return RegevKey{Q: q, A: a, B: b}, s
}

// RegevEnc encrypts the bit mu. It draws x in {0, 1}^m and returns
// u = Ax and v = <b, x> + mu (q-1)/2, modulo q.
func RegevEnc(rng *rand.Rand, pk RegevKey, mu int64) ([]int64, int64) {
    u := make([]int64, len(pk.A))
    v := mu * (pk.Q - 1) / 2
    for j := range pk.B {
        if rng.IntN(2) == 0 {
            continue
        }
        for i := range u {
            u[i] += pk.A[i][j]
        }
        v += pk.B[j]
    }
    for i := range u {
        u[i] = mod(u[i], pk.Q)
    }
    return u, mod(v, pk.Q)
}

// RegevValue returns c = v - <s, u> modulo q, in the range from -(q-1)/2
// to (q-1)/2.
func RegevValue(s []int64, q int64, u []int64, v int64) int64 {
    c := v
    for i := range s {
        c -= s[i] * u[i]
    }
    c = mod(c, q)
    if c > q/2 {
        c -= q
    }
    return c
}

// RegevDec returns 0 when |c| < q/4 and 1 otherwise.
func RegevDec(s []int64, q int64, u []int64, v int64) int64 {
    c := RegevValue(s, q, u, v)
    if 4*max(c, -c) < q {
        return 0
    }
    return 1
}
```

The Go test runs the scheme with $n = 4$, $m = 80$, $q = 521$ and errors uniform on $\{-1, 0, 1\}$, for 10000 fresh keys and random bits. Since $80 < 129.75$, @prop:latw-regev-correct promises that every decryption is right, and all 10000 were. The noise $E$ has mean $0$ and variance $80 \cdot \frac13$, so its standard deviation is $5.16$. The largest $\lvert E \rvert$ in the 10000 runs was $25$, an unusually large draw at $4.8$ standard deviations; other seeds gave $18$ to $23$. @fig:latw-regev shows the values of $c$.

::: figure fig:latw-regev {fig=c9-latw-regev width=0.86}
The value $c$ of @eq:latw-regev-dec in 10000 runs of the scheme with $n = 4$, $m = 80$ and $q = 521$. The runs with $\mu = 0$ (ink) gather near $0$, and the runs with $\mu = 1$ (accent) gather near $\pm 260$. The dashed lines at $\pm\frac{q}{4} = \pm 130.25$ separate the two answers, and no run comes near them.
:::

## The leftover hash lemma

Why does the ciphertext hide $\mu$? Suppose for a moment that $b$ is uniform, not an LWE vector. Then the $(n + 1) \times m$ matrix $A'$ with the rows of $A$ and the row $b$ is uniform, and $(u, v - \mu\frac{q-1}{2}) = A' x^{T}$ is a random subset sum of its columns. A counting lemma says that such a sum is close to uniform when $2^m$ is much larger than $q^{n+1}$.

A family $\mathcal{H}$ of functions from a finite set $X$ to a finite set $Y$ is universal if $\Pr_h[h(x) = h(x')] \le 1/\lvert Y \rvert$ for all $x \ne x'$ in $X$, where $h$ is uniform in $\mathcal{H}$.

::: lemma lem:latw-leftover-hash (The leftover hash lemma)
Let $\mathcal{H}$ be a universal family of functions from $X$ to $Y$. Let $h$ be uniform in $\mathcal{H}$, let $x$ be uniform in $X$, and let $y$ be uniform in $Y$, all independent. Then
$$ \Delta\bigl( (h, h(x)), (h, y) \bigr) \le \frac12 \sqrt{\frac{\lvert Y \rvert}{\lvert X \rvert}} . $$
:::

::: proof
Let $P$ be the law of $(h, h(x))$ on $\mathcal{H} \times Y$, and let $U$ be the uniform law there, with $U(h, y) = 1/K$ for $K = \lvert \mathcal{H} \rvert \lvert Y \rvert$. The collision probability $\sum P(h, y)^2$ is the probability that two independent copies $(h, h(x))$ and $(h', h'(x'))$ agree. They agree when $h = h'$, which has probability $1/\lvert \mathcal{H} \rvert$, and $h(x) = h(x')$. The second event has probability at most $\Pr[x = x'] + \Pr[h(x) = h(x') \mid x \ne x'] \le \frac{1}{\lvert X \rvert} + \frac{1}{\lvert Y \rvert}$. So
$$ \sum (P - U)^2 = \sum P^2 - \frac2K \sum P + \frac1K = \sum P^2 - \frac1K \le \frac{1}{\lvert \mathcal{H} \rvert} \Bigl( \frac{1}{\lvert X \rvert} + \frac{1}{\lvert Y \rvert} \Bigr) - \frac{1}{\lvert \mathcal{H} \rvert \lvert Y \rvert} = \frac{1}{\lvert \mathcal{H} \rvert \lvert X \rvert} . $$
The sum $\sum \lvert P - U \rvert$ has $K$ terms, so by the Cauchy-Schwarz inequality it is at most $\sqrt{K} \sqrt{\sum (P - U)^2} \le \sqrt{\lvert Y \rvert / \lvert X \rvert}$. Half of it is $\Delta$.
:::

The **leftover hash lemma** applies to the maps $h_{A'}(x) = A' x^{T} \bmod q$ from $X = \{0, 1\}^m$ to $Y = \mathbb{Z}_q^{n+1}$, for a uniform $A'$. The family is universal for every $q$. For $x \ne x'$, the difference $z = x - x'$ has an entry $z_j = \pm 1$, and $A' z^{T}$ is the column $\pm a'_j$ plus a sum that does not depend on $a'_j$. So $A' z^{T}$ is uniform, and it is $0$ with probability $q^{-(n+1)}$. The lemma gives
$$ \Delta\bigl( (A', A' x^{T}), (A', y) \bigr) \le \delta, \qquad \delta = \frac12 \sqrt{\frac{q^{n+1}}{2^m}} . $$ {#eq:latw-leftover}
For $n = 4$, $q = 521$ and $m = 80$ this is $\delta = \frac12 \sqrt{521^5 / 2^{80}} = 2.82 \cdot 10^{-6}$. For $n = 4$, $q = 97$ and $m = 20$ the scheme still decrypts correctly, since $20 < \frac{97}{4} - \frac12 = 23.75$, but the bound is $45.3$ and says nothing. The lemma asks for $m > (n + 1) \log_2 q$, and much larger for a small $\delta$.

## Security

The adversary sees the public key and a ciphertext, and tries to tell an encryption of $0$ from an encryption of $1$. Its advantage, in the form of @def:secd-distinguisher, is
$$ \operatorname{Adv}(\mathcal{A}) = \bigl\lvert \Pr[\mathcal{A}(A, b, u, v) = 1 \mid \mu = 0] - \Pr[\mathcal{A}(A, b, u, v) = 1 \mid \mu = 1] \bigr\rvert . $$
Section 5.1 of this volume calls a scheme secure against chosen plaintext attacks when every efficient adversary has negligible advantage in this sense, for messages that it may choose itself. For one bit the only messages are $0$ and $1$, so the definition above is the whole matter.

::: theorem thm:latw-regev-secure (Regev's scheme hides the bit)
For every adversary $\mathcal{A}$ there are algorithms $\mathcal{B}_0$ and $\mathcal{B}_1$ for decision LWE with the parameters $n$, $q$, $\chi$, $m$, each running $\mathcal{A}$ once and doing $O(nm)$ further operations modulo $q$, such that
$$ \operatorname{Adv}(\mathcal{A}) \le \operatorname{Adv}(\mathcal{B}_0) + \operatorname{Adv}(\mathcal{B}_1) + 2\delta , $$
with $\delta$ from @eq:latw-leftover. So if decision LWE is hard and $m \ge (n+1) \log_2 q + \omega(\log n)$, the scheme hides the bit.
:::

::: proof
Fix $\mu \in \{0, 1\}$ and consider three worlds, each a law of $(A, b, u, v)$.

- $H_\mu^0$: the real world. The vector $b = sA + e$ is an LWE vector, and $(u, v)$ encrypts $\mu$.
- $H_\mu^1$: the same, but $b$ is uniform in $\mathbb{Z}_q^m$.
- $H^2$: $A$, $b$, $u$ and $v$ are all uniform and independent. This world does not depend on $\mu$.

Let $p_\mu^i$ be the probability that $\mathcal{A}$ answers $1$ in $H_\mu^i$, and $p^2$ the probability in $H^2$.

From $H_\mu^0$ to $H_\mu^1$. The algorithm $\mathcal{B}_\mu$ gets $(A, b)$, draws $x$, computes $u = Ax^{T}$ and $v = \langle b, x \rangle + \mu \frac{q-1}{2}$, and returns the answer of $\mathcal{A}$ on $(A, b, u, v)$. If $(A, b)$ is an LWE instance, $\mathcal{A}$ sees $H_\mu^0$. If $b$ is uniform, it sees $H_\mu^1$. So $\lvert p_\mu^0 - p_\mu^1 \rvert = \operatorname{Adv}(\mathcal{B}_\mu)$.

From $H_\mu^1$ to $H^2$. In $H_\mu^1$ the matrix $A'$ with the rows of $A$ and the row $b$ is uniform, and $(A, b, u, v) = f_\mu(A', A' x^{T})$, where $f_\mu$ adds $\mu \frac{q-1}{2}$ to the last entry of the second part. In $H^2$ the law is that of $f_\mu(A', y)$ with $y$ uniform, because a uniform $y$ stays uniform after the shift. By @prop:secd-tv-map and @eq:latw-leftover the two laws are within $\delta$, and by @prop:secd-tv-optimal $\lvert p_\mu^1 - p^2 \rvert \le \delta$.

So $\lvert p_\mu^0 - p^2 \rvert \le \operatorname{Adv}(\mathcal{B}_\mu) + \delta$ for each $\mu$, and $\operatorname{Adv}(\mathcal{A}) = \lvert p_0^0 - p_1^0 \rvert \le \lvert p_0^0 - p^2 \rvert + \lvert p^2 - p_1^0 \rvert$ gives the bound. If $m \ge (n + 1) \log_2 q + \omega(\log n)$, then $\delta = \frac12 2^{-(m - (n+1)\log_2 q)/2}$ is negligible, by @def:secd-negligible.
:::

The proof is a game hop in the sense of Chapter 1: one hop uses a computational assumption, the other a statistical lemma. It never uses the shape of $\chi$. Any law for which decision LWE is hard will do, and the size of $\chi$ enters only through @prop:latw-regev-correct.

The scheme is far from practical. A public key holds $(n + 1) m$ numbers modulo $q$, and each bit of the message costs a ciphertext of $n + 1$ numbers. With a matrix of secrets one public key encrypts many bits at once, and @exr:latw-many-bits works this out. The schemes in use go further and replace $\mathbb{Z}_q^n$ by a ring of polynomials, which shrinks the keys by a factor near $n$.

::: pitfall pit:latw-regev-malleable (Hiding is not the same as integrity)
The scheme is malleable. Anyone who adds $\frac{q-1}{2}$ to $v$ turns an encryption of $\mu$ into an encryption of $1 - \mu$, up to one more unit of noise, without knowing $\mu$. @thm:latw-regev-secure says nothing about such changes. An adversary who can also ask for decryptions breaks the scheme at once, so the schemes in use add a transform that checks the ciphertext.
:::

::: check chk:latw-regev
1. In @ex:latw-regev-small, encrypt $\mu = 1$ with $x = (0, 1, 0, 0)$ and decrypt it.
2. What goes wrong in the proof of @thm:latw-regev-secure if $m < n \log_2 q$?
3. Why is the bit $1$ encoded as $\frac{q-1}{2}$ and not as $1$?
:::
