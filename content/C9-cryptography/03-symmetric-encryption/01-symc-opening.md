---
title: A pad from a short key
---

Alice and Bob met one time and agreed on a key of 256 bits. Now Alice wants to send a photo of four million bytes. The [[one-time-pad|one-time pad]] needs a key of 32 million bits, and by @thm:secd-shannon every perfectly secret cipher needs a key that is as long. But Alice only fears adversaries with bounded time. For them a pad need not be random. It must look random.

::: definition def:symc-stream-cipher (Stream cipher)
Let $G$ be a deterministic polynomial-time algorithm that sends a word of $\lambda$ bits to a word of $\ell(\lambda) > \lambda$ bits. The **stream cipher** of $G$ has the messages $\{0, 1\}^{\ell(\lambda)}$. $\mathrm{Gen}(1^\lambda)$ draws $k \leftarrow \{0, 1\}^\lambda$, and
$$ \mathrm{Enc}(k, m) = G(k) \oplus m, \qquad \mathrm{Dec}(k, c) = G(k) \oplus c . $$ {#eq:symc-stream}
The word $G(k)$ is the pad.
:::

A shorter message uses the start of the pad. The cipher is only as good as $G$. The function $G$ is a **secure pseudorandom generator** if no efficient distinguisher tells $G(k)$, for a uniform $k$, from a uniform word of the same length, except with negligible advantage.

::: proposition prop:symc-stream-secure (One message under a generated pad)
If $G$ is a secure pseudorandom generator, then its stream cipher is secure for one message.

In exact form: for each adversary $\mathcal{A}$ in the one-message game there is a distinguisher $\mathcal{B}$ against $G$ with $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{A})$. It runs $\mathcal{A}$ one time, adds two words and tosses one coin.
:::

::: proof
$\mathcal{B}$ gets a word $w$ of $\ell(\lambda)$ bits. It plays the challenger for $\mathcal{A}$. When $\mathcal{A}$ sends $m_0$ and $m_1$, it draws $b \leftarrow \{0, 1\}$ and sends $c = w \oplus m_b$. When $\mathcal{A}$ answers $b'$, it returns 1 if $b' = b$, and 0 otherwise.

If $w = G(k)$, then $\mathcal{A}$ plays the one-message game with the stream cipher. So $\mathcal{B}$ returns 1 with the probability that $\mathcal{A}$ wins, and this differs from $\frac12$ by $\mathrm{Adv}(\mathcal{A})$. If $w$ is uniform, then $c$ is a one-time pad encryption. By @thm:secd-one-time-pad it is independent of $b$, so $\mathcal{B}$ returns 1 with probability exactly $\frac12$. The difference of the two probabilities is $\mathrm{Adv}(\mathcal{A})$ in absolute value. If $\mathcal{A}$ is efficient, then so is $\mathcal{B}$, and its advantage is negligible.
:::

## The same pad twice

The next day Alice sends a second photo with the same key. The algorithm $G$ is deterministic, so the pad is the same, and the adversary adds the two ciphertexts:
$$ (G(k) \oplus m) \oplus (G(k) \oplus m') = m \oplus m' . $$ {#eq:symc-two-time}
The pad has gone. @fig:symc-two-time shows what remains for two pictures. With texts the method is as good. The adversary guesses that a word such as *the* occurs somewhere in $m$, and adds it to $m \oplus m'$ at each place. Where the guess is right, three letters of $m'$ appear, and they look like language. @exr:symc-two-texts does this by hand.

So a pad serves one time, and yet the key stays the same. The way out is a second input that changes with each message. A **nonce** for a key is a value that is used with this key at most one time. The word comes from "number used once". The algorithm computes a pad $G(k, r)$ from the key $k$ and the nonce $r$, and Alice sends $r$ together with $G(k, r) \oplus m$. The nonce is not secret. It can be a counter of the messages, or a random word that is long enough.

How long? Let the nonce have 96 random bits. By @eq:secd-repeats the probability that some nonce repeats among $q = 2^{32}$ messages is at most $q(q - 1)/2^{97}$, which is about $2^{-33}$. With 32 random bits, $q = 2^{16}$ messages already give a repeat with probability about $0.39$, by @prop:birthday.

## ChaCha20

ChaCha20 is a stream cipher with a nonce. Bernstein designed ChaCha in 2008, and the version here is the one of RFC 8439 [@rfc8439]. Its key has 256 bits and its nonce 96 bits. It cuts the pad into blocks of 64 bytes and computes each block from the key, the nonce and the number of the block. So Bob can start to decrypt in the middle of a long text.

The state has 16 words of 32 bits, written as a square of four rows (@fig:symc-chacha). A word of 32 bits is also a number modulo $2^{32}$. Three operations mix the words. They are the sum $x + y$ modulo $2^{32}$, the xor $x \oplus y$ and the rotation $x \lll s$. The rotation moves each bit up by $s$ places, and the bits that fall out come back at the low end. One quarter round takes four words $a, b, c, d$ and computes, in this order,
$$ \begin{aligned} a &\leftarrow a + b, & d &\leftarrow (d \oplus a) \lll 16, & c &\leftarrow c + d, & b &\leftarrow (b \oplus c) \lll 12, \\ a &\leftarrow a + b, & d &\leftarrow (d \oplus a) \lll 8, & c &\leftarrow c + d, & b &\leftarrow (b \oplus c) \lll 7 . \end{aligned} $$ {#eq:symc-quarter}

::: example ex:symc-quarter (One quarter round by hand)
We write words in hexadecimal digits. Take $a = \texttt{00000001}$ and $b = c = d = 0$. The first half gives $a = \texttt{00000001}$, then $d = a \lll 16 = \texttt{00010000}$, then $c = \texttt{00010000}$, and $b = c \lll 12 = \texttt{10000000}$. The second half starts with $a = \texttt{10000001}$. Next $d \oplus a = \texttt{10010001}$, and moved up by two digits it is $d = \texttt{01000110}$. Then $c = \texttt{00010000} + \texttt{01000110} = \texttt{01010110}$. Last, $b \oplus c = \texttt{11010110}$, and the rotation by 7 places gives $b = \texttt{80808808}$.

The quarter round takes four zero words to four zero words. So one changed bit of the input has changed 14 bits of the output, and they lie in all four words. In a test with 20000 random states, one changed bit of the nonce changed on average 21 bits of the state after one round, 161 after two, and half of the 512 bits after four.
:::

::: figure fig:symc-chacha {fig=c9-symc-chacha width=1.0}
The state of ChaCha20. (a) The start: four constant words, eight words of the key, the number of the block and three words of the nonce. (b) A column round applies the quarter round to each column. (c) A diagonal round applies it to each broken diagonal. Words of one shade go through the same quarter round.
:::

::: algorithm alg:symc-chacha20 (ChaCha20)
1. input: a key $k$ of 32 bytes, a nonce $r$ of 12 bytes, a message $m$ of at most $2^{38}$ bytes
2. for each block number $j = 0, 1, 2, \ldots$ until the pad is as long as $m$:
3. $\quad$ $S \leftarrow$ the 16 words of @fig:symc-chacha (a): the constants $\texttt{61707865}$, $\texttt{3320646e}$, $\texttt{79622d32}$, $\texttt{6b206574}$, then $k$, $j$ and $r$
4. $\quad$ $T \leftarrow S$
5. $\quad$ repeat 10 times:
6. $\quad\quad$ apply @eq:symc-quarter to the words $(0, 4, 8, 12)$, $(1, 5, 9, 13)$, $(2, 6, 10, 14)$, $(3, 7, 11, 15)$ of $T$
7. $\quad\quad$ apply @eq:symc-quarter to the words $(0, 5, 10, 15)$, $(1, 6, 11, 12)$, $(2, 7, 8, 13)$, $(3, 4, 9, 14)$ of $T$
8. $\quad$ the next 64 bytes of the pad are the words of $S + T$, added word by word modulo $2^{32}$
9. return the xor of $m$ with the start of the pad
:::

Bytes become words with the lowest byte first. The 10 double rounds are the 20 rounds of the name.

```go file=examples/C9/symmetric/chacha.go region=quarter
// Quarter mixes the four words a, b, c and d.
func Quarter(a, b, c, d uint32) (uint32, uint32, uint32, uint32) {
    a += b
    d = bits.RotateLeft32(d^a, 16)
    c += d
    b = bits.RotateLeft32(b^c, 12)
    a += b
    d = bits.RotateLeft32(d^a, 8)
    c += d
    b = bits.RotateLeft32(b^c, 7)
    return a, b, c, d
}
```

Why these steps? The xor and the rotation are linear over $\mathbb{F}_2$, and a pad made only of linear steps would fall to linear algebra. The sum modulo $2^{32}$ has carries, and these are not linear. Each step can be undone, so the rounds permute the states. This is why line 8 adds $S$. The adversary often knows a part of the message, and so a whole block of the pad. Without the last sum it would run the rounds backwards from this block and read the key in the start state.

::: pitfall pit:symc-assumption (No proof that it is a generator)
Nobody has proved that ChaCha20 gives a pseudorandom pad. This is an assumption, and it is the usual one in practice. The proofs of this chapter start from such assumptions. They show that the way we use the building block adds no new weakness.
:::

::: check chk:symc-opening
1. The adversary knows $c = G(k) \oplus m$ and also the whole message $m$. What does it learn about the pad, and why does this not contradict @prop:symc-stream-secure?
2. What does @eq:symc-quarter make of four zero words, and which line of @alg:symc-chacha20 keeps the state away from this input?
3. Alice uses the time of day in seconds as nonce. What can go wrong?
:::
