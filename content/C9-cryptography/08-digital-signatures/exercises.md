---
title: Exercises
---

::: exercise exr:dsig-rsa-running {level=1}
Use textbook RSA with the running key $N = 1032247$, $e = 3$ and $d = 171703$. The adversary may ask for signatures on $2$ and $3$ only, and it gets $\sigma_2 = 147521$ and $\sigma_3 = 377886$.

1. Compute signatures on $6$, $12$ and $18$ from these two, and check one of them with the public key.
2. Find the signature on $8$ and on $1000$ with no query and no power with the exponent $d$. Which messages below $N$ have a signature that anybody can write down at once?
:::

::: exercise exr:dsig-lamport-three {level=1}
Take the keys of @ex:dsig-lamport-three, with $f(x) = 4^x \bmod 2039$.

1. Write down the signature on $110$.
2. Check its last value with the public key: compute $4^{130} \bmod 2039$ by repeated squaring, and list the squares that you use.
:::

::: exercise exr:dsig-check-692 {level=1}
In @ex:dsig-two-runs the prover answers the challenge $5$ with $692$. Check by hand that $4^{692} \equiv 360 \cdot 572^5 \pmod{2039}$. Write $692$ in base 2, compute $4^{2^i} \bmod 2039$ for $i \le 9$, and multiply the squares that the bits select. Then compute $572^5$ from $572^2$ and $572^4$.
:::

::: exercise exr:dsig-lamport-two {level=2}
Let a key of Lamport's scheme sign two messages $m \ne m'$ of $\ell$ bits, and let $D$ be the set of the places where they differ.

1. Show that from the two signatures anybody can compute a valid signature on every message $m''$ with $m''_i = m_i$ for $i \notin D$. How many such messages are there apart from $m$ and $m'$?
2. Conclude that a forgery follows when $|D| \ge 2$, and that no forgery follows in this way when $|D| = 1$.
3. Give an adversary with two queries that wins the game of @def:dsig-unforgeable with probability 1 for every $\ell \ge 2$.
4. With the keys of @ex:dsig-lamport-three and the signatures on $101$ and $010$, sign $111$.
:::

::: exercise exr:dsig-winternitz {level=2}
Use the notation of @alg:dsig-winternitz.

1. Show that the checksum $C$ satisfies $0 \le C \le L_1 (w - 1) < w^{L_2}$, so that $L_2$ digits hold it.
2. Prove @prop:dsig-winternitz.
3. Suppose that the checksum were $C' = \sum_{i=1}^{L_1} a_i$ instead. Give two digit vectors $a \ne a'$ for which $v(a')_i \ge v(a)_i$ for every $i$.
:::

::: exercise exr:dsig-textbook-rsa {level=2}
Prove @prop:dsig-textbook-rsa. In part 2, show how the adversary finds $m_1$ and $m_2$ for a target $m$ when $m$ is a unit modulo $N$, and say how to handle the case where it is not.
:::

::: exercise exr:dsig-linear-nonces {level=2}
A signer of Schnorr signatures draws its first nonce $k_1$ well, but then takes $k_2 = a k_1 + b \bmod q$ for public constants $a$ and $b$.

1. Let $(R_1, s_1)$ and $(R_2, s_2)$ be the two signatures, with the challenges $e_1$ and $e_2$. Show that $x = (s_2 - a s_1 - b)(e_2 - a e_1)^{-1} \bmod q$ when $e_2 \ne a e_1$ in $\mathbb{Z}/q\mathbb{Z}$.
2. In the running group, $x$ is unknown, $k_1 = 77$, $a = 2$ and $b = 1$. The two challenges are $e_1 = 5$ and $e_2 = 9$, and the answers are $s_1 = 692$ and $s_2 = 243$. Find $x$. Check that $R_2 = 4^{155} \bmod 2039 = 494$ fits.
3. Do the same for ECDSA: two signatures $(r_1, s_1)$ on $h_1$ and $(r_2, s_2)$ on $h_2$ with $k_2 = a k_1 + b$. Write the key $d$ as a quotient, and say when it exists.
:::

::: exercise exr:dsig-aggregate {level=2}
Prove @prop:dsig-aggregate. Then let $\sigma_1, \sigma_2$ be valid signatures on $m_1, m_2$ under $pk_1, pk_2$, and let $u \ne 1$ be an element of $\mathbb{G}$. Show that the pair $(\sigma_1 u, \sigma_2 u^{-1})$ has the same aggregate, although neither of its two parts is a valid signature. What does an aggregate prove, and what does it not prove?
:::

::: exercise exr:dsig-hash-collision {level=2}
1. In @thm:dsig-hash-and-sign, suppose that an adversary knows two messages $m \ne m'$ with $H^s(m) = H^s(m')$. Give an adversary against $\Pi'$ with one query that wins with probability 1. So the term for collisions in @eq:dsig-hash-and-sign cannot be left out.
2. The toy hash of @ex:dsig-bls-toy has the values $h(m) \in \{0, \ldots, 16\}$. Explain why among any 18 messages two have one signature under every key. Why does this not contradict @thm:dsig-bls?
:::

::: exercise exr:dsig-message-nonce {level=2}
A signer of Schnorr signatures has no source of random bits. It takes the nonce $k = G(m)$, where $G$ is a public hash function into $\mathbb{Z}/q\mathbb{Z}$.

1. Show that anybody recovers $x$ from one signature $(R, s)$ on a message $m$ with $e = H(R, m) \ne 0$.
2. In the running group, $G(m) = 77$, $e = 5$ and $s = 692$. Find $x$.
3. Which assumption of @prop:dsig-deterministic fails here?
:::

::: exercise exr:dsig-stateless {level=3}
A tree scheme as in @thm:dsig-merkle-many has $N = 2^h$ one-time keys and no counter. For each signature it picks a leaf uniformly and independently. Let $p(n)$ be the probability that $n$ signatures use some leaf two times.

1. Show that $p(n) \le n(n-1)/(2N)$.
2. Show that $p(n) \ge 1 - \exp(-n(n-1)/(2N))$. Use $1 - t \le e^{-t}$.
3. For $h = 20$, a program finds that 1206 signatures give $p(n) \ge 1/2$ for the first time. Compare with the two bounds. What do the bounds say about the order of size of this number?
4. What happens to security when a leaf of Lamport keys is used two times (@exr:dsig-lamport-two)? How large must $h$ be for the bound of part 1 to give $p(2^{30}) \le 2^{-30}$?
:::

::: exercise exr:dsig-forking-one {level=3}
Prove @lem:dsig-forking for $Q = 1$ directly: show that $\mathrm{frk} \ge \mathrm{acc} (\mathrm{acc} - 1/h)$. Then let $S \subseteq \mathcal{C}$ have $\varepsilon h$ elements, and let $\mathcal{A}$ output $J = 1$ if $h_1 \in S$ and $J = 0$ otherwise. Show that for this $\mathcal{A}$ the bound holds with equality.
:::

::: exercise exr:dsig-listener {level=3}
Prove that Schnorr's protocol with $h \le q$ is secure against a listener when discrete logarithms in the group are hard. More exactly: let $\mathcal{A}$ see $n$ transcripts and then pass the check with probability $\varepsilon$. Build an algorithm $\mathcal{B}$ of about two times the time of $\mathcal{A}$ that finds $x$ from $y$ with probability at least $\varepsilon (\varepsilon - 1/h)$. Then show that if $1/h$ is negligible and $\varepsilon$ is not negligible, then $\varepsilon(\varepsilon - 1/h)$ is not negligible.
:::

::: exercise exr:dsig-rogue-key {level=3}
1. In the group of @ex:dsig-bls-toy, let $pk_A = 3P_0 = (672, 683)$. The adversary takes $t = 5$. Compute its rogue key $pk_E = tP_0 - pk_A$ as a multiple of $P_0$, and the false aggregate on the message $\texttt{buy}$, with $h(\texttt{buy}) = 7$. Check @eq:dsig-aggregate with powers of $z = \hat e(P_0, P_0)$. A program gives $2P_0 = (48, 155)$.
2. Now every key must come with a proof of possession $\pi = H'(pk)^x$, checked by $\hat e(\pi, g) = \hat e(H'(pk), pk)$, where $H'$ is a second hash function into $\mathbb{G}$. Let $E$ publish $pk_E = g^t pk_A^{-1}$ with a valid proof $\pi_E$. Show that $E$ can then compute a BLS signature of $A$, with the hash $H'$, on the message $pk_E$. If $pk_E \ne pk_A$, why is this a forgery in the sense of @def:dsig-unforgeable? What does $E$ know if $pk_E = pk_A$?
3. Why must $H'$ differ from the hash $H$ of the messages? Find an attack when $H' = H$ and a signer signs messages chosen by others.
:::

::: exercise exr:dsig-fdh-coron {level=4 source=coron2000}
Improve the loss of @thm:dsig-fdh as Coron did. Fix $\rho \in [0, 1)$. The algorithm $\mathcal{B}$ gets $(N, e, y)$ and runs $\mathcal{A}'$ of the proof of @thm:dsig-fdh. For each hash query $m_i$ it draws a uniform unit $r_i$ and a coin $c_i$ with $\Pr[c_i = 1] = \rho$. It answers $r_i^e$ if $c_i = 1$ and $y \, r_i^e$ if $c_i = 0$.

1. Show that all hash values are independent uniform units, and that the coins are independent of the view of $\mathcal{A}'$ up to the moment when $\mathcal{B}$ stops.
2. Say how $\mathcal{B}$ answers signing queries, when it stops, and how it finds a root of $y$ from a forgery on a message with $c_i = 0$.
3. Show that $\mathcal{B}$ succeeds with probability at least $\rho^{q_S} (1 - \rho) \Pr_{G_1}[\mathcal{A}' \text{ wins}]$.
4. Show that $\rho = q_S/(q_S + 1)$ gives $\rho^{q_S}(1 - \rho) \ge 1/(\mathrm{e}(q_S + 1))$, where $\mathrm{e}$ is the base of the natural logarithm. Conclude that
$$ \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) \le \mathrm{e}\,(q_S + 1) \, \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) + \frac{Q\,(p + q - 1)}{N} , $$
so that the loss is less than $3(q_S + 1)$ and no longer depends on $q_H$.
:::

::: exercise exr:dsig-forking-general {level=4 source=bellareneven2006}
Bellare and Neven state @lem:dsig-forking for any algorithm that gets a list of random values. This exercise shows that the bound is close to the truth.

1. Let the forking algorithm draw a new value only for $h'_J$ and keep $h_{J+1}, \ldots, h_Q$ in the second run. Show that @eq:dsig-forking still holds.
2. Let $S \subseteq \mathcal{C}$ have $p h$ elements with $0 < p < 1$. Let $\mathcal{A}$ output the first $j$ with $h_j \in S$ as $J$, and $J = 0$ if there is none. Show that $\mathrm{acc} = 1 - (1 - p)^Q$ and that $\mathrm{frk} = \mathrm{acc}\,(p - 1/h)$ for the forking algorithm of the text.
3. Show that $\mathrm{acc} \ge Q p \,(1 - (Q - 1)p/2)$. Conclude that when $Q p \le 1/5$, this $\mathcal{A}$ has $\mathrm{frk} \le \mathrm{acc}^2 / (0.9\, Q)$. So the factor $1/Q$ in @eq:dsig-forking cannot be replaced by a factor much larger than $1/Q$.
:::

::: exercise exr:dsig-compute {level=2 compute=true}
Use the package `signatures`.

1. Recover $x$ from the two runs $(5, 692)$ and $(9, 165)$ of @ex:dsig-two-runs with `Running.Extract`.
2. In @ex:dsig-ecdsa-nonce the signer used one nonce for $(r, s_1) = (252, 32)$ on $h_1 = 100$ and $(r, s_2) = (252, 505)$ on $h_2 = 200$, on the curve with $1021$ points. Recover $k$ and $d$ with `math/big`. Show that `Extract`, called on a `Group` with `Q` equal to 1021 and with the roles of the hashes and the answers exchanged, gives $k$.
:::

::: exercise exr:dsig-lean {level=2 lean=true}
Prove @eq:dsig-extract in Lean: two answers with one nonce give the key. The tactic `field_simp` clears the denominator once it knows that $e - e' \ne 0$.

```lean
example (p : ℕ) [Fact p.Prime] (k x e e' s s' : ZMod p)
    (hs : s = k + e * x) (hs' : s' = k + e' * x) (he : e ≠ e') :
    x = (s - s') / (e - e') := by
  sorry
```
:::
