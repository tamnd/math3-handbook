---
title: Encryption with authentication
---

Section 3.5 showed a receiver that leaks one bit for each changed ciphertext, and the padding oracle attack that reads the whole message from these bits (@alg:symc-padding-oracle). Its cure is to reject each changed ciphertext before its content is looked at. A code gives this check. This section puts a cipher and a code together, proves that the result has security under chosen ciphertexts (@def:symc-cca), and describes the two schemes that most protocols use today (@fig:hmsg-aead).

::: definition def:hmsg-authenticated (Authenticated encryption)
Let $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ be a cipher whose $\mathrm{Dec}$ may return the sign $\bot$. The game of forged ciphertexts goes as follows.

1. $\mathcal{C}$ draws $k \leftarrow \mathrm{Gen}(1^\lambda)$.
2. $\mathcal{A}$ gets $1^\lambda$. It sends messages $m$, one after the other, and gets $\mathrm{Enc}(k, m)$ for each. Let $Q$ be the set of the ciphertexts that it got.
3. $\mathcal{A}$ returns a word $c^*$. It wins if $c^* \notin Q$ and $\mathrm{Dec}(k, c^*) \ne \bot$.

The cipher has unforgeable ciphertexts if each efficient $\mathcal{A}$ wins with negligible probability. A cipher with chosen-plaintext security (@def:symc-cpa) and unforgeable ciphertexts gives **authenticated encryption**.
:::

The second property says that the receiver gets $\bot$ for each ciphertext that the sender did not make. The first says that the ciphertexts of the sender hide the messages.

## Encrypt, then authenticate

There are three ways to put a cipher and a code together. Let $k_E$ be a key of the cipher and $k_M$ a key of the code, drawn independently. In encrypt-then-MAC the sender computes
$$ c \leftarrow \mathrm{Enc}(k_E, m), \qquad t = \mathrm{Mac}_{k_M}(c) , $$ {#eq:hmsg-etm-scheme}
and sends $(c, t)$. The receiver returns $\bot$ if $\mathrm{Vrfy}_{k_M}(c, t) = 0$, and $\mathrm{Dec}(k_E, c)$ otherwise. So the tag protects the ciphertext, and the receiver decrypts only after the check. In encrypt-and-MAC the sender sends $\mathrm{Enc}(k_E, m)$ and $\mathrm{Mac}_{k_M}(m)$. In MAC-then-encrypt it sends $\mathrm{Enc}(k_E, m \,\|\, \mathrm{Mac}_{k_M}(m))$. Only the first order works for each cipher with chosen-plaintext security and each strongly unforgeable code.

::: theorem thm:hmsg-encrypt-then-mac (Encrypt-then-MAC)
Let a cipher with chosen-plaintext security be given, with $\mathrm{Dec}(k_E, \mathrm{Enc}(k_E, m)) = m$ for all keys and messages. Let a strongly unforgeable code be given whose messages are the ciphertexts. Then encrypt-then-MAC with independent keys gives authenticated encryption and has chosen-ciphertext security.

In detail, let $\mathcal{A}$ be an adversary in the game with chosen ciphertexts that makes $q_d$ decryption queries. Then there are an adversary $\mathcal{B}$ against the cipher in the game with chosen plaintexts and a forger $\mathcal{F}$ in the strong game of @def:hmsg-unforgeable, each with about the time of $\mathcal{A}$, such that
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{B}) + q_d \Pr[\mathcal{F} \text{ wins}] . $$ {#eq:hmsg-etm-bound}
For each adversary $\mathcal{A}'$ in the game of forged ciphertexts there is a forger $\mathcal{F}'$ in the strong game with $\Pr[\mathcal{A}' \text{ wins}] \le \Pr[\mathcal{F}' \text{ wins}]$.
:::

::: proof
First the forged ciphertexts. $\mathcal{F}'$ draws $k_E$ itself and runs $\mathcal{A}'$. For a query $m$ it computes $c \leftarrow \mathrm{Enc}(k_E, m)$, asks its own oracle for $t = \mathrm{Mac}_{k_M}(c)$, and answers $(c, t)$. So the pairs that $\mathcal{F}'$ asked for and got are exactly the ciphertexts that $\mathcal{A}'$ got. When $\mathcal{A}'$ returns $(c^*, t^*)$, then $\mathcal{F}'$ returns the same pair. If $\mathcal{A}'$ wins, then $(c^*, t^*)$ is not one of these pairs and $\mathrm{Vrfy}_{k_M}(c^*, t^*) = 1$, so $\mathcal{F}'$ wins the strong game.

Now the game with chosen ciphertexts. Let Game 0 be this game for encrypt-then-MAC. Call a decryption query $(c, t)$ new if $\mathcal{A}$ did not get $(c, t)$ as an answer to an earlier encryption query. Game 1 differs in one rule. A query that is not new is answered with the message of the earlier encryption query, and each new query is answered with $\bot$. Let $F$ be the event that $\mathcal{A}$ sends a new query $(c, t)$ with $\mathrm{Vrfy}_{k_M}(c, t) = 1$.

The two games give the same answers as long as $F$ has not happened. A query that is not new is decrypted correctly in Game 0, by the condition on $\mathrm{Dec}$. A new query with an invalid tag gets $\bot$ in both games. So the two games run in the same way until $F$ happens, and $F$ has the same probability in both. By @lem:secd-difference,
$$ \bigl\lvert \Pr\nolimits_0[b' = b] - \Pr\nolimits_1[b' = b] \bigr\rvert \le \Pr\nolimits_1[F] . $$

To bound $\Pr_1[F]$, the forger $\mathcal{F}$ draws $k_E$ and $b$ itself, draws $i$ uniformly from $\{1, \ldots, q_d\}$, and runs $\mathcal{A}$. It answers the encryption queries and the challenge as $\mathcal{F}'$ does, and the decryption queries by the rules of Game 1, which need no key of the code. At the $i$th decryption query $(c, t)$ it stops and returns this pair. The view of $\mathcal{A}$ is that of Game 1. If $F$ happens, let $j$ be the first decryption query that is new and valid. With probability $1/q_d$ we have $i = j$. Then $(c, t)$ is not among the pairs that $\mathcal{F}$ asked for and got, and $\mathcal{F}$ wins the strong game. So $\Pr_1[F] \le q_d \Pr[\mathcal{F} \text{ wins}]$.

In Game 1 the decryption answers need no key at all. So $\mathcal{B}$ draws $k_M$ itself and runs $\mathcal{A}$. For an encryption query $m$, it asks its own oracle for $c = \mathrm{Enc}(k_E, m)$ and answers $(c, \mathrm{Mac}_{k_M}(c))$. It sends the pair of the challenge to its own challenger, and adds a tag in the same way to the answer. It answers the decryption queries by the rules of Game 1, and at the end it returns the bit $b'$ of $\mathcal{A}$. This is Game 1 exactly, so $\Pr_1[b' = b] = \Pr[\mathcal{B} \text{ wins}]$. Together,
$$ \Bigl\lvert \Pr\nolimits_0[b' = b] - \tfrac12 \Bigr\rvert \le \Bigl\lvert \Pr\nolimits_1[b' = b] - \tfrac12 \Bigr\rvert + \Pr\nolimits_1[F] \le \mathrm{Adv}(\mathcal{B}) + q_d \Pr[\mathcal{F} \text{ wins}] . $$
Chosen-ciphertext security includes chosen-plaintext security, since the adversary may send no decryption query. So the scheme gives authenticated encryption.
:::

The proof uses each assumption once. The strong form is needed: if $(c, t')$ with $t' \ne t$ were valid for the challenge $(c, t)$, then $\mathcal{A}$ could ask for the decryption of $(c, t')$ and read $m_b$. The keys must be independent, since $\mathcal{B}$ draws $k_M$ and $\mathcal{F}$ draws $k_E$. Boneh and Shoup give an example of a good cipher and a good code that fail together under one shared key [@bonehshoup2023, Exercise 9.8]. They prove the same theorem in two steps, with authenticated encryption in the middle [@bonehshoup2023, Theorems 9.1 and 9.2].

The other two orders fail in general. If the code is deterministic, the tag $\mathrm{Mac}_{k_M}(m)$ of encrypt-and-MAC shows whether two messages are equal, and the cipher loses chosen-plaintext security (@exr:hmsg-encrypt-and-mac). In MAC-then-encrypt the receiver must decrypt before it can check, and with CBC mode and padding a padding oracle reads the messages again (@exr:hmsg-mac-then-encrypt). With counter mode as the cipher, MAC-then-encrypt is secure [@bonehshoup2023, Section 9.4], but this needs a separate proof for each cipher.

## Nonces and headers

The schemes in use add two things. First, $\mathrm{Enc}$ gets a nonce $N$ from the sender, a value that is never used twice under one key, in place of its own random choices. A counter of the records is a good nonce [@rfc8439, Section 2.6], and the receiver knows the next value. Second, many protocols send a header $A$ in clear, such as an address or a record number, which must not be changed either. So the algorithms become $\mathrm{Enc}(k, N, A, m)$ and $\mathrm{Dec}(k, N, A, c)$, and $c$ contains the tag. The games change in the same way: the adversary chooses $N$ and $A$ in its queries, and it may not repeat a nonce in its encryption queries. A forgery is a valid triple $(N, A, c)$ that it did not get as an answer [@bonehshoup2023, Section 9.5].

Encrypt-then-MAC gives such a scheme. Encrypt $m$ in counter mode with the nonce $N$, and compute the tag over $N$, $A$ and $c$. The input of the code must show where $A$ ends and $c$ begins. Otherwise the adversary moves the border and the tag stays valid. Both schemes below put the lengths of $A$ and $c$ into a last block, as the length block of Section 4.2 does. In TLS 1.3 the nonce of each record comes from a sequence number of 64 bits [@bonehshoup2023, Section 9.8]. The number is not sent, since the receiver counts the records itself. A record that comes a second time is checked with the next nonce, and its tag is wrong. This is the cure of @pit:hmsg-replay.

## GCM

The Galois counter mode of NIST, or GCM, is encrypt-then-MAC with counter mode as the cipher and a polynomial code as the code [@bonehshoup2023, Section 9.7]. Both use one block cipher $E_K$ with blocks of 128 bits. Its field is $\mathbb{F}_{2^{128}}$, with the blocks of 128 bits as its elements and the xor as its addition. The product of two blocks is defined by the polynomial $u^{128} + u^7 + u^2 + u + 1$, and bit $i$ of a block is the coefficient of $u^i$, with bit 0 on the left [@dworkin2007, Section 6.3].

::: algorithm alg:hmsg-gcm (GCM with a nonce of 96 bits)
Input: a key $K$ of the block cipher, a nonce $N$ of 96 bits, a header $A$ and a message $m$. Output: the ciphertext $c$ and the tag $T$.

1. Compute the point $H = E_K(0^{128})$.
2. Let $J_0 = N \,\|\, 0^{31} \,\|\, 1$.
3. Encrypt $m$ in counter mode, with the counter blocks $J_0 + 1, J_0 + 2, \ldots$, where $+$ adds modulo $2^{32}$ to the last 32 bits. The last block of the pad is cut to the length of the last block of $m$. Call the result $c$.
4. Fill $A$ and $c$ with zero bits up to whole blocks. Let $X = X_1 \,\|\, \cdots \,\|\, X_r$ be the filled $A$, then the filled $c$, then one block with the lengths of $A$ and of $c$ in bits, each written with 64 bits.
5. Compute $S = X_1 H^r + X_2 H^{r-1} + \cdots + X_r H$ in $\mathbb{F}_{2^{128}}$, by Horner's rule: $Y_0 = 0^{128}$ and $Y_i = (Y_{i-1} \oplus X_i) \cdot H$, so that $S = Y_r$.
6. Return $c$ and $T = E_K(J_0) \oplus S$.

$\mathrm{Dec}$ computes $T$ again from $N$, $A$ and $c$. It returns $\bot$ if the result differs from the tag that it got. Otherwise it decrypts $c$ in counter mode.
:::

The algorithm is Algorithm 4 of the standard for nonces of 96 bits [@dworkin2007, Sections 6.4, 6.5 and 7.1]. The standard also allows tags cut to 120, 112, 104 or 96 bits, and shorter ones for some applications [@dworkin2007, Section 5.2.1.2]. The program below follows the algorithm, and its tests compare it with the GCM of the Go library on 1000 random inputs. They also check that a change of one bit in the header, the ciphertext or the tag is rejected.

```go file=examples/C9/hashing/gcm.go region=gcm
// ghash evaluates the polynomial code at the point h: with the blocks
// X_1, ..., X_m of the input it returns X_1 h^m + ... + X_m h.
func ghash(h [16]byte, in []byte) [16]byte {
    var y, x [16]byte
    for i := 0; i < len(in); i += 16 {
        copy(x[:], in[i:i+16])
        for j := range y {
            y[j] ^= x[j]
        }
        y = gfMul(y, h)
    }
    return y
}

// GCMSeal encrypts m with AES in counter mode and computes the tag over the
// header and the ciphertext. The nonce has 12 bytes.
func GCMSeal(key, nonce, header, m []byte) (c []byte, tag [16]byte) {
    block, err := aes.NewCipher(key)
    if err != nil {
        panic(err)
    }
    var h, j0, pad [16]byte
    block.Encrypt(h[:], h[:]) // H = E_K(0^128), the point
    copy(j0[:], nonce)
    j0[15] = 1 // J_0 = N || 0^31 || 1
    c = make([]byte, len(m))
    ctr := j0
    for i := 0; i < len(m); i += 16 {
        inc32(&ctr)
        block.Encrypt(pad[:], ctr[:])
        for j := i; j < len(m) && j < i+16; j++ {
            c[j] = m[j] ^ pad[j-i]
        }
    }
    s := ghash(h, gcmInput(header, c))
    block.Encrypt(pad[:], j0[:]) // E_K(J_0), the pad of the tag
    for j := range tag {
        tag[j] = s[j] ^ pad[j]
    }
    return c, tag
}
```

Step 5 evaluates a message polynomial like that of Section 4.2 at the point $H$, with the block of lengths in place of the length block, and Step 6 adds the pad $E_K(J_0)$. This is the code of Wegman and Carter with a nonce: the point stays the same for all messages under one key, and the pad is new for each nonce. The counter blocks of Step 3 start at $J_0 + 1$. So for the message lengths that the standard allows, the blocks that encrypt the message differ from $J_0$ and from $0^{128}$, the inputs that give the pad and the point [@bonehshoup2023, Section 9.7].

::: example ex:hmsg-gcm-zero (GCM with the zero key)
Take AES-128 with the key $K = 0^{128}$, the nonce $N = 0^{96}$ and no header. The program gives $H = E_K(0^{128}) = \texttt{66e94bd4ef8a2c3b884cfa59ca342b2e}$ and $E_K(J_0) = \texttt{58e2fccefa7e3061367f1d57a4e7455a}$.

For the empty message, $X$ is one block of zeros, since both lengths are 0. So $S = 0$, and the tag is $E_K(J_0)$ itself: the pad shows in clear. This does no harm, because the pad serves one nonce only.

For the message of one zero block, $c = E_K(J_0 + 1) = \texttt{0388dace60b6a392f328c2b971b2fe78}$. Then $X_1 = c$ and $X_2$ is the length block $0^{64} \,\|\, [128]_{64}$, so $S = c H^2 + X_2 H = \texttt{f38cbb1ad69223dcc3457ae5b6b0f885}$. The tag is $T = E_K(J_0) \oplus S = \texttt{ab6e47d42cec13bdf53a67b21257bddf}$. Change one bit of $c$, and $S$ changes by this bit times $H^2$, which is not zero. The receiver gets another $T$ and returns $\bot$.
:::

A nonce must never repeat. Two messages with the same nonce share the pad of counter mode, so the xor of the two ciphertexts is the xor of the messages. They also share the pad $E_K(J_0)$ of the tag. Then the sum of the two tags is the value at $H$ of a known polynomial, so $H$ is a root of this polynomial plus the sum of the tags, as in @prop:hmsg-nonce-reuse. With $H$ the adversary finds the pad of every nonce for which it has seen one valid ciphertext, and it forges tags for these nonces [@bonehshoup2023, Section 9.7]. The standard therefore requires that the probability of a repeated nonce under one key is at most $2^{-32}$ [@dworkin2007, Section 8].

## ChaCha20-Poly1305

The second scheme uses the stream cipher ChaCha20 of @alg:symc-chacha20, with a key of 256 bits and a nonce of 96 bits. Its code Poly1305 is a polynomial code modulo the prime $p = 2^{130} - 5$ [@rfc8439, Section 2.5]. For each message the scheme does three things [@rfc8439, Sections 2.6 and 2.8].

- The block of ChaCha20 with the counter 0 gives a key of 32 bytes for the code. Its first 16 bytes are the point $r$, after 22 fixed bits of $r$ are set to zero. The other 16 bytes are the pad $s$.
- The blocks with the counters $1, 2, \ldots$ encrypt the message to $c$.
- The input of the code is $A$, filled with zero bytes to a multiple of 16 bytes, then $c$, filled in the same way. Then come the lengths of $A$ and $c$ in bytes, each in 8 bytes.

Poly1305 cuts its input into blocks of 16 bytes, the last one maybe shorter. It reads each block as a number with the least significant byte first, and it adds one bit directly above the highest byte. This gives numbers $n_1, \ldots, n_q$. The tag is
$$ T = \Bigl( \bigl( n_1 r^q + n_2 r^{q-1} + \cdots + n_q r \bigr) \bmod p \; + \; s \Bigr) \bmod 2^{128} , $$ {#eq:hmsg-poly1305}
written with 16 bytes. The added bit plays the part of the length block of Section 4.2: a block that ends in zero bytes and a shorter block give different numbers. Here the point $r$ and the pad $s$ are both new for each nonce. So each key of the code serves one message only, and the proof of @thm:hmsg-carter-wegman applies with two changes. The 22 fixed bits leave $2^{106}$ values for $r$. The last sum is modulo $2^{128}$, so a given difference of two tags comes from at most 8 differences modulo $p$. For inputs of at most $l$ blocks, a forgery succeeds with probability at most $8l / 2^{106}$. GCM keeps its point for the life of the key, and ChaCha20-Poly1305 does not.

::: check chk:hmsg-authenticated
1. An adversary changes one bit of the amount in a bank order sent with encrypt-then-MAC. What does the receiver return, and what does the adversary learn from it?
2. In the proof of @thm:hmsg-encrypt-then-mac, why can $\mathcal{B}$ answer the decryption queries of $\mathcal{A}$ without the key $k_E$?
3. A sender uses AES-GCM and sends two messages of one block each with the same nonce. Which two facts does the adversary learn from the two ciphertexts and tags?
:::
