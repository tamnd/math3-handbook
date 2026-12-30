---
title: An adversary who changes the text
---

An adversary on the line can do more than read. It can change a ciphertext and look at what the receiver does. Does the receiver answer, complain or stay silent? Each reaction tells something about the decrypted text. We put this into the game in the strongest form: the adversary may ask for full decryptions.

::: definition def:symc-cca (Security under chosen ciphertexts)
The game with chosen ciphertexts is the game of @def:symc-cpa with one addition. At any time $\mathcal{A}$ may send a word $c'$ and gets $\mathrm{Dec}(k, c')$. This is a message, or the sign $\bot$ if $c'$ is not a correct ciphertext. After the challenge $c$ has been sent, the query $c' = c$ is not allowed.

The cipher has **chosen-ciphertext security**, or CCA security, if for each efficient adversary the advantage $\lvert \Pr[b' = b] - \frac12 \rvert$ is negligible.
:::

The ban on this one query is needed, since the query would give the answer at once. No receiver hands out decryptions like this. The definition is strong on purpose: a cipher that passes is safe whatever the receiver lets slip. The ciphers of @sec:symc-modes do not pass.

::: proposition prop:symc-malleable (Changing one bit in counter mode)
Let $N \,\|\, y$ be an encryption of $m$ in counter mode. Then for each word $d$ of the length of $m$, the word $N \,\|\, (y \oplus d)$ is decrypted to $m \oplus d$. An adversary with one decryption query has the advantage $\frac12$ in the game with chosen ciphertexts.
:::

The proof is @exr:symc-malleable. The same holds for the ciphers @eq:symc-stream and @eq:symc-prf-encryption, since they too add a pad.

::: example ex:symc-flip (One bit, eight hundred coins)
A bank order in counter mode begins with $\texttt{PAY 100}$. In ASCII the digit 1 is $\texttt{31}$ and the digit 9 is $\texttt{39}$. They differ in one bit. An adversary who knows the form of the order flips this bit of the fifth byte after the nonce, and the bank reads $\texttt{PAY 900}$. The adversary has not learned the key or the pad.
:::

A cipher that permits such planned changes is called malleable. Encryption hides a text, and it does not protect the text from changes.

## One bit of answer

In CBC mode the change of a block $c_{i-1}$ adds the same change to $m_i$ and turns $m_{i-1}$ into noise. That looks less useful. But CBC mode needs whole blocks, so a message of bytes must be filled up. The usual padding adds $p$ bytes with the value $p$, where $1 \le p \le 16$ makes the length a multiple of 16. A message that already has such a length gets 16 more bytes. The receiver decrypts, reads the last byte $p$, and checks that the last $p$ bytes are all equal to $p$. If not, it reports an error.

This error is an answer of one bit. Suppose that an adversary can send ciphertexts and see whether the padding was correct. Such a receiver is called a padding oracle. In 2002 Vaudenay showed that it is enough to decrypt everything [@vaudenay2002]. This is the **padding oracle attack**.

Let $c$ be a block of a CBC ciphertext, and let $c^-$ be the block before it. The message block is $x \oplus c^-$ with $x = E_k^{-1}(c)$. So it is enough to find $x$. The adversary sends the two blocks $r \,\|\, c$ for a block $r$ of its choice. The receiver computes $x \oplus r$ and says whether this ends in a correct padding.

First take $r = 0$ except for the last byte $g$. If the last byte of $x \oplus r$ is $\texttt{01}$, the padding is correct. So the adversary tries $g = 0, 1, 2, \ldots$ until the answer is yes (@fig:symc-padding). Then the last byte of $x$ is $g \oplus \texttt{01}$. With this byte known it sets the last byte of $x \oplus r$ to $\texttt{02}$ and searches for the byte before it in the same way.

::: figure fig:symc-padding {fig=c9-symc-padding width=0.95}
The search for the last byte in @ex:symc-padding. Panel (b) has one cell for each value $g$ of the last byte of $r$, with the first digit on the left and the second digit above. The queries $\texttt{00}$ to $\texttt{36}$ get the answer no, and $\texttt{37}$ gets the answer yes.
:::

::: algorithm alg:symc-padding-oracle (Decryption with a padding oracle)
1. input: a block $c$ and access to the oracle; output: $x = E_k^{-1}(c)$, with bytes $x_1, \ldots, x_{16}$
2. for $j = 16, 15, \ldots, 1$:
   1. put $p = 17 - j$, and let $r_i = 0$ for $i < j$ and $r_i = x_i \oplus p$ for $i > j$
   2. for $g = 0, 1, \ldots, 255$: put $r_j = g$ and ask for $r \,\|\, c$
   3. at the answer yes, put $x_j = g \oplus p$ and go on with the next $j$
3. return $x$
:::

One detail needs care. For $j = 16$ the answer is also yes if $x \oplus r$ ends in $\texttt{02}\,\texttt{02}$ or another longer padding. The adversary finds out with one more query, in which byte 15 of $r$ is changed. A padding $\texttt{01}$ stays correct, and a longer one does not. For $j < 16$ the last byte is $p$ for certain, so yes means that byte $j$ is $p$ too.

```go file=examples/C9/symmetric/padding.go region=oracle
// Preimage finds x = D_k(c) from the answers of valid(r, c), which tells
// whether the block x + r ends in a correct padding.
func Preimage(valid func(r, c [16]byte) bool, c [16]byte) (x [16]byte) {
    for j := 15; j >= 0; j-- {
        p := byte(16 - j)
        var r [16]byte
        for i := j + 1; i < 16; i++ {
            r[i] = x[i] ^ p
        }
        for g := 0; g < 256; g++ {
            r[j] = byte(g)
            if !valid(r, c) {
                continue
            }
            if j == 15 { // is the padding really one byte 01?
                s := r
                s[14] ^= 1
                if !valid(s, c) {
                    continue
                }
            }
            x[j] = byte(g) ^ p
            break
        }
    }
    return x
}
```

How many queries does this take? One byte needs at most 256. If $x_j$ is uniform, the right $g$ is uniform, and the average is $(1 + 2 + \cdots + 256)/256 = 128.5$. This makes about $16 \cdot 128.5 = 2056$ queries for a block, where a search through the keys of AES needs $2^{128}$ steps. In a test with 20000 random blocks the mean was 2055.2.

::: example ex:symc-padding (Reading one block)
Take the AES key $\texttt{000102} \ldots \texttt{0f}$, the initial value $c_0 = \texttt{3243f6a8885a308d313198a2e0370734}$ and the message $\texttt{MEET AT PIER 9}$. It has 14 bytes, so the padding is $\texttt{02}\,\texttt{02}$. The ciphertext block is $c_1 = \texttt{daf0a9a137384e79bb7d05a75394f3d6}$. The program does not get the key. It sees $c_0$ and $c_1$ and asks the oracle.

The first yes comes for $g = \texttt{37}$, the 56th value. So $x_{16} = \texttt{37} \oplus \texttt{01} = \texttt{36}$, and the last byte of the message is $\texttt{36} \oplus \texttt{34} = \texttt{02}$. For byte 15 the last byte of $r$ is $\texttt{36} \oplus \texttt{02} = \texttt{34}$. The yes comes for $g = \texttt{07}$, so $x_{15} = \texttt{05}$ and the message byte is $\texttt{05} \oplus \texttt{07} = \texttt{02}$. After 1988 queries the program has all 16 bytes and prints the message with its padding.
:::

AES has no part in this, and any block cipher in its place would fail in the same way. @thm:symc-cbc is also not wrong. It speaks about adversaries who only choose plaintexts, and here the receiver does more.

::: pitfall pit:symc-padding-cure (Hiding the error is not a cure)
One could send the same error message in all cases. Then the time until the answer may still differ, because a receiver with a wrong padding stops earlier. The cure is to reject each changed ciphertext before its content is looked at. For this the sender adds a tag that only the owners of the key can compute. Such authentication is the subject of Chapter 4, and it gives CCA security.
:::

CCA security asks for more than CPA security, and the gap can be as wide as possible. @exr:symc-key-leak builds a cipher with CPA security that hands out its key after one decryption query.

::: check chk:symc-cca
1. In the game with chosen ciphertexts, why may $\mathcal{A}$ ask for the decryption of a word that differs from the challenge in one bit?
2. After padding, a message of 32 bytes has 48 bytes. Why not leave it as it is?
3. The adversary changes the initial value $c_0$ of a CBC ciphertext by adding $d$. What does the receiver read?
:::
