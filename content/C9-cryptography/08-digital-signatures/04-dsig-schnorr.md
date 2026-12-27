---
title: Schnorr's identification
---

Before we sign, we look at a simpler task. A prover holds a secret $x$, and a checker holds the public value $y = g^x$. The prover must convince the checker that it knows $x$. A password does this badly: a listener who sees it once can use it again. Schnorr's protocol [@schnorr1991] uses a new conversation each time, and a listener learns nothing from it that helps later. Section 8.5 turns the protocol into a signature.

## Commitment, challenge and answer

::: definition def:dsig-identification (Identification scheme)
An **identification scheme** consists of an algorithm $\mathrm{Gen}$, a prover $\mathsf{P}$ and a checker $\mathsf{V}$. $\mathrm{Gen}(1^\lambda)$ outputs a pair $(pk, sk)$; the prover gets $sk$, and the checker gets $pk$. A run has three moves.

1. The prover draws coins, computes a commitment $R$ and sends it. It keeps a state.
2. The checker draws a challenge $e$ uniformly from a set $\mathcal{C}$ of size $h$ and sends it.
3. The prover computes an answer $s$ from $sk$, its state and $e$, and sends it.

Then the checker outputs $\mathsf{V}(pk, R, e, s) \in \{0, 1\}$, where $\mathsf{V}$ is a deterministic algorithm. The triple $(R, e, s)$ is a transcript. The scheme is correct if the checker accepts every honest run.
:::

The attack that we want to stop is that of a listener. In the game, the adversary gets $pk$ and as many transcripts of honest runs as it asks for. Then it plays the prover against an honest checker: it sends some $R$, gets a uniform $e \in \mathcal{C}$, and sends some $s$. It wins if the checker accepts. The scheme is secure against a listener if every efficient adversary wins with negligible probability (@def:secd-negligible).

An adversary that guesses the challenge before it sends $R$ wins with probability $1/h$, as we show below for Schnorr's protocol. So the set of challenges must be large. A stronger attack lets the adversary play the checker in some runs before it tries to pass. We do not need that notion here.

## Schnorr's protocol

Let $g$ generate a group of prime order $q$, as in Chapter 6. In the running group of this volume, $g = 4$ has the order $q = 1019$ in the units modulo $2039$. The secret key is a uniform $x \in \mathbb{Z}/q\mathbb{Z}$, and the public key is $y = g^x$. The challenges are the numbers $0, 1, \dots, h - 1$ for some $h \le q$, read in $\mathbb{Z}/q\mathbb{Z}$.

1. The prover draws a uniform nonce $k \in \mathbb{Z}/q\mathbb{Z}$ and sends $R = g^k$.
2. The checker sends a uniform challenge $e$.
3. The prover sends $s = k + e x \bmod q$.

The checker accepts if
$$ g^s = R \, y^e . $$ {#eq:dsig-schnorr-check}
The scheme is correct: $g^q = 1$, so $g^s = g^{k + e x} = g^k (g^x)^e = R \, y^e$. @fig:dsig-schnorr shows a run with the numbers of the next example.

::: figure fig:dsig-schnorr {fig=c9-dsig-schnorr width=0.86}
A run of Schnorr's protocol in the running group, with $x = 123$ and the nonce $k = 77$. The prover commits to $R = 4^{77} \bmod 2039 = 360$, the checker sends the challenge $5$, and the prover answers $s = 77 + 5 \cdot 123 = 692$. The checker tests $4^{692} = 360 \cdot 572^5$ modulo 2039; both sides are $272$.
:::

::: example ex:dsig-two-runs (Two runs with one commitment)
Take $x = 123$. Then $y = 4^{123} \bmod 2039 = 572$. With the nonce $k = 77$ the commitment is $R = 4^{77} \bmod 2039 = 360$.

For the challenge $e = 5$ the answer is $s = 77 + 5 \cdot 123 = 692$. The checker computes $4^{692} \bmod 2039 = 272$ and $572^5 \bmod 2039 = 182$, and $360 \cdot 182 = 65520 = 32 \cdot 2039 + 272$. It accepts.

For the challenge $e' = 9$ the answer is $s' = 77 + 9 \cdot 123 = 1184 \equiv 165 \pmod{1019}$. The checker computes $4^{165} \bmod 2039 = 828$ and $572^9 \bmod 2039 = 614$, and $360 \cdot 614 = 221040 = 108 \cdot 2039 + 828$. It accepts.

Now suppose that somebody sees both runs. The commitment is the same, so
$$ x \equiv \frac{s - s'}{e - e'} = \frac{692 - 165}{5 - 9} \equiv 527 \cdot (-4)^{-1} \equiv 527 \cdot 764 \equiv 123 \pmod{1019} , $$
since $-4 \equiv 1015$ and $1015 \cdot 764 = 775460 = 761 \cdot 1019 + 1$. The two runs give the key.
:::

The example is a general fact. Suppose that $(R, e, s)$ and $(R, e', s')$ are two accepted transcripts with the same commitment and $e \ne e'$. Divide the two checks: $g^{s - s'} = y^{e - e'} = g^{x (e - e')}$. Since $g$ has the prime order $q$ and $e - e' \not\equiv 0 \pmod q$,
$$ x = (s - s') (e - e')^{-1} \bmod q . $$ {#eq:dsig-extract}
This holds for any two accepted answers, also those of a cheater, not only for honest ones. In the honest case, the answers lie on the line $s = k + x e$ over $\mathbb{Z}/q\mathbb{Z}$, and the key is its slope. @fig:dsig-line in the introduction of the chapter shows the two points of the example on it. So a prover must never use one nonce for two challenges. The same mistake breaks the signatures of Sections 8.5 and 8.6.

The package `signatures` carries out the three moves and the extraction. Its tests check the numbers of @ex:dsig-two-runs.

```go file=examples/C9/signatures/schnorr.go region=identify
// Commit returns the first message R = g^k for the nonce k.
func (gr Group) Commit(k *big.Int) *big.Int { return gr.Exp(gr.G, k) }

// Answer returns s = k + e x mod Q.
func (gr Group) Answer(x, k, e *big.Int) *big.Int {
    s := new(big.Int).Mul(e, x)
    s.Add(s, k)
    return s.Mod(s, gr.Q)
}

// Check reports whether g^s = R y^e mod P.
func (gr Group) Check(y, R, e, s *big.Int) bool {
    right := new(big.Int).Mul(R, gr.Exp(y, e))
    right.Mod(right, gr.P)
    return gr.Exp(gr.G, s).Cmp(right) == 0
}

// Extract returns x = (s1 - s2)/(e1 - e2) mod Q from two answers to one
// commitment. It needs e1 != e2 mod Q.
func (gr Group) Extract(e1, s1, e2, s2 *big.Int) *big.Int {
    num := new(big.Int).Sub(s1, s2)
    den := new(big.Int).Sub(e1, e2)
    den.Mod(den, gr.Q)
    num.Mul(num, new(big.Int).ModInverse(den, gr.Q))
    return num.Mod(num, gr.Q)
}
```

## What a listener sees

Anybody can make transcripts that pass the check without $x$. Draw $e \in \mathcal{C}$ and $s \in \mathbb{Z}/q\mathbb{Z}$ uniformly, and put
$$ R = g^s \, y^{-e} . $$ {#eq:dsig-simulate}
Then $g^s = R \, y^e$, so the checker accepts. For example, $e = 3$ and $s = 500$ give $R = 1616$ in the running group, and $4^{500} \bmod 2039 = 277 = 1616 \cdot 572^3 \bmod 2039$.

These false transcripts have exactly the law of honest ones. In an honest run, $e$ is uniform, and $s = k + e x$ is uniform on $\mathbb{Z}/q\mathbb{Z}$ and independent of $e$, because $k$ is uniform and independent of $e$. Then $R = g^s y^{-e}$ by the check. So in both cases $(e, s)$ is uniform on $\mathcal{C} \times \mathbb{Z}/q\mathbb{Z}$, and $R$ is the same function of $(e, s)$. A listener could have made all the transcripts that it sees by itself, from $y$ and nothing else. They do not help it.

The false transcripts need $e$ before $R$. This shows why the challenge must come after the commitment. A cheater who knows the challenge in advance computes $R$ by @eq:dsig-simulate and passes. A cheater who guesses the challenge passes with probability $1/h$. Can a cheater do much better? Suppose that it passes with probability $\varepsilon$. Run it, and if it passes, run it again from the moment after it sent $R$, with a new challenge. If it passes a second time with a different challenge, @eq:dsig-extract gives $x$. Section 8.5 shows that both runs pass with different challenges with probability at least $\varepsilon (\varepsilon - 1/h)$. So a cheater who passes with probability well above $1/h$ gives an algorithm that finds discrete logarithms. Together with the simulation, this shows that Schnorr's protocol is secure against a listener when discrete logarithms in the group are hard (@exr:dsig-listener).

The simulation is the idea of zero knowledge, and the extraction from two answers is the idea of a proof of knowledge. Chapter 9 studies both for protocols of this shape in general.

::: check chk:dsig-schnorr
1. In @ex:dsig-two-runs, what is the answer to the challenge $e = 1$? Check it with $4^{200} \bmod 2039 = 2020$.
2. A careless prover answers the challenges $2$ and $3$ with one commitment. What is $x$ in terms of the two answers?
3. In the false transcripts of @eq:dsig-simulate, the challenge is chosen first. Why does this not let a cheater pass against a real checker?
:::
