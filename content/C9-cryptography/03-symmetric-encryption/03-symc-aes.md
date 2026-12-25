---
title: Block ciphers and AES
---

The cipher of @thm:symc-prf-encryption needs a pseudorandom function. In practice this place is taken by a machine that has a fixed size and that scientists have attacked for years. It does a little more than a function does, since it can be run backwards.

::: definition def:symc-block-cipher (Block cipher)
A **block cipher** with block length $n$ and key length $\kappa$ is a function $E \colon \{0, 1\}^{\kappa} \times \{0, 1\}^n \to \{0, 1\}^n$ such that for each key $k$ the map $E_k = E(k, \cdot)$ is a permutation of $\{0, 1\}^n$. There are fast algorithms for $E_k(x)$ and $E_k^{-1}(y)$.

The advantage of a distinguisher $\mathcal{D}$ against $E$ is $\lvert \Pr[\mathcal{D}^{E_k} = 1] - \Pr[\mathcal{D}^{P} = 1] \rvert$, with a uniform key $k$ and a uniform random permutation $P$ of $\{0, 1\}^n$. It may ask for values at blocks of its choice.
:::

If the lengths $n$ and $\kappa$ grow with the parameter $\lambda$, then $E$ is called a **pseudorandom permutation** if this advantage is negligible for each efficient distinguisher. A real block cipher has two fixed numbers in place of $\lambda$. For fixed sizes the word negligible says nothing. We say instead how large the advantage can be for a given time and number of queries. For a good block cipher the best known method should be no faster than trying the keys. A block cipher is a building block. How it encrypts a long text is the subject of @sec:symc-modes.

## The rounds of AES

**AES**, the Advanced Encryption Standard, is a block cipher with blocks of 128 bits. Daemen and Rijmen designed it [@daemen2002], and it won an open competition. It has been a standard of the United States since 2001 [@fips197]. Its keys have 128, 192 or 256 bits, and it has 10, 12 or 14 rounds. We describe AES-128.

The 16 bytes of a block fill a square of four rows and four columns, the state, column by column. A byte with the bits $b_7 \ldots b_0$ stands for the polynomial $b_7 x^7 + \cdots + b_1 x + b_0$, an element of the [[finite-field|field]] $\mathbb{F}_{256} = \mathbb{F}_2[x]/(x^8 + x^4 + x^3 + x + 1)$ (@def:ffld-finite-field). We write bytes with two hexadecimal digits, so $\texttt{53} = 01010011$. The sum of two bytes is their xor, and @alg:ffld-arith computes products and inverses. A round has four steps (@fig:symc-aes-round).

- SubBytes replaces each byte $a$ by $S(a)$, where $S$ is the S-box below.
- ShiftRows moves row $i$ by $i$ places to the left, for $i = 0, 1, 2, 3$. Bytes that leave come back on the right.
- MixColumns multiplies each column by the matrix
$$ M = \begin{bmatrix} \texttt{02} & \texttt{03} & \texttt{01} & \texttt{01} \\ \texttt{01} & \texttt{02} & \texttt{03} & \texttt{01} \\ \texttt{01} & \texttt{01} & \texttt{02} & \texttt{03} \\ \texttt{03} & \texttt{01} & \texttt{01} & \texttt{02} \end{bmatrix} . $$ {#eq:symc-mix}
- AddRoundKey adds the 16 bytes of the round key.

::: figure fig:symc-aes-round {fig=c9-symc-aes-round width=1.0}
Round 1 of the example in the standard [@fips197, Appendix B]. The four shaded bytes start on a diagonal. ShiftRows brings them into one column, and MixColumns makes each new byte of the column from all four.
:::

::: algorithm alg:symc-aes (AES-128)
1. input: a key of 16 bytes and a block of 16 bytes
2. make the round keys $K_0, \ldots, K_{10}$ from the key by @eq:symc-key-schedule
3. add $K_0$ to the state
4. for $r = 1, \ldots, 9$: SubBytes, ShiftRows, MixColumns, then add $K_r$
5. SubBytes, ShiftRows, then add $K_{10}$
6. return the state
:::

Each step can be undone, and the inverse cipher takes the inverse steps in the reverse order. For the round keys let $w_0, w_1, w_2, w_3$ be the four columns of the key, and for $4 \le i \le 43$ put
$$ w_i = \begin{cases} w_{i-4} \oplus w_{i-1} & \text{if } 4 \nmid i, \\ w_{i-4} \oplus S(w_{i-1} \uparrow) \oplus (x^{i/4 - 1}, 0, 0, 0) & \text{if } 4 \mid i . \end{cases} $$ {#eq:symc-key-schedule}
Here $w \uparrow$ is the column $w$ after its top byte has moved to the bottom, and $S$ acts on each byte. The columns $w_{4r}, \ldots, w_{4r+3}$ form $K_r$.

::: example ex:symc-aes (Two entries by hand)
Take the first byte after MixColumns in @fig:symc-aes-round. It is $\texttt{02} \cdot \texttt{d4} \oplus \texttt{03} \cdot \texttt{bf} \oplus \texttt{5d} \oplus \texttt{30}$. The factor $\texttt{02}$ is $x$. It shifts the byte to the left, and if a bit falls out, we add $\texttt{1b}$. So $\texttt{02} \cdot \texttt{d4} = \texttt{a8} \oplus \texttt{1b} = \texttt{b3}$. In the same way $\texttt{02} \cdot \texttt{bf} = \texttt{7e} \oplus \texttt{1b} = \texttt{65}$, so $\texttt{03} \cdot \texttt{bf} = \texttt{65} \oplus \texttt{bf} = \texttt{da}$. The sum is $\texttt{b3} \oplus \texttt{da} \oplus \texttt{5d} \oplus \texttt{30} = \texttt{04}$, as in the figure.
:::

The program follows the algorithm. For the key $\texttt{000102} \ldots \texttt{0f}$ and the block $\texttt{00112233445566778899aabbccddeeff}$ it gives $\texttt{69c4e0d86a7b0430d8cdb78070b4c55a}$, as the standard of 2001 does in its Appendix C.1. It agrees with the Go library on 2000 random keys and blocks.

```go file=examples/C9/symmetric/aes.go region=encrypt
// Encrypt sends one block through AES-128.
func Encrypt(key, block [16]byte) [16]byte {
    rk := ExpandKey(key)
    s := State(block)
    s.AddRoundKey(rk[0])
    for r := 1; r <= 10; r++ {
        s.SubBytes()
        s.ShiftRows()
        if r < 10 {
            s.MixColumns()
        }
        s.AddRoundKey(rk[r])
    }
    return s
}
```

## The S-box

ShiftRows, MixColumns and AddRoundKey are affine maps over $\mathbb{F}_2$. If SubBytes were affine too, the whole cipher would be $x \mapsto Ax + v_k$ with a fixed matrix $A$, and one known pair of a block and its ciphertext would decrypt all others. So all resistance starts with one map on 256 bytes. An **S-box**, or substitution box, is a nonlinear map on a small set of words, given by a table. The S-box of AES takes the inverse $a^{-1}$ in $\mathbb{F}_{256}$, with $0^{-1} = 0$, and then an affine map. If $b = a^{-1}$ has the bits $b_7 \ldots b_0$, then $S(a)$ has the bits
$$ s_i = b_i \oplus b_{i+4} \oplus b_{i+5} \oplus b_{i+6} \oplus b_{i+7} \oplus c_i , $$ {#eq:symc-sbox}
with indices modulo 8 and the constant $c = \texttt{63}$.

For $a = \texttt{00}$ all $b_i$ are 0, so $S(\texttt{00}) = \texttt{63}$. For $a = \texttt{53}$ the inverse is $\texttt{ca}$, as A5 computes with the algorithm of Euclid. Its bits are $11001010$. Then $s_0 = b_0 \oplus b_4 \oplus b_5 \oplus b_6 \oplus b_7 \oplus c_0 = 0 \oplus 0 \oplus 0 \oplus 1 \oplus 1 \oplus 1 = 1$, and all eight bits together give $S(\texttt{53}) = \texttt{ed}$.

Why the inverse? An attack that we meet in @sec:symc-differential follows a difference. It encrypts $x$ and $x \oplus a$ and asks how often the outputs differ by $b$. A linear map answers with certainty. The best that an S-box can do is to spread the answers over many $b$.

::: proposition prop:symc-sbox (Differences through the S-box)
Let $a, b \in \mathbb{F}_{256}$ with $a \ne 0$. The number of $x \in \mathbb{F}_{256}$ with $S(x \oplus a) \oplus S(x) = b$ is 0, 2 or 4. For each $a \ne 0$ exactly one $b$ gives the number 4, and exactly 126 values of $b$ give the number 2.
:::

The proof is @exr:symc-sbox. The affine map only renames the $b$, so the question is about $x^{-1}$. For $x \ne 0, a$ the equation $(x + a)^{-1} + x^{-1} = c$ turns into an equation of degree 2 for $x$, and in a field this has at most two roots. The two places $x = 0$ and $x = a$ can add two more. @fig:symc-sbox compares the S-box with a random permutation of the bytes, whose largest entry is 12.

::: figure fig:symc-sbox {fig=c9-symc-sbox width=0.9}
Tables of differences for the input differences $\texttt{01}$ to $\texttt{20}$ (rows) and the output differences $\texttt{01}$ to $\texttt{20}$ (columns). White is 0, light is 2, dark is 4, and black is 6 or more. The S-box of AES has nothing above 4. The random permutation has 19 black cells in this corner.
:::

## The matrix

An S-box changes one byte. The matrix $M$ makes one changed byte into many. To measure this, let $\operatorname{wt}(u)$ be the number of nonzero entries of a column $u$. The **branch number** of an invertible matrix $M$ is the least value of $\operatorname{wt}(u) + \operatorname{wt}(Mu)$ over all columns $u \ne 0$.

::: proposition prop:symc-mixcolumns (The branch number of MixColumns)
The matrix $M$ of @eq:symc-mix has branch number 5. So if two columns differ in $j \ge 1$ bytes, their images under $M$ differ in at least $5 - j$ bytes.
:::

For the lower bound, all square submatrices of $M$ must have a determinant other than 0. There are 69 of them, and @exr:symc-mixcolumns does the work and derives the claim. A column with one nonzero byte $u$ goes to the four nonzero bytes $\texttt{02} u, u, u, \texttt{03} u$, so the value 5 is taken. No matrix of size 4 can have more, since $Mu$ has only four entries.

ShiftRows spreads the four changed bytes of a column over the four columns. So one changed byte becomes 4 after one round and 16 after two (@fig:symc-diffusion).

::: figure fig:symc-diffusion {fig=c9-symc-diffusion width=1.0}
The difference of two states of AES when the inputs differ in one bit. Empty cells are bytes that agree. After round 1 one column has changed. In round 2 ShiftRows moves its four bytes into four columns, and then MixColumns changes every byte.
:::

::: pitfall pit:symc-aes-code (A correct program can still leak)
The program above looks up a table at a place that depends on the key. On a real processor the time of such a look-up depends on what the cache holds, and an adversary who measures the time learns about the key. Tested libraries use the AES instructions of the processor or code without such look-ups.
:::

How good is AES? No proof of its security is known. The first attack on the full AES-128 that beats the search through all keys came in 2011. It needs about $2^{126.1}$ cipher calls in place of $2^{128}$ [@bogdanov2011], and this is no danger to users. So the assumption that AES is a pseudorandom permutation has survived a long public test.

::: check chk:symc-aes
1. Compute $S(\texttt{01})$ from @eq:symc-sbox.
2. A designer removes ShiftRows from all rounds. How many bytes of the ciphertext can one byte of the block influence?
3. Why may the last round omit MixColumns with no loss of security? Think of an adversary who applies $M^{-1}$ to the ciphertext.
:::
