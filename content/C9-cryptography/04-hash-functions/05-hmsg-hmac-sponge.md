---
title: HMAC and the sponge
---

Section 4.4 showed that the code $H(k \| m)$ fails for a Merkle-Damgård function $H$, because the chain goes on after the tag. There are two answers. HMAC keeps the hash function and changes the way the key enters: it hashes twice. The sponge changes the hash function: it keeps part of its state hidden, so the chain cannot go on from the output. SHA-3 is a sponge.

## HMAC

Bellare, Canetti and Krawczyk proposed HMAC in 1996 together with a proof of its security, and RFC 2104 fixed the details in 1997 [@bellarecanettikrawczyk1996; @rfc2104]. It uses the hash function as a black box, so it works with any implementation of SHA-256.

::: definition def:hmsg-hmac (HMAC)
Let $H$ be a hash function that works on blocks of $B$ bytes, for example SHA-256 with $B = 64$. Let $\mathrm{ipad}$ be the byte $\mathtt{36}$ repeated $B$ times and $\mathrm{opad}$ the byte $\mathtt{5c}$ repeated $B$ times, both in hexadecimal. A key $k$ of at most $B$ bytes is padded with zero bytes to $B$ bytes; a longer key is first replaced with $H(k)$. Then
$$ \mathrm{HMAC}_k(m) = H\bigl( (k \oplus \mathrm{opad}) \,\|\, H((k \oplus \mathrm{ipad}) \,\|\, m) \bigr) . $$ {#eq:hmsg-hmac}
This code is **HMAC**. The verifier computes the tag again and compares.
:::

The inner hash $H((k \oplus \mathrm{ipad}) \| m)$ is the code of @pit:hmsg-secret-prefix with the key block $k \oplus \mathrm{ipad}$, and it has the length extension. But the adversary never sees the inner value: it sees only the outer hash. A length extension of the outer hash gives the value of $H$ on a string $(k \oplus \mathrm{opad}) \| v \| \mathrm{pad} \| y$ that is longer than one block and a hash value. This is not the outer input of any message, so the extension gives no tag.

::: example ex:hmsg-hmac (HMAC with SHA-256)
Take the key `key` and the message `The quick brown fox jumps over the lazy dog`, both as ASCII text. The key has the bytes `6b 65 79` and gets 61 zero bytes. So $k \oplus \mathrm{ipad}$ begins with `5d 53 4f 36 36`, and $k \oplus \mathrm{opad}$ begins with `37 39 25 5c 5c`. The inner hash of the 64 key bytes and the 43 bytes of the message is
$$ \mathtt{7ad04e5a\ a19eee72\ 182c9a75\ ac71ba13\ 833c53fc\ 4dc8c815\ ceb7946d\ 562e3631} . $$
The outer hash of the 64 bytes of $k \oplus \mathrm{opad}$ and these 32 bytes gives the tag
$$ \mathtt{f7bc83f4\ 30538424\ b13298e6\ aa6fb143\ ef4d59a1\ 49461759\ 97479dbc\ 2d1a3cd8} . $$
The package `crypto/hmac` of Go and the module `hmac` of Python give the same value. Without the two pads, SHA-256 of the text `keyThe quick brown fox jumps over the lazy dog` begins with `51729876` instead, and the length extension applies to that value.
:::

The proof works with a variant with two keys. For a chain value $\kappa$ of $n$ bits, let $F_\kappa$ be the Merkle-Damgård construction of @def:hmsg-merkle-damgard with two changes. Its start value is $\kappa$ in place of $\mathrm{IV}$, so the start value acts as a key. Its length block for an input of $L$ bits is $L + b$ in place of $L$, as if a key block stood in front of the input. For two keys $\kappa_1$ and $\kappa_2$, the nested code is
$$ \mathrm{NMAC}_{\kappa_1, \kappa_2}(m) = F_{\kappa_1}\bigl( F_{\kappa_2}(m) \bigr) . $$
The first block of each hash in @eq:hmsg-hmac is a key block, and the first step of the chain turns it into a chain value. So HMAC is exactly NMAC with the derived keys $\kappa_1 = h(\mathrm{IV} \| k \oplus \mathrm{opad})$ and $\kappa_2 = h(\mathrm{IV} \| k \oplus \mathrm{ipad})$.

The proof needs a weak form of collision resistance. The keyed chain $F$ is weakly collision-resistant if no efficient adversary finds $m \ne m'$ with $F_\kappa(m) = F_\kappa(m')$ for a uniform secret key $\kappa$, when it may ask for the values $F_\kappa(m_i)$ on messages of its choice [@bellarecanettikrawczyk1996, Definition 3.1]. This is weaker than collision resistance of $H$: the start value is secret, so the adversary cannot search offline.

::: proposition prop:hmsg-hmac (Bellare, Canetti and Krawczyk)
Suppose that the outer step $y \mapsto F_{\kappa}(y)$ on inputs of $n$ bits, with the key $\kappa$, is an unforgeable code, and that the keyed chain $F$ is weakly collision-resistant. Let $\varepsilon_f$ and $\varepsilon_F$ bound the success of adversaries with $q + 1$ queries against these two properties. Then every adversary with $q$ queries forges a tag of NMAC with probability at most $\varepsilon_f + \varepsilon_F$. If moreover the derived keys $\kappa_1$ and $\kappa_2$ of a uniform key $k$ cannot be told apart from two independent uniform keys, then HMAC is unforgeable too.
:::

For SHA-256 the outer step is one call of the compression function with the key as its chain value, since a value of 256 bits and its padding fit into one block. So the first assumption is about the compression function only, as in the paper [@bellarecanettikrawczyk1996, Theorem 4.1]. The last assumption, on the derived keys, is about $h$ with the key in its block input. It is more than the usual assumption on a pseudorandom function, because the two keys $k \oplus \mathrm{opad}$ and $k \oplus \mathrm{ipad}$ are related: their xor is a known constant.

::: proof
Let $\mathcal{A}$ ask for the tags $t_i = F_{\kappa_1}(y_i)$ of messages $m_1, \ldots, m_q$, where $y_i = F_{\kappa_2}(m_i)$, and output a new message $m^*$ with a tag $t^*$. Let $y^* = F_{\kappa_2}(m^*)$, and let $C$ be the event that $y^* = y_i$ for some $i$.

The adversary $\mathcal{C}$ against weak collision resistance gets values of $F_{\kappa_2}$ on request. It draws $\kappa_1$ itself, answers each query $m_i$ of $\mathcal{A}$ with $F_{\kappa_1}(y_i)$, where it asks for $y_i$, and at the end it asks for $y^*$. If $C$ happens, it outputs the pair $m^*$ and $m_i$. They differ, since $m^*$ is new, and they have the same value under $F_{\kappa_2}$. So $\Pr[C] \le \varepsilon_F$.

The adversary $\mathcal{B}$ against the outer step gets tags under $\kappa_1$ on request. It draws $\kappa_2$ itself, computes each $y_i$, and asks for the tag of $y_i$. At the end it outputs $y^*$ with the tag $t^*$. If $\mathcal{A}$ wins and $C$ does not happen, then $y^*$ was never asked and $t^* = F_{\kappa_1}(y^*)$, so $\mathcal{B}$ wins. So the probability that $\mathcal{A}$ wins and $C$ fails is at most $\varepsilon_f$, and $\mathcal{A}$ wins with probability at most $\varepsilon_f + \varepsilon_F$.

For HMAC, run the same adversaries with the derived keys in place of $\kappa_1$ and $\kappa_2$. If the probability of a forgery changed by more than a negligible amount, then the game of HMAC would tell the derived keys apart from uniform ones, against the last assumption.
:::

A collision of SHA-256 found offline from the public $\mathrm{IV}$ does not break HMAC at once, since the inner chain starts from the secret $\kappa_2$. A simpler way to code long messages, hash first and then apply a code for short inputs, needs full collision resistance; @exr:hmsg-hash-then-prf proves that it works.

## The sponge

The sponge of Bertoni, Daemen, Peeters and Van Assche is the structure of SHA-3 [@fips202, Section 4]. It replaces the compression function with a permutation $f$ of $b$ bits. The state of $b$ bits has two parts. The rate part of the first $r$ bits meets the input and gives the output. The capacity part of the other $c = b - r$ bits is touched by neither the input nor the output directly.

::: definition def:hmsg-sponge (The sponge construction)
Let $f$ be a permutation of $\{0,1\}^b$, and let $b = r + c$. To hash a string $M$ to $d$ bits, append to $M$ a bit 1, then the least number of zero bits, then a bit 1, so that the length becomes a multiple of $r$. Split the result into blocks $P_0, \ldots, P_{N-1}$ of $r$ bits. Start from the state $S = 0^b$.

1. Absorbing: for $i = 0, \ldots, N - 1$, replace $S$ with $f(S \oplus (P_i \| 0^c))$.
2. Squeezing: output the first $r$ bits of $S$; while fewer than $d$ bits are out, replace $S$ with $f(S)$ and output the first $r$ bits of $S$ again.

The output is the first $d$ bits of the string of outputs. This is the **sponge construction** with the rate $r$ and the capacity $c$.
:::

@fig:hmsg-sponge shows three blocks going in and two output blocks coming out. The padding is the rule $\mathrm{pad10^{*}1}$ of FIPS 202 [@fips202, Algorithm 9].

::: figure fig:hmsg-sponge {fig=c9-hmsg-sponge width=0.95}
The sponge construction. The state is drawn as two lanes: the rate part of $r$ bits on top and the capacity part of $c$ bits below, both zero at the start. In the absorbing phase each block $P_i$ is added into the rate part by exclusive or, and then the permutation $f$ acts on the whole state. In the squeezing phase the rate part is read out as $Z_0, Z_1, \ldots$, with a call of $f$ between the reads. The capacity part never meets the input or the output directly.
:::

SHA-3 uses the permutation Keccak-p of $b = 1600$ bits with 24 rounds. Before the padding, SHA3-256 appends the two bits $01$ to the message and uses $c = 512$, so $r = 1088$ bits or 136 bytes, and $d = 256$. The extendable output function SHAKE128 appends the four bits $1111$, uses $c = 256$, and gives any number $d$ of output bits [@fips202, Sections 5.2, 6.1 and 6.2]. The suffixes keep the inputs of the different functions apart. For SHA3-256 the capacity is twice the output length.

::: example ex:hmsg-sha3-padding (The padding of SHA3-256)
For the empty message, the suffix $01$ and the padding fill one block of 136 bytes. In the byte form of FIPS 202, the block is the byte `06`, then 134 zero bytes, then the byte `80` [@fips202, Appendix B.2]. The first byte holds the suffix and the first bit 1 of the padding, read from the low bit up, and the last byte holds the final bit 1. One call of Keccak-p absorbs this block, and the first 256 bits of the state are the value
$$ \mathtt{a7ffc6f8\ bf1ed766\ 51c14756\ a061d662\ f580ff4d\ e43b49fa\ 82d80a4b\ 80f8434a} . $$
For SHAKE128 the first padding byte is `1f` instead, since the suffix has four bits.
:::

Why twice the output length? Suppose that two inputs of whole blocks lead to states $S$ and $S'$ with the same capacity part, an inner collision. Append a block $P$ to the first input and the block $P' = P \oplus S_r \oplus S'_r$ to the second, where $S_r$ and $S'_r$ are the rate parts. Then the two states before the next call of $f$ are equal, and with the same further blocks the two inputs get the same output. A birthday attack on the capacity part finds an inner collision with about $2^{c/2}$ calls of $f$. So $c = 2d$ makes this attack no cheaper than the birthday attack on the output, and SHA3-256 has 128 bits of security against collisions and 256 bits against preimages [@fips202, Table 4].

The output is the first 256 bits of a state of 1600 bits, and the other 1344 bits stay hidden. To go on from a value of SHA3-256, an adversary would need the hidden part of the state, so the length extension of Section 4.4 does not work. FIPS 202 names resistance to length extension among the design goals [@fips202, Appendix A]. With SHA-3, the code $H(k \| m)$ is therefore a reasonable choice, and in the random oracle model of Section 4.7 it is a pseudorandom function (@ex:hmsg-ro-prf).

## Two broken designs

MD5, with 128 bits, and SHA-1, with 160 bits, are Merkle-Damgård functions like SHA-256. @thm:hmsg-merkle-damgard moves collision resistance from the compression function to the hash function, but it cannot create it, and both compression functions fell to differential attacks. Wang and her coauthors announced collisions of MD5 in August 2004 and published the method in 2005 [@wang2005]. In 2017 Stevens and his coauthors published the first collision of SHA-1, two PDF files with the same value and different visible content [@stevens2017]. The search cost the equivalent of $2^{63.1}$ calls of the compression function, about 6500 years of one processor and 100 years of one graphics card. This was still more than 100000 times faster than a brute force search, that is, the birthday attack.

SHA-256 has the same general structure as SHA-1 but a larger state and more complex rounds, and no collision of it is known. SHA-3 is an alternative to the SHA-2 functions [@fips202, Appendix A]. Its structure is different, so a break of one family need not break the other. Today MD5 and SHA-1 must not be used where collisions matter, as in signatures and certificates.

::: check chk:hmsg-hmac-sponge
1. In @ex:hmsg-hmac, why does the length extension of the inner hash not give the adversary a forgery?
2. How many calls of Keccak-p does SHA3-256 make on a message of 200 bytes?
3. A sponge has the capacity $c = 128$ and outputs of 256 bits. About how many calls of $f$ does a collision need?
:::
