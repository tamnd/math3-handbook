---
title: What a signature proves
---

A message authentication code lets the receiver check that a text comes from the holder of a shared key. A stranger has no shared key. Diffie and Hellman proposed in 1976 a scheme with two keys: the signer keeps one, and everybody reads the other. Whoever has the public key can check a signature, and nobody without the secret key can make a new one. This section makes the last sentence exact.

::: definition def:dsig-scheme (Signature scheme)
Let $\mathcal{M}$ be a set of messages, for example $\{0,1\}^*$ or $\{0,1\}^{\ell(\lambda)}$. A **digital signature** scheme for $\mathcal{M}$ is a triple of efficient algorithms $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$.

1. $\mathrm{Gen}$ takes $1^\lambda$ and outputs a pair of keys $(pk, sk)$, the public key and the secret key. It may use random coins.
2. $\mathrm{Sign}$ takes $sk$ and a message $m \in \mathcal{M}$ and outputs a signature $\sigma$. We write $\sigma \leftarrow \mathrm{Sign}_{sk}(m)$. It may use random coins.
3. $\mathrm{Vrfy}$ takes $pk$, a message $m$ and a signature $\sigma$, and outputs 1 (valid) or 0 (invalid). It uses no coins. We write $\mathrm{Vrfy}_{pk}(m, \sigma)$.

The scheme is correct if $\mathrm{Vrfy}_{pk}(m, \mathrm{Sign}_{sk}(m)) = 1$ for every pair $(pk, sk)$ that $\mathrm{Gen}$ can output and every $m \in \mathcal{M}$.
:::

What must a signature resist? The adversary knows the public key. It may also see signatures on messages of its choice: a server signs what its clients send, and a notary signs the papers that people bring. It wins if it produces any valid signature on any message that the signer did not sign. The message need not make sense, because a text without meaning today can get one tomorrow. Goldwasser, Micali and Rivest gave this definition in 1988 [@goldwassermicalirivest1988].

::: definition def:dsig-unforgeable (Unforgeability of signatures)
Let $\Pi = (\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ be a signature scheme and $\mathcal{A}$ an adversary. The game $\mathsf{Forge}_{\mathcal{A}, \Pi}(\lambda)$ runs as follows.

1. The challenger draws $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ and gives $1^\lambda$ and $pk$ to $\mathcal{A}$.
2. $\mathcal{A}$ may ask a signing oracle for $\mathrm{Sign}_{sk}(m)$ on messages $m$ of its choice, each one after it has seen the answers before. Let $Q$ be the set of the messages that it asks.
3. $\mathcal{A}$ outputs a pair $(m^*, \sigma^*)$.

$\mathcal{A}$ wins if $\mathrm{Vrfy}_{pk}(m^*, \sigma^*) = 1$ and $m^* \notin Q$. Its advantage is $\mathrm{Adv}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins}]$. The scheme is unforgeable under chosen messages if every efficient adversary has negligible advantage.
:::

The game has no secret bit, so the advantage is the probability of a win and not its distance from $1/2$. In the strong form of the definition the adversary also wins with a new signature $\sigma^*$ on an old message, as long as the pair $(m^*, \sigma^*)$ is not one of the answers. Chapter 4 makes the same two definitions for message authentication codes (@def:hmsg-unforgeable).

## A signature is not a public code

A message authentication code (@def:hmsg-mac) uses one key $k$ for the tag and for the check. Whoever can check a tag can also make one. So a tag convinces the holder of the key and nobody else. If Bob shows a tagged text to a judge, the judge cannot tell whether Alice or Bob wrote it. A signature is checked with $pk$, and $pk$ gives no power to sign. So Bob can show a signed text to anybody, and Alice cannot deny it later, unless her secret key was stolen. This property is called non-repudiation. The price is speed and length: a signature costs much more to compute than a tag.

There is a second difference. Chapter 4 builds codes for one message that resist every adversary, with no bound on time. No signature scheme can do this. An adversary without a bound on time tries all strings $\sigma$ of a given length until $\mathrm{Vrfy}_{pk}(m^*, \sigma) = 1$, and the check is public. So every signature scheme needs a bound on the time of the adversary and an assumption of hardness. Section 8.2 shows that a one-way function is enough.

## Textbook RSA signatures

The first proposal for signatures was RSA used backwards. The public key is $(N, e)$ and the secret key is $(N, d)$ with $ed \equiv 1 \pmod{\lambda_C(N)}$. The signature on $m \in \mathbb{Z}/N$ is $\sigma = m^d \bmod N$, and the check asks whether $\sigma^e \equiv m \pmod N$. The scheme is correct by @lem:rsac-carmichael: $\sigma^e = m^{de} \equiv m \pmod N$ for every $m$. We call it textbook RSA. Its signatures are easy to forge.

::: proposition prop:dsig-textbook-rsa (Textbook RSA signatures can be forged)
Textbook RSA is not unforgeable under chosen messages.

1. With no query, an adversary picks any $\sigma \in \mathbb{Z}/N$ and outputs the valid pair $(\sigma^e \bmod N, \sigma)$.
2. If $\sigma_1$ and $\sigma_2$ are valid signatures on $m_1$ and $m_2$, then $\sigma_1 \sigma_2 \bmod N$ is a valid signature on $m_1 m_2 \bmod N$. So an adversary that wants a signature on $m$ asks for signatures on $m_1$ and $m_2$ with $m_1 m_2 \equiv m$ and $m_1, m_2 \ne m$, and wins with probability 1.
:::

The proof is @exr:dsig-textbook-rsa. Both parts rest on the identity $(\sigma_1 \sigma_2)^e = \sigma_1^e \sigma_2^e$. The first forgery gives a message that the adversary does not choose. The second gives any message it wants. The definition counts both as wins.

::: example ex:dsig-rsa-forgery (A forgery with the running key)
Take the running key of Chapter 5 (@ex:rsac-running-key): $N = 1032247$, $e = 3$ and $d = 171703$. The adversary wants a signature on $m = 2024$, but it may not ask for it. It asks for $m_1 = 2$ and $m_2 = 1012$, and it gets $\sigma_1 = 2^{d} \bmod N = 147521$ and $\sigma_2 = 1012^{d} \bmod N = 1012999$. It outputs
$$ \sigma^* = 147521 \cdot 1012999 \bmod 1032247 = 227289 . $$
The check passes: $227289^3 \bmod 1032247 = 2024$. This is exactly $2024^d \bmod N$, the signature that the signer would give. For the first forgery, the adversary picks $\sigma = 1000$ and gets the valid pair $(784904, 1000)$, since $1000^3 \bmod N = 784904$.
:::

## Hash, then sign

Textbook RSA signs numbers below $N$. Other schemes sign strings of a fixed length $\ell$. A long message cut into blocks with one signature on each block fails: the adversary changes the order of the blocks or drops some. The answer is to hash the message first. The key of the hash function becomes part of the public key, in the keyed form of @def:hmsg-collision-resistant.

::: theorem thm:dsig-hash-and-sign (Hash, then sign)
Let $\Pi = (\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ be a signature scheme for messages of $\ell(\lambda)$ bits, and let $(\mathrm{Gen}_H, H)$ be a hash function with outputs of $\ell(\lambda)$ bits. Define $\Pi'$ for messages in $\{0,1\}^*$:

1. $\mathrm{Gen}'(1^\lambda)$ draws $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ and $s \leftarrow \mathrm{Gen}_H(1^\lambda)$, and outputs $pk' = (pk, s)$ and $sk' = (sk, s)$;
2. $\mathrm{Sign}'_{sk'}(m) = \mathrm{Sign}_{sk}(H^s(m))$;
3. $\mathrm{Vrfy}'_{pk'}(m, \sigma) = \mathrm{Vrfy}_{pk}(H^s(m), \sigma)$.

For every adversary $\mathcal{A}$ against $\Pi'$ there are adversaries $\mathcal{B}_1$ against $\Pi$ and $\mathcal{B}_2$ against the hash function, each of about the time of $\mathcal{A}$, with
$$ \mathrm{Adv}_{\Pi'}(\mathcal{A}) \le \mathrm{Adv}_{\Pi}(\mathcal{B}_1) + \Pr[\mathcal{B}_2 \text{ finds a collision}] . $$ {#eq:dsig-hash-and-sign}
So if $\Pi$ is unforgeable under chosen messages and the hash function is collision-resistant, then $\Pi'$ is unforgeable under chosen messages.
:::

::: proof
Run $\mathsf{Forge}_{\mathcal{A}, \Pi'}$. Let $m_1, \dots, m_q$ be the queries of $\mathcal{A}$ and $(m^*, \sigma^*)$ its output. Let $W$ be the event that $\mathcal{A}$ wins, and $C$ the event that $H^s(m^*) = H^s(m_i)$ for some $i$. Then $\Pr[W] = \Pr[W \wedge C] + \Pr[W \wedge \neg C]$, and we bound the two terms.

The adversary $\mathcal{B}_2$ gets a key $s$ from the collision game. It draws $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ itself, gives $(pk, s)$ to $\mathcal{A}$, and answers each query $m_i$ with $\mathrm{Sign}_{sk}(H^s(m_i))$. These are the keys and answers of the real game. When $\mathcal{A}$ stops, $\mathcal{B}_2$ looks for an $i$ with $H^s(m_i) = H^s(m^*)$ and outputs $(m_i, m^*)$. On $W \wedge C$ we have $m^* \notin Q$, so $m^* \ne m_i$, and the pair is a collision. Hence $\Pr[W \wedge C] \le \Pr[\mathcal{B}_2 \text{ finds a collision}]$.

The adversary $\mathcal{B}_1$ gets $pk$ from the game $\mathsf{Forge}$ for $\Pi$. It draws $s \leftarrow \mathrm{Gen}_H(1^\lambda)$ itself and gives $(pk, s)$ to $\mathcal{A}$. For a query $m_i$ it asks its own oracle for a signature on $H^s(m_i)$ and passes the answer on. Again $\mathcal{A}$ sees the real game. At the end $\mathcal{B}_1$ outputs $(H^s(m^*), \sigma^*)$. On $W$ the check $\mathrm{Vrfy}_{pk}(H^s(m^*), \sigma^*) = 1$ holds. On $\neg C$ the string $H^s(m^*)$ differs from all queries $H^s(m_i)$ of $\mathcal{B}_1$. So on $W \wedge \neg C$ the adversary $\mathcal{B}_1$ wins, and $\Pr[W \wedge \neg C] \le \mathrm{Adv}_{\Pi}(\mathcal{B}_1)$.

Each of $\mathcal{B}_1$ and $\mathcal{B}_2$ runs $\mathcal{A}$ once, with $q$ extra hashes and, for $\mathcal{B}_2$, $q$ signatures. If both terms on the right of @eq:dsig-hash-and-sign are negligible, so is the left side.
:::

The theorem does not rescue textbook RSA: there $\Pi$ itself fails, and the bound says nothing. The signature $H(m)^d \bmod N$ is still the right idea. Section 8.3 proves it secure when $H$ is a random oracle whose values fill all of $\mathbb{Z}/N$. Collision resistance is too weak for that proof, because the multiplicative attack of @prop:dsig-textbook-rsa needs only three messages whose hashes satisfy $H(m_1) H(m_2) \equiv H(m)$, and collision resistance does not forbid such messages.

::: check chk:dsig-opening
1. In the game of @def:dsig-unforgeable, the adversary asks for a signature on $m$ and then outputs $(m, \sigma')$ with a new valid $\sigma'$. Does it win in the normal form? In the strong form?
2. With the running key, which message has the signature $2$?
3. Why can a message authentication code be secure against every adversary, while a signature scheme cannot?
:::
