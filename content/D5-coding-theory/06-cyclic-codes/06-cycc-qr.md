---
title: Quadratic residue codes
---

The Golay code of length 23 has the defining set $K_1$, and these are exactly the nonzero squares modulo 23. What do the squares give for other primes?

## The squares modulo a prime

Let $p$ be an odd prime. Let $Q$ be the set of nonzero squares modulo $p$, and let $N$ be the set of the other nonzero residues. The group $\mathbb{F}_p^\times$ is cyclic of even order $p - 1$ (@prop:ffld-generators). The squares are the even powers of a generator. So

- $Q$ and $N$ have $(p - 1)/2$ elements each;
- a product of two elements of $Q$, or of two elements of $N$, lies in $Q$, and a product of one from each lies in $N$;
- $-1$, the power $(p - 1)/2$ of the generator, lies in $Q$ exactly when $p \equiv 1 \pmod 4$.

For a binary code we need $2 \in Q$. When does this hold? Let $\beta$ be an element of order 8 in $\mathbb{F}_{p^2}$. It exists, since 8 divides $p^2 - 1$. Put $\gamma = \beta + \beta^{-1}$. Since $\beta^4 = -1$, we have $\beta^2 + \beta^{-2} = \beta^{-2}(\beta^4 + 1) = 0$. So $\gamma^2 = 2$, and 2 is a square modulo $p$ exactly when $\gamma \in \mathbb{F}_p$, that is, when $\gamma^p = \gamma$. Now $\gamma^p = \beta^p + \beta^{-p}$. For $p \equiv \pm 1 \pmod 8$ this is $\gamma$. For $p \equiv \pm 3 \pmod 8$ it is $\beta^3 + \beta^{-3} = \beta^4 (\beta^{-1} + \beta) = -\gamma \ne \gamma$. So $2 \in Q$ exactly when $p \equiv \pm 1 \pmod 8$.

## The codes

::: definition def:cycc-qr (Quadratic residue code)
Let $p \equiv \pm 1 \pmod 8$ be a prime, and let $\alpha$ have order $p$ in an extension of $\mathbb{F}_2$. A binary **quadratic residue code** of length $p$ is a binary cyclic code of length $p$ with the defining set $Q$ or $N$ with respect to $\alpha$.
:::

::: lean def:cycc-qr
:::

::: proposition prop:cycc-qr-dimension (Dimension and equivalence) {lean="none: rests on thm:cycc-zeros"}
Let $p \equiv \pm 1 \pmod 8$ be a prime. The sets $Q$ and $N$ are unions of cyclotomic cosets of 2 modulo $p$. The two quadratic residue codes of length $p$ have dimension $(p + 1)/2$, are equivalent, and contain the word $11 \dots 1$. Another choice of $\alpha$ gives the same two codes.
:::

::: proof
Since $2 \in Q$, the products $2Q$ and $2N$ are $Q$ and $N$. So both are unions of cosets, and by @thm:cycc-zeros the dimension is $p - (p - 1)/2$. The word $11 \dots 1$ has the transform 0 at every $j \ne 0$. Since $0 \notin Q \cup N$, it lies in both codes.

Let $C$ have the defining set $Q$ and let $u \in N$. Move the letter at each position $i$ to the position $ui$. The word $c$ becomes $c'(x) = \sum_i c_i x^{ui}$, and its transform is
$$ C'_j = \sum_i c_i \alpha^{uij} = C_{uj} . $$ {#eq:cycc-multiplier}
For $j \in N$ we have $uj \in Q$, so $C'_j = 0$. So $c'$ lies in the code with the defining set $N$. Both codes have the same dimension, so the permutation maps one onto the other.

If $\alpha' = \alpha^u$, the defining set $Q$ with respect to $\alpha$ becomes $u^{-1} Q$ with respect to $\alpha'$. This is $Q$ or $N$.
:::

For $p = 7$ we have $Q = \{1, 2, 4\} = K_1$, and the codes are the two $[7, 4]$ Hamming codes. For $p = 23$ the set $Q$ is $K_1$ (@fig:cycc-qr), and the codes are the cyclic Golay code of @eq:cycc-golay-g and the one with the reversed generator polynomial. For $p = 31$ the order of 2 is 5, so $Q$ is the union of three cosets.

::: figure fig:cycc-qr {fig=d5-cycc-qr width=0.6}
The residues modulo 23 on a circle. The filled points are the 11 nonzero squares, and the path multiplies by 2. It meets every square.
:::

## The square root bound

Words of odd weight exist in both codes, since $11 \dots 1$ has weight $p$.

::: theorem thm:cycc-square-root (Square root bound) {lean="none: rests on prop:cycc-qr-dimension"}
Let $C$ be a binary quadratic residue code of prime length $p$, and let $d$ be the least odd weight of a codeword. Then $d^2 \ge p$. If $p \equiv 3 \pmod 4$, then also $d^2 - d + 1 \ge p$.
:::

::: proof
Let $C$ have the defining set $Q$; for $N$ exchange the two sets below. Let $c \in C$ have the odd weight $d$, let $u \in N$, and let $c'$ be the word with $c'(x) = \sum_i c_i x^{ui}$ in $R_p$. By @eq:cycc-multiplier its transform is 0 on $N$. So the product $w = c c'$ in $R_p$ has the transform $W_j = C_j C'_j = 0$ for all $j \ne 0$ (@prop:ffc-convolution). At $j = 0$ we have $W_0 = c(1) c'(1) = d^2 = 1$ in $\mathbb{F}_2$. The word $11 \dots 1$ has the same transform, since $p$ is odd. So by @thm:ffc-fourier-inverse
$$ c(x) \, c'(x) = 1 + x + \dots + x^{p-1} \quad \text{in } R_p . $$
The left side is a sum of $d^2$ powers of $x$. All $p$ exponents occur, so $d^2 \ge p$.

If $p \equiv 3 \pmod 4$, then $-1 \in N$ and we can take $u = -1$. The $d^2$ exponents are the differences $i - i'$ of positions with $c_i = c_{i'} = 1$. The $d$ pairs with $i = i'$ all give the exponent 0. So at most $1 + d^2 - d$ different exponents occur.
:::

The theorem speaks of the least odd weight. Section 6.7 shows that it is the minimum distance.

For $p = 23$ the value $d = 5$ gives $5^2 - 5 + 1 = 21 < 23$. So $d \ge 6$, and since $d$ is odd, $d \ge 7$. This is the minimum distance of the Golay code.

## The programs

The function `Residue` in `examples/D5/cyclic` finds the codes without a field extension.

::: algorithm alg:cycc-qr (The two quadratic residue codes)
1. input: a prime $p \equiv \pm 1 \pmod 8$
2. compute the set $Q$ of the squares $i^2 \bmod p$ for $1 \le i < p$, and the set $N$ of the other nonzero residues
3. $\varepsilon \leftarrow 1$ if $p \equiv 1 \pmod 8$, and $\varepsilon \leftarrow 0$ if $p \equiv 7 \pmod 8$
4. for $B = Q$ and $B = N$: output $\gcd \bigl( \varepsilon + \sum_{i \in B} x^i, \ x^p - 1 \bigr)$
:::

Why does this work? Let $a(x) = \sum_{i \in Q} x^i$ and $b(x) = \sum_{i \in N} x^i$. Since $2Q = Q$, $a(\alpha^j)^2 = a(\alpha^{2j}) = a(\alpha^j)$, so all values are in $\mathbb{F}_2$. The value depends only on the set $Q$, $N$ or $\{0\}$ that contains $j$. For $j \ne 0$ we have $a(\alpha^j) + b(\alpha^j) = \sum_{i \ne 0} \alpha^{ij} = 1$, and multiplication by $u \in N$ exchanges $a$ and $b$. So $a$ is 0 on one of the sets $Q$, $N$ and 1 on the other. At $j = 0$ the value $\varepsilon + (p - 1)/2$ is 1 in $\mathbb{F}_2$. So $\varepsilon + a$ is the generating idempotent of one of the codes, $\varepsilon + b$ is that of the other, and @eq:cycc-gcd gives the generator polynomials.

To find the least weights, `MinWeights` goes through all $2^k$ codewords in the order of a Gray code. For $p = 47$ these are $2^{24}$ words. `TestResidue` gets this table.

| $p$ | $k$ | least odd $d$ by the bound | least odd weight | least even weight above 0 |
| --- | --- | --- | --- | --- |
| 7 | 4 | 3 | 3 | 4 |
| 17 | 9 | 5 | 5 | 6 |
| 23 | 12 | 7 | 7 | 8 |
| 31 | 16 | 7 | 7 | 8 |
| 41 | 21 | 7 | 9 | 10 |
| 47 | 24 | 9 | 11 | 12 |

The bound is exact for the first four primes and not for 41 and 47 (@fig:cycc-sqrt).

::: figure fig:cycc-sqrt {fig=d5-cycc-sqrt width=0.85}
The square root bound, rounded up to an odd number, and the true minimum distance of the binary quadratic residue codes for $p \le 47$. The curve is $\sqrt{p}$.
:::

The same construction works over $\mathbb{F}_q$ for each prime $q \ne p$ that is a square modulo $p$. For $q = 3$ and $p = 11$ we have $3 \equiv 5^2$, and the defining set $Q = \{1, 3, 4, 5, 9\}$ gives an $[11, 6]_3$ code. `TestTernaryGolay` finds the minimum distance 5. By the theorem of Pless [@pless1968] it is equivalent to the ternary Golay code $\mathcal{G}_{11}$.

::: check chk:cycc-qr
1. For which primes $p < 100$ with $p > 47$ are there binary quadratic residue codes?
2. The prime $p = 103$ is 7 modulo 8. What does the square root bound say about the least odd weight?
3. Where does the proof of $d^2 \ge p$ use that $d$ is odd?
:::
