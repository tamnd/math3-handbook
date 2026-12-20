---
title: Attacks on the discrete logarithm
---

How hard is the problem of @def:eccr-dlp? This section gives the methods that work in any group, a method that uses the factors of the group order, and two special attacks. Together they explain the key sizes in use.

## Square-root methods

Trying $k = 0, 1, 2, \dots$ in turn takes up to $n$ group operations. [[baby-step-giant-step|Baby steps and giant steps]] (@alg:ord-bsgs) cut this to about $2\sqrt{n}$. Let $m = \lceil \sqrt{n} \rceil$. Store the baby steps $jG$ for $0 \leq j < m$. Then compute the giant steps $Q - i(mG)$ for $i = 0, 1, \dots$ until one of them is a stored point $jG$. Then $Q = (im + j)G$. Every $k < n$ has the form $im + j$ with $0 \leq i, j < m$, so a match occurs. The method stores $m$ points.

Pollard's [[pollard-rho|rho method]] needs almost no memory. Split the points into three sets $S_0$, $S_1$, $S_2$ by the residue of the $x$-coordinate modulo 3. Define a walk by
$$ f(R) = R + G \text{ on } S_0 , \qquad f(R) = 2R \text{ on } S_1 , \qquad f(R) = R + Q \text{ on } S_2 , $$
with $f(O) = G$. Each term of $R_0 = G$, $R_{i+1} = f(R_i)$ has the form $R_i = a_iG + b_iQ$, with $a_i$, $b_i$ updated along the way. The group is finite, so the walk repeats: $R_i = R_j$ with $i < j$. Then $(a_i - a_j)G = (b_j - b_i)Q = k(b_j - b_i)G$, a congruence for $k$ modulo $n$. @prop:prt-rho-birthday shows how to detect the repeat while storing only two points.

::: example ex:eccr-rho (Rho on the curve over $\mathbb{F}_{101}$)
Take $G = (8, 4)$ of order 105 on $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$, and $Q = (64, 66)$. The walk from $R_0 = G$ has 13 terms before the cycle and a cycle of 15 terms (@fig:eccr-rho). The first repeat is $R_{28} = R_{13} = (66, 97)$, with
$$ R_{13} = 37G + 41Q , \qquad R_{28} = 4G + 35Q . $$
So $33G = -6Q$, and $6k \equiv -33 \equiv 72 \pmod{105}$. Here $\gcd(6, 105) = 3$ divides 72, so $2k \equiv 24 \pmod{35}$ and $k \equiv 12 \pmod{35}$. Of the three candidates 12, 47 and 82, a check finds $47G = Q$.
:::

::: figure fig:eccr-rho {fig=t4-eccr-rho width=0.8}
The rho walk of @ex:eccr-rho, from $R_0 = G$. The tail has the 13 points $R_0, \dots, R_{12}$, and the loop has the 15 points $R_{13}, \dots, R_{27}$. The next step returns to $R_{13} = (66, 97)$, which closes the loop and gives the shape of the Greek letter rho.
:::

How long is the tail and the loop? For a walk given by a random map the answer is about $\sqrt{n}$.

::: theorem thm:eccr-rho-bound (The length of a random walk)
Let $S$ be a set of $n$ elements and $x_0 \in S$. Choose a map $f : S \to S$ uniformly at random among all $n^n$ maps, and let $T$ be the number of distinct terms of $x_0, f(x_0), f(f(x_0)), \dots$. Then
$$ \mathbb{E}[T] = \sum_{k=1}^{n} \prod_{i=1}^{k-1} \left(1 - \frac{i}{n}\right) = \sqrt{\frac{\pi n}{2}} + O(1) . $$
:::

The sum comes from the fact that the first $k$ terms are distinct with probability $\prod_{i<k} (1 - i/n)$, as in @prop:prt-rho-birthday. Random maps are treated in [@knuth1997, Section 3.1]. The sum is Knuth's function $Q(n)$, and its asymptotic is in [@knuth1968, Section 1.2.11.3]. The walk $f$ of the rho method is not a random map. Experiments show that walks of this kind come close to one, though the three-set walk is somewhat slower. So rho needs about $1.25\sqrt{n}$ steps and constant memory.

## Pohlig and Hellman

If $n$ has small prime factors, the problem splits into problems in subgroups of prime order [@pohlig1978].

::: proposition prop:eccr-pohlig-hellman (Pohlig-Hellman reduction)
Let $G$ have order $n$, let $Q = kG$, and let $q^e$ be the exact power of a prime $q$ that divides $n$. Write $k \equiv k_0 + k_1q + \dots + k_{e-1}q^{e-1} \pmod{q^e}$ with $0 \leq k_j < q$, and put $H = (n/q)G$. Then $H$ has order $q$, and for $j = 0, 1, \dots, e - 1$,
$$ \frac{n}{q^{j+1}} \left( Q - (k_0 + k_1q + \dots + k_{j-1}q^{j-1})G \right) = k_jH . $$
So $k \bmod q^e$ follows from $e$ discrete logarithms in $\langle H \rangle$, and $k \bmod n$ follows from these residues for all $q \mid n$ by the Chinese remainder theorem.
:::

The proof is @exr:eccr-pohlig-proof. With baby steps and giant steps in each subgroup, the cost is about $\sum e_i (\log_2 n + 2\sqrt{q_i})$ operations, over the prime powers $q_i^{e_i}$ of $n$. The problem is only as hard as the largest prime factor of $n$, so in practice $n$ is prime.

::: example ex:eccr-pohlig (Pohlig-Hellman in a group of order 105)
On the curve of @ex:eccr-f101, take $Q = (6, 83)$. Here $105 = 3 \cdot 5 \cdot 7$, and every exponent is 1, so $(105/q)Q = k_0 (105/q)G$ for $q = 3, 5, 7$.

- $q = 3$: $35G = (28, 93)$ and $35Q = (28, 93)$, so $k \equiv 1 \pmod 3$.
- $q = 5$: $21G = (46, 76)$ and $21Q = (86, 34) = 2 \cdot 21G$, so $k \equiv 2 \pmod 5$.
- $q = 7$: $15G = (57, 44)$ and $15Q = (72, 96) = 3 \cdot 15G$, so $k \equiv 3 \pmod 7$.

The Chinese remainder theorem gives $k = 52$, and indeed $52G = (6, 83)$.
:::

## Special curves and key sizes

Two kinds of curve have faster attacks. A bilinear map, the Weil pairing, sends $\langle G \rangle$ into the multiplicative group of $\mathbb{F}_{q^r}$, where, for $n$ prime to $q$, $r$ is the least integer with $n \mid q^r - 1$. When $r$ is small, sieve methods in $\mathbb{F}_{q^r}^\times$ solve the problem; this is the MOV attack. A supersingular curve over $\mathbb{F}_p$ with $p \geq 5$ has $p + 1$ points (@sec:ecff-supersingular), so $n \mid p^2 - 1$ and $r \leq 2$. A curve over $\mathbb{F}_p$ with exactly $p$ points is called anomalous, and a $p$-adic lift solves its discrete logarithms in polynomial time. For example $y^2 = x^3 + x + 1$ has exactly 97 points over $\mathbb{F}_{97}$. Both attacks are in [@washington2008, Chapter 5], and standard curves avoid both cases.

For the multiplicative group of a finite field, the index calculus combines [[smooth-number|smooth]] numbers into discrete logarithms in subexponential time. For a general curve over $\mathbb{F}_p$ no such method is known [@miller1986]. So the best attacks on a curve group of prime order $n$ take about $\sqrt{n}$ steps, and a curve of 256 bits gives $2^{128}$ steps.

RSA (@prop:pc-rsa-correct) is broken by factoring $n$, and the number field sieve factors in subexponential time. So an RSA modulus must be much longer than a curve for the same work. @fig:eccr-key-sizes compares the sizes of the NIST table.

::: figure fig:eccr-key-sizes {fig=t4-eccr-key-sizes width=0.9}
Key sizes in bits for the same security, on a logarithmic scale [@barker2020]. The security levels are 80, 112, 128, 192 and 256 bits. For them an RSA modulus needs 1024, 2048, 3072, 7680 and 15360 bits. A curve group needs at least 160, 224, 256, 384 and 512 bits. The curve sizes are twice the security level, from the $\sqrt{n}$ steps of rho.
:::

## Choosing a curve

The attacks give a list of tests for a curve over $\mathbb{F}_p$ and its base point $G$.

1. Count the points, by Schoof's algorithm or by complex multiplication. Require $\#E(\mathbb{F}_p) = hn$ with $n$ prime and the cofactor $h$ small. Then Pohlig-Hellman gains nothing, and rho needs about $\sqrt{n}$ steps.
2. Require $n \nmid p^r - 1$ for all small $r$, against the MOV attack.
3. Require $\#E(\mathbb{F}_p) \neq p$, against the anomalous attack.
4. Take $G = hR$ for a point $R$, and try another $R$ if $G = O$. Then $G$ has order $n$, since $n$ is prime.

The curve of @ex:eccr-f101 fails the first test. Its order $105 = 3 \cdot 5 \cdot 7$ has no large prime factor, and @ex:eccr-pohlig solves its logarithms through three small problems. P-256 has cofactor 1, and Curve25519 has cofactor 8 (@sec:eccr-ecdsa).

::: check chk:eccr-attacks
1. A curve group has prime order $n \approx 2^{160}$. About how many group operations and how many stored points does baby steps and giant steps need?
2. Run Pohlig-Hellman on a group of order $2^{10} \cdot q$, with $q$ prime. How many logarithms in a group of order 2 does it solve, and how many in a group of order $q$?
3. Why does a check like $47G = Q$ end @ex:eccr-rho?
:::
