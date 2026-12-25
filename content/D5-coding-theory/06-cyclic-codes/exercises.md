---
title: Exercises
---

::: exercise exr:cycc-length-nine {level=1}
Use the cyclotomic cosets of 2 modulo 9 to list the generator polynomials and the dimensions of all binary cyclic codes of length 9.
:::

::: exercise exr:cycc-sum-zero {level=1}
Show that the code of all words of $\mathbb{F}_q^n$ with $c_0 + \dots + c_{n-1} = 0$ is cyclic with the generator polynomial $x - 1$. Find its check polynomial and its dual code. For which $q$ and $n$ does it contain the word $11 \dots 1$?
:::

::: exercise exr:cycc-other-seven {level=1}
Let $C$ be the binary cyclic code of length 7 with $g = 1 + x^2 + x^3$. Find its check polynomial, a parity check matrix from @thm:cycc-dual, and the codeword whose last four letters are $1100$.
:::

::: exercise exr:cycc-smallest {level=2}
Let $c$ be a word of length $n$ over $\mathbb{F}_q$. Prove that the smallest cyclic code that contains $c$ has the generator polynomial $\gcd(c(x), x^n - 1)$. Find the smallest binary cyclic code of length 7 that contains $1111000$.
:::

::: exercise exr:cycc-lattice {level=2}
Let $C_1$ and $C_2$ be cyclic codes of length $n$ over $\mathbb{F}_q$ with the generator polynomials $g_1$ and $g_2$. Prove that $C_1 \cap C_2$ and $C_1 + C_2$ are cyclic, and find their generator polynomials. For $\gcd(n, q) = 1$, find the generating idempotent of $C_1 \cap C_2$.
:::

::: exercise exr:cycc-dual-zeros {level=2}
Let $\gcd(n, q) = 1$, and let $C$ be a cyclic code of length $n$ over $\mathbb{F}_q$ with the defining set $T$. Prove that the defining set of $C^{\perp}$ is $\{ -j : j \notin T \}$. Deduce that $C \subseteq C^{\perp}$ exactly when every $j$ or its negative $-j$ lies in $T$, and that no cyclic code of this length is self-dual.
:::

::: exercise exr:cycc-four-codes {level=2}
Let $n \ge 2$ and $\gcd(n, q) = 1$. Prove that there are exactly four cyclic codes of length $n$ over $\mathbb{F}_q$ if and only if $n$ is a prime and $q$ generates the group $(\mathbb{Z}/n\mathbb{Z})^\times$. For which primes $n < 20$ does this happen with $q = 2$?
:::

::: exercise exr:cycc-crc16 {level=2}
A check with 16 bits uses $g = x^{16} + x^{12} + x^5 + 1$ over $\mathbb{F}_2$. `TestCRC` finds that $x$ has order $32767$ modulo $g$.

1. Prove that $x + 1$ divides $g$. Deduce that every odd number of errors is detected, in blocks of every length.
2. Prove that two errors are detected in blocks of at most $32767$ bits, and give two errors in a block of $32768$ bits that are not.
3. Which fraction of the bursts of length 17 with a given first position is not detected?
:::

::: exercise exr:cycc-hamming-q {level=2}
Let $r \ge 2$ and $n = (q^r - 1)/(q - 1)$ with $\gcd(r, q - 1) = 1$. Let $\beta$ generate $\mathbb{F}_{q^r}^\times$ and let $\alpha = \beta^{q-1}$. Prove that $\gcd(n, q - 1) = 1$. Then prove that no two of $1, \alpha, \dots, \alpha^{n-1}$ are proportional over $\mathbb{F}_q$. Deduce that $\operatorname{Ham}(r, q)$ is equivalent to the cyclic code with the defining set $K_1$.
:::

::: exercise exr:cycc-repeated {level=2}
Let $n = 2^a$ with $a \ge 1$ and $q = 2$.

1. List the binary cyclic codes of length $n$, and show that of any two of them one contains the other.
2. Show that the code with $g = (1 + x)^{n/2}$ consists of the words $(u, u)$ with $u \in \mathbb{F}_2^{n/2}$.
3. Prove that $f^n = f(1)$ for every $f \in R_n$. Deduce that 0 and 1 are the only idempotents of $R_n$. Which cyclic codes have an element $e$ as in @thm:cycc-idempotent?
:::

::: exercise exr:cycc-idempotent-power {level=3}
Prove @thm:cycc-idempotent without Euclid's algorithm. Let $\gcd(n, q) = 1$, let $m$ be the order of $q$ modulo $n$, and let $g$ be the generator polynomial of $C$. Use @prop:cycc-crt to show that $e = g^{q^m - 1}$, computed in $R_n$, has all the properties of the theorem. Check it for $n = 7$ and $g = 1 + x + x^3$.
:::

::: exercise exr:cycc-perfect-differences {level=3}
In @thm:cycc-square-root let $p \equiv 3 \pmod 4$ and suppose that $p = d^2 - d + 1$. Let $c$ be a codeword of weight $d$ and let $B$ be the set of the positions of its 1s. Prove that every nonzero residue modulo $p$ is $i - i'$ for exactly one pair $(i, i')$ in $B \times B$.
:::

::: exercise exr:cycc-burst-correct {level=3}
Let $C$ be a cyclic $[n, k]_q$ code with $k \ge 1$. Suppose that the bursts of length at most $b$ have syndromes that are not 0 and are all different, so that $C$ corrects them. Prove that $n - k \ge 2b$. Then check by program that the binary cyclic code of length 15 with $g = 1 + x^3 + x^4 + x^5 + x^6$ corrects all bursts of length at most 3.
:::

::: exercise exr:cycc-qr-self-dual {level=4 source=huffmanpless2003}
Let $C$ be a binary quadratic residue code of prime length $p$, with the defining set $Q$.

1. Let $p \equiv 7 \pmod 8$. Prove that $C^{\perp}$ is the subcode of the words of even weight in $C$, and that the extended code $\widehat{C}$ is self-dual.
2. For the same $p$, prove that all weights of $\widehat{C}$ are divisible by 4. Deduce that the minimum distance of $C$ is 3 modulo 4, and that it is at least 11 for $p = 47$.
3. Let $p \equiv 1 \pmod 8$. Prove that $C^{\perp}$ is the subcode of the words of even weight in the other quadratic residue code.
:::

::: exercise exr:cycc-qr-weights {level=3 compute=true}
Compute with @alg:cycc-qr the number $A_w$ of codewords of each weight $w$ in a binary quadratic residue code of length $p = 7$, $17$, $23$ and $31$. Check for $1 \le i \le (p-1)/2$ that $(p + 1 - 2i) A_{2i-1} = 2i A_{2i}$. Then prove this equation from @prop:cycc-gleason-prange.
:::

::: exercise exr:cycc-lean-factor {level=2 lean=true}
In Lean 4 with Mathlib, prove that $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$ in `Polynomial (ZMod 2)`. Show first that $2 = 0$ in this ring.
:::
