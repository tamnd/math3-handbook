---
title: The exchange and the man in the middle
---

In 1976 Diffie and Hellman showed how two parties who share no secret can agree on one over a public line [@diffie1976]. T1 meets the exchange as a fact about indices modulo a prime. This section states it for a group, says what a listener learns from it, and shows what an adversary who can change the messages does with it. The answer to the first question is the subject of the next section. The answer to the second is that the plain exchange gives no protection at all against such an adversary.

## The exchange

Let $\mathbb{G}$ be a cyclic group of prime order $q$ with generator $g$. The description $(\mathbb{G}, q, g)$ is public, and both parties know it.

1. Alice draws $a \leftarrow \mathbb{Z}/q\mathbb{Z}$ and sends $A = g^a$.
2. Bob draws $b \leftarrow \mathbb{Z}/q\mathbb{Z}$ and sends $B = g^b$.
3. Alice computes $K = B^a$, and Bob computes $K = A^b$.

The two values agree, since $B^a = g^{ba} = g^{ab} = A^b$. Each party does one power of its own and one with the received value, so the cost is two powers, about $2 \log_2 q$ multiplications each with repeated squaring. The parties keep $a$ and $b$ secret, and they draw new exponents for each exchange.

::: example ex:dlgc-exchange (The exchange in the running group)
In the running group, the squares modulo $2039$ with $g = 4$ of order $q = 1019$, let $a = 123$ and $b = 456$. Then
$$ A = 4^{123} \bmod 2039 = 572, \qquad B = 4^{456} \bmod 2039 = 1777 , $$
and
$$ K = 1777^{123} \bmod 2039 = 572^{456} \bmod 2039 = 348 . $$
A listener sees $572$ and $1777$. To find $348$ in the obvious way she needs $123$ from $572$ or $456$ from $1777$: a discrete logarithm in a group of order $1019$.
:::

The program computes the exchange in the same way. Its function `Middle` belongs to the attack below.

```go file=examples/C9/dlog/dlog.go region=exchange
// Exchange returns the public values A = g^a and B = g^b and the shared
// value g^(ab), computed by Alice as B^a.
func Exchange(gr Group, a, b *big.Int) (A, B, K *big.Int) {
    A = gr.Exp(gr.G, a)
    B = gr.Exp(gr.G, b)
    K = gr.Exp(B, a)
    return A, B, K
}

// Middle returns the keys of an adversary with exponent e who replaces A and
// B by E = g^e: the key E^a that Alice shares with it, and the key E^b that
// Bob shares with it.
func Middle(gr Group, a, b, e *big.Int) (E, KA, KB *big.Int) {
    E = gr.Exp(gr.G, e)
    return E, gr.Exp(E, a), gr.Exp(E, b)
}
```

## What a listener learns

A listener sees the transcript $(g^a, g^b)$. What must she not be able to do? The weakest demand is that she cannot compute $g^{ab}$. This is the computational Diffie-Hellman problem of @def:dlgc-cdh, and it is at most as hard as the problem of finding $a$: with $a$ she computes $(g^b)^a = g^{ab}$. But the parties want to use $K$ as a key, and a key that is only hard to compute may still leak some bits. The strong demand is that $K$ looks like a uniform element to the listener. This is the decisional problem of @def:dlgc-ddh. Under the computational assumption only, a key can still be made from $K$ with a hash in the random oracle model, as @prop:dlgc-hashed-elgamal does for encryption.

Both demands concern a listener who only reads. They say nothing about an adversary who also writes.

## The man in the middle

Suppose the adversary controls the line: it can stop a message, and it can send a message of its own in the name of either party. Alice and Bob have no way to tell where a group element comes from, since all elements look alike.

::: proposition prop:dlgc-man-in-the-middle (Man in the middle)
In the exchange above, let an adversary draw $e \leftarrow \mathbb{Z}/q\mathbb{Z}$, stop $A$ and $B$, and send $E = g^e$ to both parties. Then:

1. Alice holds the key $K_A = g^{ae}$ and Bob holds the key $K_B = g^{be}$, and the adversary computes both, as $A^e$ and $B^e$.
2. The view of Alice, that is $a$ and the received element, has the same law as in an exchange without the adversary, and the same holds for Bob.
:::

::: proof
1. Alice computes $E^a = g^{ea}$, and the adversary computes $A^e = g^{ae}$, the same element. In the same way Bob computes $E^b = g^{eb} = B^e$.

2. Without the adversary, Alice sees $a$ and $B = g^b$, where $a$ and $b$ are independent and uniform in $\mathbb{Z}/q\mathbb{Z}$. With the adversary, she sees $a$ and $E = g^e$, where $e$ is uniform and independent of $a$. These two pairs have the same law. The case of Bob is the same with $a$ replaced by $b$.
:::

This attack is called a **man-in-the-middle attack**. After the exchange the adversary can read and change all later traffic. When Alice sends a message encrypted under $K_A$, the adversary decrypts it, reads or changes it, encrypts it under $K_B$, and sends it on to Bob. Part 2 of the proposition says that no test of the received element can reveal the attack, since the received element has the same law as an honest one.

::: example ex:dlgc-middle (The man in the middle in the running group)
Take $a = 123$ and $b = 456$ as before, and let the adversary choose $e = 789$, so $E = 4^{789} \bmod 2039 = 1332$. Alice computes $1332^{123} \bmod 2039 = 386$, and Bob computes $1332^{456} \bmod 2039 = 360$. The adversary computes $572^{789} \bmod 2039 = 386$ and $1777^{789} \bmod 2039 = 360$. Alice and Bob believe that they share a key, but they hold two different keys, and the adversary holds both. @fig:dlgc-middle shows the run, and the test of the program checks the numbers.
:::

The proposition does not break any of the problems of the next section. The adversary computes no logarithm. It uses the fact that the exchange does not say who sent each element. So the cure is not a larger group but authentication: each party must be able to check that the element it receives comes from the other party. Chapter 8 gives the tool, digital signatures, and with it the exchange can be authenticated. Until then, every statement of this chapter about the exchange concerns a listener who only reads.

::: check chk:dlgc-opening
In the running group, find the public values and the shared key for $a = 5$ and $b = 7$. Suppose the adversary replaces only the element that Alice receives, by $E = g^e$, and sends $A$ on to Bob unchanged. Which key does each party hold, and which of them does the adversary know?
:::
