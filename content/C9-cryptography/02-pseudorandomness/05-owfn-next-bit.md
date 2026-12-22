---
title: The next bit
---

## The next bit {#sec:owfn-next-bit}

The register of @sec:owfn-opening failed in a special way: after eight bits the adversary knew the ninth. A gambler who sees the first bits of a pad would like to bet on the next one. Is this the only way in which a generator can fail? It looks like one test among many. Yao's theorem says that it is the only one that matters.

::: definition def:owfn-next-bit (The next-bit test)
Let $G$ be a deterministic polynomial-time algorithm that sends $\lambda$ bits to $\ell(\lambda)$ bits. $\mathcal{C}$ draws $s \leftarrow \{0, 1\}^\lambda$ and computes $z = G(s)$. The adversary $\mathcal{P}$, a predictor, knows $G$ and gets $1^\lambda$. It names a position $i$ with $1 \le i \le \ell(\lambda)$ and sees the bits $z_1, \ldots, z_{i-1}$. It returns a bit, and it wins if this bit is $z_i$. Its advantage is
$$ \mathrm{Adv}(\mathcal{P}) = \lvert \Pr[\mathcal{P} \text{ wins}] - \tfrac12 \rvert . $$
$G$ passes the **next-bit test** if this advantage is negligible for each efficient predictor $\mathcal{P}$.
:::

The predictor chooses the position before it sees any bit, and it may choose it at random. A register of length $n$ fails the test at the position $i = 2n + 1$: by @prop:owfn-linear-fails its predictor always wins.

::: theorem thm:owfn-next-bit (Yao's theorem on the next bit)
Let $G$ be a deterministic polynomial-time algorithm that sends $\lambda$ bits to $\ell(\lambda) > \lambda$ bits. Then $G$ is a secure pseudorandom generator if and only if $G$ passes the next-bit test. In exact form:

1. For each predictor $\mathcal{P}$ there is a distinguisher $\mathcal{D}$ against $G$ with $\mathrm{Adv}(\mathcal{D}) = \mathrm{Adv}(\mathcal{P})$. It runs $\mathcal{P}$ one time.
2. For each distinguisher $\mathcal{D}$ against $G$ there is a predictor $\mathcal{P}$ with $\mathrm{Adv}(\mathcal{P}) = \mathrm{Adv}(\mathcal{D})/\ell(\lambda)$. It runs $\mathcal{D}$ one time and tosses at most $\ell(\lambda)$ coins, besides the choice of a position.
:::

::: proof
*Part 1.* $\mathcal{D}$ gets $w$ and runs $\mathcal{P}$. When $\mathcal{P}$ names $i$, $\mathcal{D}$ sends it $w_1, \ldots, w_{i-1}$, and it returns 1 if the answer is $w_i$. For $w = G(s)$ this has the probability $\Pr[\mathcal{P} \text{ wins}]$. For a uniform $w$ the bit $w_i$ is independent of the answer, and the probability is $\frac12$.

*Part 2.* For $0 \le i \le \ell$ let $H_i$ be the word whose first $i$ bits are the first $i$ bits of $z = G(s)$ and whose other bits are independent fair coins, as in @fig:owfn-hybrids. So $H_0$ is uniform and $H_\ell = G(s)$. Let $\delta$ and $\delta_i$ be as in @thm:secd-hybrid, so $\lvert \delta \rvert = \mathrm{Adv}(\mathcal{D})$.

The predictor draws $I$ uniformly from $\{1, \ldots, \ell\}$, names it, and sees $z_1, \ldots, z_{I-1}$. It draws fair bits $u_I, \ldots, u_\ell$ and runs $\mathcal{D}$ on
$$ w = z_1 \cdots z_{I-1} u_I \cdots u_\ell . $$
If $\mathcal{D}$ returns 1, the predictor returns $u_I$, and otherwise $u_I \oplus 1$.

Fix $I = i$. Let $p$ be the probability that $\mathcal{D}$ returns 1 on $z_1 \cdots z_{i-1} z_i u_{i+1} \cdots u_\ell$, which is $H_i$, and $\bar p$ the same with $z_i \oplus 1$ in the place of $z_i$. As in the proof of @thm:owfn-prg-permutation, the predictor wins with probability $\frac12 + \frac12(p - \bar p)$. And $w$ has the law of $H_{i-1}$, so $\Pr[\mathcal{D}(H_{i-1}) = 1] = \frac12(p + \bar p)$. Hence
$$ \Pr[\mathcal{P} \text{ wins} \mid I = i] - \tfrac12 = \Pr[\mathcal{D}(H_i) = 1] - \Pr[\mathcal{D}(H_{i-1}) = 1] = \delta_i . $$ {#eq:owfn-next-bit}
By part 2 of @thm:secd-hybrid the mean over $I$ is $\delta/\ell$.

*Conclusion.* If $G$ is secure, part 1 makes the advantage of each efficient predictor negligible. If $G$ passes the test and $\mathcal{D}$ is efficient, then $\mathrm{Adv}(\mathcal{D}) = \ell(\lambda)\, \mathrm{Adv}(\mathcal{P})$ is a polynomial times a negligible function.
:::

::: figure fig:owfn-hybrids {fig=c9-owfn-hybrids width=0.86}
The hybrids for $\ell = 5$. The bits $z_i$ of the generator are shaded, and the bits $u_i$ are fair coins. The rows $H_2$ and $H_3$ differ in one bit. A distinguisher that tells them apart tells $z_3$ from a coin, given $z_1$ and $z_2$, and so it predicts $z_3$.
:::

The predictor names one position at random and does not search for the best one. This is again the step that @pit:secd-common-bound asks for: one adversary for all $\ell(\lambda)$ hybrids.

Blum and Micali defined unpredictable generators before Yao's theorem, and they built the first one as in @fig:owfn-stretch. The state is $x$, the step is $x \mapsto g^x \bmod p$, and the output is the bit that says whether $x$ lies in the upper half of its range (@exr:owfn-discrete-log). Blum, Blum and Shub replaced the power by one multiplication.

::: definition def:owfn-bbs (Blum-Blum-Shub generator)
Let $N = pq$ with different primes $p \equiv q \equiv 3 \pmod 4$. The **Blum-Blum-Shub generator** modulo $N$ takes as seed a unit $x$ modulo $N$. Its states and output bits are
$$ s_0 = x^2 \bmod N, \qquad s_{i+1} = s_i^2 \bmod N, \qquad z_i = s_i \bmod 2 \quad (i \ge 0), $$ {#eq:owfn-bbs}
with $0 < s_i < N$. The number $N$ is public, and the seed, the states and the two primes are secret.
:::

::: algorithm alg:owfn-bbs (Bits from squares)
Input: $N$, a seed $x$ with $\gcd(x, N) = 1$, and a length $\ell$.

1. $s \gets x^2 \bmod N$
2. for $i = 0, \ldots, \ell - 1$: output $s \bmod 2$, then $s \gets s^2 \bmod N$
:::

```go file=examples/C9/prng/prng.go region=bbs
// BBS returns the first count bits of the Blum-Blum-Shub generator
// modulo n: the low bits of s, s^2, s^4, ..., where s is the square of
// the seed.
func BBS(n, seed uint64, count int) []int {
    s := seed * seed % n
    out := make([]int, count)
    for i := range out {
        out[i] = int(s & 1)
        s = s * s % n
    }
    return out
}
```

This is the chain of @fig:owfn-stretch for the permutation $s \mapsto s^2$ of $Q_N$ (@prop:owfn-squares) and the bit $s \bmod 2$. Is the low bit hard-core? Let $J_N$ be the set of units with [[jacobi-symbol|Jacobi symbol]] 1 modulo $N$. A unit in $J_N$ is a square modulo both primes or modulo neither, so half of $J_N$ is $Q_N$. To tell the two halves apart without the factors of $N$ is an old problem of number theory. We assume that it is hard: given a random $N$ and a uniform $y \in J_N$, no efficient adversary decides $y \in Q_N$ with an advantage over $\frac12$ that is not negligible.

::: proposition prop:owfn-bbs (Prediction decides squares)
Let $\mathcal{A}$ guess $s \bmod 2$ from $N$ and $s^2 \bmod N$, for uniform $s \in Q_N$, with advantage $\varepsilon$. Then one run of $\mathcal{A}$ gives an algorithm that decides $y \in Q_N$ for uniform $y \in J_N$ with advantage $\varepsilon$. So if it is hard to decide squares in $J_N$, the word $z_0 z_1 \cdots z_{\ell - 1}$ is computationally indistinguishable from uniform for each polynomial $\ell$, with the loss $\ell$, also for an adversary that knows $N$.
:::

::: proof
Given $y$ with $0 < y < N$, ask $\mathcal{A}$ for the low bit of the root $s \in Q_N$ of $y^2 \bmod N$. Say that $y$ is a square exactly when the answer is $y \bmod 2$. Since $-1$ is a square modulo neither prime, $-y$ is in $J_N$, and exactly one of $y$ and $N - y$ is in $Q_N$. That one is $s$. Now $N$ is odd, so $y$ and $N - y$ have different low bits. So $s \equiv y \pmod 2$ exactly when $y \in Q_N$, and our answer is right exactly when the answer of $\mathcal{A}$ is right. Each $s^2$ with $s \in Q_N$ comes from the two elements $\pm s$ of $J_N$, so $y^2$ has the law that $\mathcal{A}$ expects.

If $x$ is a uniform unit, then $s_0$ is uniform on $Q_N$, because each square has four roots. The proofs of @thm:owfn-prg-permutation and @prop:owfn-stretch hold with $Q_N$ in the place of $\{0, 1\}^\lambda$ and with $N$ given to all algorithms. They use only that the step is a bijection and that the bit is hard-core. At the end we drop the last state.
:::

::: example ex:owfn-bbs (A toy modulus)
Let $N = 1019 \cdot 1031 = 1050589$. Both primes are 3 modulo 4. The seed $2024$ gives $s_0 = 944809$, then $635550$, $697903$, $828763$, and the first 16 bits are
$$ 1011100100110000 . $$
The states repeat for the first time after $25908$ steps, and so do the bits. The number can be explained. Since $s_i = s_0^{2^i}$, the state $s_i$ returns to $s_0$ exactly when $2^i \equiv 1$ modulo the order $d$ of $s_0$ (@prop:ord-divides). Here $d = 5 \cdot 103 \cdot 509 = 262135$. The orders of 2 modulo 5, 103 and 509 are 4, 51 and 508, and their least common multiple is $25908$. @fig:owfn-bbs shows the same for a smaller modulus.
:::

::: figure fig:owfn-bbs {fig=c9-owfn-bbs width=0.62}
The Blum-Blum-Shub generator modulo $209 = 11 \cdot 19$ with the seed 2. The states return after 12 steps, and the bit outside each circle is its low bit. The order of $4$ modulo 209 is 45, and the order of 2 modulo 45 is 12.
:::

Security says nothing about one toy modulus: whoever factors $1050589$ breaks it. For a modulus of 2048 bits the generator costs one product of large numbers for each output bit. That is far too slow for a stream of data, and Chapter 3 uses faster generators that have no such proof.

Can one start from a one-way function that is not a permutation? Then $f(s)$ is not uniform, and the proof of @thm:owfn-prg-permutation fails at its second step. The answer is still yes.

::: proposition prop:owfn-hill (A generator from any one-way function)
If a one-way function exists, then a secure pseudorandom generator exists.
:::

This theorem of Håstad, Impagliazzo, Levin and Luby is stated here and not proved [@hill1999]. Their proof uses the bit of Goldreich and Levin, and it smooths the uneven output of $f$ by random hash functions.

::: check chk:owfn-next-bit
1. Each output of $G$ ends with the xor of its other bits. Give a position and a predictor that always wins.
2. A distinguisher has advantage $2^{-10}$ against a generator with $\ell = 2^{20}$. What advantage has the predictor of the theorem?
3. Compute $s_0, \ldots, s_4$ and the first four bits of the generator modulo $77$ with the seed 3.
:::
