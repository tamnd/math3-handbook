---
title: From one game to the other
---

Many encryption schemes are secure under chosen plaintexts and fail under chosen ciphertexts. ElGamal is one of them (@def:dlgc-elgamal): a change of the ciphertext gives a planned change of the message, as in counter mode (@prop:symc-malleable). A mechanism for the exchange of keys must resist an adversary who sends changed ciphertexts and watches the reply. Fujisaki and Okamoto gave a transform that adds this strength to a scheme that has only the weaker one [@fujisakiokamoto2013]. This section gives a form of it, its proof in the random oracle model, and the attack that it stops.

## The transform

Let $\mathrm{PKE} = (\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ be a public-key encryption scheme (@def:rsac-public-key-encryption) with the set of messages $\mathcal{M}$. We make its random choices visible: they are coins $r$ from a finite set $\mathcal{R}$, and $\mathrm{Enc}(pk, m; r)$ is the ciphertext of $m$ with the coins $r$. $\mathrm{Dec}(sk, c)$ returns a message or $\bot$. The scheme may fail now and then, so we measure how often. For a key pair put
$$ \delta(pk, sk) = \max_{m \in \mathcal{M}} \Pr_{r \leftarrow \mathcal{R}} \big[ \mathrm{Dec}(sk, \mathrm{Enc}(pk, m; r)) \ne m \big] , $$ {#eq:pqcs-failure}
and let the failure probability $\delta$ of the scheme be the mean of $\delta(pk, sk)$ over the key pairs from $\mathrm{Gen}$. A scheme that never fails, such as ElGamal, has $\delta = 0$.

::: definition def:pqcs-fo (The transform of Fujisaki and Okamoto)
Let $\mathrm{PKE}$ be as above, let $\mathcal{K}$ be a set of keys and $\mathcal{S}$ a finite set, and let $G \colon \mathcal{M} \to \mathcal{R}$, $H \colon \mathcal{M} \to \mathcal{K}$ and $H' \colon \mathcal{S} \times \{0,1\}^* \to \mathcal{K}$ be hash functions. The key encapsulation mechanism $\mathrm{FO}[\mathrm{PKE}]$ (@def:rsac-kem) has three algorithms.

1. Key generation: $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ and $s \leftarrow \mathcal{S}$. The public key is $pk$, and the secret key is $(sk, pk, s)$.
2. Encapsulation: draw $m \leftarrow \mathcal{M}$, compute $c = \mathrm{Enc}(pk, m; G(m))$ and $K = H(m)$, and return $(c, K)$.
3. Decapsulation of $c$: compute $m' = \mathrm{Dec}(sk, c)$. If $m' \ne \bot$ and $\mathrm{Enc}(pk, m'; G(m')) = c$, return $H(m')$. Otherwise return $H'(s, c)$.

The **Fujisaki-Okamoto transform** is the map from $\mathrm{PKE}$ to $\mathrm{FO}[\mathrm{PKE}]$.
:::

The transform does three things. It derives the coins from the message, so that $m$ fixes the whole ciphertext. It encrypts again when it decrypts, so that only a ciphertext made honestly from its own message passes. And it refuses without telling: a ciphertext that fails the test gets a key $H'(s, c)$ that looks like any other key. @fig:pqcs-fo shows the two algorithms.

::: figure fig:pqcs-fo {fig=c9-pqcs-fo width=1.0}
The mechanism $\mathrm{FO}[\mathrm{PKE}]$. Left: the coins $r = G(m)$ and the key $K = H(m)$ both come from the message. Right: the second encryption (shaded) builds $c'$ from the decrypted message $m'$, and a mismatch gives the key $H'(s, c)$. If $\mathrm{Dec}$ returns $\bot$, the answer is $H'(s, c)$ as well.
:::

In the game with chosen ciphertexts for a mechanism, the challenger makes a key pair and computes $(c^*, K_0)$ by encapsulation. It draws $K_1 \leftarrow \mathcal{K}$ and $b \leftarrow \{0, 1\}$. The adversary gets $pk$, $c^*$ and $K_b$. It may ask for the decapsulation of every $c \ne c^*$, and it returns a bit $b'$. Its advantage is $\mathrm{Adv}^{\mathrm{cca}}(\mathcal{A}) = \lvert \Pr[b' = b] - \frac12 \rvert$, as in @def:symc-cca. In the random oracle model (@def:hmsg-random-oracle), $G$, $H$ and $H'$ are random oracles, and the adversary may query them.

::: theorem thm:pqcs-fujisaki-okamoto (Security of the transform)
Let $\mathrm{PKE}$ have the failure probability $\delta$ and a message space with $\lvert \mathcal{M} \rvert \ge 2$, and let $G$, $H$ and $H'$ be random oracles. Let $\mathcal{A}$ be an adversary against $\mathrm{FO}[\mathrm{PKE}]$ under chosen ciphertexts. Let it make at most $Q_G$, $Q_H$ and $Q_{H'}$ queries to $G$, $H$ and $H'$, and at most $Q_D$ queries for decapsulation. Put $Q = Q_G + Q_H + Q_D + 1$. Then there is an adversary $\mathcal{B}$ against $\mathrm{PKE}$ under chosen plaintexts (@def:rsac-pke-security), with the running time of $\mathcal{A}$ plus $Q_H$ encryptions and the work for its tables, such that
$$ \mathrm{Adv}^{\mathrm{cca}}(\mathcal{A}) \le 2Q \, \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{B}) + \frac{Q}{\lvert \mathcal{M} \rvert - 1} + 2Q\delta + \frac{Q_{H'}}{\lvert \mathcal{S} \rvert} . $$ {#eq:pqcs-fo-bound}
So let $\mathrm{PKE}$ be secure under chosen plaintexts, let $\delta$ be negligible, and let $\lvert \mathcal{M} \rvert$ and $\lvert \mathcal{S} \rvert$ grow faster than every polynomial in $\lambda$. Then $\mathrm{FO}[\mathrm{PKE}]$ is secure under chosen ciphertexts in the random oracle model.
:::

::: proof
*Step 1: finding the message.* In the one-way game, the challenger draws $(pk, sk)$, a message $m^* \leftarrow \mathcal{M}$ and coins $r^* \leftarrow \mathcal{R}$, and gives $pk$ and $c^* = \mathrm{Enc}(pk, m^*; r^*)$ to an adversary $\mathcal{B}_1$. The adversary wins if it returns $m^*$, and $\mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1)$ is the probability of a win. We show that some $\mathcal{B}$ with about the same time has
$$ \mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1) \le 2 \, \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{B}) + \frac{1}{\lvert \mathcal{M} \rvert - 1} . $$ {#eq:pqcs-ow-cpa}
The adversary $\mathcal{B}$ draws two distinct messages $m_0, m_1$ uniformly, sends them as its pair, and gets $c = \mathrm{Enc}(pk, m_b)$. It runs $\mathcal{B}_1$ on $(pk, c)$. If the answer is $m_0$ it returns 0, if it is $m_1$ it returns 1, and otherwise it returns a uniform bit. The message $m_b$ is uniform in $\mathcal{M}$, so $\mathcal{B}_1$ sees the one-way game and returns $m_b$ with the probability $\varepsilon = \mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1)$. Given $m_b$, the message $m_{1-b}$ is uniform among the other $\lvert \mathcal{M} \rvert - 1$ messages and independent of what $\mathcal{B}_1$ sees. So $\mathcal{B}_1$ returns it with probability $\eta \le 1/(\lvert \mathcal{M} \rvert - 1)$. Then $\Pr[b' = b] = \varepsilon + \frac12 (1 - \varepsilon - \eta)$, so $\Pr[b' = b] - \frac12 = \frac12(\varepsilon - \eta)$, and @eq:pqcs-ow-cpa follows.

*Step 2: one key pair at a time.* Write $\mathrm{PKE}_1(m) = \mathrm{Enc}(pk, m; G(m))$. Fix a key pair $(pk, sk)$, put $\delta_0 = \delta(pk, sk)$, and let all probabilities of Steps 3 to 8 be conditional on this pair. We show
$$ \Big\lvert \Pr[b' = b] - \tfrac12 \Big\rvert \le \frac{Q_{H'}}{\lvert \mathcal{S} \rvert} + 2Q\delta_0 + Q \Pr[\mathcal{B}_1 \text{ wins}] $$ {#eq:pqcs-fo-one-key}
for a one-way adversary $\mathcal{B}_1$ that does not depend on the key pair. If $\delta_0 = 1$, the right side is at least $2 > \frac12$, and there is nothing to prove. So let $\delta_0 < 1$. Then for each $m$ the set $\mathrm{Good}(m)$ of coins $r$ with $\mathrm{Dec}(sk, \mathrm{Enc}(pk, m; r)) = m$ is not empty. The mean of @eq:pqcs-fo-one-key over the key pairs, with @eq:pqcs-ow-cpa, gives @eq:pqcs-fo-bound.

*Step 3: the hidden value $s$.* Game $\mathsf{G}_0$ is the game of the theorem. In $\mathsf{G}_1$ the decapsulation returns $F(c)$ instead of $H'(s, c)$, where $F$ is a new random function. Let both games use the same random choices, with $H'(s, c) = F(c)$ in $\mathsf{G}_0$. Then the two games differ only in the answers to queries of $\mathcal{A}$ to $H'$ at a point $(s, c)$. In $\mathsf{G}_1$ nothing that $\mathcal{A}$ sees depends on $s$, so each query to $H'$ hits $s$ with probability $1/\lvert \mathcal{S} \rvert$. By @lem:secd-difference, the probabilities of $b' = b$ in $\mathsf{G}_0$ and $\mathsf{G}_1$ differ by at most $Q_{H'}/\lvert \mathcal{S} \rvert$.

*Step 4: only good coins.* In $\mathsf{G}_2$ the oracle $G$ is replaced by $G'$, defined as follows. For each new point $m$, draw $r \leftarrow \mathcal{R}$ and let $G(m) = r$. Let $G'(m) = r$ if $r \in \mathrm{Good}(m)$, and otherwise a uniform element of $\mathrm{Good}(m)$. The two games agree unless some point $m$ at which $G$ is evaluated gets coins outside $\mathrm{Good}(m)$. For each new point this has probability at most $\delta_0$, since its coins are drawn after the point is chosen. In $\mathsf{G}_1$ the oracle $G$ is evaluated at $m^*$, at the queries of $\mathcal{A}$, and once in each decapsulation, so at at most $Q_G + Q_D + 1 \le Q$ points. The cost is at most $Q\delta_0$.

*Step 5: decapsulation without $sk$.* Under $G'$ the map $\mathrm{PKE}_1$ is injective, since $\mathrm{Dec}(sk, \mathrm{PKE}_1(m)) = m$ for every $m$. A ciphertext $c$ passes the test exactly when $c = \mathrm{PKE}_1(m)$ for some $m$, and then $m' = m$. So in $\mathsf{G}_2$ the decapsulation of $c$ is $H(m)$ if $c = \mathrm{PKE}_1(m)$, and $F(c)$ if $c$ is not in the image. Game $\mathsf{G}_3$ uses one random function $L$ on ciphertexts instead of $H$ and $F$. It answers $H(m) = L(\mathrm{PKE}_1(m))$, the decapsulation of each $c \ne c^*$ is $L(c)$, and $K_0 = L(c^*)$. Since $\mathrm{PKE}_1$ is injective, $m \mapsto L(\mathrm{PKE}_1(m))$ is a random function on $\mathcal{M}$, and $L$ outside the image is a second one, independent of it. So $\mathsf{G}_2$ and $\mathsf{G}_3$ give the same law to all that $\mathcal{A}$ sees, and $\Pr[b' = b]$ does not change. The game $\mathsf{G}_3$ does not use $sk$.

*Step 6: the key falls out.* In $\mathsf{G}_3$ the value $L(c^*)$ reaches $\mathcal{A}$ only as $K_0$ and as the answer to a query $H(m^*)$. The reason is that the decapsulation of $c^*$ is not allowed, and $\mathrm{PKE}_1(m) = c^*$ only for $m = m^*$. In $\mathsf{G}_4$ the query $H(m^*)$ gets a new uniform value, and all else stays. The games differ only on the event $E$ that $\mathcal{A}$ queries $H$ at $m^*$. In $\mathsf{G}_4$ the value $L(c^*)$ is used only for $K_0$, so $K_0$ is uniform and independent of all else that $\mathcal{A}$ sees, like $K_1$. So $\Pr[b' = b] = \frac12$ in $\mathsf{G}_4$, and @lem:secd-difference gives $\lvert \Pr_3[b' = b] - \frac12 \rvert \le \Pr_4[E]$. For the same reason we may let $\mathsf{G}_4$ draw $K_0$ as a new uniform key, independent of $L$. This changes neither the law of what $\mathcal{A}$ sees nor $\Pr_4[E]$.

*Step 7: back to real coins.* Game $\mathsf{G}_5$ is $\mathsf{G}_4$ with $G$ in place of $G'$. Now $G$ is evaluated at $m^*$, at the queries of $\mathcal{A}$ to $G$, and at each query to $H$, so at at most $Q$ points. As in Step 4, $\Pr_4[E] \le \Pr_5[E] + Q\delta_0$.

*Step 8: the reduction.* The adversary $\mathcal{B}_1$ gets $pk$ and $c^* = \mathrm{Enc}(pk, m^*; r^*)$. It draws $K \leftarrow \mathcal{K}$ and runs $\mathcal{A}$ on $(pk, c^*, K)$. It answers $G$, $H'$ and $L$ with tables, $H(m)$ by $L(\mathrm{Enc}(pk, m; G(m)))$, and each decapsulation of $c \ne c^*$ by $L(c)$. At the end it returns a uniform element of the list of messages that $\mathcal{A}$ sent to $G$ or to $H$. Let $E^*$ be the event that $\mathcal{A}$ sends $m^*$ to $G$ or to $H$, so $E \subseteq E^*$. Until $E^*$ happens, what $\mathcal{A}$ sees has the same law here as in $\mathsf{G}_5$. There $G(m^*)$ is uniform and shows only in $c^*$, as $r^*$ does here, and in both runs the key that $\mathcal{A}$ gets is uniform and independent of $L$. So $E^*$ has the same probability in both runs. The list has at most $Q_G + Q_H \le Q$ entries, so $\Pr[\mathcal{B}_1 \text{ wins}] \ge \Pr_5[E^*]/Q \ge \Pr_5[E]/Q$. The costs of Steps 3 to 8 add up to @eq:pqcs-fo-one-key.
:::

Each term of @eq:pqcs-fo-bound pays for one step. The factor $2Q$ in front of the first term is the price of the guess in Step 8 and of Step 1. The term $Q/(\lvert \mathcal{M} \rvert - 1)$ is why the set of messages must be large. With few messages, an adversary could find $m^*$ by trying all of them. The term $2Q\delta$ says that each query to an oracle is a chance to find a message whose coins make the scheme fail, so $\delta$ must be far below $1/Q$. The last term pays for the secret $s$ that hides the refusals.

The answer $H'(s, c)$ matters in Step 5. There every ciphertext gets the answer $L(c)$, and the simulation does not need to know which ciphertexts are valid. An explicit $\bot$ would tell the adversary which ones fail the test, and the known proofs for that form ask more of the encryption scheme [@hhk2017]. The proof above joins the two steps of the modular proof of Hofheinz, Hövelmanns and Kiltz into one chain of games.

FIPS 203 builds its mechanism from an encryption scheme by a variant of the transform, and NIST writes that it is "believed to satisfy so-called IND-CCA2 security" [@fips203]. In the variant, one hash function gives both the key and the coins, $(K, r) = G(m \,\|\, H(ek))$, where $ek$ is the public key. The decapsulation decrypts, encrypts again with the coins from $G(m' \,\|\, H(ek))$, and on a mismatch returns $J(z \,\|\, c)$ for a secret $z$ of 32 bytes. The standard demands that the result of the comparison stays secret and is never returned in any form.

## Without the second encryption

The check in step 3 of @def:pqcs-fo is not a detail. Let $\mathrm{FO}^-[\mathrm{PKE}]$ be the mechanism without it: decapsulation returns $H(\mathrm{Dec}(sk, c))$ for every $c$. For ElGamal this loses everything.

::: proposition prop:pqcs-reaction-attack (An attack on the mechanism without the check)
Let $\mathrm{PKE}$ be ElGamal in a group $\mathbb{G}$ of prime order $q$ with generator $g$ and public key $h = g^a$ (@def:dlgc-elgamal). Let $c^* = (u, v)$ be the challenge of $\mathrm{FO}^-[\mathrm{PKE}]$, and put $c' = (ug, vh)$. Then $c' \ne c^*$, and $c'$ decrypts to the message $m^*$ of $c^*$. So the decapsulation oracle answers $c'$ with $H(m^*) = K_0$. The adversary that asks for $c'$ and returns 0 exactly when the answer equals $K_b$ has the advantage $\frac12 - 1/(2\lvert \mathcal{K} \rvert)$. In $\mathrm{FO}[\mathrm{PKE}]$ the same query gets the answer $H'(s, c')$.
:::

The proof is @exr:pqcs-reaction-attack. The oracle tells the adversary the real key $K_0$, so it learns the bit $b$ and the key that the parties will use. It does not learn $a$ or $m^*$. The pair $c'$ is the honest ciphertext of $m^*$ with the coins $r + 1$, and the check finds that these are not the coins $G(m^*)$.

::: example ex:pqcs-reaction-toy (The attack in the running group)
Take the group of Chapter 6: $p = 2039$, the generator $g = 4$ of order 1019, the secret key $a = 123$ and the public key $h = 4^{123} \bmod 2039 = 572$. Let the message be $m^* = 530$ and let the oracle give the coins $G(530) = 456$. Then $c^* = (4^{456}, 530 \cdot 572^{456}) = (1777, 930)$. The adversary sends $c' = (1777 \cdot 4, 930 \cdot 572) = (991, 1820)$, with both products modulo 2039. Decryption gives $1820 \cdot 991^{-123} \equiv 530 \pmod{2039}$. Without the check, the answer is $H(530) = K_0$. With the check, the decapsulation computes $\mathrm{Enc}(pk, 530; 456) = (1777, 930) \ne (991, 1820)$ and returns $H'(s, (991, 1820))$, which tells nothing about $K_0$.
:::

The group here has 1019 messages, far too few for @thm:pqcs-fujisaki-okamoto. It only shows the step that the check blocks. A second danger comes from schemes that fail now and then. If the receiver reacts in a visible way when decryption fails, each reply is one bit of information, as in the padding oracle of @sec:symc-cca. Whether a decryption fails depends on the secret key, so these bits are about the key. The answer $H'(s, c)$ gives no such bit.

::: check chk:pqcs-fo
1. Which term of @eq:pqcs-fo-bound is there because the scheme may fail, and which because the set of messages may be small?
2. In @ex:pqcs-reaction-toy, the adversary sends $(1777 \cdot 4^2, 930 \cdot 572^2)$ instead. To what message does it decrypt, and what does the decapsulation of $\mathrm{FO}[\mathrm{PKE}]$ return?
3. Let $\lvert \mathcal{M} \rvert = 2^{256}$ and $Q = 2^{64}$. About how large is the term $Q/(\lvert \mathcal{M} \rvert - 1)$?
:::
