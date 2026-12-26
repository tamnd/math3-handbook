---
title: ElGamal encryption
---

The exchange of @sec:dlgc-opening gives two parties a shared element. ElGamal turned it into a public-key encryption scheme in 1985 [@elgamal1985]. The receiver publishes her half $h = g^x$ of an exchange once and for all. A sender makes a fresh half $g^r$ for each message, computes the shared element $h^r$, and uses it as a one-time pad in the group. This section shows that the scheme is secure under chosen plaintexts exactly when the decisional assumption holds, and that it is not secure under chosen ciphertexts. A variant with a hash needs only the computational assumption, in the random oracle model.

## The scheme

We use the words of @def:rsac-public-key-encryption and @def:rsac-pke-security for public-key encryption and its two games.

::: definition def:dlgc-elgamal (ElGamal encryption)
Let $\mathrm{Gen}_{\mathbb{G}}$ be a group generator. **ElGamal encryption** is the following scheme.

- $\mathrm{Gen}(1^\lambda)$ runs $\mathrm{Gen}_{\mathbb{G}}(1^\lambda)$ to get $(\mathbb{G}, q, g)$, draws $x \leftarrow \mathbb{Z}/q\mathbb{Z}$, and returns $pk = (\mathbb{G}, q, g, h)$ with $h = g^x$ and $sk = x$. The messages are the elements of $\mathbb{G}$.
- $\mathrm{Enc}(pk, m)$ draws $r \leftarrow \mathbb{Z}/q\mathbb{Z}$ and returns $(c_1, c_2) = (g^r, m h^r)$.
- $\mathrm{Dec}(sk, (c_1, c_2))$ returns $\bot$ if $c_1$ or $c_2$ is not in $\mathbb{G}$, and $c_2 c_1^{-x}$ otherwise.
:::

The scheme is correct: $c_2 c_1^{-x} = m h^r g^{-rx} = m g^{xr} g^{-rx} = m$. Encryption makes a random choice, as it must by @prop:rsac-deterministic, and a ciphertext is twice as long as a message. The test of membership costs one power, and the proof of @sec:dlgc-cramer-shoup needs it, since there every part of a ciphertext must lie in $\mathbb{G}$. For the squares modulo a safe prime $p = 2q + 1$, the test is $1 \le c < p$ and $c^q \equiv 1$, by Euler's criterion (@thm:qres-euler-criterion).

::: algorithm alg:dlgc-elgamal (ElGamal encryption)
1. key generation: $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}_{\mathbb{G}}(1^\lambda)$; $x \leftarrow \mathbb{Z}/q\mathbb{Z}$; publish $h := g^x$ and keep $x$
2. encryption of $m \in \mathbb{G}$: $r \leftarrow \mathbb{Z}/q\mathbb{Z}$; return $(g^r, m h^r)$
3. decryption of $(c_1, c_2)$: if $c_1 \notin \mathbb{G}$ or $c_2 \notin \mathbb{G}$, return $\bot$
4. $\quad$ $s := c_1^x$; return $c_2 s^{-1}$
:::

::: example ex:dlgc-elgamal (ElGamal in the running group)
In the running group take $x = 123$, so $h = 4^{123} \bmod 2039 = 572$. The message $m = 530$ is a square modulo 2039, since $530^{1019} \equiv 1$, so it lies in the group. With $r = 456$ the sender computes $c_1 = 4^{456} \bmod 2039 = 1777$ and $h^r = 572^{456} \bmod 2039 = 348$, and $c_2 = 530 \cdot 348 \bmod 2039 = 930$. The ciphertext is $(1777, 930)$. The receiver computes $1777^{123} \bmod 2039 = 348$, its inverse $1623$, and $930 \cdot 1623 \bmod 2039 = 530$. The numbers are those of the exchange in @sec:dlgc-opening: $c_1$ is the public value of the second party, and $h^r$ is the shared value.
:::

The program has the two halves of the scheme. Decryption returns `false` in the place of $\bot$. The test decrypts $(1777, 930)$ to 530, refuses $(1777, 7)$ because 7 is not a square modulo 2039, and makes a round trip in the group of 256 bits.

```go file=examples/C9/dlog/dlog.go region=elgamal
// ElGamalEncrypt returns the ciphertext (g^r, m h^r) of the group element m
// under the public key h, with the exponent r.
func ElGamalEncrypt(gr Group, h, m, r *big.Int) (c1, c2 *big.Int) {
    return gr.Exp(gr.G, r), gr.Mul(m, gr.Exp(h, r))
}

// ElGamalDecrypt returns c2 / c1^x and true, or nil and false (the symbol
// bot) when c1 or c2 is not in the group.
func ElGamalDecrypt(gr Group, x, c1, c2 *big.Int) (*big.Int, bool) {
    if !gr.In(c1) || !gr.In(c2) {
        return nil, false
    }
    return gr.Mul(c2, gr.Inv(gr.Exp(c1, x))), true
}
```

## Security under chosen plaintexts

::: theorem thm:dlgc-elgamal (ElGamal and the decisional problem)
Let $\mathrm{Gen}_{\mathbb{G}}$ be a group generator, and consider ElGamal encryption over it.

1. For each adversary $\mathcal{A}$ in the game with chosen plaintexts there is a distinguisher $\mathcal{D}$ for the decisional problem, with the time of $\mathcal{A}$ plus one multiplication and one random bit, such that $\mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D}) = \mathrm{Adv}(\mathcal{A})$.
2. For each distinguisher $\mathcal{D}$ there is an adversary $\mathcal{A}$, with the time of $\mathcal{D}$ plus the choice of one uniform element, such that $\mathrm{Adv}(\mathcal{A}) = \frac12 \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D})$.

So ElGamal encryption over $\mathrm{Gen}_{\mathbb{G}}$ is secure under chosen plaintexts if and only if the decisional Diffie-Hellman assumption holds for $\mathrm{Gen}_{\mathbb{G}}$.
:::

The plan of the proof has two steps.

1. The distinguisher of part 1 uses its triple $(X, Y, Z)$ as a public key and a ciphertext. In the real world it plays the game with $\mathcal{A}$ exactly, and in the random world the challenge hides $b$ completely (@fig:dlgc-elgamal).
2. The adversary of part 2 sends the messages $1$ and a uniform element. The first gives a Diffie-Hellman triple and the second a uniform triple, so a distinguisher tells the two messages apart.

::: proof
Step 1. The distinguisher $\mathcal{D}$ gets $(\mathbb{G}, q, g)$ and a triple $(X, Y, Z)$. It sends $pk = (\mathbb{G}, q, g, X)$ to $\mathcal{A}$ and gets two messages $m_0, m_1$. It draws $b \leftarrow \{0, 1\}$, sends $c^* = (Y, m_b Z)$, gets the guess $b'$, and returns 1 if $b' = b$ and 0 otherwise.

In the real world $X = g^u$, $Y = g^v$ and $Z = g^{uv}$ with $u, v$ independent and uniform. Then $X$ has the law of a public key of $\mathrm{Gen}$, and $c^* = (g^v, m_b X^v)$ is the encryption of $m_b$ with the uniform exponent $v$. So $\mathcal{A}$ sees exactly the game with chosen plaintexts, and $\Pr[\mathcal{D} = 1] = \Pr[b' = b]$.

In the random world $Z$ is uniform in $\mathbb{G}$ and independent of $X$, $Y$, $b$ and the random choices of $\mathcal{A}$, so also of $m_0$ and $m_1$, which depend only on $X$ and those choices. For a fixed element $m$, the map $Z \mapsto mZ$ is a bijection of $\mathbb{G}$, so $m_b Z$ is uniform and independent of $b$. Then the whole view of $\mathcal{A}$ is independent of $b$, and so is $b'$. So $\Pr[\mathcal{D} = 1] = \Pr[b' = b] = \frac12$. The difference of the two probabilities is
$$ \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D}) = \bigl\lvert \Pr[b' = b] - \tfrac12 \bigr\rvert = \mathrm{Adv}(\mathcal{A}) , $$
where $\Pr[b' = b]$ is taken in the game with chosen plaintexts.

Step 2. The adversary $\mathcal{A}$ gets $pk = (\mathbb{G}, q, g, X)$ with $X = g^u$. It draws $m_1$ uniform in $\mathbb{G}$, sends $m_0 = 1$ and $m_1$, and gets $c^* = (c_1, c_2)$. It runs $\mathcal{D}$ on $(X, c_1, c_2)$ and returns $b' = 0$ if $\mathcal{D}$ returns 1, and $b' = 1$ otherwise.

If $b = 0$, then $(X, c_1, c_2) = (g^u, g^v, g^{uv})$ with $u, v$ uniform: a uniform Diffie-Hellman triple. If $b = 1$, then $c_2 = m_1 g^{uv}$, and $m_1$ is uniform and independent of $u$ and $v$, so $c_2$ is uniform and independent of $X$ and $c_1$: a uniform triple. Let $p_1$ and $p_0$ be the probabilities that $\mathcal{D}$ returns 1 in the real and in the random world. Then
$$ \Pr[b' = b] = \tfrac12 p_1 + \tfrac12 (1 - p_0) = \tfrac12 + \tfrac12 (p_1 - p_0) , $$
so $\mathrm{Adv}(\mathcal{A}) = \frac12 \lvert p_1 - p_0 \rvert = \frac12 \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D})$.

The two messages have the same length, since all elements of $\mathbb{G}$ have the same encoding length. If the decisional assumption holds, part 1 makes the advantage of each efficient $\mathcal{A}$ negligible. If the scheme is secure, part 2 makes the advantage of each efficient $\mathcal{D}$ at most twice a negligible function.
:::

::: figure fig:dlgc-elgamal {fig=c9-dlgc-elgamal width=1.0}
The distinguisher of part 1 of @thm:dlgc-elgamal in its two worlds. In the real world the triple becomes a public key and an ElGamal ciphertext, and $\mathcal{D}$ wins exactly when $\mathcal{A}$ does. In the random world the second part of the challenge is a uniform element whatever $b$ is, and no adversary guesses $b$ with probability other than $\frac12$.
:::

The theorem needs the decisional assumption, and @prop:dlgc-ddh-fails shows why. In the full group $(\mathbb{Z}/p\mathbb{Z})^\times$ the Legendre symbol of $m h^r$ is the product of the symbols of $m$ and $h^r$, and the symbols of $h$ and $g^r$ give the symbol of $h^r$. So the ciphertext tells the symbol of $m$, which is one bit of the message (@exr:dlgc-elgamal-bit). In a group of prime order the decisional assumption may hold, and then no bit leaks.

## Not secure under chosen ciphertexts

An ElGamal ciphertext can be changed into a ciphertext of a related message. If $(c_1, c_2)$ encrypts $m$, then for each $u \in \mathbb{G}$
$$ (c_1, u c_2) = (g^r, (um) h^r) $$
encrypts $um$. This is the property of @prop:symc-malleable, and it breaks the game with chosen ciphertexts. The adversary sends any two different messages $m_0, m_1$ and gets $c^* = (c_1, c_2)$. It asks for the decryption of $(c_1, g c_2)$, which is a different ciphertext and so an allowed query. The answer is $g m_b$. It divides by $g$, compares with $m_0$ and $m_1$, and always wins, with advantage $\frac12$. In the running group the ciphertext $(1777, 930 \cdot 4 \bmod 2039) = (1777, 1681)$ decrypts to $81 = 4 \cdot 530 \bmod 2039$, and the program checks this.

The defect is not a flaw of the proof. A scheme whose ciphertexts can be changed in a controlled way can never be secure under chosen ciphertexts. @sec:dlgc-cramer-shoup adds a check that makes changed ciphertexts fail.

## A variant with a hash

ElGamal encrypts group elements, while messages are strings of bits, and it needs the decisional assumption, while some useful groups only seem to satisfy the computational one. A hash solves both problems. Let $H$ map group elements to strings of $\ell$ bits. In hashed ElGamal the public and secret keys are as before, the messages are strings $m \in \{0,1\}^\ell$, and
$$ \mathrm{Enc}(pk, m) = \bigl( g^r, H(h^r) \oplus m \bigr), \qquad \mathrm{Dec}(sk, (c_1, c_2)) = H(c_1^x) \oplus c_2 , $$ {#eq:dlgc-hashed-elgamal}
with $\bot$ when $c_1 \notin \mathbb{G}$. The shared element now gives a key $H(h^r)$ for a one-time pad.

::: proposition prop:dlgc-hashed-elgamal (Hashed ElGamal from the computational problem)
Let $H$ be a random oracle with outputs of $\ell(\lambda)$ bits (@def:hmsg-random-oracle). Let $\mathcal{A}$ be an adversary in the game with chosen plaintexts against @eq:dlgc-hashed-elgamal that makes at most $Q$ queries to $H$. Then there is an adversary $\mathcal{B}$ for the computational problem, with about the time of $\mathcal{A}$, such that
$$ \mathrm{Adv}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B}) . $$
So hashed ElGamal is secure under chosen plaintexts in the random oracle model if the computational Diffie-Hellman assumption holds.
:::

The idea of the proof uses two facts about the oracle of @def:hmsg-random-oracle: a value that nobody has asked for is unknown, and the reduction sees the queries. Let $Z^* = g^{xr}$ be the shared element of the challenge, and let $E$ be the event that $\mathcal{A}$ asks $H$ for $Z^*$. Until $E$ happens, the pad $H(Z^*)$ is a uniform string that $\mathcal{A}$ has never seen, so the challenge hides $b$ completely. The game $G_1$, where the challenge uses a fresh uniform pad, agrees with the real game $G_0$ until $E$. By the difference lemma (@lem:secd-difference) $\lvert \Pr[b' = b \text{ in } G_0] - \frac12 \rvert \le \Pr[E \text{ in } G_1]$. The adversary $\mathcal{B}$ gets $(g^x, g^r)$, runs $G_1$ for $\mathcal{A}$ with $pk = g^x$ and $c_1 = g^r$, answers the queries with a table, and at the end returns one of the at most $Q$ queries, chosen uniformly. It is right with probability at least $\Pr[E]/Q$. @exr:dlgc-hashed-elgamal asks for the details. Hashed ElGamal can be changed like plain ElGamal: flipping a bit of $c_2$ flips the same bit of $m$. So it is not secure under chosen ciphertexts either.

::: check chk:dlgc-elgamal
In the running group with $pk = 572$, the pair $(4, 1144)$ is an ElGamal ciphertext. Which exponent $r$ was used, and what is the message? Why must the sender draw a new $r$ for each message?
:::
