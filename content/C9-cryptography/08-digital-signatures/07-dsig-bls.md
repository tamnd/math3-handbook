---
title: Short signatures from pairings
---

A Schnorr signature is a pair $(R, s)$, and an RSA signature is a number as long as $N$. Boneh, Lynn and Shacham found a signature that is one element of a group [@bls2004]. Its check needs a pairing, the tool of Section 7.6. The same check also tests many signatures at once, after they are added into one.

## Pairings and the scheme

We write the groups multiplicatively, as in Chapter 6. Let $\mathbb{G}$ be a group of prime order $q$ with a generator $g$. A symmetric pairing on $\mathbb{G}$ is an efficient map $\hat e \colon \mathbb{G} \times \mathbb{G} \to \mathbb{G}_T$ into a group $\mathbb{G}_T$ of order $q$ with two properties.

1. It is bilinear: $\hat e(u^a, v^b) = \hat e(u, v)^{ab}$ for all $u, v \in \mathbb{G}$ and all integers $a, b$.
2. It is nondegenerate: $\hat e(g, g) \ne 1$.

Section 7.6 builds such a pairing from the Weil pairing and a distortion map on a supersingular curve (@prop:eccp-modified-pairing). Two facts follow from the properties. First, $\hat e(g, g)$ has order $q$, since $q$ is prime. So for $v = g^b \ne 1$ the map $u \mapsto \hat e(u, v)$ is one to one: if $u = g^a$ and $\hat e(u, v) = \hat e(g, g)^{ab} = 1$, then $q$ divides $ab$ and so $a$, and $u = 1$. Second, the decisional problem of @def:dlgc-ddh is easy in $\mathbb{G}$: the triple $(g^a, g^b, g^c)$ has $c \equiv ab$ if and only if $\hat e(g^a, g^b) = \hat e(g^c, g)$. The computational problem of @def:dlgc-cdh can still be hard, and the scheme rests on it.

::: definition def:dsig-bls (BLS signature)
Let $\mathrm{Gen}_{\hat e}$ output $(\mathbb{G}, q, g, \hat e)$ with a symmetric pairing, and let $H$ map $\{0,1\}^*$ to $\mathbb{G}$. The **BLS signature** scheme has these algorithms.

1. $\mathrm{Gen}$ draws a uniform $x \in \mathbb{Z}/q\mathbb{Z}$ and outputs $pk = g^x$ and $sk = x$.
2. $\mathrm{Sign}_{sk}(m) = H(m)^x$.
3. $\mathrm{Vrfy}_{pk}(m, \sigma) = 1$ if and only if $\hat e(\sigma, g) = \hat e(H(m), pk)$.
:::

The scheme is correct by bilinearity: $\hat e(H(m)^x, g) = \hat e(H(m), g)^x = \hat e(H(m), g^x)$. By the first fact, $u \mapsto \hat e(u, g)$ is one to one, so $H(m)^x$ is the only valid signature on $m$. A scheme with unique signatures that is unforgeable is also unforgeable in the strong form of @def:dsig-unforgeable, since a new valid signature on an old message does not exist.

::: theorem thm:dsig-bls (BLS signatures are unforgeable)
Let $H$ be a random oracle with uniform values in $\mathbb{G}$. Let $\mathcal{A}$ be an adversary against the scheme of @def:dsig-bls that makes at most $q_H$ hash queries and $q_S$ signing queries, and put $Q = q_H + q_S + 1$. Then there is an algorithm $\mathcal{B}$ for the computational Diffie-Hellman problem in $\mathbb{G}$ that runs $\mathcal{A}$ once and computes at most $2Q$ powers in $\mathbb{G}$, with
$$ \mathrm{Adv}_{\mathrm{BLS}}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B}) . $$ {#eq:dsig-bls}
:::

::: proof
The proof has the plan of @thm:dsig-fdh. Put $\mathcal{A}$ in the normal form $\mathcal{A}'$ of that proof: it makes at most $Q$ distinct hash queries $m_1, m_2, \ldots$, and it asks $H(m)$ before a signing query on $m$ and before its output. $\mathcal{B}$ gets $(g, g^a, g^b)$. It draws $j$ uniformly from $\{1, \ldots, Q\}$ and runs $\mathcal{A}'$ on $pk = g^a$.

1. For the hash query $m_i$ with $i \ne j$, it draws a uniform $r_i \in \mathbb{Z}/q\mathbb{Z}$ and answers $g^{r_i}$. For $m_j$ it answers $g^b$.
2. For a signing query on $m_i$ with $i \ne j$, it answers $(g^a)^{r_i}$. For a signing query on $m_j$, it stops and fails.
3. If $\mathcal{A}'$ outputs $(m_j, \sigma^*)$, then $\mathcal{B}$ outputs $\sigma^*$.

The key $g^a$ has the law of a real key. The hash values $g^{r_i}$ and $g^b$ are independent and uniform in $\mathbb{G}$, because $g$ generates $\mathbb{G}$. The signing answers are right: $(g^a)^{r_i} = (g^{r_i})^a = H(m_i)^a$. So until $\mathcal{B}$ stops, $\mathcal{A}'$ sees the real game, and nothing that it sees depends on $j$. As in the proof of @thm:dsig-fdh, $\mathcal{A}'$ wins with $m^* = m_j$ with probability $\mathrm{Adv}_{\mathrm{BLS}}(\mathcal{A})/Q$, and then $\mathcal{B}$ did not stop. In that case $\hat e(\sigma^*, g) = \hat e(g^b, g^a) = \hat e(g^{ab}, g)$, and since $u \mapsto \hat e(u, g)$ is one to one, $\sigma^* = g^{ab}$. Each hash query and each signing query costs $\mathcal{B}$ at most one power.
:::

No error term appears here, unlike in @eq:dsig-fdh, because every element of $\mathbb{G}$ is a power of $g$. The loss $Q$ can be lowered to about $q_S$ by Coron's method, as for the full-domain hash [@bonehshoup2023, Section 15.5.1].

The theorem needs a hash function into $\mathbb{G}$ whose values have no known logarithms. If $H(m) = g^{h(m)}$ for a function $h$ that anybody can compute, then anybody computes $pk^{h(m)} = (g^{h(m)})^x = H(m)^x$, the signature on $m$. Real schemes map a hash value to a point of the curve by a method that gives no logarithm. The toy example below uses $H(m) = h(m) P_0$ only to keep the numbers small, and its signatures can be forged in this way.

## Many signatures, one check

Let $n$ signers have the keys $pk_i = g^{x_i}$, and let $\sigma_i$ be a signature of signer $i$ on the message $m_i$. Anybody can multiply the signatures into one element $\sigma = \sigma_1 \cdots \sigma_n$, without a secret key and long after the signing. The product is an **aggregate signature**. This is useful for a chain of certificates, whose signatures become one [@bonehshoup2023, Section 15.5.2].

::: proposition prop:dsig-aggregate (Aggregate signatures)
Let $\sigma_1, \ldots, \sigma_n$ be valid BLS signatures on $m_1, \ldots, m_n$ under $pk_1, \ldots, pk_n$, and let $\sigma = \sigma_1 \cdots \sigma_n$. Then
$$ \hat e(\sigma, g) = \prod_{i=1}^n \hat e(H(m_i), pk_i) , $$ {#eq:dsig-aggregate}
and $\sigma$ is the only element of $\mathbb{G}$ that satisfies @eq:dsig-aggregate.
:::

The proof is @exr:dsig-aggregate. The check @eq:dsig-aggregate costs $n + 1$ pairings instead of $2n$, and the aggregate $\sigma$ is as short as one signature. @alg:dsig-bls collects the algorithms.

::: algorithm alg:dsig-bls (BLS signatures and their aggregate)
Input: $(\mathbb{G}, q, g, \hat e)$ and a hash function $H$ into $\mathbb{G}$.
1. $\mathrm{Gen}$: draw $x \leftarrow \mathbb{Z}/q\mathbb{Z}$; return $pk = g^x$, $sk = x$
2. $\mathrm{Sign}(x, m)$: return $\sigma = H(m)^x$
3. $\mathrm{Vrfy}(pk, m, \sigma)$: return 1 if $\hat e(\sigma, g) = \hat e(H(m), pk)$, else 0
4. $\mathrm{Agg}(\sigma_1, \ldots, \sigma_n)$: return $\sigma = \sigma_1 \cdots \sigma_n$
5. $\mathrm{AggVrfy}((pk_i, m_i)_{i \le n}, \sigma)$:
6. $\quad$ return 1 if $\hat e(\sigma, g) = \prod_{i} \hat e(H(m_i), pk_i)$, else 0
:::

::: example ex:dsig-bls-toy (Two signatures on the group of order 17)
On a curve we write the group law as addition, so $g^x$ becomes $x P_0$ and the product of signatures becomes a sum. Take the curve $y^2 = x^3 + x$ over $\mathbb{F}_{1019}$, with 1020 points, and the point $P_0 = (568, 136)$ of order $17$. The pairing is $\hat e(P, Q) = e_{17}(P, \phi(Q))$, where $e_{17}$ is the Weil pairing (@def:isog-weil-pairing) and $\phi(x, y) = (-x, iy)$, with values in $\mathbb{F}_{1019^2} = \mathbb{F}_{1019}(i)$ and $i^2 = -1$. By a program run, $z = \hat e(P_0, P_0) = 498 + 885i$, and $z^{17} = 1$.

Signer 1 has $x_1 = 3$ and $pk_1 = 3P_0 = (672, 683)$. Signer 2 has $x_2 = 10$ and $pk_2 = 10P_0 = (115, 547)$. The toy hash is $H(m) = h(m) P_0$ with $h(m) = \mathrm{SHA256}(m) \bmod 17$. Then $h(\texttt{buy}) = 7$ and $h(\texttt{sell}) = 11$, so
$$ \sigma_1 = 3 \cdot 7 P_0 = 4P_0 = (493, 621), \qquad \sigma_2 = 10 \cdot 11 P_0 = 8P_0 = (406, 115) . $$
The aggregate is $\sigma = \sigma_1 + \sigma_2 = 12P_0 = (969, 464)$. The check of @eq:dsig-aggregate reads
$$ \hat e(\sigma, P_0) = 130 + 960i = (789 + 947i)(842 + 512i) = \hat e(H(\texttt{buy}), pk_1) \, \hat e(H(\texttt{sell}), pk_2) . $$
In terms of $z$, both sides are $z^{12}$, since $21 + 110 = 131 \equiv 12 \pmod{17}$. @fig:dsig-aggregate shows the two signatures and the one check.
:::

::: figure fig:dsig-aggregate {fig=c9-dsig-aggregate width=0.86}
Two BLS signatures on the group of order 17 become one point, and one check with three pairings tests both. The numbers are those of @ex:dsig-bls-toy.
:::

## A rogue key

Suppose that all $n$ signers sign the same message $m$. Then @eq:dsig-aggregate becomes $\hat e(\sigma, g) = \hat e(H(m), pk_1 \cdots pk_n)$, with two pairings for any $n$. Here an adversary $E$ that chooses its key after it sees the key $pk_A$ of the signer $A$ can cheat. It draws $t$ and publishes the rogue key $pk_E = g^t \, pk_A^{-1}$. It does not know the secret key of $pk_E$. But for any message $m$, the element $\sigma = H(m)^t$ satisfies
$$ \hat e(H(m)^t, g) = \hat e(H(m), g^t) = \hat e(H(m), pk_A \, pk_E) . $$
So $\sigma$ passes as an aggregate of signatures of $A$ and $E$ on $m$, and $A$ signed nothing [@bonehshoup2023, Section 15.5.2.1].

There are two common repairs [@bonehshoup2023, Section 15.5.3]. In the first, each signer signs the pair $(pk, m)$ instead of $m$. Then the signers hash different inputs, and the product of the keys no longer appears in the check. In the second, each public key comes with a proof of possession: the signature $H'(pk)^x$ on the key itself, with a second hash function $H'$ that is separated from $H$ as in @pit:hmsg-domains. The adversary cannot make this proof for $pk_E$, since it does not know the secret key. @exr:dsig-rogue-key asks for the details. The Go code below works on the toy group, and its tests check the example, the sum of eight signatures, and the rogue key.

The pairing and the scheme read as follows; the arithmetic in $\mathbb{F}_{1019^2}$, the points and Miller's functions are in the same file.

```go file=examples/C9/signatures/bls.go region=bls
// Pair returns e(P, Q) = e_17(P, distort(Q)) = -f_{17,P}(Q')/f_{17,Q'}(P),
// with Q' = distort(Q), for P and Q in the group generated by P0.
func Pair(P, Q BPoint) Fp2 {
    if P.Inf || Q.Inf {
        return Fp2{1, 0}
    }
    Qd := distort(Q)
    e := millerF(blsN, P, Qd).mul(millerF(blsN, Qd, P).inv())
    return f2(0, 0).sub(e) // the sign (-1)^n with n = 17
}

// BlsHash is a toy hash to the group: (SHA-256(m) mod 17) P0. Its values
// have known logarithms, so it is not a random oracle into the group.
func BlsHash(m []byte) BPoint {
    h := sha256.Sum256(m)
    r := 0
    for _, b := range h {
        r = (r*256 + int(b)) % blsN
    }
    return BMul(r, P0)
}

// BlsPublic returns the public key x P0 of the secret key x.
func BlsPublic(x int) BPoint { return BMul(x, P0) }

// BlsSign returns the signature x H(m).
func BlsSign(x int, m []byte) BPoint { return BMul(x, BlsHash(m)) }

// BlsVerify checks e(sigma, P0) = e(H(m), pk).
func BlsVerify(pk BPoint, m []byte, sigma BPoint) bool {
    return Pair(sigma, P0).equal(Pair(BlsHash(m), pk))
}

// BlsAggregate adds the signatures.
func BlsAggregate(sigs []BPoint) BPoint {
    s := BPoint{Inf: true}
    for _, x := range sigs {
        s = BAdd(s, x)
    }
    return s
}

// BlsAggregateVerify checks e(sigma, P0) = prod_i e(H(m_i), pk_i).
func BlsAggregateVerify(pks []BPoint, msgs [][]byte, sigma BPoint) bool {
    rhs := Fp2{1, 0}
    for i := range pks {
        rhs = rhs.mul(Pair(BlsHash(msgs[i]), pks[i]))
    }
    return Pair(sigma, P0).equal(rhs)
}
```

::: check chk:dsig-bls
1. In @ex:dsig-bls-toy, write $\hat e(\sigma_1, P_0)$ and $\hat e(H(\texttt{buy}), pk_1)$ as powers of $z$ and check that they agree.
2. Why does unforgeability of BLS signatures give the strong form of unforgeability for free?
3. With the toy hash of @ex:dsig-bls-toy, how does anybody compute the signature of signer 1 on a new message $m$?
:::
