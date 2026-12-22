---
title: Fingerprints
---

## The value of a window

Read the letters as numbers in $\{0, \dots, \sigma - 1\}$, or as bytes in $\{0, \dots, 255\}$ as in Go. Then a word $x$ of length $m$ is a number in base $b$ for each base $b > \sigma$, namely $\sum_j x_j b^{m-1-j}$. Two words of length $m$ are equal exactly when these numbers are equal. The numbers are too large to compare in one step, since they have $m$ digits. So we reduce them modulo a prime.

::: definition def:str-fingerprint (Fingerprint)
Let $q$ be a prime larger than every letter, and let $b \in \{0, \dots, q - 1\}$. The **fingerprint** of a word $x = x_0 \cdots x_{m-1}$ is
$$ h_b(x) = \Bigl(\sum_{j=0}^{m-1} x_j \, b^{m-1-j}\Bigr) \bmod q . $$
:::

::: lean def:str-fingerprint
:::

Equal words have equal fingerprints. Different words can share a fingerprint, and then we speak of a false match. Horner's rule computes $h_b(x)$ with $m$ multiplications and additions modulo $q$, by $h \leftarrow (hb + x_j) \bmod q$ for $j = 0, \dots, m - 1$. On the word RAM with $q < 2^{31}$ each step is $O(1)$, since a product of two residues fits in 64 bits.

The windows $t[s:s+m]$ of the text overlap, and the fingerprint of one window gives the next one at once. Moving from $s$ to $s + 1$ drops the letter $t_s$, of weight $b^{m-1}$, shifts the rest by one place and adds $t_{s+m}$:
$$ h_b(t[s+1:s+m+1]) = \bigl(b\,(h_b(t[s:s+m]) - t_s \, b^{m-1}) + t_{s+m}\bigr) \bmod q . $$
This is the rolling rule. With $b^{m-1} \bmod q$ computed once, each step costs $O(1)$. @fig:str-rolling shows the rule in base 10 modulo 11.

::: figure fig:str-rolling {fig=d12-str-rolling width=0.9}
The windows of length 3 in the digits 2718281828, in base 10 modulo 11. Each window value follows from the one before by the rolling rule, for example $718 = 10(271 - 2 \cdot 100) + 8$. The pattern 828 has fingerprint 3. The windows at shifts 3 and 7 are occurrences, and the window 718 at shift 1 is a false match.
:::

## The Rabin-Karp algorithm

The **Rabin-Karp algorithm** compares the fingerprint of $p$ with the fingerprint of each window. Only when they are equal does it compare the letters.

::: algorithm alg:str-rabin-karp (Rabin-Karp matching)
Input: a text $t$ of length $n$, a pattern $p$ of length $m \le n$, a prime $q$ and a base $b$.

1. compute $h_p = h_b(p)$, $h = h_b(t[0:m])$ and $c = b^{m-1} \bmod q$
2. for $s = 0, 1, \dots, n - m$:
3. $\quad$ if $h = h_p$: compare $t[s:s+m]$ with $p$ letter by letter, and report $s$ if they are equal
4. $\quad$ if $s < n - m$: set $h = (b(h - t_s c) + t_{s+m}) \bmod q$
:::

```go file=examples/D12/strings/rabinkarp.go region=rabin-karp
var hp, ht, top uint64 = 0, 0, 1 // top = b^(m-1) mod Mod
for j := 0; j < m; j++ {
    hp = (hp*b + uint64(p[j])) % Mod
    ht = (ht*b + uint64(t[j])) % Mod
    if j > 0 {
        top = top * b % Mod
    }
}
for s := 0; ; s++ {
    if ht == hp { // a candidate: check it
        if t[s:s+m] == p {
            occ = append(occ, s)
        } else {
            bad++
        }
    }
    if s+m == n {
        break
    }
    // roll the window: drop t[s], add t[s+m]
    ht = (ht + Mod - uint64(t[s])*top%Mod) % Mod
    ht = (ht*b + uint64(t[s+m])) % Mod
}
```

The Go function adds `Mod` before the subtraction, so that the residue stays in the unsigned range. Its output is always correct, since each candidate is checked. Only the time depends on the base. The bad case is a base for which many windows share the fingerprint of $p$. With $b = 1$, for example, the fingerprint is the sum of the letters, and every window that is a permutation of $p$ is a false match. The test of the Go package runs this base, and the output is still right.

## A random base

Choose $b$ uniformly at random from $\{0, \dots, q - 1\}$. The next theorem bounds the chance that two different words share a fingerprint. The proof rests on the fact that a nonzero polynomial of degree $d$ over a field has at most $d$ roots. The integers modulo a prime $q$ form a field, since each nonzero residue has an inverse (@prop:inverse-mod-n).

::: theorem thm:str-rabin-karp (False matches are rare)
Let $q$ be a prime larger than every letter, and let $b$ be uniform on $\{0, \dots, q - 1\}$.

1. For two different words $x$ and $y$ of length $m$, the probability that $h_b(x) = h_b(y)$ is at most $(m - 1)/q$.
2. The expected number of false matches of @alg:str-rabin-karp is at most $(n - m + 1)(m - 1)/q$, and its expected number of comparisons is at most $m \cdot k + (n - m + 1)(m - 1)m/q$, where $k$ is the number of occurrences.
:::

::: proof
Part 1. Let $D(z) = \sum_{j=0}^{m-1} (x_j - y_j) z^{m-1-j}$, a polynomial with coefficients modulo $q$. Then $h_b(x) - h_b(y) \equiv D(b) \pmod q$. The words differ at some $j$, and $0 < |x_j - y_j| < q$ because the letters are smaller than $q$. So $D$ is not the zero polynomial modulo $q$, and its degree is at most $m - 1$. Over the field of residues modulo $q$, a nonzero polynomial of degree $d$ has at most $d$ roots: each root $r$ splits off a factor $z - r$, and the degree drops by one. So at most $m - 1$ of the $q$ bases give $h_b(x) = h_b(y)$.

Part 2. For each shift $s$ with $t[s:s+m] \ne p$, let $X_s$ be 1 if the fingerprints agree and 0 otherwise. By part 1, $E[X_s] \le (m - 1)/q$. The number of false matches is $\sum_s X_s$, and linearity of expectation (@thm:linearity-expectation) gives the first bound. Each occurrence and each false match costs at most $m$ comparisons, and the other shifts cost none.
:::

::: lean thm:str-rabin-karp
:::

Take $q = 2^{31} - 1$, a prime, as in Go. For a text of $10^6$ letters and a pattern of 100 letters the expected number of false matches is below $10^6 \cdot 100 / 2^{31} < 0.05$. So the expected time is $O(n + m)$ plus $m$ for each occurrence. The worst case is still $O(nm)$. A false match costs $m$ comparisons, and the bound holds only on average over the base, for any fixed text and pattern.

The algorithm has two forms. The form above checks each candidate and is always right; only its time is random. A faster form reports each candidate without the check. Its time is $O(n + m)$ in all cases, but it may report a false match, with the small probability of the theorem. The first kind of randomized algorithm is a Las Vegas algorithm, and the second a Monte Carlo algorithm.

The fingerprint is a hash function on words, as in @sec:dst-chaining, with the extra property that it rolls. This makes it useful where the other matchers are awkward. To search for many patterns of the same length, put their fingerprints in a hash table and look up the fingerprint of each window. Fingerprints of the rows of a two-dimensional pattern roll in the same way.

::: check chk:str-rabin-karp
1. Compute $h_{10}(\text{3141})$ modulo 7 by Horner's rule.
2. In base 10 modulo 11, the window 182 has fingerprint 6. Compute the fingerprint of the next window 828 of @fig:str-rolling by the rolling rule.
3. Why is the bound of @thm:str-rabin-karp useless for a fixed base $b$ that an adversary knows?
:::
