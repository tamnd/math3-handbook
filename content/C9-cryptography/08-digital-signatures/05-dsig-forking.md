---
title: The forking lemma
---

Fiat and Shamir saw how to remove the checker from a protocol like Schnorr's [@fiatshamir1987]. The prover computes the challenge itself, as a hash of the commitment and the message. A signature is then a transcript that nobody could have made without the key. To prove this, we run a forger two times with one commitment and two answers of the hash function, and we read off the key as in @eq:dsig-extract. The **forking lemma** bounds the probability that this works. It is due to Pointcheval and Stern [@pointchevalstern2000]; we prove the general form of Bellare and Neven [@bellareneven2006].

## Schnorr signatures

Let $H$ be a hash function with values in $\mathbb{Z}/q\mathbb{Z}$. A hash with values in $\{0,1\}^\ell$ is read as a number and reduced modulo $q$. For a uniform string, this gives a value at statistical distance at most $q/2^{\ell}$ from uniform on $\mathbb{Z}/q\mathbb{Z}$. So we may take the values as uniform when $\ell$ is larger than $\log_2 q + \lambda$, at a cost of $q/2^\ell$ in the advantage for each query.

::: definition def:dsig-schnorr (Schnorr signature)
Let $g$ generate a group of prime order $q$, and let $H$ map pairs $(R, m)$ to $\mathbb{Z}/q\mathbb{Z}$. The **Schnorr signature** scheme has the keys of Schnorr's protocol, a uniform $x \in \mathbb{Z}/q\mathbb{Z}$ and $y = g^x$. To sign $m$, run the protocol with the challenge $e = H(R, m)$; the signature is $(R, s)$. To check $(R, s)$ on $m$, compute $e = H(R, m)$ and test $g^s = R \, y^e$.
:::

::: algorithm alg:dsig-schnorr (Schnorr signatures and the extraction)
1. key: draw $x \in \mathbb{Z}/q\mathbb{Z}$ uniformly; the public key is $y = g^x$
2. sign $m$: draw a fresh nonce $k \in \mathbb{Z}/q\mathbb{Z}$ uniformly and put $R := g^k$
3. $\quad$ $e := H(R, m)$ and $s := k + e x \bmod q$; output $(R, s)$
4. check $(R, s)$ on $m$: $e := H(R, m)$; output 1 if $g^s = R \, y^e$
5. extract: from two valid signatures $(R, s)$ and $(R, s')$ with hash values $e \ne e'$, output $x = (s - s') (e - e')^{-1} \bmod q$
:::

The check needs no separate test that $R$ lies in the group: if $g^s = R y^e$, then $R = g^s y^{-e}$ lies in it. The package `signatures` signs with SHA-256, reduced modulo $q$, as the hash. Its tests sign 200 messages in the running group and check them. They also check that two signatures with one nonce give the key by the last line of the algorithm.

```go file=examples/C9/signatures/schnorr.go region=sign
// Challenge returns H(R, m): SHA-256 of R, written with as many bytes as P,
// and of the message, read as a number modulo Q.
func (gr Group) Challenge(R *big.Int, msg []byte) *big.Int {
    h := sha256.New()
    h.Write(R.FillBytes(make([]byte, (gr.P.BitLen()+7)/8)))
    h.Write(msg)
    e := new(big.Int).SetBytes(h.Sum(nil))
    return e.Mod(e, gr.Q)
}

// Sign returns a Schnorr signature (R, s) on msg with the key x. The nonce k
// comes from r and must never be used again.
func (gr Group) Sign(x *big.Int, msg []byte, r io.Reader) (R, s *big.Int, err error) {
    k, err := Uniform(r, gr.Q)
    if err != nil {
        return nil, nil, err
    }
    R = gr.Commit(k)
    return R, gr.Answer(x, k, gr.Challenge(R, msg)), nil
}

// Verify checks g^s = R y^H(R, m), with R a unit below P and s below Q.
func (gr Group) Verify(y *big.Int, msg []byte, R, s *big.Int) bool {
    if R.Sign() <= 0 || R.Cmp(gr.P) >= 0 || s.Sign() < 0 || s.Cmp(gr.Q) >= 0 {
        return false
    }
    return gr.Check(y, R, gr.Challenge(R, msg), s)
}
```

The message must go into the hash together with $R$. If the challenge were only $H(R)$, a signature on one message would be a signature on every message. Many schemes in use also put $y$ into the hash, so that one signature belongs to one key.

## Two runs that part at one query

Let $\mathcal{A}$ be an algorithm that gets an input $\mathit{in}$ and $Q$ values $h_1, \dots, h_Q$ from a set $\mathcal{C}$ of size $h$. It also uses coins $\rho$. It outputs a pair $(J, \mathit{out})$ with $J \in \{0, 1, \dots, Q\}$. Think of the $h_i$ as the answers of the hash function to the queries of a forger, and of $J \ge 1$ as the number of the query that its forgery uses; $J = 0$ means failure. Let
$$ \mathrm{acc} = \Pr[J \ge 1] , $$
where $\mathit{in}$ has some law, $\rho$ is uniform, and the $h_i$ are uniform and independent.

The forking algorithm $F_{\mathcal{A}}$ gets $\mathit{in}$. It draws $\rho$ and $h_1, \dots, h_Q$, and runs $\mathcal{A}(\mathit{in}, h_1, \dots, h_Q; \rho)$ to get $(J, \mathit{out})$. If $J = 0$, it fails. Otherwise it draws new values $h'_J, \dots, h'_Q$ and runs
$$ \mathcal{A}(\mathit{in}, h_1, \dots, h_{J-1}, h'_J, \dots, h'_Q; \rho) $$
to get $(J', \mathit{out}')$. It succeeds, with the output $(\mathit{out}, \mathit{out}')$, if $J' = J$ and $h'_J \ne h_J$. The two runs have the same coins and the same first $J - 1$ answers, so they agree up to the moment when the $J$-th answer arrives (@fig:dsig-forking). Let $\mathrm{frk}$ be the probability that $F_{\mathcal{A}}$ succeeds.

::: figure fig:dsig-forking {fig=c9-dsig-forking width=0.86}
The two runs of the forking algorithm. They share the coins and the answers $h_1, \dots, h_{J-1}$, so they agree up to query $J$, the query $(R, m)$ that the forgery uses. There they get different answers, here $5$ and $9$, and from then on they may differ. If both end with a valid forgery on query $J$, the answers $692$ and $165$ lie on one line, and its slope $x = 123$ is the key.
:::

::: lemma lem:dsig-forking (Forking lemma)
With the notation above,
$$ \mathrm{frk} \ge \mathrm{acc} \left( \frac{\mathrm{acc}}{Q} - \frac{1}{h} \right) . $$ {#eq:dsig-forking}
:::

::: proof
Fix $j \in \{1, \dots, Q\}$. Let $X = (\mathit{in}, \rho, h_1, \dots, h_{j-1})$, and let $a_j(X)$ be the probability that $J = j$ given $X$, over the remaining values $h_j, \dots, h_Q$. Put $a_j = \mathbb{E}[a_j(X)] = \Pr[J = j]$, so that $a_1 + \dots + a_Q = \mathrm{acc}$.

Given $X$, the two runs use independent uniform values $(h_j, \dots, h_Q)$ and $(h'_j, \dots, h'_Q)$, with the same law. So the first run gives $J = j$ and the second run gives $J' = j$ with probability $a_j(X)^2$. The value $h'_j$ is uniform and independent of the first run, so $J = j$ and $h'_j = h_j$ together have probability at most $a_j(X)/h$. Hence
$$ \Pr[J = J' = j, \; h'_j \ne h_j \mid X] \ge a_j(X)^2 - \frac{a_j(X)}{h} . $$
Take the expectation over $X$. By Jensen's inequality for the convex function $t \mapsto t^2$ (@thm:jensen), $\mathbb{E}[a_j(X)^2] \ge a_j^2$. The events for different $j$ are disjoint, so
$$ \mathrm{frk} \ge \sum_{j=1}^{Q} a_j^2 - \frac{1}{h} \sum_{j=1}^{Q} a_j \ge \frac{1}{Q} \Big( \sum_{j=1}^{Q} a_j \Big)^2 - \frac{\mathrm{acc}}{h} = \frac{\mathrm{acc}^2}{Q} - \frac{\mathrm{acc}}{h} . $$
The middle step is the Cauchy-Schwarz inequality (@thm:cauchy-schwarz) for the vectors $(a_1, \dots, a_Q)$ and $(1, \dots, 1)$.
:::

The bound is the square of $\mathrm{acc}$, divided by $Q$. The square is the price of running the adversary two times and asking that both runs succeed. For $Q = 1$ the lemma gives the bound $\varepsilon (\varepsilon - 1/h)$ that Section 8.4 used for a cheating prover (@exr:dsig-forking-one).

## Schnorr signatures are unforgeable

::: theorem thm:dsig-schnorr (Security of Schnorr signatures)
Model $H$ as a random oracle with values uniform in $\mathbb{Z}/q\mathbb{Z}$. Let $\mathcal{A}$ be a forger against Schnorr signatures that makes at most $q_H$ queries to $H$ and $q_S$ signing queries and wins with probability $\varepsilon$. Put $Q = q_H + 1$ and
$$ \varepsilon' = \varepsilon - \frac{q_S (q_S + Q)}{q} . $$
If $\varepsilon' \ge 0$, then there is an algorithm $\mathcal{B}$ that runs $\mathcal{A}$ two times and finds $x$ from $y = g^x$, for a uniform $x$, with probability at least $\varepsilon' (\varepsilon'/Q - 1/q)$.
:::

::: proof
First we answer the signing queries without $x$, by the simulation of Section 8.4. Keep the oracle as a table. For a signing query $m$, draw $e$ and $s$ uniformly, put $R = g^s y^{-e}$, and enter $H(R, m) = e$ in the table; return $(R, s)$. This is exactly the law of a real signature with $H(R, m) = e$, unless the table already has a value at $(R, m)$. Each $R$ is uniform in the group, and the table holds fewer than $q_S + Q$ entries, so this happens with probability less than $(q_S + Q)/q$ for each query. A union bound (@thm:union-bound) over the $q_S$ queries shows that the simulated game differs from the real game with probability at most $q_S (q_S + Q)/q$.

Now we build the algorithm $\mathcal{A}'$ of the lemma. Its input is $\mathit{in} = y$. It runs $\mathcal{A}$ with the simulated signer, and it uses its coins $\rho$ for the coins of $\mathcal{A}$ and for the values of the simulation. The $i$-th query to $H$ at a point that is not yet in the table gets the answer $h_i$. When $\mathcal{A}$ outputs $(m, (R, s))$, the algorithm $\mathcal{A}'$ asks $H(R, m)$ itself if $\mathcal{A}$ did not; this is why $Q = q_H + 1$. It outputs $J = 0$ if the simulation failed, if $m$ was a signing query, or if the forgery is not valid. Otherwise $H(R, m)$ was not set by the simulation, since $m$ was never signed, so it is some $h_J$. Then $\mathcal{A}'$ outputs $J$ and $\mathit{out} = (R, s, h_J)$. In the simulated game $\mathcal{A}$ wins with probability at least $\varepsilon'$, so $\mathrm{acc} \ge \varepsilon'$.

The algorithm $\mathcal{B}$ runs the forking algorithm $F_{\mathcal{A}'}$ on $y$. Suppose that it succeeds, with the outputs $(R, s, h_J)$ and $(R', s', h'_J)$. Up to query $J$ the two runs see the same values, so they ask the same query $J$, and $(R', m') = (R, m)$. Both forgeries are valid: $g^s = R \, y^{h_J}$ and $g^{s'} = R \, y^{h'_J}$, with $h_J \ne h'_J$. By @eq:dsig-extract, $\mathcal{B}$ finds $x$. If $0 \le \varepsilon' < Q/q$, the bound is at most 0 and there is nothing to prove. Otherwise the lemma with $h = q$ gives the bound, since $t (t/Q - 1/q)$ grows with $t$ for $t \ge Q/(2q)$.
:::

The loss is large. A forger with $q_H = 2^{60}$ queries and $\varepsilon = 2^{-20}$ gives only a probability of about $\varepsilon^2/q_H = 2^{-100}$ of finding the logarithm. So the theorem is a statement about the shape of the scheme more than a guide to its parameters. On a good elliptic curve with a group of order about $2^{256}$, the best known attacks are the generic ones of Chapter 6. They need about $2^{128}$ steps, and the parameters are chosen for them.

::: check chk:dsig-forking
1. A signer uses $H(R)$ as the challenge, without the message. Forge a signature on a new message from one signature.
2. In @lem:dsig-forking, take $Q = 10$, $h = 1019$ and $\mathrm{acc} = 0.5$. What bound on $\mathrm{frk}$ does the lemma give?
3. Why does the simulated signer in the proof of @thm:dsig-schnorr need to program the oracle, and not only ask it?
:::
