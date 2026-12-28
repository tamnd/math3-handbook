---
title: Solutions
---

## Check yourself

::: answer chk:symc-opening
1. It learns the pad $G(k) = c \oplus m$, or its start. There is no contradiction, because the message was already known and the pad is used one time only. The proposition says nothing about a second message under this pad.
2. Four zero words stay zero. Line 3 puts one constant that is not 0 into each column.
3. Two messages in the same second get the same nonce, and so the same pad. The same happens when the clock is set back.
:::

::: answer chk:symc-cpa
1. After the first day $r$ is fixed and $\mathrm{Enc}$ makes no random choices. So an adversary with one query has the advantage $\frac12$.
2. Encryption does not hide the length. With two lengths the adversary would win against every cipher whose ciphertext grows with the message.
3. It is $q(q-1)/2^{129} < 2^{80 - 129} = 2^{-49}$.
:::

::: answer chk:symc-aes
1. The inverse of $\texttt{01}$ is $\texttt{01}$, so only $b_0 = 1$. This bit occurs in $s_0, s_1, s_2, s_3, s_4$, which gives $\texttt{1f}$. Then $S(\texttt{01}) = \texttt{1f} \oplus \texttt{63} = \texttt{7c}$.
2. Only four. Each column then stays by itself in all rounds.
3. With MixColumns the ciphertext would be $c' = Mx \oplus K_{10}$. Since $M^{-1}$ is public, the adversary can compute $M^{-1} c' = x \oplus M^{-1} K_{10}$. This is the cipher without MixColumns and with another last round key. So the matrix in the last round would not cost the adversary anything.
:::

::: answer chk:symc-modes
1. The block $m_2 = E_k^{-1}(c_2) \oplus c_1$ becomes noise, and $m_3 = E_k^{-1}(c_3) \oplus c_2$ has one wrong bit. All others are right.
2. The formula $m_i = E_k^{-1}(c_i) \oplus c_{i-1}$ needs only blocks of the ciphertext, which are all known. For encryption $c_{i-1}$ must be computed before $c_i$.
3. It is $q(q-1)/2^{97} < 2^{64 - 97} = 2^{-33}$.
:::

::: answer chk:symc-cca
1. Only the challenge itself would give the answer for free. A real receiver also reacts to a changed ciphertext, so a definition that forbids such queries would miss real attacks.
2. The receiver could not tell a message from its padding. A message of 32 bytes that ends in $\texttt{01}$ would lose its last byte.
3. It reads $m_1 \oplus d$ in the first block and all other blocks unchanged.
:::

::: answer chk:symc-search
1. It takes $2^{80}/10^{15}$ seconds, or about 38 years.
2. It cuts the $2^\kappa$ keys for $k_1$ into 16 parts. For each part it fills the table and runs through all $k'$. This makes $2^\kappa + 16 \cdot 2^\kappa = 17 \cdot 2^\kappa$ calls in place of $2 \cdot 2^\kappa$.
3. About $2^{32} \cdot 2^{-64} = 2^{-32}$, so none.
:::

::: answer chk:symc-differential
1. $S(\texttt{f}) \oplus S(\texttt{0}) = \texttt{7} \oplus \texttt{e} = \texttt{9}$ and $S(\texttt{e}) \oplus S(\texttt{1}) = \texttt{0} \oplus \texttt{4} = \texttt{4}$.
2. It is $\frac38 \cdot \frac38 = \frac{9}{64}$, over two rounds.
3. For example 1, 4, 16, 4. The proof gives $1 + 4 \ge 5$ and $16 + 4 \ge 5 \cdot 4$.
:::

::: answer chk:symc-link-d5
1. It is 2, since the identity matrix sends $u$ to $u$, so both parts have the same weight, and the least weight of a nonzero $u$ is 1.
2. It is $(\texttt{01}, 0, 0, 0, \texttt{02}, \texttt{01}, \texttt{01}, \texttt{03})$, with the weight 5.
3. No. Let $u$ have its only nonzero byte in the column of this entry. Then the image has at most 3 nonzero bytes, and the sum is at most 4.
:::

## Exercises

::: solution exr:symc-two-texts
1. The sum is $\texttt{04 04 07 10 00 12 07 17 00 19 0e 1d}$. It is 0 at places 5 and 9, so the texts agree there.
2. THE is $\texttt{54 48 45}$. Added to $\texttt{12 07 17}$ at places 6 to 8 it gives $\texttt{46 4f 52}$, which is FOR.
3. SEND is $\texttt{53 45 4e 44}$. Added to $\texttt{04 04 07 10}$ it gives $\texttt{57 41 49 54}$, which is WAIT. The places 5 and 9 look like spaces, so the texts are SEND THE and WAIT FOR, each with a last word of three letters. The two words have the difference $\texttt{19 0e 1d}$. MAP and TOM fit, since $\texttt{4d} \oplus \texttt{54} = \texttt{19}$, $\texttt{41} \oplus \texttt{4f} = \texttt{0e}$ and $\texttt{50} \oplus \texttt{4d} = \texttt{1d}$. The last step is a guess that makes sense, not a proof.
:::

::: solution exr:symc-field
1. Each product is the one before, shifted by one place, with $\texttt{1b}$ added when a bit falls out. The products with $\texttt{02}, \texttt{04}, \texttt{08}, \texttt{10}, \texttt{20}, \texttt{40}, \texttt{80}$ are $\texttt{ae}, \texttt{47}, \texttt{8e}, \texttt{07}, \texttt{0e}, \texttt{1c}, \texttt{38}$. Since $\texttt{83} = \texttt{80} \oplus \texttt{02} \oplus \texttt{01}$, the result is $\texttt{38} \oplus \texttt{ae} \oplus \texttt{57} = \texttt{c1}$.
2. For $\texttt{53}$ the list is $\texttt{a6}, \texttt{57}, \texttt{ae}, \texttt{47}, \texttt{8e}, \texttt{07}, \texttt{0e}$. Since $\texttt{ca} = \texttt{80} \oplus \texttt{40} \oplus \texttt{08} \oplus \texttt{02}$, the product is $\texttt{0e} \oplus \texttt{07} \oplus \texttt{ae} \oplus \texttt{a6} = \texttt{01}$.
:::

::: solution exr:symc-ctr-inverse
1. $\mathrm{Dec}$ returns the blocks $c_i \oplus E_k(N \,\|\, \langle i - 1 \rangle)$. By @eq:symc-ctr this is $m_i$, since the pad is added two times. The receiver computes the same pads as the sender, and these use $E_k$ only.
2. $1000 = 62 \cdot 16 + 8$. So he needs the output for the input $N \,\|\, \langle 62 \rangle$, and in it byte number 8, counted from 0.
3. Yes. The proof goes from game 0 to game 2 in one step, with $\mathrm{Adv}(\mathcal{D})$ for a distinguisher against a pseudorandom function. The second term, which pays for the step from a permutation to a function, drops out.
:::

::: solution exr:symc-deterministic
Let $m_0 \ne m_1$ have the same length. The adversary asks for the encryption of $m_0$ and gets $c^*$. Then it sends the pair $(m_0, m_1)$ and gets $c$. It answers 0 if $c = c^*$, and 1 otherwise.

If $b = 0$, then $c = c^*$, because $\mathrm{Enc}$ makes no random choices. If $b = 1$, then $\mathrm{Dec}(k, c) = m_1$ and $\mathrm{Dec}(k, c^*) = m_0$, so $c \ne c^*$. This is the place where correct decryption is used. The adversary always wins, and its advantage is $\frac12$.

For the second part take such a cipher and let $\mathrm{Enc}'(k, m) = r \,\|\, \mathrm{Enc}(k, m)$ with a random bit $r$ that $\mathrm{Dec}'$ ignores. The adversary drops the first bit and wins as before. So a random choice helps only if it changes the part that depends on the message.
:::

::: solution exr:symc-malleable
The pad of $N \,\|\, y$ is a function of $k$ and $N$ only. Call it $w$, so $y = w \oplus m$. The word $N \,\|\, (y \oplus d)$ has the same nonce, and it is decrypted to $w \oplus y \oplus d = m \oplus d$.

The adversary sends $m_0 = 0^n$ and $m_1 = 1^n$ and gets $N \,\|\, y$. It takes $d = 1 0^{n-1}$ and asks for the decryption of $N \,\|\, (y \oplus d)$. This word is not the challenge, so the query is allowed. The answer is $m_b \oplus d$. The adversary adds $d$ and reads $m_b$. It always wins, and the advantage is $\frac12$.

In CBC mode it sends the same two blocks and gets $c_0 \,\|\, c_1$. It asks for the decryption of $(c_0 \oplus d) \,\|\, c_1$. The answer is $E_k^{-1}(c_1) \oplus c_0 \oplus d = m_b \oplus d$, and again it reads $b$.
:::

::: solution exr:symc-double
1. Step 2 calls $E_k$ one time for each of the $2^\kappa$ keys and stores one entry each time. Step 3 calls $E_{k'}^{-1}$ one time for each key. This makes $2^{\kappa + 1}$ calls. A pair $(k, k')$ is a candidate exactly if $E_k(m) = E_{k'}^{-1}(c)$. We apply the permutation $E_{k'}$ to both sides and get $E_{k'}(E_k(m)) = c$, and each step can be reversed. The right pair satisfies this equation. There are $2^{2\kappa} - 1$ wrong pairs, and each is a candidate with probability $2^{-n}$. By linearity the expected number is $(2^{2\kappa} - 1)\, 2^{-n} < 2^{2\kappa - n}$.
2. With $s$ pairs about $2^{112 - 64 s}$ wrong keys remain. For $s = 1$ this is $2^{48}$ and for $s = 2$ it is $2^{-16}$. So two pairs are enough.
3. From $c = E_{k_3}(E_{k_2}^{-1}(E_{k_1}(m)))$ follows $E_{k_1}(m) = E_{k_2}(E_{k_3}^{-1}(c))$. Store $k_1$ under $E_{k_1}(m)$ for all $k_1$. For each $k_3$ compute $z = E_{k_3}^{-1}(c)$, and for each $k_2$ look for $E_{k_2}(z)$ in the table. The calls are $2^\kappa + 2^\kappa + 2^{2\kappa}$, so about $2^{2\kappa}$. About $2^{3\kappa - n}$ candidates remain for the other pairs.
:::

::: solution exr:symc-cbc-iv
Let $\langle j \rangle$ be the block of the number $j$.

1. The adversary asks for the encryption of the block $m = 0$. The initial value is $\langle 1 \rangle$, so it gets $c_1 = E_k(\langle 1 \rangle)$. It knows that the next initial value is $\langle 2 \rangle$. It sends $m_0 = \langle 1 \rangle \oplus \langle 2 \rangle$ and $m_1 = 0$. For $b = 0$ the input of $E_k$ is $\langle 1 \rangle$, and the new block is equal to $c_1$. For $b = 1$ the input is $\langle 2 \rangle$, and the block is different, since $E_k$ is a permutation. So it always wins.
2. Yes, with a small change. After the first answer $c_0 \,\|\, c_1$ it knows that the next initial value is $c_1$. It sends $m_0 = c_0 \oplus c_1$ and any other block as $m_1$. For $b = 0$ the input of $E_k$ is $c_0$, as in the query.
3. Let $q$ be the number of messages. First replace $E_{k'}$ by a uniform permutation. A distinguisher $\mathcal{D}'$ draws $k$ and $b$ itself and asks its oracle for the at most $q$ initial values, so this costs $\mathrm{Adv}(\mathcal{D}')$. Then replace the permutation by a uniform function, which costs at most $q(q-1)/2^{n+1}$. The nonces are all different, so the initial values are now independent uniform blocks, and this is CBC mode as in @def:symc-cbc. By @thm:symc-cbc
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \mathrm{Adv}(\mathcal{D}') + \frac{\sigma(\sigma-1)}{2^n} + \frac{q(q-1)}{2^{n+1}} . $$
For an efficient adversary all four terms are negligible.
:::

::: solution exr:symc-ctr-repeat
1. The pads are equal, so
$$ c \oplus c' = m \oplus m' = \texttt{00 0a 13 11 00 15 1b 00 00 00 00 00 00 0d} . $$
The two messages agree at the places 1, 5 and 8 to 13.
2. $m' = m \oplus c \oplus c'$. The letters E, E, T at places 2 to 4 become $\texttt{45} \oplus \texttt{0a} = \texttt{4f}$, $\texttt{45} \oplus \texttt{13} = \texttt{56}$ and $\texttt{54} \oplus \texttt{11} = \texttt{45}$, which are O, V, E. The word AT becomes TO, and the digit $\texttt{39}$ becomes $\texttt{34}$. The message is MOVE TO PIER 4.
3. Take two messages with the first inputs $r$ and $r'$. They have a common input only if $r - r'$ is one of the $2\ell - 1$ numbers $-(\ell - 1), \ldots, \ell - 1$ modulo $2^n$. Since $r$ and $r'$ are uniform and independent, this has probability at most $(2\ell - 1)/2^n$. Inside one message no input repeats for $\ell \le 2^n$. For $\ell > 2^n$ the claimed bound is above 1. There are $q(q-1)/2$ pairs of messages, so the probability is at most
$$ \frac{q(q-1)}{2} \cdot \frac{2\ell - 1}{2^n} < \frac{q^2 \ell}{2^n} . $$
:::

::: solution exr:symc-ctr-loss
1. For $b = 0$ the blocks of the ciphertext are $E_k(N \,\|\, \langle i \rangle)$ with $\ell$ different inputs. They are different, since $E_k$ is a permutation. So the adversary always answers 0. For $b = 1$ the message is uniform and independent of the pad, so the ciphertext consists of $\ell$ independent uniform blocks. The adversary answers 1 with probability $\rho$. By @prop:secd-two-forms its advantage is $\frac12 \lvert \rho - 0 \rvert$.
2. By @prop:birthday $\rho \approx 1 - e^{-\ell^2/2^{n+1}} = 1 - e^{-1/2} = 0.393$ for $n = 64$, and the advantage is about $0.197$. For $n = 128$ we have $\rho \le \ell(\ell - 1)/2^{129} < 2^{-33}$, so the advantage is below $2^{-34}$.
3. The values of a uniform function at different places are independent uniform blocks, and they repeat as often as the blocks of a random text. So the second parts look the same for both messages, unless two of the words $r$ are equal.
:::

::: solution exr:symc-small-trail
1. The eight pairs $\{x, x \oplus 4\}$ with $x = \texttt{0}, \texttt{1}, \texttt{2}, \texttt{3}, \texttt{8}, \texttt{9}, \texttt{a}, \texttt{b}$ have the output differences $\texttt{c}, \texttt{b}, \texttt{6}, \texttt{9}, \texttt{6}, \texttt{3}, \texttt{6}, \texttt{b}$. The value $\texttt{6}$ comes for three pairs, so $D_S(\texttt{4}, \texttt{6}) = 6$.
2. In round 1 $\texttt{0b00}$ becomes $\texttt{0200}$. Bit 1 of digit 2 goes to bit 2 of digit 1, so the next difference is $\texttt{0040}$. In round 2 it becomes $\texttt{0060}$. Bits 1 and 2 of digit 1 go to bit 1 of digits 1 and 2, which gives $\texttt{0220}$. In round 3 both active S-boxes turn $\texttt{2}$ into $\texttt{5}$, so we have $\texttt{0550}$. Bits 0 and 2 of digits 1 and 2 go to bits 1 and 2 of digits 0 and 2. The difference before round 4 is $\texttt{0606}$.
3. The probability is $\frac12 \cdot \frac38 \cdot \frac38 \cdot \frac38 = \frac{27}{1024} \approx 0.026$. Among 400 pairs about 10.5 follow it, against 14 for the trail with $\frac{9}{256} = \frac{36}{1024}$.
:::

::: solution exr:symc-many
Let $h_i$ be the probability that $\mathcal{A}$ answers 1 in $H_i$. The game with $q$ pairs is $H_0$ for $b = 0$ and $H_q$ for $b = 1$. So $\mathrm{Adv}(\mathcal{A}) = \frac12 \lvert h_q - h_0 \rvert$ by @prop:secd-two-forms.

$\mathcal{B}$ draws $i \leftarrow \{1, \ldots, q\}$ and runs $\mathcal{A}$. When $\mathcal{A}$ sends pair number $j$, then $\mathcal{B}$ does the following.

- For $j < i$ it asks its challenger for the encryption of $m_1^j$ and passes it on.
- For $j = i$ it sends the pair as its own pair and passes the challenge on.
- For $j > i$ it asks for the encryption of $m_0^j$ and passes it on.

At the end it returns the answer of $\mathcal{A}$. If $\mathcal{A}$ stops before pair number $i$, then $\mathcal{B}$ sends a pair of two equal messages and ignores the challenge. In this case $H_{i-1}$ and $H_i$ are the same for $\mathcal{A}$. So $\mathcal{B}$ sends one pair and at most $q - 1$ messages.

Fix $i$. If the bit of the challenger is 0, then $\mathcal{A}$ sees the game $H_{i-1}$, and if it is 1, the game $H_i$. Since $i$ is uniform, the probabilities that $\mathcal{B}$ answers 1 in its two worlds have the difference
$$ \frac1q \sum_{i=1}^{q} (h_i - h_{i-1}) = \frac{h_q - h_0}{q} . $$
Half of its absolute value is $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{A})/q$.

If $\mathcal{A}$ is efficient, then $q$ is at most a polynomial, and $\mathcal{B}$ is efficient. So $\mathrm{Adv}(\mathcal{A}) = q\, \mathrm{Adv}(\mathcal{B})$ is negligible.
:::

::: solution exr:symc-sbox
1. By @eq:symc-sbox the linear part is $s_i = b_i + b_{i-1} + b_{i-2} + b_{i-3} + b_{i-4}$ over $\mathbb{F}_2$, with indices modulo 8. If the byte $b$ is read as $\sum b_i z^i$ modulo $z^8 + 1$, then $L$ is the multiplication by $e = 1 + z + z^2 + z^3 + z^4$. Now $z^8 + 1 = (z + 1)^8$, and $e(1) = 1 \ne 0$. So $e$ is coprime to $z^8 + 1$ and has an inverse modulo it. Hence $L$ is bijective.

2. The equation $S(x \oplus a) \oplus S(x) = b$ means $(x + a)^{-1} + x^{-1} = c$ with $c = L^{-1}(b)$, where $0^{-1} = 0$. For $x \ne 0, a$ we multiply by $x(x + a)$ and get $a = c\, x (x + a)$, which is $x^2 + ax + a/c = 0$. The steps can be reversed. The numbers $0$ and $a$ are not roots, since $a/c \ne 0$. For $x = 0$ and for $x = a$ the left side of the equation is $a^{-1}$, so these two are solutions exactly if $c = a^{-1}$.

3. Put $x = ay$. The polynomial becomes $y^2 + y = 1/(ac)$. The map $y \mapsto y^2 + y$ is additive with the kernel $\{0, 1\}$. So it takes 128 values, each two times, and one of them is 0. The multiplicative group of $\mathbb{F}_{256}$ is cyclic of order $255 = 3 \cdot 85$, so it has an element $y$ of order 3. For this one $y^2 + y + 1 = 0$, and so the value 1 is taken.

Fix $a \ne 0$. For $c = 0$ there is no solution, because $S$ is injective. As $c$ runs through the 255 other values, $1/(ac)$ runs through all nonzero elements. For 127 of them the polynomial has two roots, and for the other 128 it has none. The value $c = a^{-1}$ belongs to $1/(ac) = 1$, so it is one of the 127. It has the two roots and also the solutions $0$ and $a$, so 4 in all. The other 126 have 2 solutions. Since $b = L(c)$ is a bijection, the same counts hold for $b$.
:::

::: solution exr:symc-mixcolumns
1. Let $\operatorname{wt}(u) = j \ge 1$ and suppose $\operatorname{wt}(Au) \le r - j$. Then $Au$ has at least $j$ entries equal to 0. Choose $j$ rows of $A$ where this holds and the $j$ columns where $u$ is not 0. This square submatrix sends the nonzero part of $u$ to 0, so it is not invertible, a contradiction. Hence $\operatorname{wt}(Au) \ge r + 1 - j$.

2. Let $P$ have the entry 1 at the places $(i, i + 1)$ modulo 4. Then $P^4 = I$ and $M = \texttt{02}\, I + \texttt{03}\, P + P^2 + P^3$. In characteristic 2 a square is taken term by term, and $\texttt{02}^2 = \texttt{04}$, $\texttt{03}^2 = \texttt{05}$. So
$$ M^2 = \texttt{04}\, I + \texttt{05}\, P^2 + P^4 + P^6 = \texttt{05}\, I + \texttt{04}\, P^2, \qquad M^4 = \texttt{11}\, I + \texttt{10}\, P^4 = I . $$
Hence $(\det M)^4 = 1$. In characteristic 2 this is $(\det M - 1)^4 = 0$, so $\det M = 1$. Also $M^{-1} = M^3$.

3. The entries $\texttt{01}, \texttt{02}, \texttt{03}$ are not 0, and $\det M = 1$. This settles 16 submatrices and 1.

Up to order, and up to signs that do not matter here, the determinants of size 3 are the entries of $\det M \cdot M^{-1} = M^3$. We multiply $M^2$ by $M$. The coefficients of $I, P, P^2, P^3$ are
$$ \texttt{05} \cdot \texttt{02} + \texttt{04} = \texttt{0e}, \quad \texttt{05} \cdot \texttt{03} + \texttt{04} = \texttt{0b}, \quad \texttt{05} + \texttt{04} \cdot \texttt{02} = \texttt{0d}, \quad \texttt{05} + \texttt{04} \cdot \texttt{03} = \texttt{09} . $$
None is 0. This settles 16 more.

For size 2 a cyclic shift of the rows and the columns together leaves $M$ unchanged. So it is enough to take the first row with the second, and the first row with the third. All other pairs of rows come from these two by shifts. For the columns 12, 13, 14, 23, 24, 34 the determinants are
$$ \begin{aligned} \text{rows 1 and 2:} \quad & \texttt{07}, \texttt{07}, \texttt{03}, \texttt{07}, \texttt{01}, \texttt{02}, \\ \text{rows 1 and 3:} \quad & \texttt{01}, \texttt{05}, \texttt{07}, \texttt{07}, \texttt{04}, \texttt{01} . \end{aligned} $$
For example, the first one is $\texttt{02} \cdot \texttt{02} + \texttt{03} \cdot \texttt{01} = \texttt{07}$. None is 0, and this settles the last 36.

4. By parts 1 and 3 the branch number is at least 5. The column with the bytes $\texttt{01}, 0, 0, 0$ goes to $\texttt{02}, \texttt{01}, \texttt{01}, \texttt{03}$, so it is 5. For two columns with the difference $u \ne 0$ of weight $j$ the images have the difference $Mu$, and its weight is at least $5 - j$.
:::

::: solution exr:symc-key-leak
1. The new cipher decrypts correctly. Let $\mathcal{A}'$ play the game with chosen plaintexts against it. Then $\mathcal{A}$ runs $\mathcal{A}'$, passes all messages and the pair on to its own challenger, and puts a 0 before each ciphertext that comes back. This is exactly the game of $\mathcal{A}'$, so both have the same advantage. The game never uses $\mathrm{Dec}'$, and so the bad line does no harm.
2. The adversary sends two different messages $m_0$ and $m_1$ and gets the challenge $0 \,\|\, c$. It asks for the decryption of the word $1$, which is allowed, and gets $k$. Then it computes $\mathrm{Dec}(k, c) = m_b$. It always wins, and its advantage is $\frac12$.
3. For $1 \le i \le \kappa$ let $\mathrm{Dec}'(k, 1 \,\|\, \langle i \rangle)$ be the message $0^\kappa$ if the bit number $i$ of $k$ is 1, and $\bot$ if it is 0. All other words that begin with 1 give $\bot$. The query for $i$ shows the bit number $i$, so $\kappa$ queries give the key. As in the padding attack, one bit for each answer is enough.
:::

::: solution exr:symc-vaudenay
1. The word $x \oplus r$ is uniform. It ends in a padding of length $p$ exactly if its last $p$ bytes all have the value $p$, and this has probability $W^{-p}$. The events for different $p$ exclude each other, because the last byte is $p$. So the sum is right. After a yes, the padding has length 1 with probability
$$ \frac{W^{-1}}{W^{-1} + \cdots + W^{-b}} > \frac{W^{-1}}{W^{-1}/(1 - W^{-1})} = 1 - \frac1W , $$
since the finite sum is smaller than the whole geometric series.

2. Let the padding have length $p$. It occupies the bytes $b - p + 1, \ldots, b$. While only bytes before it are changed, the last $p$ bytes stay as they are and the answer is yes. If $p \ge 2$, then the change of byte $i = b - p + 1 \le b - 1$ gives this byte another value than $p$. The last byte is still $p$, so the answer is no. Hence the first no at byte $i$ gives $p = b + 1 - i$. If all $b - 1$ answers are yes, then $p = 1$. For the original $r$ we have $x_j = r_j \oplus p$ for the last $p$ places $j$.

3. Start with $r = 0$ and try $r_b = 0, 1, 2, \ldots$ until the first yes. Then find $p$ as in part 2, with at most $b - 1$ queries, and so the last $p$ bytes of $x$. For each remaining byte $j = b - p, \ldots, 1$ put $p' = b + 1 - j \ge 2$. Let $r_i = x_i \oplus p'$ for $i > j$ and $r_i = 0$ for $i < j$. The last $p' - 1$ bytes of $x \oplus r$ are $p'$, so the answer is yes exactly if $x_j \oplus r_j = p'$. Try $r_j = 0, 1, 2, \ldots$ until this happens.

Let $T_j$ be 1 plus the number $x_j \oplus (b + 1 - j)$. The search for a byte $j < b$ takes $T_j$ queries. The first search takes at most $T_b$, since $r_b = x_b \oplus 1$ always gives a yes. So the number of queries is at most $T_1 + \cdots + T_b + b - 1$. For uniform $x$ each $T_j$ is uniform on $1, \ldots, W$ with the mean $(W + 1)/2$. By linearity the mean of the sum is $b(W+1)/2 + b - 1$. For $b = 16$ and $W = 256$ it is $2056 + 15 = 2071$. The search for the key does not occur in this number.

4. The answer is yes exactly if $x_b \oplus r_b$ lies in $Q = \{1, \ldots, 16\}$. It does not depend on the other bytes of $x$, so nothing about them comes out. The adversary tries all 256 values of $r_b$ and gets the set $x_b \oplus Q$. We show that this set determines $x_b$. Suppose $x_b \oplus Q = x_b' \oplus Q$ and $s = x_b \oplus x_b' \ne 0$. Then $s \oplus Q = Q$. If $s \in Q$, then $s \oplus s = 0$ is in $Q$, which is false. So $s > 16$. But $s \oplus 1$ is in $Q$, and it differs from $s$ by 1, so $s = 17$. Then $17 \oplus 2 = 19$ is in $Q$, which is false too. So this padding leaks one byte of each block, and the padding of @sec:symc-cca leaks all.
:::

::: solution exr:symc-wide-trail
Let $A_j$ be the pattern of nonzero bytes before round $j$, and $B_j$ the pattern after $\pi$ in round $j$. As in @prop:symc-active-boxes let $\lvert \cdot \rvert$ count the nonzero bytes and $c(\cdot)$ the columns that are not zero. Then $\lvert A_j \rvert = \lvert B_j \rvert$ and $c(B_j) = c(A_{j+1})$.

1. The $r$ bytes of a column go to $r$ different columns, so there must be at least $r$. Let two bytes of one column after $\pi$ come from the same column before $\pi$. Then $\pi$ would have taken two bytes of one column to the same column, which is excluded.

2. A nonzero column of $B_j$ and its image in $A_{j+1}$ have together at least $B$ nonzero bytes. So $\lvert A_j \rvert + \lvert A_{j+1} \rvert \ge B\, c(B_j)$. For $j = 1$ and $j = 3$ this gives at least $B\,(c(A_2) + c(B_3))$ active S-boxes. Take a nonzero column of $B_2$ with $u$ nonzero bytes, whose image has $v$ nonzero bytes, so $u + v \ge B$. By part 1 the $u$ bytes come from $u$ different columns of $A_2$, and the $v$ bytes go to $v$ different columns of $B_3$. So $c(A_2) + c(B_3) \ge u + v \ge B$, and the total is at least $B^2$.

3. First a remark on the S-box. For each output difference $\beta \ne 0$ there is an input difference $\alpha \ne 0$ with $D_S(\alpha, \beta) > 0$. Take any $y$ and put $\alpha = S^{-1}(y) \oplus S^{-1}(y \oplus \beta)$. In the same way each $\alpha \ne 0$ has a possible $\beta \ne 0$.

   Let a column of weight $u$ have an image of weight $v = r + 1 - u$. Put this column into $B_2$ and 0 into the other columns. Then $A_3$ has $v$ nonzero bytes in one column. Going back through $\pi$, the $u$ bytes lie in $u$ different columns, and we choose possible differences before the S-boxes. So $A_2$ has $u$ columns with one nonzero byte each. Their preimages under $A$ have weight at least $(r + 1) - 1 = r$, so exactly $r$. Hence $\lvert A_1 \rvert = \lvert B_1 \rvert = ur$, again with possible differences before the S-boxes. Forward, we choose possible differences after the S-boxes of round 3. The $v$ bytes go to $v$ different columns of $B_3$, and each of these has an image of weight $r$. So $\lvert A_4 \rvert = vr$. The sum is
$$ ur + u + v + vr = (u + v)(r + 1) = (r + 1)^2 . $$
   Each step has a positive probability, and so does the trail. ShiftRows has the property of $\pi$, and $M$ has the branch number 5. So 25 is reached for AES.

4. Start with a difference in one column only. Without $\pi$ it stays in this column in all rounds. So each round has at most $r$ active S-boxes, and four rounds have at most $4r$. For $r = 4$ this is 16 in place of 25. The cipher is then worse than this number says, because it is $C$ separate ciphers with blocks of one column. For AES such a block has 32 bits.
:::

::: solution exr:symc-compute
`MeetMiddle(0x00000002, 0x8ab0000b)` returns two candidates, $(\texttt{002e}, \texttt{afd9})$ and $(\texttt{7a31}, \texttt{c4e8})$. We compute `Toy(k2, Toy(k1, 3))` for both. Only the second gives $\texttt{45e7076f}$. So $k_1 = \texttt{7a31}$ and $k_2 = \texttt{c4e8}$. The two lists take $2 \cdot 2^{16} = 131072$ cipher calls, and the test takes 4 more. A search through all pairs of keys would go through up to $2^{32}$ pairs.
:::

::: solution exr:symc-lean
```lean
example {n : ℕ} (m pad : Fin n → Bool) :
    (fun i => xor (xor (m i) (pad i)) (pad i)) = m := by
  funext i
  rw [Bool.xor_assoc, Bool.xor_self, Bool.xor_false]
```
Two functions are equal if they agree at each place $i$. There the claim is $(a \oplus p) \oplus p = a \oplus (p \oplus p) = a \oplus 0 = a$. The pad may be any word, so the same proof covers the one-time pad, a stream cipher and counter mode.
:::
