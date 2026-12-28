---
title: The Merkle-Damgård construction
---

A compression function hashes inputs of one fixed length to shorter outputs. In 1989 Merkle and Damgård showed, each on his own, how to hash texts of any length with such a function so that collision resistance stays [@merkle1989; @damgard1989]. MD5, SHA-1 and SHA-256 are all built in this way. The construction is easy to state and its proof is short. It also has one weakness that every user must know, the length extension.

Let $(\mathrm{Gen}, h)$ be a compression function: for a key $s$, the function $h^s$ maps $n + b$ bits to $n$ bits. We read its input as a chain value of $n$ bits followed by a block of $b$ bits. Collision resistance for $h$ means @def:hmsg-collision-resistant with the inputs restricted to $n + b$ bits.

::: definition def:hmsg-merkle-damgard (The Merkle-Damgård construction)
Let $h^s : \{0,1\}^{n+b} \to \{0,1\}^n$ be a compression function with key $s$, and let $\mathrm{IV}$ be a fixed string of $n$ bits. For an input $x$ of $L < 2^b$ bits, append the least number of zero bits that makes the length a multiple of $b$, and split the result into blocks $x_1, \ldots, x_B$ of $b$ bits. Let $x_{B+1}$ be the number $L$ written with $b$ bits. Set $z_0 = \mathrm{IV}$ and
$$ z_i = h^s(z_{i-1} \,\|\, x_i) \qquad \text{for } i = 1, \ldots, B+1 . $$ {#eq:hmsg-chain}
The output is $H^s(x) = z_{B+1}$. The function $H$ is the **Merkle-Damgård construction** from $h$, the values $z_0, \ldots, z_{B+1}$ are its chain values, and $x_{B+1}$ is the length block.
:::

The length block plays the same part as the block that holds the length in the polynomial codes of Section 4.2: it makes inputs of different lengths differ at a known place.

::: theorem thm:hmsg-merkle-damgard (Merkle and Damgård)
If the compression function $(\mathrm{Gen}, h)$ is collision-resistant, then the Merkle-Damgård construction $(\mathrm{Gen}, H)$ is collision-resistant on the inputs of fewer than $2^b$ bits. More exactly, a collision of $H^s$ with $B + 1$ and $B' + 1$ chain steps gives a collision of $h^s$ with at most $B + B' + 2$ evaluations of $h^s$.
:::

::: proof
Let $\mathcal{A}$ be an efficient adversary against $H$. The adversary $\mathcal{B}$ against $h$ gets $s$, runs $\mathcal{A}$ on $s$, and gets two strings $x$ and $x'$. Suppose that they are a collision of $H^s$. Then $\mathcal{B}$ computes the two chains of @eq:hmsg-chain, with $L$, $B$, $x_i$ and $z_i$ for $x$, and $L'$, $B'$, $x'_i$ and $z'_i$ for $x'$. Write $I_i = z_{i-1} \| x_i$ and $I'_i = z'_{i-1} \| x'_i$ for the inputs of the steps. We show that two of these inputs are a collision of $h^s$.

If $L \ne L'$, then the length blocks $x_{B+1}$ and $x'_{B'+1}$ differ, so $I_{B+1} \ne I'_{B'+1}$. But $h^s(I_{B+1}) = H^s(x) = H^s(x') = h^s(I'_{B'+1})$, so this is a collision of $h^s$.

If $L = L'$, then $B = B'$ and the padded inputs have the same length. Since $x \ne x'$, they differ in some bit, so $x_i \ne x'_i$ for some $i \le B$, and then $I_i \ne I'_i$. Let $j$ be the largest index in $1, \ldots, B + 1$ with $I_j \ne I'_j$. If $j = B + 1$, then $h^s(I_j) = H^s(x) = H^s(x') = h^s(I'_j)$. If $j \le B$, then $I_{j+1} = I'_{j+1}$. The first $n$ bits of these inputs are $z_j$ and $z'_j$, so $h^s(I_j) = z_j = z'_j = h^s(I'_j)$. In both cases $I_j$ and $I'_j$ are a collision of $h^s$.

So $\mathcal{B}$ wins whenever $\mathcal{A}$ wins. Since $\mathcal{A}$ is efficient, the lengths of $x$ and $x'$ are polynomial in $\lambda$, so $\mathcal{B}$ is efficient too: it adds $B + B' + 2$ evaluations of $h^s$ and some bookkeeping. If $\mathcal{A}$ won with a probability that is not negligible, so would $\mathcal{B}$, and $h$ would not be collision-resistant.
:::

@fig:hmsg-merkle-damgard shows the case $j \le B$ of the proof for two inputs of three blocks. The search goes back from the end to the last step with different inputs and finds the collision of $h^s$ there.

::: figure fig:hmsg-merkle-damgard {fig=c9-hmsg-merkle-damgard width=0.95}
The chains of two inputs $x$ and $x'$ of three blocks each and of the same length $L$. The third steps get different inputs but give the same chain value $z_3 = z'_3$, so the last steps get the same input and $H(x) = H(x')$. The proof of @thm:hmsg-merkle-damgard walks back from the end to the last step with different inputs, here the shaded third step, and finds a collision of $h$ there.
:::

The case $L \ne L'$ needs the length block. Without it, suppose that someone knows a block $u$ with $h^s(\mathrm{IV} \| u) = \mathrm{IV}$. Then every input $x$ of whole blocks has the same value as $u \| x$, but this collision of $H^s$ need not come from a collision of $h^s$. @exr:hmsg-suffix-free shows that the proof works for every padding in which no padded input is the end part of another.

## SHA-256

SHA-256 of FIPS 180-4 is a Merkle-Damgård function with $n = 256$ and $b = 512$ and with no key [@fips180, Sections 5 and 6.2]. Its padding puts the length into the last block when there is room. To a message of $L < 2^{64}$ bits, it appends the bit 1, then the least number $k \ge 0$ of zero bits with $L + 1 + k \equiv 448 \pmod{512}$, then $L$ written with 64 bits. The proof of @thm:hmsg-merkle-damgard works for this padding too. If $L \ne L'$, the last 64 bits of the last blocks differ. If $L = L'$, the two padded messages have the same length and differ in some block.

::: example ex:hmsg-sha256-padding (The padding of a short text)
The text `abc` has the bytes `61 62 63` in hexadecimal, so $L = 24$. The padding appends the byte `80`, which holds the bit 1 and seven zero bits, then 52 zero bytes, then $24$ as the eight bytes `00 00 00 00 00 00 00 18`. The result is one block of 64 bytes, so SHA-256 calls the compression function once, from $\mathrm{IV}$. The value is the 256 bits
$$ \mathtt{ba7816bf\ 8f01cfea\ 414140de\ 5dae2223\ b00361a3\ 96177a9c\ b410ff61\ f20015ad} . $$
A text of 55 bytes still fits into one block, but a text of 56 bytes needs two, since $56 + 1 + 8 > 64$.
:::

The compression function works on eight words of 32 bits. In @alg:hmsg-sha256, the sign $+$ is addition modulo $2^{32}$, $\mathrm{ROTR}^r$ turns a word $r$ places to the right, and $\mathrm{SHR}^r$ shifts it $r$ places to the right with zeros coming in. The letter $h$ is one of the eight working words here, not the compression function.

::: algorithm alg:hmsg-sha256 (SHA-256)
1. given a message of $L < 2^{64}$ bits, pad it as above and split it into blocks $M^{(1)}, \ldots, M^{(N)}$ of 512 bits; set the chain value $(H_0, \ldots, H_7)$ to the eight words of $\mathrm{IV}$
2. for each block in turn: split it into words $W_0, \ldots, W_{15}$, and let $W_t = \sigma_1(W_{t-2}) + W_{t-7} + \sigma_0(W_{t-15}) + W_{t-16}$ for $t = 16, \ldots, 63$
3. set $(a, b, c, d, e, f, g, h) = (H_0, \ldots, H_7)$
4. for $t = 0, \ldots, 63$: let $T_1 = h + \Sigma_1(e) + \mathrm{Ch}(e, f, g) + K_t + W_t$ and $T_2 = \Sigma_0(a) + \mathrm{Maj}(a, b, c)$, and replace $(a, b, c, d, e, f, g, h)$ with $(T_1 + T_2, a, b, c, d + T_1, e, f, g)$
5. add $a, b, \ldots, h$ to $H_0, H_1, \ldots, H_7$ word by word, and go to step 2 with the next block
6. return $H_0 \| H_1 \| \cdots \| H_7$
:::

The functions of the rounds act on words bit by bit [@fips180, Section 4.1.2]:
$$ \begin{aligned} \mathrm{Ch}(e, f, g) &= (e \wedge f) \oplus (\neg e \wedge g), \\ \mathrm{Maj}(a, b, c) &= (a \wedge b) \oplus (a \wedge c) \oplus (b \wedge c), \\ \Sigma_0(a) &= \mathrm{ROTR}^{2}(a) \oplus \mathrm{ROTR}^{13}(a) \oplus \mathrm{ROTR}^{22}(a), \\ \Sigma_1(e) &= \mathrm{ROTR}^{6}(e) \oplus \mathrm{ROTR}^{11}(e) \oplus \mathrm{ROTR}^{25}(e), \\ \sigma_0(x) &= \mathrm{ROTR}^{7}(x) \oplus \mathrm{ROTR}^{18}(x) \oplus \mathrm{SHR}^{3}(x), \\ \sigma_1(x) &= \mathrm{ROTR}^{17}(x) \oplus \mathrm{ROTR}^{19}(x) \oplus \mathrm{SHR}^{10}(x) . \end{aligned} $$
For each bit, $\mathrm{Ch}$ takes the bit of $f$ where $e$ has a 1 and the bit of $g$ where $e$ has a 0, and $\mathrm{Maj}$ takes the majority of the three bits. The words of $\mathrm{IV}$ are the first 32 bits of the fractional parts of the square roots of the first eight primes. The constants $K_0, \ldots, K_{63}$ come in the same way from the cube roots of the first 64 primes [@fips180, Sections 4.2.2 and 5.3.3]. Anybody can check such constants, so the designers had little freedom to choose them.

Steps 2 to 5 are the compression function. Its rounds act like a block cipher whose key comes from the message block and whose plaintext is the chain value. Step 5 adds the old chain value to the result, so that nobody can invert the compression function by running the rounds backwards. A compression function of this shape, built from a block cipher, is the Davies-Meyer construction [@katzlindell2020, Chapter 7]. The function `Compress` of the package `examples/C9/hashing` carries out steps 2 to 5. The package also has the padding and the whole function, and its tests compare it with the package `crypto/sha256` of Go on 1000 random texts.

```go file=examples/C9/hashing/sha256.go region=sha256
// Compress is the compression function of SHA-256: it mixes one block of 64
// bytes into the chain value h with 64 rounds, and adds the old value.
func Compress(h *[8]uint32, block []byte) {
    var w [64]uint32
    for t := 0; t < 16; t++ {
        w[t] = binary.BigEndian.Uint32(block[4*t:])
    }
    for t := 16; t < 64; t++ {
        s0 := bits.RotateLeft32(w[t-15], -7) ^ bits.RotateLeft32(w[t-15], -18) ^ w[t-15]>>3
        s1 := bits.RotateLeft32(w[t-2], -17) ^ bits.RotateLeft32(w[t-2], -19) ^ w[t-2]>>10
        w[t] = s1 + w[t-7] + s0 + w[t-16]
    }
    a, b, c, d, e, f, g, hh := h[0], h[1], h[2], h[3], h[4], h[5], h[6], h[7]
    for t := 0; t < 64; t++ {
        S1 := bits.RotateLeft32(e, -6) ^ bits.RotateLeft32(e, -11) ^ bits.RotateLeft32(e, -25)
        ch := e&f ^ ^e&g
        t1 := hh + S1 + ch + k[t] + w[t]
        S0 := bits.RotateLeft32(a, -2) ^ bits.RotateLeft32(a, -13) ^ bits.RotateLeft32(a, -22)
        maj := a&b ^ a&c ^ b&c
        t2 := S0 + maj
        a, b, c, d, e, f, g, hh = t1+t2, a, b, c, d+t1, e, f, g
    }
    h[0] += a
    h[1] += b
    h[2] += c
    h[3] += d
    h[4] += e
    h[5] += f
    h[6] += g
    h[7] += hh
}
```

## Length extension

The output of a Merkle-Damgård function is its last chain value, and the chain can go on from there. So whoever knows $H^s(x)$ and the length of $x$ can hash longer inputs that begin with $x$, without knowing $x$. For an input $x$ of $L$ bits, write $\mathrm{pad}(L)$ for the zero bits and the length block that @def:hmsg-merkle-damgard appends to $x$. Then $x \| \mathrm{pad}(L)$ is the string of the blocks $x_1, \ldots, x_{B+1}$.

::: proposition prop:hmsg-length-extension (Length extension)
Let $H$ be the Merkle-Damgård construction from $h$. There is an efficient algorithm that gets $s$, the value $H^s(x)$, the length $L$ of $x$ and a string $y$, and outputs $H^s(x \,\|\, \mathrm{pad}(L) \,\|\, y)$, as long as this input has fewer than $2^b$ bits. The algorithm does not use $x$.
:::

::: proof
Let $x' = x \| \mathrm{pad}(L) \| y$. The number $B$ of blocks of $x$ follows from $L$, and $x'$ has $L' = (B + 1)b + \lvert y \rvert$ bits. Since $(B + 1)b$ is a multiple of $b$, the first $B + 1$ blocks of $x'$ are $x_1, \ldots, x_{B+1}$. The other blocks are the blocks $y_1, \ldots, y_C$ of $y$ padded with zeros, and then the length block of $L'$. The first $B + 1$ steps of the chain of $x'$ are those of $x$, so the chain value after them is $z_{B+1} = H^s(x)$. The algorithm starts from this value and computes the remaining $C + 1$ steps of @eq:hmsg-chain, which use only $s$, $y$ and $L'$.
:::

Its use against codes is the **length extension attack**, and the next pitfall shows it.

::: pitfall pit:hmsg-secret-prefix (A secret prefix is not a code)
Let $\mathrm{Mac}_k(m) = H(k \| m)$ for a key $k$ of one block and a Merkle-Damgård function $H$. An adversary asks for the tag $t$ of one message $m$ and picks any string $y$. It outputs the message $m' = m \| \mathrm{pad}(b + \lvert m \rvert) \| y$ and the tag that @prop:hmsg-length-extension computes from $t$. Since $k \| m' = (k \| m) \| \mathrm{pad}(b + \lvert m \rvert) \| y$, this is the correct tag of $m'$, and $m'$ is not $m$. So the code is not existentially unforgeable (@def:hmsg-unforgeable), however strong $h$ is: one query suffices, and the forgery always works. SHA-256 and MD5 have this weakness. A truncated output, as in the function SHA-512/256 of FIPS 180-4, hides part of the last chain value, and then an extension must guess the missing bits.
:::

The order $H(m \| k)$ stops this attack, but it has another fault. The birthday attack of Section 4.3 on the map $u \mapsto h(\mathrm{IV} \| u)$ finds two blocks $m \ne m'$ with the same chain value after one step, in about $2^{n/2}$ evaluations and without the key. The rest of the chains of $m \| k$ and $m' \| k$ is then the same, so $H(m \| k) = H(m' \| k)$ for every key $k$, and the tag of $m$ is also a tag of $m'$. So this code has at most $n/2$ bits of security, and none for MD5. HMAC in Section 4.5 hashes twice with two derived keys and avoids both faults. @exr:hmsg-length-extension carries out the extension for SHA-256 itself.

The attack is easy to follow in a toy hash, where all numbers are small.

::: example ex:hmsg-length-extension (Length extension of a toy hash)
The toy hash has its blocks and chain values in $\mathbb{Z}_{1019}$, the compression function $h(z, x) = (z + x)^3 + z \bmod 1019$, the start value $\mathrm{IV} = 1$, and as its length block the number of blocks. It is broken on purpose. Cubing is a bijection of $\mathbb{Z}_{1019}$, since $3$ is prime to $1018$, so for all $z$, $x$ and $z'$ the equation $(z' + x')^3 = (z + x)^3 + z - z'$ has a solution $x'$, and collisions of $h$ are easy to find. Take the code $H(k \| m)$ with the key $k = 345$ and the message $m = (3, 141)$. The chain of the blocks $345, 3, 141$ and the length block $3$ is
$$ z_1 = h(1, 345) = 406, \quad z_2 = h(406, 3) = 637, \quad z_3 = h(637, 141) = 100, \quad z_4 = h(100, 3) = 459 , $$
so the tag of $m$ is $459$. The adversary sees $m$ and $459$ but not $k$. It appends the block $500$. The message $m' = (3, 141, 3, 500)$ gives, with the key in front, the five blocks $345, 3, 141, 3, 500$, so the chain of $k \| m'$ passes $459$ after four steps and ends with the length block $5$. Its tag is
$$ h(h(459, 500), 5) = h(487, 5) = 350 . $$
A direct computation with the key gives the same value $350$. @fig:hmsg-length-extension shows the two chains as one.
:::

::: figure fig:hmsg-length-extension {fig=c9-hmsg-length-extension width=0.95}
The chain of the toy hash for the code $H(k \| m)$ of @ex:hmsg-length-extension. The owner of the key computes the first four steps, from the start value 1 to the tag 459. The adversary does not know $k$. It starts from 459 and computes the two shaded steps, with the block 500 and the length block 5, and gets the tag 350 of the message $(3, 141, 3, 500)$.
:::

The chain has other weaknesses. Joux showed that $2^r$ inputs with one common value cost only $r$ birthday attacks on $h$, about $r \cdot 2^{n/2}$ evaluations, far less than for a random function [@joux2004b]. @exr:hmsg-joux works this out and draws a consequence: joining the outputs of two such functions gives little more strength than the stronger of the two.

::: check chk:hmsg-merkle-damgard
1. How many times does SHA-256 call its compression function on a text of 100 bytes?
2. In the proof of @thm:hmsg-merkle-damgard, why do the chain values $z_j$ and $z'_j$ agree when $I_{j+1} = I'_{j+1}$?
3. In @ex:hmsg-length-extension, compute the tag of the message $(3, 141, 3, 500, 7)$ with the tag $459$ as the only data.
:::
