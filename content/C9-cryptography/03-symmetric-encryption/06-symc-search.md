---
title: Search for the key
---

One attack works against each cipher with short keys. The adversary knows a message block $m$ and its ciphertext $c = E_k(m)$. It tries all keys $k'$ and keeps those with $E_{k'}(m) = c$. With $\kappa$ bits of key this takes at most $2^\kappa$ cipher calls, and $2^{\kappa - 1}$ on average. How large must $\kappa$ be?

First a question about the result. Is the key that survives the right one? If the cipher behaves like $2^\kappa$ independent random permutations, a wrong key passes the test for one pair with probability $2^{-n}$. For $s$ different pairs the probability is about $2^{-sn}$, so the expected number of wrong keys that pass is about
$$ 2^{\kappa} \cdot 2^{-sn} . $$ {#eq:symc-wrong-keys}
For AES-128 one pair leaves about one wrong key, and two pairs leave none in practice.

## Why DES ended

The Data Encryption Standard, DES, was the standard of the United States from 1977 to 2005. It is a Feistel network. Such a cipher cuts a block into two halves $(L, R)$ of the same length. One **Feistel round** with the round key $k_i$ and the round function $f$ is
$$ (L, R) \mapsto \bigl(R,\; L \oplus f(k_i, R)\bigr) . $$ {#eq:symc-feistel}
The half $R$ comes out unchanged. So whoever knows $k_i$ can compute $f(k_i, R)$ again and add it a second time, which gives $L$ back. This works for every function $f$, also when $f$ itself cannot be inverted. A **Feistel network** is several such rounds in a row, and it is decrypted by undoing the rounds, the last one first.

DES has 16 rounds, blocks of 64 bits and keys of 56 bits. Its rounds have stood up well. Its key was too short from the first day. In 1977 Diffie and Hellman described a machine of one million chips that would try all keys in a day, and they put its price at 20 million dollars [@diffiehellman1977]. In 1998 a machine for less than 250,000 dollars found a key in 56 hours [@eff1998].

::: example ex:symc-key-sizes (56 bits and 128 bits)
Let one processor try $10^9$ keys per second. For DES it needs $2^{56}/10^9$ seconds, or 2.3 years. The search splits perfectly: 1000 processors need 20 hours. For AES-128 take $10^9$ such processors. They need $2^{128}/10^{18}$ seconds, and this is about $10^{13}$ years, some 800 times the age of the universe.
:::

Each bit of key doubles the work of the adversary, while the user pays almost nothing. This is the reason why a key of 128 bits is considered enough against search on ordinary computers.

## Two keys are not twice as good

When DES became weak, there was much hardware for it. Could one encrypt two times with two keys? The double cipher
$$ E^{(2)}_{k_1, k_2}(m) = E_{k_2}(E_{k_1}(m)) $$ {#eq:symc-double}
has $2\kappa$ bits of key, so a plain search takes $2^{2\kappa}$ steps. But the adversary can work from both ends. If $c = E_{k_2}(E_{k_1}(m))$, then
$$ E_{k_1}(m) = E_{k_2}^{-1}(c) . $$ {#eq:symc-middle}
The left side does not contain $k_2$, and the right side does not contain $k_1$. The adversary computes both lists and looks for a common value in the middle. This is the **meet-in-the-middle attack** [@diffiehellman1977].

::: algorithm alg:symc-meet-middle (Meet in the middle)
1. input: a pair $(m, c)$ with $c = E^{(2)}_{k_1, k_2}(m)$, and a few more pairs
2. for each key $k$ store $k$ in a table under the entry $E_k(m)$
3. for each key $k'$ compute $y = E_{k'}^{-1}(c)$; for each $k$ that is stored under $y$, note the candidate $(k, k')$
4. test the candidates with the other pairs, and return those that pass
:::

::: proposition prop:symc-double (Double encryption adds one bit)
Steps 2 and 3 of @alg:symc-meet-middle make $2^{\kappa+1}$ cipher calls and store $2^\kappa$ entries. Their candidates are exactly the pairs $(k, k')$ with $E^{(2)}_{k, k'}(m) = c$, and the right pair is among them. If each wrong pair is a candidate with probability $2^{-n}$, then the expected number of wrong candidates is less than $2^{2\kappa - n}$.
:::

The proof is @exr:symc-double. For DES the attack makes $2^{57}$ cipher calls, not $2^{112}$. It needs memory for $2^{56}$ entries, and this is a real cost, but not one to rely on. About $2^{112 - 64} = 2^{48}$ wrong candidates remain after one pair, and a second pair removes nearly all.

::: example ex:symc-meet (A toy cipher with 16-bit keys)
The cipher `Toy` of our program is a Feistel network of 8 rounds (@eq:symc-feistel) with a swap of the halves at the end. It has blocks of 32 bits and keys of 16 bits. We take the keys $k_1 = \texttt{1a2b}$ and $k_2 = \texttt{3c4d}$ and give the program two pairs. The message $\texttt{00000000}$ has the ciphertext $\texttt{cc82fb7d}$, and $\texttt{00000001}$ has $\texttt{0365f5be}$.

After $2^{17} = 131072$ cipher calls there are three candidates: $(\texttt{95fd}, \texttt{307e})$, $(\texttt{1a2b}, \texttt{3c4d})$ and $(\texttt{18b4}, \texttt{eb59})$. Only the second fits the other pair. A plain search has $2^{32}$, or more than four billion, pairs of keys to go through. The formula $2^{2\kappa - n}$ predicts about one wrong candidate, and over 60 random pairs of keys the program finds 1.10 on average.
:::

```go file=examples/C9/symmetric/search.go region=meet
// MeetMiddle returns all pairs with Toy(k2, Toy(k1, m)) = c.
func MeetMiddle(m, c uint32) (found []KeyPair) {
    table := make(map[uint32][]uint16)
    for k := 0; k < 1<<16; k++ {
        y := Toy(uint16(k), m)
        table[y] = append(table[y], uint16(k))
    }
    for k := 0; k < 1<<16; k++ {
        for _, k1 := range table[ToyInverse(uint16(k), c)] {
            found = append(found, KeyPair{k1, uint16(k)})
        }
    }
    return found
}
```

Three encryptions do help. Triple DES computes $E_{k_3}(E_{k_2}^{-1}(E_{k_1}(m)))$. The inverse in the middle has a practical reason: with $k_1 = k_2 = k_3$ the result is plain DES, so new machines could talk to old ones. Meeting in the middle now has one key on one side and two on the other. It takes about $2^{2\kappa} = 2^{112}$ calls in place of $2^{168}$, and no machine can do that. Triple DES ended for another reason, its blocks of 64 bits (@ex:symc-sizes). The last version of its standard allowed at most $2^{20}$ blocks, or 8 MiB, under one set of keys [@barkermouha2017]. Since the end of 2023 it is no longer allowed for encryption in systems of the United States government [@barkerroginsky2019].

## Quantum search

A quantum computer searches faster. Grover's algorithm finds a marked element among $M$ elements with about $\frac{\pi}{4} \sqrt{M}$ evaluations of the test [@grover1996]. For a key of $\kappa$ bits this is about $2^{\kappa/2}$ in place of $2^\kappa$: the exponent is halved. AES-128 would fall after about $2^{64}$ evaluations, and AES-256 after about $2^{128}$.

These evaluations are not like the steps of a normal search. Each one is a full AES on a quantum computer without errors, and they must run one after the other. Sharing the search among $w$ machines makes it faster only by the factor $\sqrt{w}$. No machine of today comes near this. Whoever wants to be safe for many decades takes a key of 256 bits, and the cost is 14 rounds in place of 10. For the public-key ciphers of Chapters 5 to 7 quantum computers are a much greater danger.

::: pitfall pit:symc-key-length (A long key does not make a good cipher)
The length of the key bounds the security from above. It says nothing from below. The cipher of @exr:secd-two-time can have a key of a million bits, and it is broken after two messages. The next section shows how a cipher can fall long before its keys have been searched.
:::

::: check chk:symc-search
1. A key of 80 bits is searched by $10^6$ processors with $10^9$ keys per second each. About how many years does the whole search take?
2. An adversary has memory for only $2^{\kappa - 4}$ entries. How can it still meet in the middle, and what does it pay?
3. For the toy cipher, how many wrong candidates for $(k_1, k_2)$ do you expect if two pairs are used from the start?
:::
