---
title: RSA with a full hash
---

Section 8.1 left one question open. Textbook RSA fails, and hashing the message first with a collision-resistant function does not repair it. What does? Bellare and Rogaway proved that the signature $H(m)^d \bmod N$ is secure when $H$ is a random oracle whose values fill all of $\mathbb{Z}/N$, and they computed the exact loss of the proof [@bellarerogaway1996]. The proof treats $H$ as a random oracle (@def:hmsg-random-oracle) and programs it: the reduction chooses the answers, and they have the right law.

## Hash values modulo $N$

The random oracle of Chapter 4 gives strings of $\ell$ bits. We read such a string as a number $u$ with $0 \le u < 2^\ell$ and take $u \bmod N$. Write $2^\ell = aN + b$ with $0 \le b < N$. Then $b$ residues modulo $N$ have $a + 1$ preimages and the other $N - b$ residues have $a$. So the law of $u \bmod N$ for a uniform $u$ has the statistical distance
$$ b \left( \frac{a+1}{2^\ell} - \frac{1}{N} \right) = \frac{b\,(N - b)}{N \, 2^\ell} < \frac{N}{2^\ell} $$
from the uniform law on $\mathbb{Z}/N$. With $\ell \ge \log_2 N + \lambda$ this is at most $2^{-\lambda}$ for each value. One output of SHA-256 has 256 bits, and $N$ has 2048 bits or more. So a real scheme joins the outputs $H(m \,\|\, 0), H(m \,\|\, 1), \ldots$ with a counter of 4 bytes at the end. The mask generation function MGF1 of the RSA standard does the same [@rfc8017, Appendix B.2.1]. The inputs of these queries differ, so in the model their answers are independent; this is the rule of @pit:hmsg-domains. From here on, $H$ is a random oracle with uniform values in $\mathbb{Z}/N$.

::: definition def:dsig-fdh (Full-domain hash)
Let $\mathrm{GenRSA}$ output $(N, e, d)$ with $ed \equiv 1 \pmod{\lambda_C(N)}$, and let $H$ map $\{0,1\}^*$ to $\mathbb{Z}/N$. The **full-domain hash** signature scheme has these algorithms.

1. $\mathrm{Gen}(1^\lambda)$ runs $\mathrm{GenRSA}(1^\lambda)$ and outputs $pk = (N, e)$ and $sk = (N, d)$.
2. $\mathrm{Sign}_{sk}(m) = H(m)^d \bmod N$.
3. $\mathrm{Vrfy}_{pk}(m, \sigma) = 1$ if and only if $\sigma^e \equiv H(m) \pmod N$.
:::

The scheme is correct by @lem:rsac-carmichael, since $(H(m)^d)^e \equiv H(m)$. It has no random coins: one message has one signature. The two attacks of @prop:dsig-textbook-rsa no longer work in an obvious way. The first one gives a pair $(\sigma^e, \sigma)$, but a forger needs a message $m$ with $H(m) = \sigma^e$, a preimage of a random function. The second needs messages with $H(m_1) H(m_2) \equiv H(m)$, and the values of $H$ are independent. The theorem shows that every attack fails if the RSA problem is hard.

## The proof by programming

In the proof, the reduction receives an instance $y$ of the RSA problem. It guesses which hash query of the adversary will carry the forgery, and it answers that query with $y$. It answers every other query $m_i$ with $r_i^e$ for a random $r_i$ that it keeps. Then it knows the signature $r_i$ on each of these messages, and a forgery on the chosen message is a root of $y$. @fig:dsig-fdh shows the plan.

::: figure fig:dsig-fdh {fig=c9-dsig-fdh width=0.86}
The hash queries in the proof of @thm:dsig-fdh. The reduction answers the query $j$ with the challenge $y$ and every other query $m_i$ with $r_i^e$. Signing queries on the other messages get the answers $r_i$. A forgery $\sigma^*$ on $m_j$ satisfies $(\sigma^*)^e = y$.
:::

::: theorem thm:dsig-fdh (Full-domain hash is unforgeable)
Let $H$ be a random oracle with uniform values in $\mathbb{Z}/N$, where $N = pq$ comes from $\mathrm{GenRSA}$. Let $\mathcal{A}$ be an adversary against the scheme of @def:dsig-fdh that makes at most $q_H$ hash queries and $q_S$ signing queries, and put $Q = q_H + q_S + 1$. Then there is an algorithm $\mathcal{B}$ for the RSA problem (@def:rsac-rsa-problem) that runs $\mathcal{A}$ once and computes at most $Q$ powers modulo $N$, with
$$ \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) + \frac{Q\,(p + q - 1)}{N} . $$ {#eq:dsig-fdh}
:::

::: proof
First we put $\mathcal{A}$ in a normal form. Let $\mathcal{A}'$ run $\mathcal{A}$ and keep a table of the hash answers. It asks no hash query twice. Before it passes a signing query on $m$, it asks $H(m)$, and before it outputs $(m^*, \sigma^*)$, it asks $H(m^*)$. Then $\mathcal{A}'$ wins exactly when $\mathcal{A}$ wins, and it makes at most $Q$ distinct hash queries. We number them $m_1, m_2, \ldots$ in their order.

Second, we draw the hash values from the units. Let $G_0$ be the game $\mathsf{Forge}$ for $\mathcal{A}'$, and let $G_1$ be the same game with each hash value drawn uniformly from $(\mathbb{Z}/N)^\times$. Run both games with one coupling: draw $u$ uniformly from $\mathbb{Z}/N$, and use it in both games if it is a unit; else draw a new unit for $G_1$. A uniform $u$ that is a unit is a uniform unit, so $G_1$ has the right law. The two games differ only if some value $u$ is not a unit. The non-units in $\mathbb{Z}/N$ are $0$ and the multiples of $p$ or of $q$, so there are $p + q - 1$ of them. By the difference lemma (@lem:secd-difference) and the union bound (@thm:union-bound) over at most $Q$ values,
$$ \Pr_{G_1}[\mathcal{A}' \text{ wins}] \ge \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) - \frac{Q\,(p+q-1)}{N} . $$

Third, the reduction. $\mathcal{B}$ gets $(N, e, y)$ with $y$ a uniform unit. It draws $j$ uniformly from $\{1, \ldots, Q\}$ and runs $\mathcal{A}'$ on $pk = (N, e)$.

1. For the hash query $m_i$ with $i \ne j$, it draws a uniform unit $r_i$, keeps it, and answers $r_i^e \bmod N$. For the query $m_j$ it answers $y$.
2. For a signing query on $m_i$ with $i \ne j$, it answers $r_i$. For a signing query on $m_j$, it stops and fails.
3. If $\mathcal{A}'$ outputs $(m^*, \sigma^*)$ with $m^* = m_j$, then $\mathcal{B}$ outputs $\sigma^*$.

By @lem:rsac-carmichael, $x \mapsto x^e$ is a permutation of the units, so each $r_i^e$ is a uniform unit. So all hash values are independent uniform units, as in $G_1$. Each signing answer is right, since $r_i = (r_i^e)^d$. Hence, until $\mathcal{B}$ stops, $\mathcal{A}'$ sees the game $G_1$, and nothing that it sees depends on $j$.

Let $W$ be the event that $\mathcal{A}'$ wins. On $W$, the message $m^*$ is one of the hash queries, say $m_I$, and it was never a signing query. If also $I = j$, then $\mathcal{B}$ did not stop, and $(\sigma^*)^e \equiv H(m_j) = y$, so $\sigma^*$ solves the instance. The index $j$ is uniform and independent of the view of $\mathcal{A}'$, so $\Pr[I = j \mid W] = 1/Q$. Hence
$$ \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) \ge \frac{1}{Q} \Pr_{G_1}[W] \ge \frac{1}{Q} \left( \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) - \frac{Q\,(p+q-1)}{N} \right) , $$
and @eq:dsig-fdh follows when we multiply by $Q$. The algorithm $\mathcal{B}$ computes one power for each hash query.
:::

The last term of @eq:dsig-fdh is small: $(p + q - 1)/N < 1/p + 1/q$, and both primes have about $\lambda$ bits or more. So if the RSA assumption holds, the full-domain hash is unforgeable in the random oracle model.

## The price of the guess

The reduction loses the factor $Q$, because it guesses one query out of $Q$. An adversary may make $2^{60}$ hash queries, since it computes hashes on its own machines. Then the theorem only shows that the RSA problem is solved with an advantage $2^{60}$ times smaller than the advantage of the forger. To make the proof say something, $N$ must be large enough that the RSA problem is about $2^{60}$ times harder than the security that we want. Signing queries are different: the signer must answer them, so their number is much smaller, perhaps $2^{30}$. Coron lowered the loss of the full-domain hash to about the number of signing queries [@coron2000]. His reduction answers each hash query either with $r^e$ or with $y \, r^e$, at random with fixed probabilities; @exr:dsig-fdh-coron works out the bound.

Bellare and Rogaway also proposed a randomized scheme, the probabilistic signature scheme PSS [@bellarerogaway1996]. The signer draws a new random salt for each signature and hashes it together with the message. A mask generation function then turns the hash and the salt into a value modulo $N$, and the signer raises this value to the power $d$. The salts of the signer are unknown to the adversary in advance. So the reduction can keep the hash values of the signing queries for itself, with the form $r^e$, and put $y$ into all the other values, with the form $y \, r^e$. Every forgery then gives a root of $y$, and the loss is a small constant instead of $Q$. Proofs of this kind are called tight.

The standard FIPS 186-5 of February 2023 approves two RSA signature schemes: RSASSA-PSS, and the older RSASSA-PKCS1-v1.5 [@fips1865, Section 5.4]. The older one is deterministic. It pads the hash with fixed bytes, so its values fill only a small part of $\mathbb{Z}/N$, and @thm:dsig-fdh does not apply to it. TLS 1.3 uses the older scheme only for signatures inside certificates; an RSA signature on the handshake must use PSS [@rfc8446, Sections 4.2.3 and 4.4.3].

::: check chk:dsig-fdh
1. In the normal form, why does $\mathcal{A}'$ ask $H(m^*)$ before it outputs its forgery?
2. An adversary makes $2^{40}$ hash queries and $2^{20}$ signing queries and forges with probability $1/2$. What advantage against the RSA problem does @thm:dsig-fdh give, if we neglect the last term?
3. Let $N$ have 2048 bits, and let $H$ be SHA-256 read as a number, so that $H(m) < 2^{256}$. Why does the proof of @thm:dsig-fdh fail for $\sigma = H(m)^d \bmod N$?
:::
