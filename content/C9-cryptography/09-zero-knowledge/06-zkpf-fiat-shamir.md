---
title: Proofs without a conversation
---

A proof of the earlier sections is a conversation, and it convinces only the verifier who took part. A listener cannot tell whether the challenges were random or agreed in advance. Often we want a proof that anybody can check later, such as a proof attached to a vote. Fiat and Shamir [@fiatshamir1987] replaced the verifier by a hash function. This section proves that the idea works in the random oracle model, and shows what must go into the hash.

## The transform

Let $(\mathcal{P}, \mathcal{V})$ be a Sigma protocol for a relation $R$, and let $H$ be a hash function whose values are challenges. The **Fiat-Shamir transform** makes a proof $\pi = (a, z)$ in one move. The prover computes its first message $a$, puts
$$ e = H(x, a) , $$ {#eq:zkpf-fiat-shamir}
and computes the answer $z$ to $e$. The verifier computes $e$ by @eq:zkpf-fiat-shamir and checks the transcript $(a, e, z)$. The hash plays the honest verifier: its value looks random, and the prover can ask for it only after $a$ is fixed. The Schnorr signature (@def:dsig-schnorr) is this transform with the message $m$ in the hash, $e = H(R, m)$. It leaves out the statement $y$, which is fixed with the key.

To prove anything we use the random oracle model of Chapter 4 (@def:hmsg-random-oracle). All parties may query one random oracle $H$, and a reduction may observe the queries and program the answers. Let $L$ be the set of statements $x$ that have a witness.

::: definition def:zkpf-nizk (Non-interactive zero-knowledge proof)
A non-interactive zero-knowledge proof for $R$ in the random oracle model is a pair of efficient algorithms with access to $H$. $\mathrm{Prove}^H(x, w)$ outputs a string $\pi$, and $\mathrm{Verify}^H(x, \pi)$ outputs accept or reject. It has three properties.

1. Completeness: for $(x, w) \in R$, $\mathrm{Verify}^H(x, \mathrm{Prove}^H(x, w))$ accepts.
2. Soundness with error $\varepsilon(Q)$: every algorithm with at most $Q$ queries to $H$, and no bound on its time, outputs a pair $(x, \pi)$ with $x \notin L$ and $\mathrm{Verify}^H(x, \pi) = \text{accept}$ with probability at most $\varepsilon(Q)$.
3. Zero knowledge: there is an efficient algorithm $\mathcal{S}$, the simulator, that answers queries to $H$ and requests for proofs, and keeps a state. Let $\mathcal{D}$ be efficient. In the real world, $\mathcal{D}$ queries the true $H$, and each request $(x, w) \in R$ gets $\mathrm{Prove}^H(x, w)$. In the simulated world, $\mathcal{S}$ answers both kinds of queries, and it gets only $x$ of each request. The two probabilities that $\mathcal{D}$ outputs 1 differ by a negligible amount.
:::

The simulator answers the hash queries, so it may program $H$. This is the power that replaces rewinding. It does not break soundness, since soundness speaks about the true oracle, and a prover cannot program it.

## Soundness and simulation

::: theorem thm:zkpf-fiat-shamir (The Fiat-Shamir transform)
Let $(\mathcal{P}, \mathcal{V})$ be a Sigma protocol for $R$ with the challenge set $\mathcal{C} = \{0, 1\}^\ell$. Suppose that each first message of the honest prover takes each value with probability at most $2^{-\beta}$. Let $H$ be a random oracle with outputs of $\ell$ bits. Then its Fiat-Shamir transform has three properties.

1. It is complete.
2. It is sound with error $\varepsilon(Q) = (Q + 1)/2^\ell$.
3. There is a simulator such that a distinguisher with $Q$ queries to $H$ and $Q_P$ requests has advantage at most $Q_P (Q + Q_P)/2^\beta$.
:::

When $\ell$ and $\beta$ grow linearly with $\lambda$ and $\mathcal{D}$ is efficient, both bounds are negligible. So the transform gives a non-interactive zero-knowledge proof. For Schnorr's protocol, $a = g^k$ is uniform in the group, so $2^\beta = q$, and challenges of $\ell$ bits need $2^\ell \le q$.

::: proof
Completeness holds because an honest transcript is accepting for every challenge.

For soundness, fix $x \notin L$ and a first message $a$. At most one $e \in \mathcal{C}$ has an answer $z$ with $(a, e, z)$ accepting. Two such challenges would give a witness for $x$ by special soundness, and $x$ has none. Let $\mathcal{A}$ make at most $Q$ queries and output $(x, (a, z))$. Change it so that it queries $H(x, a)$ before it outputs, if it has not done so. This adds at most one query. Now $\mathcal{A}$ wins only if some query $(x, a)$ with $x \notin L$ gets the one good challenge of $(x, a)$, if there is one. The answer to a new query is uniform in $\mathcal{C}$ and independent of the query, so this has probability at most $2^{-\ell}$ for each query. The union bound (@thm:union-bound) over $Q + 1$ queries gives the claim.

For zero knowledge, $\mathcal{S}$ keeps a table of the values of $H$ that it has given. A query of $H$ gets the value in the table, or a new uniform value that is then put in the table. A request $x$ is answered as follows: draw a uniform $e \in \mathcal{C}$, and run the simulator of the Sigma protocol on $(x, e)$ to get $(a, z)$. If $(x, a)$ is in the table, stop and output "fail". Else put $H(x, a) := e$ in the table and answer $(a, z)$.

Compare with a middle world. It is the real world, except that a request $(x, w)$ is answered by the honest prover as follows. It computes $a$ and draws a uniform $e$. It stops with "fail" if $(x, a)$ is in the table, and else it puts $H(x, a) := e$ and answers $(a, z)$ for this $e$. Until a failure, the middle world has the law of the real world. In the real world, $e = H(x, a)$ is a new uniform value whenever $(x, a)$ has no value yet. So the two worlds differ only on the event "fail". Each request finds at most $Q + Q_P$ entries in the table, and $a$ takes each value with probability at most $2^{-\beta}$. So each request fails with probability at most $(Q + Q_P) 2^{-\beta}$, and some request fails with probability at most $Q_P (Q + Q_P) 2^{-\beta}$.

The middle world and the simulated world have the same law. In both, $e$ is uniform, and given $e$ the pair $(a, z)$ has the law of an honest run with the challenge $e$, by the third property of @def:zkpf-sigma. The event "fail" depends only on $(x, a)$ and the table, so it has the same law too. So the advantage of $\mathcal{D}$ is at most $Q_P (Q + Q_P)/2^\beta$.
:::

## What goes into the hash

The statement $x$ is part of the input of $H$ in @eq:zkpf-fiat-shamir. A weak form hashes only the first message, $e = H(a)$. The proof of soundness then fails: a cheater can choose $x$ after it knows $e$. Bernhard, Pereira and Warinschi [@bernhard2012] showed that the weak form occurred in practice, and that it breaks the security argument of voting schemes. The next example shows the attack on the proof of equal logarithms @eq:zkpf-dleq.

::: example ex:zkpf-weak-fs (A false statement with the weak hash)
Take the running group and $h = 4^{700} \bmod 2039 = 854$. A cheater picks $k_1 = 10$, $k_2 = 20$ and $z = 30$, and sends $a_1 = 4^{10} \bmod 2039 = 530$ and $a_2 = 854^{20} \bmod 2039 = 1049$. The weak hash of the program gives $e = H(530, 1049) = 393$. Only now does the cheater choose the statement:
$$ A = (g^z a_1^{-1})^{e^{-1}} = 949 , \qquad B = (h^z a_2^{-1})^{e^{-1}} = 1171 , $$
with $e^{-1}$ taken modulo 1019. Both checks of @eq:zkpf-dleq hold: $4^{30} = 1454 = 530 \cdot 949^{393}$ and $854^{30} = 819 = 1049 \cdot 1171^{393}$, all modulo 2039. But $\log_4 A = 892$ and $\log_h B = 446$, so the statement is false. With the statement in the hash, $e = H(g, h, A, B, a_1, a_2) = 851$, and the check fails.
:::

The rule is to hash the full statement, with the group, the generators and every public value, and the first message. Different uses of one hash need different prefixes, as in @pit:hmsg-domains.

## A vote that proves itself

The pieces of this chapter now give a simple vote. An authority publishes an ElGamal key $h = g^x$ (@def:dlgc-elgamal). A voter with the vote $v \in \{0, 1\}$ draws a uniform $r$ and posts the box
$$ (C_1, C_2) = (g^r, g^v h^r) , $$ {#eq:zkpf-vote}
an ElGamal encryption of $g^v$. Every pair in $\mathbb{G}^2$ has this form for exactly one $r$ and one exponent $v$ modulo $q$. A voter could post $v = 5$, and nothing in the box shows it. So the voter adds a proof that $v = 0$ or $v = 1$. Side $s$ is the statement $(h, C_1, C_2 g^{-s})$ of equal logarithms, with the witness $r$ when $v = s$. The proof joins the two sides by @alg:zkpf-or, and the transform makes it one message, with $e = H(h, C_1, C_2, a_0, a_1)$.

```go file=examples/C9/zkproofs/sigma.go region=or
// CastVote encrypts v with the key h and proves that v is 0 or 1. The true
// side v runs the proof of equal logarithms with a fresh k. The other side
// is simulated: its challenge and answer are drawn first, and its first
// message is computed from them. The challenge of the true side is what
// is left of the hashed challenge e, so that E0 + E1 = e modulo Q.
func CastVote(h, v, r int64, rnd *rand.Rand) Vote {
    t := Vote{C1: Exp(G, r), C2: Mul(Exp(G, v), Exp(h, r))}
    o := 1 - int(v)
    k := rnd.Int64N(Q)
    eo, zo := rnd.Int64N(Q), rnd.Int64N(Q)
    bo := side(t.C2, o)
    fake1 := Mul(Exp(G, zo), Inv(Exp(t.C1, eo), P))
    fake2 := Mul(Exp(h, zo), Inv(Exp(bo, eo), P))
    if v == 0 {
        t.A1, t.A2, t.B1, t.B2 = Exp(G, k), Exp(h, k), fake1, fake2
    } else {
        t.A1, t.A2, t.B1, t.B2 = fake1, fake2, Exp(G, k), Exp(h, k)
    }
    e := Hash(h, t.C1, t.C2, t.A1, t.A2, t.B1, t.B2)
    ev := Mod(e-eo, Q)
    zv := Mod(k+ev*r, Q)
    if v == 0 {
        t.E0, t.Z0, t.E1, t.Z1 = ev, zv, eo, zo
    } else {
        t.E0, t.Z0, t.E1, t.Z1 = eo, zo, ev, zv
    }
    return t
}

// CheckVote checks that the two challenges add up to the hashed challenge
// and that both sides are accepted conversations.
func CheckVote(h int64, t Vote) bool {
    e := Hash(h, t.C1, t.C2, t.A1, t.A2, t.B1, t.B2)
    return Mod(t.E0+t.E1, Q) == e &&
        EqCheck(G, h, t.C1, side(t.C2, 0), t.A1, t.A2, t.E0, t.Z0) &&
        EqCheck(G, h, t.C1, side(t.C2, 1), t.B1, t.B2, t.E1, t.Z1)
}
```

::: proposition prop:zkpf-vote (The proof of a vote)
Model $H$ as a random oracle with uniform values in $\mathbb{Z}/q\mathbb{Z}$. Then an honest vote passes `CheckVote`. A box with $v \notin \{0, 1\}$ passes with probability at most $(Q + 1)/q$ for a cheater with $Q$ queries. The proofs can be simulated from the boxes, with advantage at most $Q_P (Q + Q_P)/q$.
:::

::: proof
By @exr:zkpf-dleq and @prop:zkpf-or, the protocol of the two sides is a Sigma protocol with the challenge set $\mathbb{Z}/q\mathbb{Z}$. Its honest first message contains $(g^k, h^k)$ with $k$ uniform, so it takes each value with probability at most $1/q$. The proof of @thm:zkpf-fiat-shamir uses only that the values of $H$ are uniform in the challenge set. So it applies with $2^\ell$ and $2^\beta$ replaced by $q$. A box with $v \notin \{0, 1\}$ is a false statement for both sides, and therefore for the joined protocol.
:::

So the box shows only that $v$ is 0 or 1. The box hides $v$ when the decisional Diffie-Hellman problem is hard (@thm:dlgc-elgamal), and the proof can be made from the box. The product of all boxes is a box of the sum of the votes, and the authority opens only this product. @exr:zkpf-vote completes the count.

::: example ex:zkpf-vote (One vote in the running group)
The authority has the key $h = 4^{456} \bmod 2039 = 1777$. A voter with $v = 1$ and $r = 300$ posts $(C_1, C_2) = (4^{300}, 4 \cdot 1777^{300}) = (522, 701)$. Side 0 is false, and the voter simulates it with $e_0 = 128$ and $z_0 = 344$. This gives $a_0 = (1913, 1054)$, and indeed $4^{344} = 740 = 1913 \cdot 522^{128}$ and $1777^{344} = 1281 = 1054 \cdot 701^{128}$. For side 1, with $C_2 / 4 = 685$, the voter draws $k = 441$ and sends $a_1 = (4^{441}, 1777^{441}) = (1225, 178)$. The hash gives $e = 840$. So $e_1 = 840 - 128 = 712$ and $z_1 = 441 + 712 \cdot 300 \bmod 1019 = 51$. The checks of side 1 are $4^{51} = 313 = 1225 \cdot 522^{712}$ and $1777^{51} = 60 = 178 \cdot 685^{712}$. All numbers are modulo 2039. @fig:zkpf-or shows the split.
:::

::: check chk:zkpf-fiat-shamir
1. A Fiat-Shamir proof uses challenges of 128 bits. A cheater makes $2^{60}$ queries. Bound its chance to prove a false statement.
2. In @ex:zkpf-weak-fs, why can the cheater not choose $A$ and $B$ first, and then $a_1$ and $a_2$?
3. A second voter copies the box and the proof of a first voter. Does the copy pass `CheckVote`? What could be added to the input of the hash to stop this?
:::
