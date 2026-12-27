---
title: Solutions
---

## Check yourself

::: answer chk:hmsg-opening
1. No. With the usual check, $\mathrm{Vrfy}_k(m, t') = 1$ only if $t' = \mathrm{Mac}_k(m) = t$, so each $t' \ne t$ is rejected.
2. Now $t_1 = E_k(\texttt{42}) = \texttt{b5}$ and $t_2 = E_k(\texttt{41}) = \texttt{aa}$. It sends $(\texttt{42}, \texttt{41} \oplus \texttt{b5}) = (\texttt{42}, \texttt{f4})$ with the tag $\texttt{aa}$. The receiver computes $E_k(\texttt{42}) = \texttt{b5}$, then $\texttt{b5} \oplus \texttt{f4} = \texttt{41}$ and $E_k(\texttt{41}) = \texttt{aa}$.
3. The adversary may guess. The value of a random function at a new point is uniform, so a guessed tag of $\ell$ bits is right with probability $2^{-\ell}$. No code with tags of $\ell$ bits avoids this.
:::

::: answer chk:hmsg-carter-wegman
1. Horner's rule gives $a = 1$, then $1 \cdot 345 + 1 = 346$, then $346 \cdot 345 + 2 = 119372 \equiv 149$, and at the end $149 \cdot 345 = 51405 \equiv 455$. The tag is $455 + 712 = 1167 \equiv 148$.
2. Without the length block, the message $m$ gives $m_1 x^s + \cdots + m_s x$. A zero block in front does not change this polynomial. So $(3, 141)$ and $(0, 3, 141)$ both give $3x^2 + 141x$ and have the same tag under every key.
3. With the length block, $l = 2^{20} + 1$, so the bound is $(2^{20} + 1)/2^{64}$, about $2^{-44}$.
:::

::: answer chk:hmsg-collisions
1. The mean is about $1.25 \cdot 2^{32}$, or $5.4 \cdot 10^9$ evaluations. A preimage needs about $2^{64}$, or $1.8 \cdot 10^{19}$.
2. Then $t = 0$, so the start has no predecessor on a tail. Step 2 ends with $y = x_i$ for a multiple $i$ of $c$, so $y = x_0$. Step 4 stops at once with $x = y = x_0$, and there is no collision to return.
3. Here $2^{\ell} \le 2^{2 \log_2 \lambda + 1} = 2\lambda^2$. Hash $2^{\ell} + 1$ different strings. By the pigeonhole principle two of them have the same value. This costs at most $2\lambda^2 + 1$ evaluations, which is polynomial, and it wins with probability 1.
:::

::: answer chk:hmsg-merkle-damgard
1. Two times. The padding adds at least $1 + 8 = 9$ bytes, and $100 + 9 = 109 > 64$, so the padded text has 128 bytes.
2. The first $n$ bits of $I_{j+1}$ are $z_j$, and the first $n$ bits of $I'_{j+1}$ are $z'_j$. Equal inputs have equal first bits.
3. The key and the message give six blocks. From the tag, $h(459, 500) = 487$, then $h(487, 7) = 457$, and the length block 6 gives $h(457, 6) = 666$.
:::

::: answer chk:hmsg-hmac-sponge
1. The adversary sees only the outer hash. An extension of the outer hash gives the value of $H$ on $(k \oplus \mathrm{opad}) \,\|\, v \,\|\, \mathrm{pad} \,\|\, y$. The outer input of a message is one key block and 32 bytes, so this string is the outer input of no message.
2. Two. The rate is 136 bytes, and $200 + 1 \le 272$, so the padded message has two blocks. The output of 256 bits fits into the rate part, so squeezing needs no more call.
3. An inner collision on 128 bits of capacity costs about $2^{64}$ calls. This is cheaper than the $2^{128}$ of the birthday attack on the output, so about $2^{64}$.
:::

::: answer chk:hmsg-merkle-tree
1. 30 values, so $30 \cdot 32 = 960$ bytes.
2. The leaf $\mathtt{c}$ has the index $2 = 010$. The proof is the value $\mathtt{d070dc5b}\ldots$ of the leaf $\mathtt{d}$, the value $\mathtt{b137985f}\ldots$ of the node over $\mathtt{a}$ and $\mathtt{b}$, and the value $\mathtt{942c3c76}\ldots$ of the node over $\mathtt{e}, \ldots, \mathtt{h}$.
3. The $D + 1$ values on the path: the leaf value, the values of its ancestors, and the root.
:::

::: answer chk:hmsg-random-oracle
1. At most $q(q-1)/2^{129} < 2^{80}/2^{129} = 2^{-49}$.
2. A random oracle gives the same answer to a repeated query. The adversary already holds the old value, and it may ask again or use the old value later. A changed answer would not have the law of a random oracle, so the proof would no longer be about the right game.
3. The proof uses that $H$ has no inner structure. SHA-256 has one: it is a chain of a compression function, and the length extension of @prop:hmsg-length-extension forges tags of $\mathrm{SHA256}(k \,\|\, m)$.
:::

::: answer chk:hmsg-authenticated
1. It returns $\bot$, except with negligible probability, since the changed pair is new and a valid tag on it would be a forgery. Every changed ciphertext gets the same $\bot$, so the adversary learns nothing about the content.
2. In Game 1 each decryption query gets either the message of an earlier encryption query, which $\mathcal{B}$ has stored, or $\bot$. Neither needs $k_E$.
3. The two messages use the same counter blocks, so $c_1 \oplus c_2 = m_1 \oplus m_2$. The inputs of GHASH are $c_i$ and the same block of lengths, so $T_1 \oplus T_2 = (c_1 \oplus c_2) H^2$. This gives $H^2$, and $H$ is its unique square root, since squaring is a bijection of a field of characteristic 2. Then $E_K(J_0) = T_1 \oplus S_1$, and the adversary can tag any ciphertext under this nonce.
:::

## Exercises

::: solution exr:hmsg-poly-compute
1. $a = 1$, then $1 \cdot 345 + 2 = 347$, then $347 \cdot 345 + 3 = 119718 \equiv 495$, then the length block: $495 \cdot 345 + 3 = 170778 \equiv 605$, and at the end $605 \cdot 345 = 208725 \equiv 849$. The tag is $849 + 712 = 1561 \equiv 542$.
2. For $(3, 141, 0)$: $3$, then $157$, then $157 \cdot 345 + 0 = 54165 \equiv 158$, then $158 \cdot 345 + 3 = 54513 \equiv 506$, and $506 \cdot 345 = 174570 \equiv 321$. The tag is $321 + 712 \equiv 14$. For $(0, 3, 141)$: $0$, then $3$, then $3 \cdot 345 + 141 = 1176 \equiv 157$, then $157 \cdot 345 + 3 = 54168 \equiv 161$, and $161 \cdot 345 = 55545 \equiv 519$. The tag is $519 + 712 \equiv 212$. The three tags $886$, $14$ and $212$ differ.
3. Without the length block, $(3, 141)$ gives $3x^2 + 141x$, $(0, 3, 141)$ gives the same polynomial, and $(3, 141, 0)$ gives $3x^3 + 141x^2$. So $(3, 141)$ and $(0, 3, 141)$ have the same tag under every key. A zero block at the end changes the polynomial, and a zero block in front does not.
:::

::: solution exr:hmsg-proof-size
1. $D = 16$, so 16 values and $16 \cdot 32 = 512$ bytes.
2. The check makes $D + 1 = 17$ calls. The tree has $2n - 1 = 131071$ nodes, one call each.
3. With $D = 17$ the proof has 17 values and 544 bytes, the check makes 18 calls, and the tree has $262143$ nodes. Doubling the records adds one value to each proof.
:::

::: solution exr:hmsg-birthday-160
1. With $N = 2^{160}$, the mean is about $1.2533 \cdot 2^{80} \approx 1.52 \cdot 10^{24}$, and the probability $1/2$ comes after about $1.1774 \cdot 2^{80} \approx 1.42 \cdot 10^{24}$ evaluations.
2. $1.1774 \cdot 2^{80} / 2^{40} = 1.1774 \cdot 2^{40} \approx 1.29 \cdot 10^{12}$ seconds, about $41000$ years. For the mean, about $44000$ years.
3. $1.2533 \cdot 2^{80} / 2^{63.1} = 1.2533 \cdot 2^{16.9} \approx 1.5 \cdot 10^5$. This agrees with the factor of more than 100000 in Section 4.5.
:::

::: solution exr:hmsg-cbc-fails
1. Ask for the tag $t = E_k(m)$ of one block $m$. The message $(m, m \oplus t)$ has the tag $t$: the chain is $E_k(m) = t$, then $E_k(t \oplus m \oplus t) = E_k(m) = t$. It has two blocks, so it is new.
2. Send $(m_1, \ldots, m_s, m'_1 \oplus t, m'_2, \ldots, m'_r)$ with the tag $t'$. After $s$ blocks the chain value is $t$. The next step is $E_k(t \oplus m'_1 \oplus t) = E_k(m'_1)$, the first step of the chain of $m'$, and from there the chain follows $m'$ to $t'$. The message is longer than both queries, so it is new.
3. Ask for $t_1$, the tag of $(m_1)$, and $t_2$, the tag of $(m_2)$, with $m_1 \ne m_2$. The chain of $(m_1, \langle 1 \rangle)$ is $E_k(m_1)$, then $t_1$. Then ask for $t_3$, the tag of $(m_1, \langle 1 \rangle, w)$ for any block $w$. Its chain passes $t_1$ after two steps, then $z_3 = E_k(t_1 \oplus w)$, and $t_3 = E_k(z_3 \oplus \langle 3 \rangle)$. Now forge the message $(m_2, \langle 1 \rangle, w \oplus t_1 \oplus t_2)$ with the tag $t_3$. Its chain passes $t_2$ after two steps, then $E_k(t_2 \oplus w \oplus t_1 \oplus t_2) = z_3$, and the length block 3 gives $t_3$. Its first block is $m_2 \ne m_1$, so it was not asked.
:::

::: solution exr:hmsg-nonce-reuse
Since $t = P_m(k) + r$ and $t' = P_{m'}(k) + r$, we get $D(k) = (t - r) - (t' - r) - (t - t') = 0$. Section 4.2 showed that $P_m - P_{m'} - \delta$ is a nonzero polynomial for each $\delta$, here $\delta = t - t'$. Both messages have at most $l - 1$ blocks, so $D$ has degree at most $l$.

Let $R$ be the set of roots of $D$. It contains $k$, and it has at most $l$ elements by @prop:idom-roots. The adversary computes $R$, picks $x \in R$ uniformly, and takes the pad $r_x = t - P_m(x)$. For a new message $m^*$ it outputs the tag $P_{m^*}(x) + r_x$. If $x = k$, then $r_x = r$, and the tag is correct.

The adversary draws $x$ from $R$ with its own coins, so $x$ is independent of $k$ once $R$ is fixed. Whatever the law of $k$ on $R$, the probability that $x = k$ is $1/\lvert R \rvert \ge 1/l$. The average over the possible sets $R$ keeps the bound.
:::

::: solution exr:hmsg-length-extension
1. Read $t$ as eight words of 32 bits, high byte first; this is the chain value after the padded text $x \,\|\, \mathrm{Pad}(n)$. This padded text has $n' = n + \lvert \mathrm{Pad}(n) \rvert$ bytes, a multiple of 64. The new text has $n' + \lvert y \rvert$ bytes, so its rest is $y \,\|\, \mathrm{Pad}(n' + \lvert y \rvert)$. Call `Compress` on each block of 64 bytes of the rest, and write the eight words out again. This is the proof of @prop:hmsg-length-extension with the padding of SHA-256.
2. Here $x$ has 26 bytes, so $\mathrm{Pad}(26)$ has 38 bytes: $\texttt{80}$, then 29 zero bytes, then the length 208 in bits as $\texttt{00} \ldots \texttt{00}\,\texttt{d0}$. The hash value of $x$ begins with $\texttt{0879875e}$. The function and `Sum256` of the 76 bytes $x \,\|\, \mathrm{Pad}(26) \,\|\, y$ both give
$$ \mathtt{896638dc\ 2785a006\ a199a441\ 60850282\ 7ca98900\ 9a0877db\ 1879a2fb\ 308ed574} . $$
The rest is one block, so the function makes one call of `Compress`.
3. The function needs the whole chain value of eight words as the start of the next step. SHA-512/256 outputs only half of its chain value. An extension has to guess the other 256 bits.
:::

::: solution exr:hmsg-mac-then-encrypt
1. The padding oracle attack sends ciphertexts $r \,\|\, c$ and needs to know only whether the padding is correct. A wrong padding gives the first error, a correct one gives the second error, since the tag is then almost certainly wrong. So the receiver is a padding oracle, and the attack of Chapter 3 decrypts each block. The tag does not stop it, because it lies inside the encrypted text, and the receiver looks at the padding before it looks at the tag.
2. The time of the answer. A correct padding costs one more computation of the tag, so the time shows the bit that the error message hid.
3. There the receiver checks the tag on the ciphertext first. A changed ciphertext gets $\bot$ before any decryption, except with negligible probability. The receiver looks at no padding of such a ciphertext, so neither the answer nor its time depends on the content.
:::

::: solution exr:hmsg-half-input
1. Suppose that $H'^s(x) = H'^s(x')$ with $x \ne x'$. The last $\ell$ bits agree, so $H^s(x) = H^s(x')$, a collision of $H^s$. The adversary against $H$ runs an adversary against $H'$ on the same $s$ and outputs its pair. It wins whenever that adversary wins.
2. In the same way, $G^s(x) = G^s(x')$ gives $H^s(x) = H^s(x')$ for $x \ne x'$.
3. The key shows the first half of $x$, that is, $\ell$ of its $2\ell$ bits. Collision resistance is a property of pairs of inputs. It says nothing about what the value shows of one input, and a key needs a different property, such as the one of the random oracle model in Section 4.7.
:::

::: solution exr:hmsg-strong
1. Let $\mathcal{A}'$ be a forger against the new code. The forger $\mathcal{A}$ against the old code runs $\mathcal{A}'$. For each query $m$ it asks its own oracle for $t = \mathrm{Mac}_k(m)$, draws a uniform bit $\beta$, and answers $t \,\|\, \beta$. This is the law of the real game. When $\mathcal{A}'$ outputs $(m^*, t^* \,\|\, \beta^*)$ with a new message $m^*$, then $\mathcal{A}$ outputs $(m^*, t^*)$. The message is new for $\mathcal{A}$ too, and $\mathrm{Vrfy}'$ accepts exactly when $\mathrm{Vrfy}_k(m^*, t^*) = 1$. So $\mathcal{A}$ wins whenever $\mathcal{A}'$ wins.
2. Ask for the tag $t \,\|\, \beta$ of one message $m$, and output $(m, t \,\|\, (1 - \beta))$. The check accepts it, and this pair is not in $Q$. The forger wins the strong game with probability 1.
:::

::: solution exr:hmsg-encrypt-and-mac
1. Ask the encryption oracle for $m_0$, and get the tag $t = \mathrm{Mac}_{k_M}(m_0)$ with it. Send the pair $(m_0, m_1)$ with $m_1 \ne m_0$, and get a tag $t^*$ with the challenge. Answer $b' = 0$ if $t^* = t$, and $b' = 1$ otherwise. For $b = 0$ the code is deterministic, so $t^* = t$, and the answer is right. For $b = 1$ the answer is right unless $\mathrm{Mac}_{k_M}(m_1) = \mathrm{Mac}_{k_M}(m_0)$. Let $\varepsilon$ be the probability of this event. A forger that asks for the tag of $m_0$ and outputs it as the tag of $m_1$ wins with probability $\varepsilon$, so $\varepsilon$ is negligible. Then $\Pr[b' = b] = 1 - \varepsilon/2$, and the advantage is $\frac12 - \varepsilon/2$.
2. A forger $\mathcal{A}'$ against $\mathrm{Mac}'$ gives a forger $\mathcal{A}$ against $\mathrm{Mac}$. It answers each query $m$ with $b \,\|\, \mathrm{Mac}_k(m)$, where $b$ comes from $m$ itself. When $\mathcal{A}'$ outputs $(m^*, b^* \,\|\, t^*)$, then $\mathcal{A}$ outputs $(m^*, t^*)$. If the first is valid, so is the second. With this code, encrypt-and-MAC shows the first bit of each message in the clear, whatever the cipher does.
:::

::: solution exr:hmsg-compute
`FirstCollision32` returns the numbers $69235$ and $95303$ with the common value $\texttt{c11eb5e6}$. SHA-256 of the text `69235` begins with `c11eb5e648603242`, and SHA-256 of `95303` begins with `c11eb5e6b0d967bb`. When $95303$ comes, the table holds the $95303$ values of $0, \ldots, 95302$, so the search made $95304$ evaluations. The mean is about $82138$. By @eq:hmsg-birthday, a search goes past $95304$ tries with probability about $e^{-95304 \cdot 95303 / 2^{33}} \approx e^{-1.06} \approx 0.35$, so this search was a little unlucky.
:::

::: solution exr:hmsg-lean
```lean
example (f : (Fin 9 → Bool) → (Fin 8 → Bool)) :
    ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```
The lemma says that a map from a finite type with more elements to a finite type with fewer elements takes some value twice. It needs the inequality of the numbers of elements, here $2^8 < 2^9$. The tactic `simp` computes both numbers with `Fintype.card_fun`, `Fintype.card_bool` and `Fintype.card_fin`, and then checks $256 < 512$. For other sizes of words only this inequality changes.
:::

::: solution exr:hmsg-suffix-free
1. Let $x \ne x'$ with $H^s(x) = H^s(x')$. Let $x_1, \ldots, x_B$ be the blocks of $\mathrm{pad}(x)$ and $x'_1, \ldots, x'_{B'}$ those of $\mathrm{pad}(x')$, with $B \le B'$, and let the chains and the inputs $I_i$ and $I'_i$ be as in the proof of @thm:hmsg-merkle-damgard. Compare the inputs from the end: $I_{B-a}$ with $I'_{B'-a}$ for $a = 0, \ldots, B - 1$. Since $\mathrm{pad}(x)$ is not the end part of $\mathrm{pad}(x')$, the blocks $x_{B-a}$ and $x'_{B'-a}$ differ for some $a$, so some pair of inputs differs. Let $a$ be the least such index. If $a = 0$, then $h^s(I_B) = H^s(x) = H^s(x') = h^s(I'_{B'})$. If $a > 0$, then $I_{B-a+1} = I'_{B'-a+1}$, and their first $n$ bits give $h^s(I_{B-a}) = h^s(I'_{B'-a})$. In both cases we have a collision of $h^s$, with at most $B + B'$ evaluations.
2. Let $x$ and $x'$ have $L$ and $L'$ bits. If $L \ne L'$, the last 64 bits of the last blocks differ, so the last blocks differ, and neither padded string is the end part of the other. If $L = L'$, the padded strings have the same length, so an end part would be the whole string. But $x \ne x'$ gives $\mathrm{pad}(x) \ne \mathrm{pad}(x')$.
3. For any input $x$, the padded string of $u \,\|\, x$ is $u \,\|\, \mathrm{pad}(x)$, so $\mathrm{pad}(x)$ is an end part. If $h^s(\mathrm{IV} \,\|\, u) = \mathrm{IV}$, the chain of $u \,\|\, x$ is back at $\mathrm{IV}$ after one step and then follows the chain of $x$. So $H^s(u \,\|\, x) = H^s(x)$, and no collision of $h^s$ comes out of this pair: $u$ is a fixed point, not a collision.
:::

::: solution exr:hmsg-multicollision
1. For three fixed indices $a < b < c$, the event $y_a = y_b = y_c$ has probability $1/N^2$: given $y_a$, each of $y_b$ and $y_c$ hits it with probability $1/N$. A union bound over the $\binom{n}{3}$ triples gives the claim.
2. The expected number of equal triples is $\binom{n}{3}/N^2$, which is about $n^3/(6N^2)$. It is 1 for $n \approx (6 \cdot 2^{64})^{1/3} \approx 1.82 \cdot 2^{21.33} \approx 4.8 \cdot 10^6$. The birthday attack on 32 bits needs about $82000$ tries on average, about 58 times fewer.
3. For $r$ fixed indices, the probability of equal values is $1/N^{r-1}$, and there are $\binom{n}{r} \le n^r / r!$ sets of indices. So the probability is at most $n^r / (r!\, N^{r-1})$. This is small unless $n$ is near $(r!)^{1/r} N^{(r-1)/r}$. For $N = 2^{\ell}$ this is about $2^{(r-1)\ell/r}$ evaluations, up to a factor that depends on $r$ only.
:::

::: solution exr:hmsg-tree-domains
1. Let $u_0 = \mathtt{00} \,\|\, d$ and $u_1, \ldots, u_{D'}$ be the inputs of the check, so that $H^s(u_{D'}) = r$. Walk down the honest tree from the root. At step $a$, take the honest node $N_a$ on level $D - a$, starting with the root. Let $N_{a+1}$ be its child on the side given by bit $D' - 1 - a$ of $i$. Compare $u_{D'-a}$ with the input $U_a$ of $N_a$. For $a = 0$ both hash to $r$. If $u_{D'-a} = U_a$, the child values on the chosen side agree, so $H^s(u_{D'-a-1})$ is the value of $N_{a+1}$, that is, $H^s(U_{a+1})$. So at each step the two inputs have the same value. If they differ at some step, we have a collision. Otherwise go on until one path ends. If $D' < D$, then at $a = D'$ the check input is $u_0 = \mathtt{00} \,\|\, d$, while $N_{D'}$ is an inner node, whose input begins with $\mathtt{01}$. If $D' > D$, then at $a = D$ the node $N_D$ is a leaf, whose input begins with $\mathtt{00}$, while the check input $u_{D'-D}$ begins with $\mathtt{01}$. In both cases the inputs differ and have the same value.
2. Without the bytes, take a node on level 1 with the child values $L$ and $R$, and the string $d = L \,\|\, R$. Then $H(d)$ is the value of this node. Its proof to the root has $D - 1$ values, and the check with the index of the node accepts $d$. Every input of this check is the input of an honest node, so no two different inputs with the same value appear, and no collision follows.
3. The bytes keep apart the hash of the leaves, $x \mapsto H(\mathtt{00} \,\|\, x)$, and the hash of the inner nodes, $x \mapsto H(\mathtt{01} \,\|\, x)$. As in @pit:hmsg-domains, their inputs never meet.
:::

::: solution exr:hmsg-hash-then-prf
1. Let $\mathcal{A}$ ask for the tags of $m_1, \ldots, m_q$ and output $(m^*, t^*)$ with a new message $m^*$. Let $C$ be the event that $H^s(m^*) = H^s(m_i)$ for some $i$. The collision finder gets $s$, draws $k$ itself, runs $\mathcal{A}$ and answers each query with $F_k(H^s(m_i))$. If $C$ happens, it outputs $m^*$ and $m_i$. They differ, since $m^*$ is new. So $\Pr[C]$ is at most the advantage of this finder. The forger $\mathcal{B}$ against the code $F_k$ on inputs of $\ell$ bits draws $s$ itself and runs $\mathcal{A}$. It answers the query $m_i$ by asking its own oracle for the tag of $y_i = H^s(m_i)$. At the end it outputs $(H^s(m^*), t^*)$. If $\mathcal{A}$ wins and $C$ does not happen, then $H^s(m^*)$ is not among the $y_i$, and $t^* = F_k(H^s(m^*))$, so $\mathcal{B}$ wins.
2. By @thm:hmsg-prf-mac for $\mathcal{B}$, there is a distinguisher $\mathcal{D}$ with at most $q + 1$ queries such that
$$ \Pr[\mathcal{A} \text{ wins}] \le \Pr[C] + \mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D}) + 2^{-\ell'} . $$
3. Ask for the tag $t$ of $m$, and output $(m', t)$. It is valid, since $H^s(m') = H^s(m)$. The key $s$ is public, so the adversary can search for the collision before any query. In HMAC the inner chain starts from the secret value $\kappa_2$, so the adversary cannot search offline: it learns about $F_{\kappa_2}$ only through tags. This is why the weak form is enough there.
:::

::: solution exr:hmsg-joux
1. Let $z_0 = \mathrm{IV}$. For $i = 1, \ldots, r$, the birthday attack on $u \mapsto h(z_{i-1} \,\|\, u)$ gives two blocks $b_i \ne b'_i$ with the same value $z_i$. Each choice of $b_i$ or $b'_i$ at each place gives a text of $r$ blocks whose chain value after $r$ steps is $z_r$. All $2^r$ texts have the same length, so the same length block, and the same value of $H$. If $h$ acts like a random function, this takes about $r \cdot 1.25 \cdot 2^{n/2}$ evaluations.
2. Take $r$ a little above $n'/2$, say $r = n'/2 + 1$, and build $2^r$ texts with the same value of $H$, at the cost of part 1. Compute $G$ on all of them. These are $2 \cdot 2^{n'/2}$ values of $n'$ bits, so by @eq:hmsg-birthday two of them agree with probability about $1 - e^{-2} \approx 0.86$ if $G$ acts like a random function. Such a pair has the same value of $H$ and of $G$, so it is a collision of $K$. The cost is about $(n'/2) \cdot 2^{n/2} + 2^{n'/2}$ evaluations, up to small factors. For $n = n' = 256$ this is about $2^{135}$, against $2^{256}$ for the birthday attack on 512 bits. So $K$ is only a little stronger than the stronger of $H$ and $G$.
:::

::: solution exr:hmsg-cgh
1. For a fixed program $P$, the values $P(1), \ldots, P(t)$ are fixed strings, and a program that does not stop in time fails the check. The values $H(1), \ldots, H(t)$ are independent and uniform on $\ell$ bits, so all $t$ agree with probability $2^{-\ell t}$. Let $L = \lvert m \rvert$, so $t = L + \lambda$. There are fewer than $2^{L+1}$ programs of at most $L$ bits. So some program of at most $L$ bits passes with probability at most $2^{L + 1 - \ell(L + \lambda)} \le 2^{1 - \lambda - (\ell - 1)L}$. For $\ell \ge 2$ the sum over all $L \ge 0$ is at most $2^{2 - \lambda}$. This event depends on $H$ only. Outside it, the new signer acts as the old one, so by @lem:secd-difference the success of each adversary changes by at most $2^{2-\lambda}$.
2. The adversary writes the program of $H^s$, with $s$ in it, and asks for a signature on this text. The check succeeds, if the bound on the steps covers the time of $H^s$ on $t$ short inputs, and the signer outputs its secret key. Then the adversary signs any message.
3. The new scheme is built to fail: no scheme in use runs its messages as programs. The example shows only that a proof in the random oracle model is not a proof for every function that replaces the oracle.
:::
