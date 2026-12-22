---
title: Pseudorandom permutations
---

## Pseudorandom permutations {#sec:owfn-permutations}

A cipher must be undone, and a pseudorandom function cannot be undone: two inputs may have the same value. For a cipher on blocks of 128 bits we want a keyed function that is a [[permutation|permutation]] of the blocks, and that nobody tells from a random permutation.

::: definition def:owfn-prp (Pseudorandom permutation)
Let $F$ be a keyed function as in @def:owfn-prf with $n = m$, such that each $F_k$ is a bijection of $\{0, 1\}^n$ and $F_k^{-1}(y)$ is computed from $k$ and $y$ in polynomial time. The adversary $\mathcal{D}$ knows $F$, gets $1^\lambda$ and sends queries $x$. The answers are $F_k(x)$ for one hidden $k \leftarrow \{0, 1\}^\lambda$, or $P(x)$ for one uniform permutation $P$ of $\{0, 1\}^n$. $\mathcal{D}$ sees only the answers and returns a bit. Its advantage is the difference of the probabilities of the output 1 in the two worlds, in absolute value. $F$ is a **pseudorandom permutation** if the advantage is negligible for each efficient $\mathcal{D}$.

In the strong form $\mathcal{D}$ may also send inverse queries $y$, which are answered by $F_k^{-1}(y)$ in the first world and by $P^{-1}(y)$ in the second. The two kinds of queries may alternate. $F$ is a strong pseudorandom permutation if the advantage is negligible for each efficient $\mathcal{D}$ of this kind.
:::

The strong form is the model for an adversary who can also decrypt. Chapter 3 meets such adversaries.

A random permutation is not a random function: its values never repeat. After how many queries does this show? The answer is the **switching lemma for permutations**.

::: lemma lem:owfn-switching (Switching lemma)
Let $S$ be a set with $N$ elements, $R$ a uniform function $S \to S$ and $P$ a uniform permutation of $S$. For each adversary $\mathcal{D}$ that asks at most $q \le N$ queries, with no bound on its time,
$$ \bigl\lvert \Pr[\mathcal{D}^{R} = 1] - \Pr[\mathcal{D}^{P} = 1] \bigr\rvert \le \frac{q(q-1)}{2N} . $$ {#eq:owfn-switching}
:::

The proof is @exr:owfn-switching. Both worlds give the same answers until two values of the random function agree, and the right side bounds the probability of this event.

The bound is nearly sharp. The adversary that asks $q$ different queries and returns 1 if two answers agree has the advantage $1 - \prod_{i=1}^{q-1}(1 - i/N) \ge 1 - e^{-q(q-1)/(2N)}$, by @prop:birthday. @fig:owfn-switching shows it. For blocks of 128 bits, $N = 2^{128}$, and the bound is about $2^{-65}$ for $q = 2^{32}$ and $2^{-33}$ for $q = 2^{48}$. For blocks of 64 bits and $q = 2^{32}$ it is already $\frac12$. So 64-bit blocks are too short for large amounts of data under one key, however good the cipher is.

::: figure fig:owfn-switching {fig=c9-owfn-switching width=0.86}
The advantage of the search for two equal answers against the number $q$ of queries, both as base 2 logarithms, for blocks of 64 and 128 bits. The slope is 2 until the advantage is near 1, at $q \approx \sqrt N$.
:::

If $2^{-n(\lambda)}$ is negligible, the bound is negligible for each polynomial $q$. Then every pseudorandom permutation is a pseudorandom function, with the same key and the loss of one additive term. The other direction needs a construction: how can a function without an inverse give a bijection? Feistel's answer keeps one half of the block and changes the other half by an xor.

::: definition def:owfn-feistel (Feistel network)
Let $f$ be any function $\{0, 1\}^n \to \{0, 1\}^n$. The Feistel round with the round function $f$ is the map on blocks of $2n$ bits, written as two halves $(L, R)$,
$$ \Phi_f(L, R) = (R,\ L \oplus f(R)) . $$ {#eq:owfn-feistel}
The **Feistel network** with the round functions $f_1, \ldots, f_r$ is the map $\Phi_{f_r} \circ \cdots \circ \Phi_{f_1}$, which applies $f_1$ first.
:::

::: proposition prop:owfn-feistel (Every round is a permutation)
For each function $f : \{0, 1\}^n \to \{0, 1\}^n$ the round $\Phi_f$ is a bijection, with the inverse
$$ \Phi_f^{-1}(A, B) = (B \oplus f(A),\ A) . $$ {#eq:owfn-feistel-inverse}
So each Feistel network is a bijection, and its inverse applies the inverse rounds from the last to the first. With the exchange $\tau(A, B) = (B, A)$ one has $\Phi_f^{-1} = \tau\, \Phi_f\, \tau$, so the same circuit encrypts and decrypts.
:::

The function $f$ need not be injective, and nobody ever computes its inverse. The proof is @exr:owfn-feistel, and @exr:owfn-lean checks it in Lean.

::: algorithm alg:owfn-feistel (A Feistel network and its inverse)
Input: round functions $f_1, \ldots, f_r$ and a block $(L, R)$.

1. to encrypt, for $i = 1, \ldots, r$: $(L, R) \gets (R,\ L \oplus f_i(R))$
2. to decrypt, for $i = r, \ldots, 1$: $(L, R) \gets (R \oplus f_i(L),\ L)$
3. return $(L, R)$
:::

```go file=examples/C9/prng/prng.go region=feistel
// Round is a function on half blocks. It need not be a bijection.
type Round func(uint64) uint64

// Feistel sends the block (l, r) through the rounds in order.
func Feistel(f []Round, l, r uint64) (uint64, uint64) {
    for _, g := range f {
        l, r = r, l^g(r)
    }
    return l, r
}

// Unfeistel undoes Feistel: the same rounds, from the last to the first.
func Unfeistel(f []Round, l, r uint64) (uint64, uint64) {
    for i := len(f) - 1; i >= 0; i-- {
        l, r = r^f[i](l), l
    }
    return l, r
}
```

::: example ex:owfn-feistel (Two rounds on 8 bits)
Take blocks of 8 bits, written as two numbers from 0 to 15, and the round functions $f_1(r) = r^2 + 3$ and $f_2(r) = 5r + 7$ modulo 16. The block $(3, 9)$ has $f_1(9) = 84 \equiv 4$, so the first round gives $(9, 3 \oplus 4) = (9, 7)$. Then $f_2(7) = 42 \equiv 10$, and the second round gives $(7, 9 \oplus 10) = (7, 3)$. Backward, $(7, 3)$ goes to $(3 \oplus f_2(7), 7) = (9, 7)$ and to $(7 \oplus f_1(9), 9) = (3, 9)$.
:::

::: check chk:owfn-permutations
1. How many permutations of $\{0, 1\}^2$ are there, and how many functions $\{0, 1\}^2 \to \{0, 1\}^2$?
2. What is the round $\Phi_f$ for $f = 0$? What are two such rounds?
3. A cipher has blocks of 128 bits. For which $q$ is the bound @eq:owfn-switching about $2^{-49}$?
:::
