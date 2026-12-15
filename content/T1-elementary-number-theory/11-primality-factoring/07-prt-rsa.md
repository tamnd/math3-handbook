---
title: RSA revisited
---

F1 built RSA from Fermat's theorem (@prop:pc-rsa-correct). A key is $n = pq$ for primes $p \neq q$, a public exponent $e$, and a secret $d$ with $ed \equiv 1 \pmod{(p - 1)(q - 1)}$. A message $m$ is sent as $c = m^e \bmod n$, and $m = c^d \bmod n$. This chapter supplies what F1 assumed: a way to find large primes, a fast decryption, and an account of what breaks the scheme.

## Making keys

A modulus of 2048 bits needs two primes of 1024 bits. By the prime number theorem of Chapter 10, a random number near $2^{1024}$ is prime with chance about $1/(1024 \log 2) \approx 1/710$, so a random odd number is prime with chance about $1/355$. A program draws random odd numbers of 1024 bits, discards those with a small prime factor, and runs @alg:prt-miller-rabin on the rest. With $t$ rounds, @thm:prt-miller-rabin bounds the chance that a composite passes by $4^{-t}$. The package `rsa` takes $e = 65537$ and the primes with $p \not\equiv 1 \pmod e$, so that $\gcd(e, (p - 1)(q - 1)) = 1$.

## Decryption with the Chinese remainder theorem

The owner of the key knows $p$ and $q$, and can compute modulo each of them separately.

::: proposition prop:prt-rsa-crt (Decryption by the Chinese remainder theorem)
Let $n = pq$ with primes $p \neq q$, let $d_p = d \bmod (p - 1)$ and $d_q = d \bmod (q - 1)$, and let $q' = q^{-1} \bmod p$. For $c$, let
$$
m_1 = c^{d_p} \bmod p, \qquad m_2 = c^{d_q} \bmod q, \qquad h = q'(m_1 - m_2) \bmod p .
$$
Then $m = m_2 + hq$ is $c^d \bmod n$.
:::

::: proof
If $p \nmid c$, then $c^{p-1} \equiv 1 \pmod p$, and $d \equiv d_p \pmod{p - 1}$ gives $c^d \equiv c^{d_p} \pmod p$. If $p \mid c$, both sides are 0. So $c^d \equiv m_1 \pmod p$, and likewise $c^d \equiv m_2 \pmod q$. Now $m \equiv m_2 \pmod q$, and $m \equiv m_2 + q q'(m_1 - m_2) \equiv m_1 \pmod p$. Also $0 \leq m \leq (q - 1) + (p - 1)q = n - 1$. By @thm:zn-crt-map, $m = c^d \bmod n$.
:::

::: algorithm alg:prt-rsa-crt (RSA decryption by the Chinese remainder theorem)
1. given $c$ and the secret $p$, $q$, $d_p$, $d_q$ and $q'$
2. let $m_1 = c^{d_p} \bmod p$ and $m_2 = c^{d_q} \bmod q$
3. let $h = q'(m_1 - m_2) \bmod p$
4. return $m_2 + hq$
:::

```go file=examples/T1/rsa/rsa.go region=crt
// DecryptCRT returns c^D mod N with two powers of half the size:
// m1 = c^DP mod P and m2 = c^DQ mod Q. Garner's form of the Chinese
// remainder theorem joins them: m = m2 + Q h with h = QInv (m1 - m2) mod P.
func (k *Key) DecryptCRT(c *big.Int) *big.Int {
    m1 := new(big.Int).Exp(c, k.DP, k.P)
    m2 := new(big.Int).Exp(c, k.DQ, k.Q)
    h := new(big.Int).Sub(m1, m2)
    h.Mul(h, k.QInv).Mod(h, k.P)
    return h.Mul(h, k.Q).Add(h, m2)
}
```

For the key of @ex:pc-rsa-small, with $p = 61$, $q = 53$, $d = 2753$ and $c = 2790$, we get $d_p = 53$, $d_q = 49$ and $q' = 38$. Then $m_1 = 2790^{53} \bmod 61 = 4$, $m_2 = 2790^{49} \bmod 53 = 12$, $h = 38 \cdot (4 - 12) \bmod 61 = 1$, and $m = 12 + 53 = 65$, the message of F1.

By @prop:prt-power-cost, a power costs about the cube of the number of digits. Each of the two powers has half the digits and an exponent of half the length, so it costs about $1/8$ of the full power, and the two cost $1/4$. @fig:prt-rsa-crt compares the two ways. In Go at 2048 bits, one decryption takes 9.1 ms the plain way and 3.1 ms with the Chinese remainder theorem. The gain is about 3, a little less than the count predicts.

::: figure fig:prt-rsa-crt {fig=t1-prt-rsa-crt width=0.95}
Two ways to decrypt. Top: one power $c^d \bmod n$, with a modulus and an exponent of $2k$ bits, at cost 1. Bottom: two powers $c^{d_p} \bmod p$ and $c^{d_q} \bmod q$ with $k$ bits each, at cost $1/8 + 1/8$, joined by the Chinese remainder theorem.
:::

## What breaks RSA

Anyone who factors $n$ can compute $d$, as Bob did in F1. The sections above give several ways to fail.

- Close primes. If $|p - q| < 2n^{1/4}$, Fermat's method factors $n$ at once (@prop:prt-fermat-factor).
- Smooth $p - 1$. Pollard's method finds $p$ (@prop:prt-pollard-p-1). Random primes of 1024 bits are safe from it with high probability.
- Shared primes. If two keys $n_1$ and $n_2$ share a prime, then $\gcd(n_1, n_2)$ reveals it, in a moment. Devices with poor random numbers have made such keys.
- Small messages. With $e = 3$ and $m < n^{1/3}$, $c = m^3$ as an integer, and its cube root is $m$. Real systems pad each message with random bits (@pit:pc-rsa-toy).

The largest threat is a machine of a new kind. In 1994 Shor found an algorithm that factors $n$ in a time polynomial in its number of digits on a quantum computer [@shor1997]. It finds the order of a unit modulo $n$, and the order gives a factor, much as in @exr:prt-order-factor. No quantum computer yet comes near the size this needs. Still, in August 2024 NIST published FIPS 203, a standard for the exchange of keys that rests on lattices instead of factoring [@fips203].

::: check chk:prt-rsa
1. Check $d_p$, $d_q$ and $q'$ in the example above.
2. The keys $3233$ and $4087$ share a prime. Find it, and factor both keys.
3. Why can only the owner of the key decrypt with @alg:prt-rsa-crt?
:::
