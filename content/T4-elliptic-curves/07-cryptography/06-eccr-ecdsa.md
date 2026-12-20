---
title: Signatures
---

A signature lets anyone check that a message came from the holder of a secret, without learning the secret. The scheme in wide use on curves is a variant of ElGamal's signature, standardised by NIST [@fips1864].

## The algorithm

Fix a curve $E$ over $\mathbb{F}_p$ and a point $G$ of prime order $N$. A message is first hashed to an integer $h$ modulo $N$; for the toy groups in Go, $h$ is SHA-256 of the message reduced modulo $N$. For a point $R$, read $x(R)$ as an integer in $[0, p - 1]$.

::: definition def:eccr-ecdsa (ECDSA)
In the **elliptic curve digital signature algorithm**, the secret key is an integer $d$ with $1 \leq d < N$ and the public key is $Q = dG$.

1. To sign $h$, choose a nonce $k$ at random with $1 \leq k < N$. Put $r = x(kG) \bmod N$ and $s = k^{-1}(h + rd) \bmod N$. If $r = 0$ or $s = 0$, choose a new $k$. The signature is $(r, s)$.
2. To verify $(r, s)$ on $h$, check that $1 \leq r, s < N$. Put $w = s^{-1} \bmod N$, $u_1 = hw \bmod N$ and $u_2 = rw \bmod N$. Accept when $X = u_1 G + u_2 Q$ is affine and $x(X) \bmod N = r$.
:::

::: proposition prop:eccr-ecdsa-correct (Signatures verify)
A signature $(r, s)$ made by @def:eccr-ecdsa with the secret $d$ passes verification with the public key $Q = dG$.
:::

The proof is @exr:eccr-ecdsa-proof. Only the holder of $d$ can produce $s$, as far as anyone knows: a forger must in effect solve the discrete logarithm.

::: example ex:eccr-ecdsa-small (A signature over $\mathbb{F}_{97}$)
Take $y^2 = x^3 + x + 4$ over $\mathbb{F}_{97}$. It has 89 points, and 89 is prime, so $G = (0, 2)$ has order $N = 89$. Let $d = 13$, so $Q = 13G = (41, 75)$.

To sign $h = 50$ with $k = 20$: $kG = (61, 58)$, so $r = 61$. Then $k^{-1} = 49$, since $20 \cdot 49 = 980 = 11 \cdot 89 + 1$. So $s = 49(50 + 61 \cdot 13) = 49 \cdot 843 \equiv 49 \cdot 42 = 2058 \equiv 11 \pmod{89}$. The signature is $(61, 11)$.

To verify: $w = 11^{-1} = 81$, since $11 \cdot 81 = 891 = 10 \cdot 89 + 1$. Then $u_1 = 50 \cdot 81 \bmod 89 = 45$ and $u_2 = 61 \cdot 81 \bmod 89 = 46$. Now $45G = (4, 13)$ and $46Q = (38, 20)$, and their sum is $(61, 58)$. Its $x$-coordinate is $61 = r$, so the signature passes.
:::

## The nonce

The nonce $k$ must be secret, random and new for each signature. If it leaks, then $d = (sk - h)/r$ modulo $N$. If it repeats, it leaks.

::: proposition prop:eccr-nonce-reuse (A repeated nonce gives the key)
Let $(r, s_1)$ and $(r, s_2)$ be signatures on $h_1$ and $h_2$ made with the same secret $d$ and the same nonce $k$, where $h_1 \not\equiv h_2 \pmod{N}$. Then $s_1 \not\equiv s_2$, and
$$ k \equiv \frac{h_1 - h_2}{s_1 - s_2}, \qquad d \equiv \frac{s_1 k - h_1}{r} \pmod{N}. $$ {#eq:eccr-nonce}
:::

::: proof
The same $k$ gives the same $r$. By the definition, $s_1 k \equiv h_1 + rd$ and $s_2 k \equiv h_2 + rd$ modulo $N$. Subtract: $(s_1 - s_2)k \equiv h_1 - h_2 \not\equiv 0$. So $s_1 \not\equiv s_2$, and as $N$ is prime we may divide, which gives $k$. Then $rd \equiv s_1 k - h_1$, and $r \not\equiv 0$, which gives $d$.
:::

This is not a remote danger. In 2010 the signing keys of a games console were recovered this way, because its software used the same $k$ for every signature. Implementations now derive $k$ from $d$ and $h$ by a hash, so it is fixed per message but unpredictable.

## Curves in use

Two curves carry most of the elliptic curve traffic today.

The curve P-256 of NIST is $y^2 = x^3 - 3x + b$ over $\mathbb{F}_p$ with
$$ p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, $$ {#eq:eccr-p256}
and a fixed $b$ of 256 bits [@fips1864]. The group $E(\mathbb{F}_p)$ has prime order $n$, so the cofactor is 1. The choice $a = -3$ saves a multiplication in the doubling formula of @eq:eccr-jacobian-double. The special shape of $p$ makes reduction modulo $p$ cheap.

Curve25519 of Bernstein is $y^2 = x^3 + 486662x^2 + x$ over $\mathbb{F}_p$ with $p = 2^{255} - 19$ [@bernstein2006]. It is in Montgomery form, made for the ladder of @sec:eccr-scalar with $x$-coordinates only. Its group has $8\ell$ points, where
$$ \ell = 2^{252} + 27742317777372353535851937790883648493 $$ {#eq:eccr-25519}
is prime, and the base point has $x = 9$ and order $\ell$. Its constants were chosen by a public rule, the least $A$ with the needed properties. This answers the doubt that hangs over curves whose constants come from an unexplained seed.

A point need not be sent in full. Given $x$, the equation fixes $y^2 = c$ with $c = x^3 + ax + b$, so $y$ is one of two square roots. They are $y$ and $p - y$, one even and one odd. So $x$ and the parity of $y$ determine the point, in 32 bytes and one bit in place of 64 bytes. For P-256, $p \equiv 3 \pmod 4$, and the receiver finds a root as
$$ z = c^{(p + 1)/4} \bmod p . $$ {#eq:eccr-sqrt}
Indeed $c$ is a square, so $c^{(p - 1)/2} = 1$ by [[euler-criterion|Euler's criterion]] (@thm:qres-euler-criterion), and $z^2 = c \cdot c^{(p - 1)/2} = c$. The receiver keeps $z$ or $p - z$, the one with the parity that was sent. For the base point of P-256 the root $z$ is $y$ itself, which is odd.

Here is the toy version in Go. Its group is a curve over the 61-bit prime $2^{61} - 1$, with a prime number of points.

```go file=examples/T4/ecc/toy.go region=ecdsa
// Sign signs the hash h with the secret d and the nonce k, which must be
// random in [1, N - 1] and never used twice: r = x(kG) mod N and
// s = (h + rd)/k mod N.
func (g Group) Sign(d, h, k *big.Int) (Signature, error) {
    r := new(big.Int).Mod(g.Mul(k, g.G).X, g.N)
    s := new(big.Int).Mul(r, d)
    s.Add(s, h).Mul(s, new(big.Int).ModInverse(k, g.N)).Mod(s, g.N)
    if r.Sign() == 0 || s.Sign() == 0 {
        return Signature{}, ErrBadNonce
    }
    return Signature{r, s}, nil
}

// Verify checks a signature of h for the public key Q: with w = 1/s,
// the point (hw)G + (rw)Q must have x-coordinate r modulo N.
func (g Group) Verify(Q Point, h *big.Int, sig Signature) bool {
    if sig.R.Sign() <= 0 || sig.R.Cmp(g.N) >= 0 || sig.S.Sign() <= 0 || sig.S.Cmp(g.N) >= 0 {
        return false
    }
    w := new(big.Int).ModInverse(sig.S, g.N)
    u1 := new(big.Int).Mul(h, w)
    u2 := new(big.Int).Mul(sig.R, w)
    X, err := g.E.Add(g.Mul(u1, g.G), g.Mul(u2, Q))
    if err != nil || X.Inf {
        return false
    }
    return new(big.Int).Mod(X.X, g.N).Cmp(sig.R) == 0
}
```

::: pitfall pit:eccr-toy-not-secure (The toy code is not secure)
The toy group in Go is NOT SECURE. Its order is near $2^{61}$, so the rho method of @sec:eccr-attacks finds a key in about $2^{31}$ steps, a few minutes on a laptop. The code also leaks timing and takes the nonce from the caller. Use it to check the formulas, never to sign anything.
:::

::: check chk:eccr-ecdsa
1. In @ex:eccr-ecdsa-small, check that $s = 11$ from $k^{-1} = 49$, $h = 50$, $r = 61$ and $d = 13$.
2. Why does verification reject $s = 0$, and what would $w$ be?
3. Two signatures with the same $r$ appear under one public key. What should one suspect?
:::
