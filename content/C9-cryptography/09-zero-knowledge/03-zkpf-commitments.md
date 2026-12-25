---
title: Commitments
---

The proof for graph isomorphism works because a copy $H$ of $G_0$ shows nothing by itself. Most statements have no such copy. For them the prover needs a way to fix an answer now and to show it later, so that the verifier cannot read it before then and the prover cannot change it after. On paper this is a locked box. Peggy puts a message into a box, locks it and gives the box to Victor. Later she gives him the key. The box hides the message until the key comes, and it binds Peggy to the message, since the box stays in Victor's hands.

## Hiding and binding

::: definition def:zkpf-commitment (Commitment scheme)
A **commitment scheme** is a triple of efficient algorithms. $\mathrm{Setup}(1^\lambda)$ returns a public key $pk$, and it is run honestly once. $\mathrm{Com}_{pk}(m; r)$ is a deterministic function of a message $m$ from a finite set $M_{pk}$ and a random string $r$ from a finite set $R_{pk}$. To commit to $m$, the committer draws a uniform $r \in R_{pk}$ and sends $c = \mathrm{Com}_{pk}(m; r)$. To open $c$, it sends $(m, r)$, and the receiver accepts if $c = \mathrm{Com}_{pk}(m; r)$. Two security games (@def:secd-game) say what the scheme must do.

1. Hiding. The challenger runs $\mathrm{Setup}$ and gives $pk$ to $\mathcal{A}$. The adversary names $m_0, m_1 \in M_{pk}$. The challenger draws $b$ and a uniform $r$, and sends $\mathrm{Com}_{pk}(m_b; r)$. The adversary returns a bit $b'$, and its advantage is $\lvert \Pr[b' = b] - \frac12 \rvert$.
2. Binding. The challenger runs $\mathrm{Setup}$ and gives $pk$ to $\mathcal{A}$. The adversary wins if it returns $(m, r, m', r')$ with $m \ne m'$ and $\mathrm{Com}_{pk}(m; r) = \mathrm{Com}_{pk}(m'; r')$. Its advantage is the probability that it wins.

The scheme is computationally hiding, or binding, if every efficient adversary has negligible advantage in the game. It is perfectly hiding if for every $pk$ that $\mathrm{Setup}$ can return and all $m_0, m_1$ the commitments $\mathrm{Com}_{pk}(m_0; r)$ and $\mathrm{Com}_{pk}(m_1; r)$ have the same law. It is perfectly binding if no $pk$ that $\mathrm{Setup}$ can return has two openings $(m, r)$, $(m', r')$ of one commitment with $m \ne m'$, and statistically binding if the probability over $pk$ that such openings exist is negligible.
:::

The receiver sees $pk$, so an adversary in the binding game knows everything that the receiver knows. The key must come from an honest setup: we will see that the person who makes $pk$ may keep a secret that breaks binding. @fig:zkpf-box shows the two phases and, for a small group, why one scheme has both properties.

::: figure fig:zkpf-box {fig=c9-zkpf-box width=0.95}
(a) The two phases of a commitment. (b) Pedersen's commitment in the subgroup of order $q = 11$ of the units modulo 23, with $g = 4$ and $h = g^3 = 18$. Of the 121 pairs $(m, r)$, the 11 marked ones open $c = g^5 h^7$. Each column holds exactly one of them, so $c$ fits every message equally well. The marked pairs solve $m + 3r \equiv 4 \pmod{11}$, and the two labeled ones give back $\log_g h = (5 - 6)/(3 - 7) = 3$ modulo 11.
:::

## Pedersen's commitment

Let $\mathrm{Gen}$ be a group generator as in @sec:dlgc-assumptions: on input $1^\lambda$ it returns a cyclic group $\mathbb{G}$ of prime order $q$ and a generator $g$. In the **Pedersen commitment** [@pedersen1992], $\mathrm{Setup}$ runs $\mathrm{Gen}$ and draws $h$ uniformly from $\mathbb{G} \setminus \{1\}$, and
$$ \mathrm{Com}_{pk}(m; r) = g^m h^r , \qquad m, r \in \mathbb{Z}/q\mathbb{Z} . $$ {#eq:zkpf-pedersen}

::: theorem thm:zkpf-pedersen (Pedersen's commitment hides perfectly and binds under the discrete logarithm assumption)
Pedersen's commitment is perfectly hiding. Let an adversary $\mathcal{A}$ win the binding game with probability $\varepsilon$ in time $t$. Then an algorithm for the discrete logarithm problem in the groups of $\mathrm{Gen}$ succeeds with probability at least $\varepsilon$, in time $t$ plus $O(1)$ operations in $\mathbb{G}$ and in $\mathbb{Z}/q\mathbb{Z}$. So the scheme is computationally binding if discrete logarithms are hard for $\mathrm{Gen}$.
:::

::: proof
Hiding. Fix $pk = (\mathbb{G}, q, g, h)$ with $h \ne 1$. Since $q$ is prime, $h$ generates $\mathbb{G}$, so $r \mapsto h^r$ is a bijection from $\mathbb{Z}/q\mathbb{Z}$ onto $\mathbb{G}$, and so is $r \mapsto g^m h^r$ for each fixed $m$. For uniform $r$ the commitment $g^m h^r$ is therefore uniform on $\mathbb{G}$, whatever $m$ is. The two laws in the hiding game are equal.

Binding. The algorithm $\mathcal{B}$ gets $(\mathbb{G}, q, g, y)$ with $y = g^a$ for a uniform $a$. If $y = 1$, it returns $0$, which is right. Otherwise it gives $pk = (\mathbb{G}, q, g, y)$ to $\mathcal{A}$. Given $y \ne 1$, the element $y$ is uniform on $\mathbb{G} \setminus \{1\}$, so $\mathcal{A}$ sees a key with the law of $\mathrm{Setup}$ and wins with probability $\varepsilon$. When it wins, it returns $m \ne m'$ and $r, r'$ with $g^m y^r = g^{m'} y^{r'}$, that is $g^{m - m'} = g^{a(r' - r)}$, so
$$ m - m' \equiv a (r' - r) \pmod q . $$
If $r = r'$, then $m \equiv m'$, which is false. So $r' - r$ is invertible modulo the prime $q$, and $\mathcal{B}$ returns $a = (m - m')(r' - r)^{-1} \bmod q$. It succeeds with probability $1/q + (1 - 1/q)\varepsilon \ge \varepsilon$.
:::

The proof shows more than the theorem says. Whoever knows $a = \log_g h$ can open any commitment to any message: from an opening $(m, r)$ and a new message $m'$, the string $r' = r + (m - m') a^{-1}$ opens the same box. This is why $\mathrm{Setup}$ must be honest. Commitments multiply well, too: $\mathrm{Com}(m; r) \cdot \mathrm{Com}(m'; r') = \mathrm{Com}(m + m'; r + r')$. Sections 9.6 and 9.7 use products of this kind.

::: example ex:zkpf-pedersen (A Pedersen commitment modulo 2039)
Take the running group: the squares modulo $P = 2039$, of prime order $q = 1019$, with $g = 4$. Let $h = 9$. A search of all exponents gives $\log_4 9 = 515$, but suppose that the setup forgot this number. To commit to $m = 5$ with $r = 77$, Peggy sends
$$ c = 4^5 \cdot 9^{77} \equiv 1024 \cdot 1780 \equiv 1893 \pmod{2039} . $$
Later she sends $(5, 77)$, and Victor computes the same product. For each other message there is exactly one $r'$ that opens 1893, by the bijection of the proof. With the secret 515 the formula above finds it: $r' = 540$ opens the box to $m' = 6$, and $r' = 1003$ opens it to $m' = 7$. Both openings pass the check, which a program confirms.
:::

## A commitment from a generator

A commitment can also rest on a weaker assumption. A [[pseudorandom-generator|pseudorandom generator]] from $n$ bits to $3n$ bits is an efficient deterministic map $G : \{0, 1\}^n \to \{0, 1\}^{3n}$. It is secure if every efficient distinguisher (@def:secd-distinguisher) has negligible advantage in telling $G(s)$, for a uniform seed $s$, from a uniform string of $3n$ bits. Chapter 2 studies such generators. Here we need only this property. Naor's scheme [@naor1991] commits to one bit. Its $\mathrm{Setup}$ draws a uniform $\rho \in \{0, 1\}^{3n}$, and
$$ \mathrm{Com}_\rho(0; s) = G(s) , \qquad \mathrm{Com}_\rho(1; s) = G(s) \oplus \rho , \qquad s \in \{0, 1\}^n . $$

::: proposition prop:zkpf-naor (Naor's commitment)
Naor's commitment is statistically binding: the probability over $\rho$ that some commitment has openings to both bits is at most $2^{-n}$. If $G$ is a secure pseudorandom generator, it is computationally hiding.
:::

Openings to both bits mean $G(s) = G(s') \oplus \rho$, that is $\rho = G(s) \oplus G(s')$. There are at most $2^{2n}$ such strings among the $2^{3n}$ values of $\rho$. For hiding, both commitments look like a uniform string, because $U \oplus \rho$ is uniform when $U$ is. The full proof, with the reduction to $G$, is @exr:zkpf-naor.

## One side for free

Pedersen's scheme binds only for efficient adversaries, and Naor's hides only for efficient ones. This is no accident.

::: proposition prop:zkpf-not-both (No commitment hides and binds perfectly)
Let a commitment scheme have at least two messages for each $pk$. If it is perfectly hiding, then for each $pk$ every commitment has openings to every message, so an adversary with unbounded time wins the binding game with probability 1. If it is perfectly binding, then an adversary with unbounded time wins the hiding game with probability 1.
:::

The proof is @exr:zkpf-not-both. So each scheme chooses which side rests on an assumption. A proof built on a perfectly hiding commitment can be perfect zero-knowledge, but it is sound only against efficient provers; such a proof is called an argument. A proof built on a perfectly binding commitment is sound against every prover, but its zero-knowledge is only computational. The proof of the next section takes the second way, with the commitment $(g^r, g^m h^r)$ of @exr:zkpf-elgamal-commitment.

::: check chk:zkpf-commitments
1. In @ex:zkpf-pedersen, which $r'$ opens 1893 to $m' = 5$, and why is there only one?
2. A setup returns $h = 1$ in Pedersen's scheme. Which property fails, and how?
3. Why does Naor's scheme use $3n$ output bits? What goes wrong in the count of the binding proof with $2n$ bits?
:::
