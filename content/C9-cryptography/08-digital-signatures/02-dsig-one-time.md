---
title: Signatures from one-way functions
---

Most signature schemes in use rest on a hard problem of algebra or number theory: factoring, discrete logarithms, or a problem on lattices. Lamport showed in 1979 that a signature needs much less [@lamport1979]. A one-way function is enough, and a hash function such as SHA-256 is believed to be one. The price is size, and at first a key that signs only one message.

## Lamport's scheme

A scheme that signs one message must resist the game of @def:dsig-unforgeable with at most one query. We call such a scheme one-time unforgeable.

::: definition def:dsig-lamport (Lamport signature)
Let $f$ be a function on $\{0,1\}^n$, where $n = n(\lambda)$, and let $\ell$ be the length of the messages. The **Lamport signature** scheme is as follows.

1. $\mathrm{Gen}(1^\lambda)$ draws $2\ell$ independent uniform strings $x_{i,b} \in \{0,1\}^n$ for $1 \le i \le \ell$ and $b \in \{0,1\}$. It computes $y_{i,b} = f(x_{i,b})$ and outputs $pk = (y_{i,b})_{i,b}$ and $sk = (x_{i,b})_{i,b}$.
2. $\mathrm{Sign}_{sk}(m)$ for $m = m_1 \cdots m_\ell \in \{0,1\}^\ell$ outputs $\sigma = (x_{1, m_1}, \dots, x_{\ell, m_\ell})$.
3. $\mathrm{Vrfy}_{pk}(m, \sigma)$ outputs 1 if $f(\sigma_i) = y_{i, m_i}$ for every $i$.
:::

The keys form a grid with two rows and $\ell$ columns. The signature opens one value in each column, the one in the row of the message bit. @fig:dsig-lamport shows this for three bits.

::: figure fig:dsig-lamport {fig=c9-dsig-lamport width=0.86}
The keys of Lamport's scheme for $\ell = 3$ with $f(x) = 4^x \bmod 2039$. Each box holds a secret $x_{i,b}$ and, under it, the public value $y_{i,b}$. The message $101$ opens the shaded boxes. A second message that differs in bit $i$ would need the other box of column $i$.
:::

::: example ex:dsig-lamport-three (A Lamport signature of three bits)
Take $f(x) = 4^x \bmod 2039$ on the exponents $0, \dots, 1018$. For a group of 1019 elements this function is easy to invert, but the numbers can be checked by hand. The secret key is
$$ (x_{1,0}, x_{1,1}) = (233, 380), \quad (x_{2,0}, x_{2,1}) = (986, 385), \quad (x_{3,0}, x_{3,1}) = (130, 198), $$
and the public key is
$$ (y_{1,0}, y_{1,1}) = (1788, 858), \quad (y_{2,0}, y_{2,1}) = (1771, 1822), \quad (y_{3,0}, y_{3,1}) = (404, 636). $$
The signature on $m = 101$ is $\sigma = (x_{1,1}, x_{2,0}, x_{3,1}) = (380, 986, 198)$. The check computes $4^{380} \bmod 2039 = 858 = y_{1,1}$, $4^{986} \bmod 2039 = 1771 = y_{2,0}$ and $4^{198} \bmod 2039 = 636 = y_{3,1}$.
:::

::: theorem thm:dsig-lamport (Lamport's scheme is one-time unforgeable)
Let $\mathcal{A}$ be an adversary against Lamport's scheme that asks at most one query. There is an algorithm $\mathcal{B}$ of about the time of $\mathcal{A}$ that gets $y = f(x)$ for a uniform $x \in \{0,1\}^n$ and outputs some $x'$ with $f(x') = y$ with probability at least $\mathrm{Adv}(\mathcal{A})/(2\ell)$. So if $f$ is one-way, the scheme is one-time unforgeable.
:::

::: proof
The algorithm $\mathcal{B}$ gets $y$. It draws a place $(i^*, b^*)$ uniformly from the $2\ell$ places of the grid. For every other place it draws $x_{i,b}$ and computes $y_{i,b} = f(x_{i,b})$ as $\mathrm{Gen}$ does, and it sets $y_{i^*, b^*} = y$. It gives this public key to $\mathcal{A}$. The value $y$ is $f$ of a uniform string, as are all the other $y_{i,b}$, so the public key has exactly the law of the real game, and it tells nothing about $(i^*, b^*)$.

If $\mathcal{A}$ asks for a signature on $m$, then $\mathcal{B}$ knows all the values it needs, unless $m_{i^*} = b^*$. In that case $\mathcal{B}$ stops and fails. Otherwise it answers as the signer would. When $\mathcal{A}$ outputs $(m^*, \sigma^*)$, the algorithm $\mathcal{B}$ outputs $\sigma^*_{i^*}$.

To bound the probability of success, compare with the real game, played with the same coins. Let $W$ be the event that $\mathcal{A}$ wins. On $W$ we have $m^* \ne m$, so there is a first place $j$ with $m^*_j \ne m_j$; with no query, let $j = 1$. The pair $(j, m^*_j)$ is a function of the view of $\mathcal{A}$ in the real game, and that view is independent of $(i^*, b^*)$. Suppose that $W$ holds, $i^* = j$ and $b^* = m^*_j$. Then $m_{i^*} \ne b^*$, so $\mathcal{B}$ does not stop, and $\mathcal{A}$ sees exactly the real game. Its output is valid, so $f(\sigma^*_{j}) = y_{j, m^*_j} = y$, and $\mathcal{B}$ succeeds. Hence
$$ \Pr[\mathcal{B} \text{ succeeds}] \ge \Pr[W \wedge i^* = j \wedge b^* = m^*_j] = \Pr[W] \cdot \frac{1}{2\ell} . $$
The output $\sigma^*_{j}$ need not be the string $x$ that the challenge came from; any preimage counts.
:::

With a hash function of 256 bits, a message is first hashed to $\ell = 256$ bits, as in @thm:dsig-hash-and-sign, and $f$ maps 32 bytes to 32 bytes. Then a public key has $2 \cdot 256 \cdot 32 = 16384$ bytes, and a signature has $256 \cdot 32 = 8192$ bytes. The secret key can be short: the $x_{i,b}$ can come from a pseudorandom function (@def:owfn-prf) whose key is one short seed.

A key must sign only one message. A second signature opens a second box in each column where the two messages differ, and then the adversary can mix the two signatures (@exr:dsig-lamport-two).

## Winternitz chains

Winternitz proposed to sign several bits with one secret value, in what is now called the **Winternitz signature**. Fix a base $w$, usually $w = 16$. A secret value $x$ is the start of a chain $x, f(x), f^2(x), \dots, f^{w-1}(x)$, and the end of the chain is public. A digit $a \in \{0, \dots, w - 1\}$ is signed by the point $f^{a}(x)$, and the checker applies $f$ another $w - 1 - a$ times and compares with the end. Anybody can go forward in a chain, so a digit $a$ signed this way also gives a signature on every larger digit. A checksum stops this.

::: algorithm alg:dsig-winternitz (Winternitz signature)
1. parameters: a base $w$, a hash length of $n$ bytes, $L_1 = \lceil 8n / \log_2 w \rceil$ and $L_2 = \lfloor \log_2 (L_1 (w - 1)) / \log_2 w \rfloor + 1$, $L = L_1 + L_2$
2. key: draw $L$ uniform strings $x_1, \dots, x_L$; the public key is $y_i = f^{w-1}(x_i)$ for $1 \le i \le L$
3. digits of $m$: write the hash of $m$ as $L_1$ digits $a_1, \dots, a_{L_1}$ in base $w$
4. $\quad$ compute the checksum $C = \sum_{i=1}^{L_1} (w - 1 - a_i)$ and write it as $L_2$ digits $a_{L_1 + 1}, \dots, a_L$ in base $w$
5. sign: output $\sigma_i = f^{a_i}(x_i)$ for $1 \le i \le L$
6. check: output 1 if $f^{w - 1 - a_i}(\sigma_i) = y_i$ for $1 \le i \le L$
:::

The checksum is at most $L_1 (w - 1)$, so $L_2$ digits hold it. For $n = 32$ and $w = 16$ the hash gives $L_1 = 64$ digits, the checksum is at most $960$ and needs $L_2 = 3$ digits, and there are $67$ chains. A signature has $67 \cdot 32 = 2144$ bytes, about a quarter of the size for Lamport's scheme. The public key can be replaced by its hash. The price is time. Key generation costs $67 \cdot 15 = 1005$ evaluations of $f$, and signing and checking together cost the same, since a digit $a$ costs $a$ steps to sign and $w - 1 - a$ steps to check.

The package `signatures` carries out the algorithm with $w = 16$, $n = 32$ and SHA-256 as the step $f$. @fig:dsig-winternitz shows the chains for a small base. The tests of the package check the 67 chains and the size of 2144 bytes. They also check @prop:dsig-winternitz on more than 9800 pairs of different hashes where the second has no smaller digit than the first.

```go file=examples/C9/signatures/winternitz.go region=winternitz
// The parameters of the text: base w = 16 and hashes of n = 32 bytes, so
// the hash of a message has 64 digits and the checksum, at most 64*15 = 960,
// has 3 digits.
const (
    WotsW    = 16
    WotsN    = 32
    WotsLen1 = 64
    WotsLen2 = 3
    WotsLen  = WotsLen1 + WotsLen2
)

// Chain applies the step f = SHA-256 to x, steps times. Real schemes use a
// different step in each place of each chain; one hash keeps the lesson short.
func Chain(x [WotsN]byte, steps int) [WotsN]byte {
    for i := 0; i < steps; i++ {
        x = sha256.Sum256(x[:])
    }
    return x
}

// WotsDigits returns the digits that the hash h opens: its 64 digits in base
// 16, then the 3 digits of the checksum C = sum of (15 - a_i).
func WotsDigits(h [WotsN]byte) []int {
    d := make([]int, 0, WotsLen)
    for _, b := range h {
        d = append(d, int(b>>4), int(b&15))
    }
    c := 0
    for _, a := range d {
        c += WotsW - 1 - a
    }
    for i := WotsLen2 - 1; i >= 0; i-- {
        d = append(d, (c>>(4*i))&15)
    }
    return d
}

// WotsKey is a key pair: the starts and the ends of the 67 chains.
type WotsKey struct {
    Secret [WotsLen][WotsN]byte
    Public [WotsLen][WotsN]byte
}

// WotsKeyGen reads the starts of the chains from r and walks each chain to
// its end.
func WotsKeyGen(r io.Reader) (*WotsKey, error) {
    k := new(WotsKey)
    for i := range k.Secret {
        if _, err := io.ReadFull(r, k.Secret[i][:]); err != nil {
            return nil, err
        }
        k.Public[i] = Chain(k.Secret[i], WotsW-1)
    }
    return k, nil
}

// Sign opens the point f^a(x_i) in chain i for each digit a. A key may sign
// one message only.
func (k *WotsKey) Sign(msg []byte) [WotsLen][WotsN]byte {
    var sig [WotsLen][WotsN]byte
    for i, a := range WotsDigits(sha256.Sum256(msg)) {
        sig[i] = Chain(k.Secret[i], a)
    }
    return sig
}

// WotsVerify walks each opened point the remaining 15 - a steps and
// compares with the end of the chain.
func WotsVerify(pub *[WotsLen][WotsN]byte, msg []byte, sig *[WotsLen][WotsN]byte) bool {
    for i, a := range WotsDigits(sha256.Sum256(msg)) {
        if Chain(sig[i], WotsW-1-a) != pub[i] {
            return false
        }
    }
    return true
}
```

::: figure fig:dsig-winternitz {fig=c9-dsig-winternitz width=0.86}
Winternitz chains for $w = 4$, three message digits and two checksum digits. Each row is a chain from the secret value on the left to the public end on the right. The digits $(2, 0, 3)$ have the checksum $1 + 3 + 0 = 4$, written $(1, 0)$ in base 4, and the signature opens the marked points. The program checks all 64 messages: for two different ones, some row of the second has its mark to the left of the mark of the first.
:::

::: proposition prop:dsig-winternitz (No message dominates another)
For a message hash with digits $a = (a_1, \dots, a_{L_1})$, let $v(a) = (a_1, \dots, a_L)$ be the digits together with the digits of the checksum, as in @alg:dsig-winternitz. If $a \ne a'$, then $v(a')_i < v(a)_i$ for some $i$.
:::

The proof is @exr:dsig-winternitz. If $a'_i \ge a_i$ for all $i \le L_1$ and $a' \ne a$, then the checksum of $a'$ is smaller than that of $a$, and a smaller number has a smaller digit somewhere. So a signature on $a$ never gives a signature on $a'$ only by steps forward. In some chain $i$ the forger needs the point $f^{a'_i}(x_i)$, which comes before the point $f^{a_i}(x_i)$ that it has seen.

Here the proof of security needs more of $f$ than that it is one-way. The forger must go back in a chain, but it does not start from $f(x)$ for a uniform $x$. It starts from $f^{a_i}(x_i)$, a point after $a_i$ steps, and the law of such a point can be far from uniform. A one-way function can be easy to invert on the values of its second iterate [@bonehshoup2023, Exercise 14.16]. So the proof asks that $f$ be one-way on its iterates: for each $j$ with $1 \le j \le w - 1$, it must be hard to find a preimage of $f^j(x)$ for a uniform $x$. A second problem is that the forger need not find a point on the old chain at all. It may give any $z$ with $f^{w - 1 - a'_i}(z) = y_i$, a new chain that meets the old one somewhere. Where the two chains first meet, two inputs of $f$ have one value. If the meeting point is after the point that the signature showed, both inputs are known to the forger, and it has found a collision of $f$. So our argument also uses that collisions of $f$ are hard to find. Boneh and Shoup define the iterated one-way property, state the theorem and give the idea of its proof [@bonehshoup2023, Section 14.3]. The schemes in use make each step of a chain a different function: the hash applied with a public value that names the chain and the step.

## Many messages from a tree of keys

A key for one message is of little use. Merkle's answer in 1989 was a tree [@merkle1989b]. Make $2^h$ key pairs $(pk_1, sk_1), \dots, (pk_{2^h}, sk_{2^h})$ of a one-time scheme, and hash the public keys into a Merkle tree (@def:hmsg-merkle-tree). The root is the new public key, together with the key $s$ of the hash function. The signer keeps a counter $j$ in its secret key. The $j$-th message $m$ is signed with the $j$-th key, and the signature is
$$ \sigma = (j, \; pk_j, \; \sigma_j, \; \pi_j) , $$
where $\sigma_j = \mathrm{Sign}_{sk_j}(m)$ and $\pi_j$ is the proof that $pk_j$ is the leaf $j$ of the tree. The checker tests $\sigma_j$ under $pk_j$ and the proof $\pi_j$ against the root. Then the signer raises $j$ by one.

This scheme is stateful: the signer must change its secret key after each signature. The algorithms of @def:dsig-scheme do not do that. Read the game of @def:dsig-unforgeable with a signer that keeps its counter between the queries, and with at most $2^h$ queries.

::: example ex:dsig-merkle-eight (A tree of eight keys)
Take $h = 3$, so eight one-time keys, at the leaves $1, \dots, 8$. The sixth message is signed with $sk_6$. Its proof holds three hashes: the leaf 5, the node over the leaves 7 and 8, and the node over the leaves 1 to 4. With these the checker computes the node over 5 and 6, then the node over 5 to 8, then the root, as in @fig:dsig-merkle. With $h = 20$ the tree covers $2^{20} = 1048576$ messages, and the proof has 20 hashes, 640 bytes for hashes of 32 bytes. Key generation then makes $2^{20}$ one-time keys, but the signer can compute them again from a seed when it needs them.
:::

::: figure fig:dsig-merkle {fig=c9-dsig-merkle width=0.86}
A Merkle tree over eight one-time public keys. The signature with key 6 carries $pk_6$, a one-time signature under it, and the three shaded hashes. The checker computes the nodes on the marked path up to the root, which is the public key.
:::

::: theorem thm:dsig-merkle-many (A tree of one-time keys)
Let $\Pi_1$ be a one-time signature scheme and $(\mathrm{Gen}_H, H)$ a hash function, and let $\Pi$ be the tree scheme above with $2^h$ leaves. Let $\mathcal{A}$ be an adversary against $\Pi$ with at most $2^h$ queries. Then there are an adversary $\mathcal{B}_1$ against $\Pi_1$ with at most one query and an adversary $\mathcal{B}_2$ against the hash function, each of about the time of $\mathcal{A}$ plus the generation of the tree, with
$$ \mathrm{Adv}_{\Pi}(\mathcal{A}) \le 2^h \, \mathrm{Adv}_{\Pi_1}(\mathcal{B}_1) + \Pr[\mathcal{B}_2 \text{ finds a collision}] . $$
:::

::: proof
Let the output of $\mathcal{A}$ be $m^*$ and $\sigma^* = (j^*, pk^*, \sigma_1^*, \pi^*)$, and let $W$ be the event that it wins. Split $W$ by whether $pk^* = pk_{j^*}$.

If $pk^* \ne pk_{j^*}$, the proof $\pi^*$ shows a value at leaf $j^*$ that is not the leaf there, and the checker accepts it. By @thm:hmsg-merkle-tree, the two paths give a collision of $H^s$. So $\mathcal{B}_2$ gets $s$, makes all $2^h$ key pairs itself, runs $\mathcal{A}$ as the signer would, and reads the collision off the paths. This bounds $\Pr[W \wedge pk^* \ne pk_{j^*}]$ by its probability of success.

If $pk^* = pk_{j^*}$, then $\sigma_1^*$ is a valid signature on $m^*$ under $pk_{j^*}$. The key $j^*$ signed at most one message, and that message is not $m^*$, since $\mathcal{A}$ never asked for $m^*$. The adversary $\mathcal{B}_1$ gets a public key $pk$ of $\Pi_1$. It draws $j_0$ uniformly from $1, \dots, 2^h$, puts $pk$ at leaf $j_0$, makes the other key pairs and $s$ itself, and builds the tree. It answers query number $j_0$ by its one query to its own oracle, and the others with its own keys. At the end it outputs $(m^*, \sigma_1^*)$. The view of $\mathcal{A}$ is that of the real game and does not depend on $j_0$. So $j^* = j_0$ with probability $2^{-h}$, independent of the event, and then $\mathcal{B}_1$ wins. Hence $\Pr[W \wedge pk^* = pk_{j^*}] \le 2^h \, \mathrm{Adv}_{\Pi_1}(\mathcal{B}_1)$, and the two cases add up to the bound.
:::

With Lamport's scheme or Winternitz chains on a hash function, the whole scheme rests only on properties of hash functions. Such schemes resist a quantum computer as far as anyone knows, and Chapter 11 returns to them. The counter is their weak point: a signer that restores an old copy of its key signs two messages with one key. A tree of one-time keys with a leaf chosen at random needs no counter, but then two messages hit the same leaf by the birthday bound (@exr:dsig-stateless).

::: check chk:dsig-one-time
1. In @ex:dsig-lamport-three, which values form the signature on $010$?
2. For $w = 16$ and $n = 32$, what is the largest checksum? Which points does a hash with all 64 digits equal to $15$ open?
3. A tree scheme has $h = 10$. How many messages can it sign, and how many hashes does a proof hold?
:::
