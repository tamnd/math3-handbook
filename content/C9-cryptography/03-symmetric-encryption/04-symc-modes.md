---
title: Modes of operation
---

AES encrypts 16 bytes. A photo has millions. The first idea is to cut the message into blocks $m_1, \ldots, m_\ell$ of $n$ bits and to send $E_k(m_1), \ldots, E_k(m_\ell)$. This way has the name electronic codebook, or ECB. It makes no random choices, so by @prop:symc-deterministic it has no CPA security. The damage is easy to see.

::: example ex:symc-ecb (A drawing, block by block)
The drawing in @fig:symc-modes has 72 by 48 pixels, and each pixel has 2 bytes. A block of 16 bytes covers 4 by 2 pixels, so there are 432 blocks. Only 26 of them are different, because most blocks are all white or all dark. AES sends equal blocks to equal blocks. So the ciphertext also has 26 different blocks, and the house and the tree are still there. In counter mode, which we define below, all 432 blocks of the ciphertext are different.
:::

::: figure fig:symc-modes {fig=c9-symc-modes width=1.0}
A drawing and two ciphertexts under the same key of AES-128. A pixel of a ciphertext is dark if the first of its 16 bits is 1.
:::

The defect is not in AES. A perfect random permutation would do the same. We need a rule that turns a block cipher into a cipher for long messages, a mode of operation. The rule must bring in random choices, and it must make sure that $E_k$ meets a new input for each block.

::: definition def:symc-cbc (Cipher block chaining)
Let $E$ be a block cipher with block length $n$. In **cipher block chaining**, or CBC mode, a message of $\ell$ blocks $m_1, \ldots, m_\ell$ is encrypted with a new uniform block $c_0 \leftarrow \{0, 1\}^n$ and
$$ c_i = E_k(m_i \oplus c_{i-1}) \qquad (i = 1, \ldots, \ell) . $$ {#eq:symc-cbc}
The ciphertext is $c_0 \,\|\, c_1 \,\|\, \cdots \,\|\, c_\ell$, and $m_i = E_k^{-1}(c_i) \oplus c_{i-1}$.
:::

The block $c_0$ is called the initial value. Each ciphertext block serves as the random mask for the next message block. Counter mode has another idea. It does not send the message through $E_k$ at all, but uses $E_k$ to make a pad (@fig:symc-cbc-ctr).

::: definition def:symc-ctr (Counter mode)
Let $E$ be a block cipher with block length $n$, and let $n = \nu + t$. In **counter mode**, or CTR mode, a message of $\ell \le 2^t$ blocks is encrypted with a new nonce $N \leftarrow \{0, 1\}^\nu$ and
$$ c_i = E_k(N \,\|\, \langle i - 1 \rangle) \oplus m_i \qquad (i = 1, \ldots, \ell) , $$ {#eq:symc-ctr}
where $\langle j \rangle$ is the number $j$ written with $t$ bits. The ciphertext is $N \,\|\, c_1 \,\|\, \cdots \,\|\, c_\ell$. The last block of a message may be shorter than $n$ bits. Then only the start of the last pad is used.
:::

::: figure fig:symc-cbc-ctr {fig=c9-symc-cbc-ctr width=1.0}
The two modes for a message of three blocks. In (a) each block waits for the one before it. In (b) the columns do not depend on each other.
:::

Common sizes for counter mode with AES are $\nu = 96$ and $t = 32$, so one message can have up to $2^{32}$ blocks, or 64 GiB. The program has the same sizes. It agrees with the Go library on random messages of 0 to 200 bytes. A final incomplete block needs no extra line, since the function `Xor` stops at the end of the shorter word.

```go file=examples/C9/symmetric/modes.go region=modes
// CBC encrypts msg, whose length is a multiple of 16, by cipher block
// chaining. The block c0 must be random.
func CBC(key, c0 [16]byte, msg []byte) []byte {
    out, last := c0[:], c0
    for ; len(msg) > 0; msg = msg[16:] {
        last = Encrypt(key, [16]byte(Xor(last[:], msg[:16])))
        out = append(out, last[:]...)
    }
    return out
}

// CTR encrypts or decrypts msg in counter mode. The nonce must be new.
func CTR(key [16]byte, nonce [12]byte, msg []byte) []byte {
    var out []byte
    for i := 0; i < len(msg); i += 16 {
        x := binary.BigEndian.AppendUint32(nonce[:], uint32(i/16))
        pad := Encrypt(key, [16]byte(x))
        out = append(out, Xor(pad[:], msg[i:])...)
    }
    return out
}
```

## What the modes guarantee

Both modes are secure if the block cipher is a pseudorandom permutation. The price depends on the total amount of text. In the next two theorems the adversary plays the game with at most $q$ pairs, and the messages $m_b^1, \ldots, m_b^q$ have together at most $\sigma$ blocks.

::: theorem thm:symc-ctr (Security of counter mode)
Let $E$ be a pseudorandom permutation, and let $\nu(\lambda) \ge \lambda$. Then counter mode with $E$ has CPA security.

In exact form: for each adversary $\mathcal{A}$ there is a distinguisher $\mathcal{D}$ against $E$ that runs $\mathcal{A}$ one time, asks at most $\sigma$ queries, and satisfies
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \frac{\sigma(\sigma - 1)}{2^{n+1}} + \frac{q(q-1)}{2^{\nu+1}} . $$ {#eq:symc-ctr-bound}
:::

::: proof
Let $W$ be the event that $\mathcal{A}$ wins. Game 0 is the game with $q$ pairs. In game 1 a uniform permutation $P$ of $\{0, 1\}^n$ takes the place of $E_k$. The distinguisher $\mathcal{D}$ plays the challenger and asks its own oracle for the pads, as in the proof of @thm:symc-prf-encryption. So $\lvert \Pr_0[W] - \Pr_1[W] \rvert = \mathrm{Adv}(\mathcal{D})$.

In game 2 a uniform function $R$ takes the place of $P$. The challenger needs the values at $\sigma$ inputs or fewer. For $R$ it can draw an independent uniform block for each new input. For $P$ it does the same, but when a block repeats an earlier answer, it draws again until the block is new. So games 1 and 2 agree unless a block repeats in the first draws. This is the situation of @ex:secd-repeats with blocks of $n$ bits, and @eq:secd-repeats gives the second term.

In game 3 each block gets a new uniform pad. Games 2 and 3 agree unless two inputs of $R$ are equal. Two inputs of one message have different counters. Two inputs of different messages can be equal only if the nonces are equal, and this happens for some pair of messages with probability at most $q(q-1)/2^{\nu+1}$. Now @lem:secd-difference gives the third term. In game 3 the ciphertexts are independent of $b$, so $\Pr_3[W] = \frac12$.

If $\mathcal{A}$ is efficient, then $q$ and $\sigma$ are at most polynomials in $\lambda$. Since $n \ge \nu \ge \lambda$, all three terms are negligible.
:::

A sender that uses the nonces $0, 1, 2, \ldots$ never repeats one, and the third term is 0. The sender must then remember the last nonce, also after a loss of power.

::: theorem thm:symc-cbc (Security of cipher block chaining)
Let $E$ be a pseudorandom permutation with block length $n(\lambda) \ge \lambda$. Then CBC mode with $E$ has CPA security.

In exact form: for each adversary $\mathcal{A}$ there is a distinguisher $\mathcal{D}$ against $E$ that runs $\mathcal{A}$ one time, asks at most $\sigma$ queries, and satisfies
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \frac{\sigma(\sigma - 1)}{2^{n}} . $$ {#eq:symc-cbc-bound}
:::

::: proof
Games 0, 1 and 2 are as before, and the step from game 0 to game 2 costs $\mathrm{Adv}(\mathcal{D}) + \sigma(\sigma-1)/2^{n+1}$. In game 3 each block $c_i$ with $i \ge 1$ is a new uniform word, whatever the input is. Then $\mathcal{A}$ sees only uniform independent blocks, and $\Pr_3[W] = \frac12$.

Games 2 and 3 agree until two inputs of $R$ are equal. We bound the probability of this event in game 3. Number all blocks of all messages in the order of the game. The input number $j$ is $x_j = m \oplus c$, where $m$ is the message block and $c$ is the ciphertext block before it, or the initial value. $\mathcal{A}$ chose $m$ before it saw any part of this ciphertext. So $c$ is uniform and independent of $m$. It is also independent of $x_i$ for each $i < j$, since $x_i$ depends only on words that were drawn before $c$. Hence $\Pr[x_i = x_j] = 2^{-n}$. There are at most $\sigma(\sigma-1)/2$ pairs $i < j$, so the event has probability at most $\sigma(\sigma-1)/2^{n+1}$. By @lem:secd-difference this is the cost of the last step. The sum of all costs is @eq:symc-cbc-bound. The asymptotic claim follows as before.
:::

The proof says where the initial value must be random. If $\mathcal{A}$ can predict $c_0$, it can choose $m_1$ so that $m_1 \oplus c_0$ is an old input. @exr:symc-cbc-iv turns this into an attack. So a counter as initial value is wrong for CBC mode, though it is right for counter mode. The first proof of this kind for the modes is in [@bellare1997].

## The size of a block

The terms of order $\sigma^2 / 2^n$ are real. When two blocks $c_i = c_j$ of CBC ciphertexts under one key are equal, their inputs are equal, because $E_k$ is a permutation. So
$$ m_i \oplus m_j = c_{i-1} \oplus c_{j-1} , $$ {#eq:symc-cbc-collision}
and the adversary reads the xor of two message blocks. By @prop:birthday this must be expected after about $2^{n/2}$ blocks.

::: example ex:symc-sizes (Blocks of 64 bits and of 128 bits)
Older block ciphers such as DES have $n = 64$. After $\sigma = 2^{32}$ blocks the probability of a repeat is about $1 - e^{-1/2} \approx 0.39$. This is $2^{32} \cdot 8$ bytes, or 32 GiB. A line with $10^9$ bits per second carries it in less than five minutes.

For AES with $n = 128$ take $\sigma = 2^{48}$ blocks, which are $2^{52}$ bytes, or 4 PiB. The last term of @eq:symc-cbc-bound is below $2^{96 - 128} = 2^{-32}$.
:::

So a key has a lifetime, and it is measured in blocks. A sender must take a new key long before $2^{n/2}$ blocks.

::: remark rem:symc-which-mode (Which mode?)
Counter mode needs only $E_k$ and never $E_k^{-1}$. Its blocks can be computed at the same time on many processors, and block number 1000 can be read without the others. It also needs no padding. CBC encryption must go block after block. On the other side, one repeated nonce breaks counter mode badly, since two messages then share a pad (@exr:symc-ctr-repeat). A repeated initial value in CBC mode shows only how long two messages agree at the start. Newer systems mostly use counter mode, together with the authentication of Chapter 4.
:::

::: check chk:symc-modes
1. One bit of the block $c_2$ of a CBC ciphertext is changed on the way. Which message blocks does the receiver get wrong?
2. Why can a CBC ciphertext be decrypted by many processors at the same time, though it cannot be encrypted that way?
3. A key is used in counter mode with $\nu = 96$ random bits for $2^{32}$ messages. Bound the last term of @eq:symc-ctr-bound by a power of two.
:::
