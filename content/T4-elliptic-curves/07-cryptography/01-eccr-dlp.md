---
title: Discrete logarithms on a curve
---

T1 built the [[diffie-hellman|Diffie-Hellman exchange]] on the powers of a primitive root modulo a prime $p$. Its security rests on the [[discrete-logarithm|discrete logarithm]]: from $g$ and $g^k$, find $k$. Any finite cyclic group gives the same problem. This section uses the group of points of an elliptic curve over a finite field, written additively.

## The problem

Let $E$ be an elliptic curve over $\mathbb{F}_q$, and let $G \in E(\mathbb{F}_q)$ have order $n$. The map $k \mapsto kG$ is a bijection from $\{0, 1, \dots, n - 1\}$ onto the cyclic subgroup $\langle G \rangle$. Powers $g^k$ become multiples $kG$, and products become sums.

::: definition def:eccr-dlp (Elliptic curve discrete logarithm)
Let $E$ be an elliptic curve over a finite field $\mathbb{F}_q$, let $G \in E(\mathbb{F}_q)$ be a point of order $n$, and let $Q \in \langle G \rangle$. The **elliptic curve discrete logarithm problem** is to find the integer $k$ with $0 \leq k < n$ and $Q = kG$. This $k$ is the discrete logarithm of $Q$ to the base $G$.
:::

The forward map is fast: @sec:eccr-scalar computes $kG$ with about $2 \log_2 k$ group operations. No method is known that inverts it for a general curve in time polynomial in $\log n$. @sec:eccr-attacks describes the methods that exist.

::: example ex:eccr-f101 (A curve over $\mathbb{F}_{101}$)
Take $E : y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$ and $G = (8, 4)$, a point since $8^3 + 8 + 1 = 521 \equiv 16 = 4^2$. For $2G$, the tangent has slope $\lambda = (3 \cdot 8^2 + 1)/(2 \cdot 4) = 193/8 \equiv 92/8$. The inverse of 8 is 38, since $8 \cdot 38 = 304 = 3 \cdot 101 + 1$. So $\lambda = 92 \cdot 38 \equiv 62$, and
$$ x(2G) = 62^2 - 2 \cdot 8 \equiv 91 , \qquad y(2G) = 62(8 - 91) - 4 \equiv 1 . $$
The chord through $G$ and $2G$ has slope $(1 - 4)/(91 - 8) = -3/83 \equiv 17$, and gives $3G = (89, 33)$. The tangent at $3G$ has slope $29/66 \equiv 54$, and gives $6G = (11, 38)$.

The point $G$ has order 105. Indeed $105G = O$, while $35G$, $21G$ and $15G$ are not $O$. So 105 divides $\#E(\mathbb{F}_{101})$. Hasse's bound (@thm:ecff-hasse) gives $\#E(\mathbb{F}_{101}) \leq 102 + 2\sqrt{101} < 123$, so $\#E(\mathbb{F}_{101}) = 105$ and $G$ generates the group.
:::

The multiples of $G$ visit all 105 points, in an order that looks random (@fig:eccr-opening). The point $Q = (64, 66)$ is $47G$, but nothing in the coordinates says so.

## The exchange

The exchange of T1 carries over word for word.

::: definition def:eccr-ecdh (Elliptic curve Diffie-Hellman)
Alice and Bob agree in public on a curve $E$ over $\mathbb{F}_q$ and a point $G$ of order $n$. Alice picks a secret integer $a$ with $1 \leq a < n$ and sends $A = aG$. Bob picks a secret $b$ and sends $B = bG$. Alice computes $aB$ and Bob computes $bA$. This is the **elliptic curve Diffie-Hellman** exchange, and the common point $K = abG$ is the shared key.
:::

The two results agree because $aB = a(bG) = (ab)G = b(aG) = bA$, by the rules of multiples in an abelian group. In practice the key is the $x$-coordinate of $K$, fed into a hash function. @fig:eccr-exchange shows who knows what.

::: figure fig:eccr-exchange {fig=t4-eccr-exchange width=0.9}
The exchange on $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$ with $G = (8, 4)$. Alice keeps $a = 6$ and sends $A = (11, 38)$; Bob keeps $b = 11$ and sends $B = (93, 84)$. Each multiplies what arrives by the secret kept, and both get $K = 66G = (32, 28)$. The middle line lists what an eavesdropper sees: the curve, $G$, $A$ and $B$.
:::

::: example ex:eccr-toy-exchange (The exchange by hand)
On the curve of @ex:eccr-f101, Alice takes $a = 6$ and sends $A = 6G = (11, 38)$. Bob takes $b = 11$ and sends $B = 11G = (93, 84)$. Alice computes $6B$ along $6 = 110_2$:

1. $2B$: the slope is $(3 \cdot 93^2 + 1)/(2 \cdot 84) \equiv 92/67 \equiv 92 \cdot 98 \equiv 27$, and $2B = (38, 88)$.
2. $3B = 2B + B$: the slope is $(84 - 88)/(93 - 38) \equiv 97/55 \equiv 97 \cdot 90 \equiv 44$, and $3B = (88, 35)$.
3. $6B = 2(3B)$: the slope is $(3 \cdot 88^2 + 1)/70 \equiv 3/70 \equiv 3 \cdot 13 = 39$, and $6B = (32, 28)$.

Bob computes $11A$ and also gets $(32, 28)$. Both have found $66G$, and neither has learned the other's secret.
:::

An eavesdropper, Eve, sees $E$, $G$, $A$ and $B$, and wants $abG$. If she can solve the discrete logarithm problem, she finds $a$ from $A$ and computes $aB$. Whether there is a faster way to get $abG$ from $A$ and $B$ is not known in general.

Why move from $(\mathbb{Z}/p\mathbb{Z})^\times$ to curves? In $(\mathbb{Z}/p\mathbb{Z})^\times$, sieve methods find discrete logarithms in subexponential time, so $p$ must have thousands of bits. Such a time is slower than any power of $\log p$ but faster than any power of $p$ (@eq:eccr-subexp). Miller observed that the sieve has no known analogue on a general curve [@miller1986]. Koblitz made the same proposal independently [@koblitz1987]. So a curve group of about $2^{256}$ elements gives the security of a much larger multiplicative group (@sec:eccr-attacks).

The package `examples/T4/ecc` has a toy version of the exchange. Its group `Toy` is a curve over $\mathbb{F}_p$ with $p = 2^{61} - 1$, whose group order is a prime $N$ near $2^{61}$. Each party keeps a secret $d$, publishes $dG$, and takes the $x$-coordinate of $d$ times the other public key as the shared key.

```go file=examples/T4/ecc/toy.go region=ecdh
// Public is the public key dG of the secret d.
func (g Group) Public(d *big.Int) Point { return g.Mul(d, g.G) }

// Shared is the x-coordinate of dQ, the key that the owner of d shares
// with the owner of the public key Q. It is not secure in the toy group.
func (g Group) Shared(d *big.Int, Q Point) *big.Int { return g.Mul(d, Q).X }
```

This toy exchange is not secure. The rho method of @sec:eccr-attacks finds a secret in about $2^{31}$ steps, and the code takes more time for some secrets than for others.

::: pitfall
The base point must have large prime order, or a large prime factor in its order. On the curve of @ex:eccr-f101 the point $(0, 1)$ is $55G$, of order $105/\gcd(55, 105) = 21$. An exchange based on $(0, 1)$ has only 21 possible keys.
:::

::: check chk:eccr-dlp
1. On $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$, compute $2(0, 1)$ by the tangent rule.
2. In the exchange, which of $E$, $G$, $a$, $b$, $A$, $B$, $K$ does Eve see?
3. Bob sends $B = (93, 84)$ and Alice's secret is $a = 6$. If Eve learned $b = 11$, how would she get $K$?
:::
