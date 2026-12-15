---
title: RSA with small numbers
---

Alice wants to send Bob a secret number over the internet, where anyone can read the messages. Alice and Bob have never met, so they share no secret code. Can Bob tell the whole world how to encrypt a message for him, and still be the only one who can read it? In 1977 Ron Rivest, Adi Shamir and Leonard Adleman found a way. It uses only the theorems of this chapter, and it protects much of the traffic on the internet today.

## The scheme

Bob makes his lock and his secret in three steps.

1. He chooses two different primes $p$ and $q$, and computes $n = pq$ and $\varphi(n) = (p - 1)(q - 1)$.
2. He chooses an exponent $e$ with $\gcd(e, \varphi(n)) = 1$.
3. He computes the inverse $d$ of $e$ modulo $\varphi(n)$ (@prop:inverse-mod-n), with $1 \leq d < \varphi(n)$.

The pair $(n, e)$ is Bob's **public key**. He publishes it. The numbers $p$, $q$ and $d$ are his secret. To send a message $m$ with $0 \leq m < n$, Alice computes
$$ c = m^e \bmod n $$
and sends $c$. Bob computes $c^d \bmod n$, and the next proposition shows that this is $m$. This scheme is **RSA**, after the initials of its three inventors.

::: example ex:pc-rsa-small (A small RSA key)
Bob chooses $p = 61$ and $q = 53$. Then $n = 3233$ and $\varphi(n) = 60 \cdot 52 = 3120$. He chooses $e = 17$, which is prime and does not divide 3120. To find $d$, he runs Euclid's algorithm: $3120 = 183 \cdot 17 + 9$, $17 = 1 \cdot 9 + 8$ and $9 = 1 \cdot 8 + 1$. Backwards, $1 = 2 \cdot 3120 - 367 \cdot 17$, so $d \equiv -367 \equiv 2753 \pmod{3120}$. Check: $17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$.

Alice wants to send $m = 65$. She computes $65^{17} \bmod 3233 = 2790$ by square and multiply (@alg:modpow), and sends 2790. Bob computes $2790^{2753} \bmod 3233 = 65$. @fig:rsa-flow shows who knows what.
:::

::: figure fig:rsa-flow {fig=f1-rsa-flow width=0.95}
The RSA example. Bob publishes $(3233, 17)$. Alice encrypts $m = 65$ as $c = 65^{17} \bmod 3233 = 2790$, and sends it over the open channel, in the dashed box, where anyone can read it. Bob decrypts it with $d = 2753$. Only Bob knows the secret under his box: $p = 61$, $q = 53$ and $d$.
:::

## Why it works

::: proposition prop:pc-rsa-correct (RSA decrypts correctly)
Let $p \neq q$ be primes, $n = pq$, and $ed \equiv 1 \pmod{(p - 1)(q - 1)}$ with $e, d \geq 1$. Then $m^{ed} \equiv m \pmod{n}$ for each integer $m$.
:::

::: proof
Write $ed = 1 + k(p - 1)(q - 1)$ with $k \geq 0$. We first show $m^{ed} \equiv m \pmod{p}$, in two cases.

If $p \mid m$, then both sides are $\equiv 0 \pmod{p}$.

If $p \nmid m$, then $m^{p-1} \equiv 1 \pmod{p}$ by Fermat's little theorem (@thm:fermat-little). So
$$ m^{ed} = m \cdot \left(m^{p-1}\right)^{k(q-1)} \equiv m \cdot 1 = m \pmod{p} . $$
In the same way $m^{ed} \equiv m \pmod{q}$. So $m^{ed}$ and $m$ both solve the pair $x \equiv m \pmod{p}$, $x \equiv m \pmod{q}$. The primes $p$ and $q$ are coprime, so the uniqueness in @thm:chinese-remainder gives $m^{ed} \equiv m \pmod{pq}$.
:::

::: lean prop:pc-rsa-correct
:::

So Bob gets $c^d = (m^e)^d = m^{ed} \equiv m \pmod{n}$, and since $0 \leq m < n$, the remainder is $m$ itself. Bob's three steps and Alice's and Bob's computations are short programs. The power uses the package of @sec:fermat-euler.

```go file=examples/F1/rsa/rsa.go region=keygen
// NewKey makes a key from two different primes p and q and an exponent e. The
// secret exponent d is the inverse of e modulo (p-1)(q-1), so e must be
// coprime to (p-1)(q-1). NewKey does not check that p and q are prime.
func NewKey(p, q, e uint64) (Key, error) {
    phi := (p - 1) * (q - 1)
    d, ok := inverse(e, phi)
    if !ok {
        return Key{}, errors.New("rsa: e has no inverse modulo (p-1)(q-1)")
    }
    return Key{N: p * q, E: e, D: d}, nil
}
```

```go file=examples/F1/rsa/rsa.go region=crypt
// Encrypt turns a message 0 <= m < N into m^E mod N. Anyone can do this.
func (k Key) Encrypt(m uint64) uint64 { return modpow.Pow(m, k.E, k.N) }

// Decrypt turns c back into c^D mod N. Only the owner of D can do this.
func (k Key) Decrypt(c uint64) uint64 { return modpow.Pow(c, k.D, k.N) }
```

## Why it is believed to be safe

Everybody knows $n$ and $e$. To find $d$, an attacker needs $\varphi(n)$. If the attacker knows $\varphi(n) = n - p - q + 1$, then he knows $p + q$ and $pq$, and $p$ and $q$ are the roots of a quadratic equation. So finding $\varphi(n)$ is as hard as factoring $n$. For $n = 3233$ the trial division of @prop:pc-trial-division finds $61$ at once. For primes with 300 digits each, $n$ has about 600 digits, and no known method can factor it in a human lifetime. Nobody has proved that factoring is hard, however. The safety of RSA is a belief, based on the failure of many people to find a fast method. It is not a theorem.

::: pitfall pit:pc-rsa-toy
Do not use the scheme of this section, or the Go package, to protect real data. Small primes are found by trial division in a moment. Large primes are not enough either. If Alice sends the same short message twice, it gives the same $c$. If $m$ is small, then $m^e$ may be less than $n$, and an ordinary $e$-th root recovers $m$. Real systems add random padding to each message and follow published standards. The comment at the top of the Go package says the same.
:::

::: check chk:pc-rsa
1. Bob chooses $p = 5$, $q = 11$ and $e = 3$. Find $n$, $\varphi(n)$ and $d$. Encrypt $m = 2$, and decrypt the result.
2. Why must $e$ be coprime to $\varphi(n)$?
3. Why does the proof of @prop:pc-rsa-correct need the case $p \mid m$ apart? Give a message $m$ with $0 < m < 3233$ that is divisible by 61.
:::
