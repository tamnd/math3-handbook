---
title: Fingerprints
---

D12 Chapter 10 defines the fingerprint of a word for the search of Rabin and Karp (@def:str-fingerprint). Let $q$ be a prime larger than every letter, and let $b \in \{0, \dots, q - 1\}$. The fingerprint of $x = x_0 \cdots x_{m-1}$ is $h_b(x) = \bigl(\sum_j x_j b^{m-1-j}\bigr) \bmod q$. By @thm:str-rabin-karp, two different words of length $m$ have the same fingerprint with probability at most $(m - 1)/q$ when $b$ is uniform. Here we use the same fingerprint for words over the letters $0$ and $1$, and we count the bits that it saves.

## Polynomials over a prime field

For a string $a = a_1 a_2 \cdots a_n$ of $n$ bits, let
$$ A(z) = \sum_{i=1}^{n} a_i z^{n-i} . $$ {#eq:fing-string-polynomial}
For a prime $p$ and a point $r \in \{0, \dots, p - 1\}$, the number $A(r) \bmod p$ is the fingerprint $h_r(a)$ of D12, with $q = p$. We compute it by Horner's rule, with one multiplication and one addition modulo $p$ per bit.

```go file=examples/D15/fingerprint/fingerprint.go region=fingerprint
// Fingerprint returns (b_1 x^(n-1) + b_2 x^(n-2) + ... + b_n) mod p for the bit string b_1 ... b_n, computed
// by Horner's rule. This is the order of the letters of the fingerprint of D12 Chapter 10.
func Fingerprint(bits string, x, p int64) int64 {
    v := int64(0)
    for _, ch := range bits {
        v = (v*x + int64(ch-'0')) % p
    }
    return v
}
```

::: proposition prop:fing-poly-fingerprint (Fingerprints of strings) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $n \ge 1$, let $p$ be a prime, and let $a$ and $b$ be strings of $n$ bits with the polynomials $A$ and $B$ of @eq:fing-string-polynomial. Let $r$ be uniform in $\{0, 1, \dots, p - 1\}$. If $a = b$, then $A(r) \equiv B(r) \pmod p$ for every $r$. If $a \ne b$, then
$$ \mathbb{P}\bigl(A(r) \equiv B(r) \pmod p\bigr) \le \frac{n - 1}{p} . $$
:::

::: proof
If $a = b$, then $A = B$. Let $a \ne b$, and read $A - B$ as a polynomial over the field $\mathbb{F}_p$. Its coefficients $a_i - b_i$ lie in $\{-1, 0, 1\}$, and at least one of them is $\pm 1$. Since $p \ge 2$, this coefficient is not $0$ in $\mathbb{F}_p$. So $A - B$ is a nonzero polynomial of degree at most $n - 1$ over $\mathbb{F}_p$. The lemma of Schwartz and Zippel (@thm:gmx-schwartz-zippel), with one variable and $S = \mathbb{F}_p$, bounds the probability of $A(r) - B(r) = 0$ by $(n - 1)/p$. This is also part 1 of @thm:str-rabin-karp.
:::

::: example ex:fing-eleven (Two strings modulo 11)
Let $a = 10110010$ and $b = 10100011$, and let $p = 11$. The strings differ in the bits $4$ and $8$, so $A(z) - B(z) = z^4 - 1$. The table gives the fingerprints at all eleven points.

| $r$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A(r) \bmod 11$ | $0$ | $4$ | $2$ | $6$ | $2$ | $7$ | $0$ | $4$ | $2$ | $8$ | $9$ |
| $B(r) \bmod 11$ | $1$ | $4$ | $9$ | $3$ | $0$ | $10$ | $3$ | $2$ | $10$ | $4$ | $9$ |

They agree only at $r = 1$ and $r = 10$, the two roots of $z^4 - 1$ modulo $11$. So the test errs with probability $\frac{2}{11}$, while @prop:fing-poly-fingerprint gives the bound $\frac{7}{11}$. @fig:fing-poly draws the two polynomials. The prime $11$ is small here so that the table fits. The bound needs only that $p$ is prime.
:::

::: figure fig:fing-poly {fig=d15-fing-poly width=0.85}
The values of $A(r) \bmod 11$ (filled dots) and $B(r) \bmod 11$ (open dots) for $r = 0, \dots, 10$, for the strings $a = 10110010$ and $b = 10100011$. The two polynomials of degree $7$ agree only at $r = 1$ and $r = 10$, which are circled.
:::

## The protocol

Now return to Alice and Bob. We fix the model before we count. Alice holds $x \in \{0, 1\}^n$ and Bob holds $y \in \{0, 1\}^n$. They want the value of the function $\mathrm{EQ}(x, y)$, which is $1$ if $x = y$ and $0$ otherwise. Both know $n$ and the protocol. They send bits in turns, and at the end both must know the answer.

**Fingerprinting for equality** works as follows. Both use the least prime $p > n^2$, which depends only on $n$. By Bertrand's postulate, which we use without proof (it is proved in T1 Chapter 10), there is a prime in each interval $(k, 2k]$, so $p \le 2n^2$. Alice chooses $r$ uniformly from $\{0, \dots, p - 1\}$ with her own random bits. She sends $r$ and $A(r) \bmod p$, each written with $\lceil \log_2 p \rceil$ bits. Bob sends $1$ if $B(r) \bmod p$ is the same number, and $0$ otherwise.

The protocol sends $2\lceil \log_2 p \rceil + 1 \le 2\lceil \log_2(2n^2) \rceil + 1$ bits. The error is one-sided: if $x = y$, Bob always sends $1$. If $x \ne y$, by @prop:fing-poly-fingerprint Bob sends $1$ with probability at most $(n - 1)/p < (n - 1)/n^2 < \frac{1}{n}$. For $n = 10^6$, $\lceil \log_2(2 \cdot 10^{12}) \rceil = 41$, so the protocol sends at most $83$ bits ($81$ with $p = 10^{12} + 39$), and it errs with probability less than $10^{-6}$. A prime larger than $2n^2$ also works, with a few more bits.

::: example ex:fing-protocol-small (A run with four bits)
Let $n = 4$, so that $p = 17$, the least prime above $16$. Alice holds $x = 1100$ and Bob holds $y = 0011$. Then $A(z) = z^3 + z^2$ and $B(z) = z + 1$, and
$$ A(z) - B(z) = z^3 + z^2 - z - 1 = (z - 1)(z + 1)^2 . $$
Modulo $17$ this is $0$ only for $r = 1$ and $r = 16$, since $-1 \equiv 16$. So Bob sends the wrong answer $1$ with probability $\frac{2}{17}$, below the bound $\frac{3}{17}$ of @prop:fing-poly-fingerprint. Say Alice draws $r = 2$. She sends $2$ and $A(2) = 12$, and Bob finds $B(2) = 3$, so he sends $0$.

The protocol sends $2 \cdot 5 + 1 = 11$ bits here. Alice could send all of $x$ with $4$ bits, and Bob the answer with $1$ bit. So for $n = 4$ the fingerprint costs more than the plain protocol. The gain comes for larger $n$. For $n = 64$ we have $4096 < p \le 8192$, so $\lceil \log_2 p \rceil = 13$, and the protocol sends $27$ bits against $65$.
:::

## No deterministic protocol is short

A deterministic protocol has no random bits. We describe it by a tree.

::: definition def:fing-protocol (Deterministic protocol) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
A deterministic protocol for inputs $x \in \{0, 1\}^n$ of Alice and $y \in \{0, 1\}^n$ of Bob is a finite rooted binary tree with these labels. Each inner node belongs to Alice or to Bob. A node $v$ of Alice carries a function $f_v : \{0, 1\}^n \to \{0, 1\}$, and a node of Bob carries a function $g_v : \{0, 1\}^n \to \{0, 1\}$. Each leaf carries an answer $0$ or $1$. The run on $(x, y)$ starts at the root. At a node of Alice it goes to the left child if $f_v(x) = 0$ and to the right child if $f_v(x) = 1$, and at a node of Bob it uses $g_v(y)$ in the same way. The output is the answer of the leaf where the run ends. The cost is the depth of the tree, the largest number of bits sent in a run. The protocol computes $\mathrm{EQ}$ if its output is $\mathrm{EQ}(x, y)$ for all $x$ and $y$.
:::

Each step of a run is one bit, sent by the owner of the node. Both players see every bit, so both know the leaf and the answer. The answer is part of the cost: in the simple protocol, Alice sends her $n$ bits, and Bob sends the answer as one more bit. So this protocol costs $n + 1$.

::: proposition prop:fing-equality-lower (Equality needs n + 1 bits) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $n \ge 1$. Every deterministic protocol that computes $\mathrm{EQ}$ on strings of $n$ bits has a cost of at least $n + 1$.
:::

::: proof
Step 1: the inputs that reach a node form a rectangle. For a node $v$, let $S_v$ be the set of the pairs $(x, y)$ whose run passes through $v$. We show by induction on the depth of $v$ that $S_v = X_v \times Y_v$ for some sets $X_v$ and $Y_v$. For the root, $S_v = \{0, 1\}^n \times \{0, 1\}^n$. Let $v$ be a node of Alice with $S_v = X_v \times Y_v$. A run in $S_v$ goes to the left child exactly if $f_v(x) = 0$. So the left child has the set $\{x \in X_v : f_v(x) = 0\} \times Y_v$, and the right child has the set $\{x \in X_v : f_v(x) = 1\} \times Y_v$. For a node of Bob the same holds with $g_v(y)$ and the second factor.

Step 2: the $2^n$ pairs $(x, x)$ end at $2^n$ different leaves. Each run on a pair $(x, x)$ ends at a leaf with the answer $1$. Suppose that the runs on $(x, x)$ and $(x', x')$ end at the same leaf $\ell$, with $x \ne x'$. By step 1, $S_\ell = X_\ell \times Y_\ell$ with $x, x' \in X_\ell$ and $x, x' \in Y_\ell$. So $(x, x') \in S_\ell$, and the run on $(x, x')$ also ends at $\ell$ and outputs $1$. But $\mathrm{EQ}(x, x') = 0$, so the protocol errs. This is a contradiction.

Step 3: counting. The run on the pair $(0^n, 1^n)$ ends at a leaf with the answer $0$, and it is not one of the leaves of step 2. So the tree has at least $2^n + 1$ leaves. A binary tree of depth $h$ has at most $2^h$ leaves. Hence $2^h \ge 2^n + 1$, and $h \ge n + 1$.
:::

The set of the pairs $(x, x)$ in step 2 is a fooling set: no two of its pairs can share a leaf. So randomness is what makes fingerprints useful. Random bits lower the cost from $n + 1$ bits to about $4 \log_2 n$ bits. An exercise shows that a protocol in which each player has only private random bits still needs about $\frac{1}{2} \log_2 n$ bits.

::: pitfall pit:fing-not-prime (A modulus that is not prime)
The bound on the number of roots needs a field. Modulo $8$ the polynomial $z^2 - 1$ of degree $2$ has the four roots $1$, $3$, $5$ and $7$. So fingerprints modulo a power of two, the natural size of a machine word, lose the bound of @prop:fing-poly-fingerprint.
:::

::: check chk:fing-fingerprints

1. For $n = 1000$ the protocol may use the prime $p = 1000003$. Give the number of bits sent and the bound on the error.
2. In step 2 of the proof of @prop:fing-equality-lower, which pair of inputs gives the contradiction?
3. A friend wants to save bits by sending only $A(r) \bmod p$, with $r = 1$ fixed. Find two strings of $3$ bits on which this fails for every prime $p$.
:::
