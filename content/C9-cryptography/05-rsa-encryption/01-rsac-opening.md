---
title: Two keys
---

Alice wants to send a secret to Bob. They never met, and every word between them passes over a line that anyone can read. With the ciphers of Chapter 3 this is not possible: both sides must hold the key before the first message, and the line cannot carry it. Bob can solve the problem if his key has two parts. He publishes the first part, the public key, for everybody. He keeps the second part, the secret key. Everybody can encrypt with the public key, and only Bob can decrypt.

::: definition def:rsac-public-key-encryption (Public-key encryption)
A **public-key encryption scheme** $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ consists of three efficient algorithms.

- $\mathrm{Gen}$ takes $1^\lambda$ and returns a pair $(pk, sk)$ of a public key and a secret key. The public key fixes a finite set $\mathcal{M}_{pk}$ of messages.
- $\mathrm{Enc}$ takes $pk$ and a message $m \in \mathcal{M}_{pk}$ and returns a ciphertext $c = \mathrm{Enc}(pk, m)$. It may use random choices of its own.
- $\mathrm{Dec}$ takes $sk$ and a word $c$ and returns a message or the sign $\bot$, with no random choice.

The scheme is correct if $\mathrm{Dec}(sk, \mathrm{Enc}(pk, m)) = m$ for every pair $(pk, sk)$ that $\mathrm{Gen}$ can return, every $m \in \mathcal{M}_{pk}$ and every random choice of $\mathrm{Enc}$.
:::

The scheme has the same three algorithms as a symmetric cipher. The difference is in who knows what. Encryption needs only $pk$, and $pk$ is public. So the adversary knows $pk$, and it can encrypt each message that it likes. The sign $\bot$ is the answer to a word that is not a correct ciphertext, as in Chapter 3.

::: example ex:rsac-running-key (The running key)
F1 describes RSA as follows. $\mathrm{Gen}$ chooses two different primes $p$ and $q$ and puts $N = pq$. It chooses $e$ with $\gcd(e, (p - 1)(q - 1)) = 1$ and computes $d$ with $ed \equiv 1$. The public key is $pk = (N, e)$ and the secret key is $sk = (N, d)$. Then $\mathrm{Enc}(pk, m) = m^e \bmod N$ and $\mathrm{Dec}(sk, c) = c^d \bmod N$ for $m, c \in \mathbb{Z}/N\mathbb{Z}$. In this chapter we take $d$ modulo Carmichael's function $\lambda_C(N)$, and @sec:rsac-assumption explains why this is correct. Our running key is
$$ p = 1019, \quad q = 1013, \quad N = 1032247, \quad e = 3, \quad d = 171703 . $$ {#eq:rsac-running-key}
Here $p - 1 = 2 \cdot 509$ and $q - 1 = 2^2 \cdot 11 \cdot 23$, so $\lambda_C(N) = \operatorname{lcm}(1018, 1012) = 515108$ by @prop:ord-carmichael-formula, and $3 \cdot 171703 = 515109 = 1 + 515108$. The message $m = 2024$ has the ciphertext
$$ c = 2024^3 \bmod 1032247 = 461920 , $$ {#eq:rsac-running-ciphertext}
and $461920^{171703} \bmod 1032247 = 2024$. Modulo $\varphi(N) = 1030216$ the inverse of 3 is $686811$, and it decrypts the same way.
:::

The scheme of the example has no random choice. @sec:rsac-textbook shows that this is a fatal fault, and the name textbook RSA marks this form. First we need a definition that can see the fault.

## The two games

Security is a game, as in Chapter 1. The adversary $\mathcal{A}$ chooses two messages, gets the encryption of one of them, and guesses which one. The new point is that $\mathcal{A}$ gets the public key at the start.

::: definition def:rsac-pke-security (Security under chosen plaintexts and chosen ciphertexts)
Let $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ be a public-key encryption scheme. The game with chosen plaintexts goes as follows.

1. $\mathcal{C}$ draws $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ and $b \leftarrow \{0, 1\}$, and sends $pk$ to $\mathcal{A}$.
2. $\mathcal{A}$ sends two messages $m_0, m_1 \in \mathcal{M}_{pk}$ of the same length, and gets the challenge $c^* = \mathrm{Enc}(pk, m_b)$.
3. $\mathcal{A}$ sends a bit $b'$, and wins if $b' = b$.

In the game with chosen ciphertexts $\mathcal{A}$ may also, at any time, send a word $c$ and get $\mathrm{Dec}(sk, c)$. After step 2 the query $c = c^*$ is not allowed.

The scheme is secure under chosen plaintexts, or **CPA-secure**, if for each efficient adversary the advantage $\mathrm{Adv}(\mathcal{A}) = \lvert \Pr[b' = b] - \frac12 \rvert$ in the first game is negligible. It is secure under chosen ciphertexts, or **CCA-secure**, if the same holds in the second game.
:::

Compare this with @def:symc-cpa. There $\mathcal{A}$ may ask for encryptions under the hidden key. Here the key for encryption is not hidden, and $\mathcal{A}$ computes $\mathrm{Enc}(pk, m)$ itself for each $m$ that it likes. So an encryption oracle would give nothing new, and the game has none. The game with chosen ciphertexts is the game of @def:symc-cca with a public key. The decryption queries model a receiver who answers questions about ciphertexts. A server that reports "bad padding" for some words and "accepted" for others is such a receiver, and @sec:rsac-padding shows that this is enough for an attack.

::: proposition prop:rsac-deterministic (A scheme without random choices fails)
Let $\mathrm{Enc}$ make no random choices, and let $\mathcal{M}_{pk}$ hold two different messages $m_0 \ne m_1$ of the same length. Then an adversary that computes one encryption has the advantage $\frac12$ in the game with chosen plaintexts.
:::

::: proof
$\mathcal{A}$ sends $m_0, m_1$ and gets $c^*$. It computes $c_0 = \mathrm{Enc}(pk, m_0)$ with the public key and answers $b' = 0$ if $c^* = c_0$, and $b' = 1$ otherwise. If $b = 0$, then $c^* = c_0$, since $\mathrm{Enc}$ makes no random choice. If $b = 1$, then $c^* = \mathrm{Enc}(pk, m_1) \ne c_0$, since $\mathrm{Dec}(sk, c^*) = m_1 \ne m_0 = \mathrm{Dec}(sk, c_0)$ by correctness. So $\mathcal{A}$ is always right, and $\mathrm{Adv}(\mathcal{A}) = 1 - \frac12 = \frac12$.
:::

The proof is the one of @prop:symc-deterministic, without the query. So textbook RSA is not CPA-secure. Whoever sees $c^* = 461920$ and suspects that the message is 2024 checks this with one cube modulo $N$.

## One message is enough

A real adversary sees many ciphertexts. In the game with $t$ pairs, $\mathcal{A}$ gets $pk$ and then sends up to $t$ pairs $(m_0^i, m_1^i)$, each of two messages of the same length. It gets $\mathrm{Enc}(pk, m_b^i)$ for each pair, with one bit $b$ for all pairs, and the encryptions use independent random choices. In the form with chosen ciphertexts it may also ask for decryptions, but not of a ciphertext that it got as an answer to a pair. For symmetric ciphers @prop:symc-many needs the encryption oracle to reduce this game to one pair. With a public key no oracle is needed.

::: proposition prop:rsac-one-message (One message is enough)
Let $\mathcal{A}$ be an adversary in the game with at most $t \ge 1$ pairs. Then there is an adversary $\mathcal{B}$ in the game of @def:rsac-pke-security that runs $\mathcal{A}$ one time, computes at most $t - 1$ encryptions, and has
$$ \mathrm{Adv}(\mathcal{B}) = \frac{\mathrm{Adv}(\mathcal{A})}{t} . $$ {#eq:rsac-one-message}
This holds for chosen plaintexts, and also for chosen ciphertexts, where $\mathcal{B}$ asks the decryption queries of $\mathcal{A}$. So a CPA-secure scheme is secure for polynomially many messages, and so is a CCA-secure scheme in the game with chosen ciphertexts.
:::

The proof is @exr:rsac-one-message. The hybrid $H_i$ answers the first $i$ pairs with $m_1$ and the other pairs with $m_0$. $\mathcal{B}$ draws $i$ at random, puts its own challenge at the place $i$, and computes the other $t - 1$ ciphertexts with $pk$. Then @thm:secd-hybrid and @prop:secd-two-forms give @eq:rsac-one-message. In the form with chosen ciphertexts, the queries of $\mathcal{A}$ are allowed queries of $\mathcal{B}$, since $\mathcal{A}$ never asks for a ciphertext that it got.

A long message is cut into parts, and each part is encrypted. By @prop:rsac-one-message a CPA-secure scheme stays secure in this use. Public-key schemes are slow, however, and real systems encrypt only a short key in this way. @sec:rsac-hybrid treats this.

::: pitfall pit:rsac-one-way (Hard to invert is not secure)
"No one can find $m$ from $m^e \bmod N$" is a statement about one-wayness. It allows that $\mathcal{A}$ finds the last bit of $m$, or tests a guess, as above. @def:rsac-pke-security asks that no information about $m$ comes out, beyond its length.
:::

::: check chk:rsac-opening
1. Encrypt $m = 10$ with the running key @eq:rsac-running-key, and decrypt the result.
2. A scheme chooses $r \leftarrow \{0, 1\}$ and sends $\mathrm{Enc}(pk, m) = (r, m^e \bmod N)$. Does @prop:rsac-deterministic still apply, and is the scheme CPA-secure?
3. In the game with $t = 4$ pairs an adversary has advantage $0.2$. What advantage does @prop:rsac-one-message give for one message?
:::
