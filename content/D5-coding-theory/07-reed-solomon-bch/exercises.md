---
title: Exercises
---

::: exercise exr:rsb-list25 {level=1}
List the 25 codewords of $\operatorname{RS}_5[4, 2]$ with the points $1, 2, 3, 4$. How many have weight 3, and how many have weight 4?
:::

::: exercise exr:rsb-defining-157 {level=1}
Find the defining set and the check polynomial of the $[15, 7, 5]$ code of @ex:rsb-fifteen. Which distance does the BCH bound give for the subcode of its words of even weight?
:::

::: exercise exr:rsb-bytes {level=1}
Write each byte of $\operatorname{RS}_{256}[255, 223]$ as 8 bits. This is concatenation with the trivial $[8, 8, 1]$ code. Find the parameters and the distance bound of the binary code. How many wrong bits can it correct in the best case, if each byte is decoded as one letter?
:::

::: exercise exr:rsb-depth {level=1}
A channel makes bursts of at most 100 wrong bytes. Which depth of interleaving do we need for $\operatorname{RS}_{256}[255, 223]$, if each block of the interleaved code has at most one burst? Which burst length does depth 8 allow?
:::

::: exercise exr:rsb-shorten {level=2}
Let $2 \le k \le n$, and let $C$ be a GRS code of length $n$ and dimension $k$. Shorten $C$ at the last position (@def:hgol-shortened). Prove that the result is a GRS code of length $n - 1$ and dimension $k - 1$, and find its points and multipliers. Deduce that the codes $[28, 24]$ and $[32, 28]$ obtained by shortening $\operatorname{RS}_{256}[255, 251]$ have minimum distance 5.
:::

::: exercise exr:rsb-other-run {level=2}
Let $q \ge 3$, $n = q - 1$, $1 \le k < n$ and $b \in \mathbb{Z}$, and let $\alpha$ generate $\mathbb{F}_q^\times$. Prove that the cyclic code of length $n$ with the zeros $\alpha^b, \alpha^{b+1}, \dots, \alpha^{b+n-k-1}$ is a GRS code of dimension $k$ with the points $\alpha^i$ and the multipliers $\alpha^{-i(b-1)}$, for $0 \le i < n$.
:::

::: exercise exr:rsb-ternary {level=2}
Let $m$ be the order of $q$ modulo $n$. Prove that the BCH code over $\mathbb{F}_q$ with $b = 1$ and designed distance $\delta \le n$ has dimension at least
$$ n - m \Bigl( \delta - 1 - \Bigl\lfloor \frac{\delta - 1}{q} \Bigr\rfloor \Bigr) . $$
Compute both sides for $q = 3$, $n = 26$ and $\delta = 5$.
:::

::: exercise exr:rsb-simplex-concat {level=2}
1. Suppose that all nonzero words of the inner code have the same weight $d$. Prove that the concatenated code has minimum distance exactly $dD$. Find the parameters for $\operatorname{RS}_8[7, k]$ with the binary $[7, 3, 4]$ simplex code.
2. Let $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$, let the outer code be $\{(a, \omega a, \omega^2 a) : a \in \mathbb{F}_4\}$ and let the inner code be the trivial $[2, 2, 1]$ code over $\mathbb{F}_2$. Show that the minimum distance is greater than $dD$.
:::

::: exercise exr:rsb-interleaved-cyclic {level=2}
Let $C$ be a cyclic code of length $n$ with the generator polynomial $g(x)$. Prove that the interleaved code of $C$ of depth $I$ is cyclic of length $In$ with the generator polynomial $g(x^I)$.
:::

::: exercise exr:rsb-lean {level=2 lean=true}
In Lean 4 with Mathlib, let $F$ be a field and let $a$ be an injective map from `Fin n` to $F$. Prove that a polynomial $p$ over $F$ with $p(a_i) = 0$ for all $i$ and `p.natDegree < n` is zero. Use `Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero`. How does @thm:rsb-rs-mds follow from this?
:::

::: exercise exr:rsb-self-dual {level=3}
Let $q$ be a power of 2, and let $n = 2k \le q$ with $k \ge 1$. Prove that for all distinct points $\alpha_1, \dots, \alpha_n \in \mathbb{F}_q$ there is exactly one choice of nonzero multipliers $v_i$ with $v_i = u_i$ in @thm:rsb-grs-dual. Then the GRS code of dimension $k$ is self-dual. Which code is this for $n = q$?
:::

::: exercise exr:rsb-bch-step {level=3}
Let $\gcd(n, q) = 1$, let $C \ne \{0\}$ be a cyclic code of length $n$ over $\mathbb{F}_q$ with the defining set $T$, and let $a$ be coprime to $n$.

1. Suppose that $T$ contains $b, b + a, \dots, b + (\delta - 2)a$ modulo $n$, with $2 \le \delta \le n$. Prove that $C$ has minimum distance at least $\delta$.
2. Let $C$ be the binary cyclic code of length 17 with $T = \{1, 2, 4, 8, 9, 13, 15, 16\}$. Which bounds do the steps 1 and 3 give?
3. Use the words of even weight to prove $d \ge 5$ for this code.
:::

::: exercise exr:rsb-delsarte-bch {level=3}
Let $n = 2^m - 1$, let $\alpha$ generate $\mathbb{F}_{2^m}^\times$ and let $2t + 1 \le n$ with $t \ge 1$. Let $C$ be the binary BCH code of length $n$ with designed distance $2t + 1$.

1. Prove that $C^{\perp}$ consists of the words $(\operatorname{Tr} f(\alpha^i))_{0 \le i < n}$ with $f = a_1 x + a_3 x^3 + \dots + a_{2t-1} x^{2t-1}$ and $a_j \in \mathbb{F}_{2^m}$.
2. Show that for $t = 1$ all nonzero words of $C^{\perp}$ have weight $2^{m-1}$.
3. For $m = 4$ and $t = 3$ there are $2^{12}$ polynomials $f$, but $C^{\perp}$ has $2^{10}$ words. Find the polynomials $f$ that give the word 0.
:::

::: exercise exr:rsb-wozencraft {level=3}
Let $N = 2^m - 1$ and $0 < \omega < 1/2$, and take the inner codes of @eq:rsb-wozencraft.

1. Prove that at most $2^{2m h(\omega)}$ of the $N$ inner codes contain a nonzero word of weight at most $2m\omega$.
2. Let $0 < R < 1/2$ and $K = \lceil 2RN \rceil < N$. Prove @prop:rsb-justesen for the codes with the outer code $\operatorname{RS}_{2^m}[N, K]$.
:::

::: exercise exr:rsb-compute-bch {level=3 compute=true}
Compute with @alg:rsb-bch the dimension $k$ and the minimum distance $d$ of all binary BCH codes of length 15 and 31 with $b = 1$. For which designed distances is $d = \delta$? Then find a cyclic code of length 15, not $\{0\}$, whose longest run of exponents gives a bound smaller than $d$.
:::

::: exercise exr:rsb-paper {level=4 source=reedsolomon1960}
Reed and Solomon proposed a decoder by votes. The receiver takes every set of $k$ positions of the received word $y$, finds the polynomial of degree less than $k$ through these $k$ values, and gives it one vote. The polynomial with the most votes wins.

1. Let $f$ be the message, and let $y$ have $e$ errors. Prove that $f$ gets at least $\binom{n - e}{k}$ votes and that every other polynomial gets at most $\binom{e + k - 1}{k}$.
2. Deduce that the vote is correct for $e \le (n - k)/2$.
3. Count the sets for $n = 15$, $k = 5$ and for $n = 255$, $k = 223$. What does this say about the method?
4. In the paper, find which points the authors use, and which length and alphabet they get.
:::
