---
title: Solutions
---

## Check yourself

::: answer chk:dlgc-opening
Alice sends $A = 4^5 \bmod 2039 = 1024$ and Bob sends $B = 4^7 \bmod 2039 = 72$. Both get the key $4^{35} \bmod 2039 = 426$. Now Alice receives $E = g^e$ in place of $B$, so she holds $E^a = g^{ea}$. Bob receives $A$ unchanged and holds $A^b = g^{ab} = 426$. The adversary knows $e$ and sees $A$, so it computes Alice's key $A^e = g^{ae}$. For $e = 789$ this is $E = 1332$ and Alice's key $1332^5 \bmod 2039 = 617$. Bob's key is the key of an honest exchange between $A$ and $B$. The adversary learns it only if it solves the computational problem for $(A, B)$. So the adversary can read and forge messages under Alice's key. But the two parties hold different keys, so Bob cannot read what Alice sends, and the attack shows. To stay hidden, the adversary must also replace $A$, as in @prop:dlgc-man-in-the-middle.
:::

::: answer chk:dlgc-assumptions
Yes. By @ex:dlgc-exchange, $572 = 4^{123}$, $1777 = 4^{456}$ and $348 = 4^{123 \cdot 456}$. All elements of the running group are squares, so all their Legendre symbols are $+1$. The symbol of $Z$ is never $-1$, and the symbols of $X$ and $Y$ are never both $-1$. So the condition of the distinguisher holds, and it returns 1 on this triple and on every other triple of the group. Its advantage there is 0.
:::

::: answer chk:dlgc-self-reduction
With $u = v = 0$ and $w = 2$ we get $X' = X^2 = g^{2a}$, $Y' = Y = g^b$ and $Z' = Z^2 = g^{2ab}$. So $x' = 246$, $y' = 456$ and $z' = 2 \cdot 123 \cdot 456 \bmod 1019 = 112176 \bmod 1019 = 86$. The elements are $X' = 944$, $Y' = 1777$ and $Z' = 803$. Since $x' y' = 246 \cdot 456 \equiv 86 \pmod{1019}$, the defect is $2 \cdot 0 = 0$ and the image is a Diffie-Hellman triple, as @eq:dlgc-defect says.
:::

::: answer chk:dlgc-elgamal
Since $c_1 = 4 = g^1$, the exponent is $r = 1$. Then $h^r = 572$, and $m = 1144 \cdot 572^{-1} \bmod 2039 = 2$, since $2 \cdot 572 = 1144$. With $r = 1$ everyone can decrypt, because $h^r = h$ is public. If the sender uses one $r$ for two messages $m$ and $m'$, then $c_2' c_2^{-1} = m' m^{-1}$. So a listener who knows one message learns the other, and two equal messages give equal ciphertexts. By @prop:rsac-deterministic that breaks the game with chosen plaintexts.
:::

::: answer chk:dlgc-cramer-shoup
The test compares $v$ with $u_1^{x_1} u_2^{x_2}$. With $4 u_2 = 1544$ the right value becomes $1016 \cdot 4^{22} \bmod 2039 = 485$, and $v = 1016$ does not match. The part $e$ does not enter the test, so the ciphertext with $4 e$ passes with the same $v$. In the proof, honesty is a property of the pair $(u_1, u_2)$. The pair $(1777, 1544)$ has $\log u_2 = 5 \cdot 456 + 1 \ne 5 \log u_1$, so the first ciphertext is dishonest. The second one keeps the honest pair $(1777, 386)$, so it is honest.
:::

::: answer chk:dlgc-generic
The bound is $(22^2/2 + 1)/1019 = 243/1019 \approx 0.2385$. For $q = 1048889$ we get $\sqrt{\pi q/2} \approx 1283.6$.
:::

::: answer chk:dlgc-index-calculus
Since $360 = 2^3 \cdot 3^2 \cdot 5$, its logarithm is $3 L_2 + 2 L_3 + L_5 = 4032 + 2556 + 664 = 7252 \equiv 1138 \pmod{2038}$. The logarithms live modulo $2038 = 2 \cdot 1019$. By the Chinese remainder theorem, a value modulo 2038 is fixed exactly when it is fixed modulo 2 and modulo 1019. If the relations have rank 4 modulo 1019 but less modulo 2, some parities stay free, and each free parity leaves two candidates modulo 2038. In @ex:dlgc-index-calculus the pivots 5, 3 and 1 are odd, so the rank is 4 modulo 2 too.
:::

::: answer chk:dlgc-quantum
Here $q = 11$ and $x = 3$. Since $14 \equiv 1 \cdot 3 \pmod{11}$, the pair $(14, 1)$ lies in $L$, so it is a period, and part 3 gives $x = 14 \cdot 1^{-1} \bmod 11 = 3$. For $c = 4$ the dual pair has $d \equiv -4 \cdot 3 = -12 \equiv 10 \pmod{11}$. Part 4 gives $x \equiv -10 \cdot 4^{-1} = -10 \cdot 3 = -30 \equiv 3 \pmod{11}$, since $4 \cdot 3 = 12 \equiv 1$.
:::

## Exercises

::: solution exr:dlgc-exchange
In binary $456 = 2^8 + 2^7 + 2^6 + 2^3$. The squares $572^{2^i} \bmod 2039$ for $i = 0, \ldots, 8$ are
$$ 572, \ 944, \ 93, \ 493, \ 408, \ 1305, \ 460, \ 1583, \ 1997 . $$
The product of the entries $i = 3, 6, 7, 8$ builds up as $493$, $493 \cdot 460 \bmod 2039 = 451$, then $283$, then $348$. This takes 8 squarings and 3 multiplications, 11 in all.

In binary $123 = 2^6 + 2^5 + 2^4 + 2^3 + 2^1 + 2^0$. The squares $1777^{2^i} \bmod 2039$ for $i = 0, \ldots, 6$ are
$$ 1777, \ 1357, \ 232, \ 810, \ 1581, \ 1786, \ 800 . $$
The product of the entries $i = 0, 1, 3, 4, 5, 6$ builds up as $1777$, $1291$, $1742$, $1452$, $1703$, $348$. This takes 6 squarings and 5 multiplications, again 11. Both powers give 348.
:::

::: solution exr:dlgc-decrypt
The power is $s = 1777^{123} \bmod 2039 = 348$, by the second computation of @exr:dlgc-exchange. Its inverse is $1623$, since $348 \cdot 1623 = 564804 = 277 \cdot 2039 + 1$. The extended Euclidean algorithm finds it. The message is $930 \cdot 1623 \bmod 2039 = 530$.
:::

::: solution exr:dlgc-parity
By @eq:dlgc-legendre-parity the index of $y$ is even exactly when $y^{1019} \equiv 1 \pmod{2039}$, and odd when $y^{1019} \equiv -1$. Repeated squaring gives $2^{1019} \equiv 1$, $5^{1019} \equiv 1$ and $11^{1019} \equiv 2038 = -1$. So the indices of 2 and 5 are even and the index of 11 is odd. This agrees with $L_2 = 1344$ and $L_5 = 664$, which are even. The program finds the index 861 for 11.
:::

::: solution exr:dlgc-order
Let $n$ be the number of bits of $q$. Repeated squaring computes $y^e$ for $0 \le e < q$ with at most $n - 1$ squarings and $n - 1$ further multiplications, so with $O(n)$ group operations.

1. The new adversary gets $(\mathbb{G}, q, g, X, Y)$ with $X = g^a$ and $Y = g^b$. It runs $\mathcal{A}$ on $(\mathbb{G}, q, g, X)$, gets $a'$, and returns $Y^{a'}$. Since $a$ is uniform, $X$ is uniform in $\mathbb{G}$, so $\mathcal{A}$ sees exactly the input law of its own game and returns $a' \equiv a$ with probability $\varepsilon = \mathrm{Adv}_{\mathrm{DL}}(\mathcal{A})$. Then $Y^{a'} = g^{ab}$. So the advantage is at least $\varepsilon$. It is larger only by the cases where $a' \not\equiv a$ but $b = 0$, and these do not hurt. The extra time is one power, that is $O(n)$ group operations.
2. The distinguisher $\mathcal{D}$ gets $(X, Y, Z)$. It runs $\mathcal{A}$ on $(\mathbb{G}, q, g, X, Y)$, gets $Z'$, and returns 1 if $Z' = Z$. In the real world $(X, Y)$ has the law of the computational game and $Z = g^{ab}$, so $\mathcal{D}$ returns 1 exactly when $\mathcal{A}$ is right, with probability exactly $\varepsilon$. In the random world $Z = g^c$, and $c$ is uniform and independent of $a$, $b$ and the coins of $\mathcal{A}$. So $Z$ is uniform and independent of $Z'$, and $\Pr[Z = Z'] = 1/q$ exactly. The advantage is $\lvert \varepsilon - 1/q \rvert \ge \varepsilon - 1/q$, and the extra cost is one test of equality.
:::

::: solution exr:dlgc-randomize
Write $X = g^x$, $Y = g^y$, $Z = g^z$ and $d = z - xy$. By the computation before @eq:dlgc-defect, the images have the exponents $x' = wx + u$, $y' = y + v$ and $z' = x' y' + wd$.

Let $d = 0$. Then every image is a Diffie-Hellman triple. Fix a target $(x_0, y_0, x_0 y_0)$. The equations $wx + u = x_0$ and $y + v = y_0$ have exactly one solution $(u, v) = (x_0 - wx, y_0 - y)$ for each $w$. So exactly $q$ of the $q^3$ choices of $(u, v, w)$ give the target, and each of the $q^2$ Diffie-Hellman triples has probability $q/q^3 = 1/q^2$. The image is a uniform Diffie-Hellman triple.

Let $d \ne 0$. Given $(x', y', z')$, the equations force $w = (z' - x'y') d^{-1}$, then $v = y' - y$ and $u = x' - wx$. Conversely these values give $(x', y', z')$. So the map $(u, v, w) \mapsto (x', y', z')$ is a bijection of $(\mathbb{Z}/q\mathbb{Z})^3$, and a uniform $(u, v, w)$ gives a uniform image. Since $a \mapsto g^a$ is a bijection, $(X', Y', Z')$ is uniform in $\mathbb{G}^3$.

The proof uses that $q$ is prime in one place: $d^{-1}$ exists for every $d \ne 0$. The map needs the seven powers $X^w$, $g^u$, $g^v$, $Z^w$, $Y^u$, $X^{wv}$, $g^{uv}$ and a few products, so $O(\log q)$ group operations.
:::

::: solution exr:dlgc-double
The element $2$ lies in the running group, since $2^{1019} \equiv 1 \pmod{2039}$. Multiply the second part by 2: $(1777, 2 \cdot 930 \bmod 2039) = (1777, 1860)$. If $(c_1, c_2) = (g^r, m h^r)$, then $(c_1, 2 c_2) = (g^r, (2m) h^r)$ encrypts $2m$. With $x = 123$ the receiver gets $1860 \cdot 1623 \bmod 2039 = 1060 = 2 \cdot 530$.

For the second part, draw a fresh $s \leftarrow \mathbb{Z}/q\mathbb{Z}$ and return $(c_1 g^s, c_2 h^s) = (g^{r+s}, m h^{r+s})$. Since $s$ is uniform and independent of $r$, the exponent $r + s$ is uniform and independent of $r$. So the new pair has exactly the law of $\mathrm{Enc}(pk, m)$, and it needs only $pk$.
:::

::: solution exr:dlgc-elgamal-bit
Write $h = g^x$ and $c_1 = g^r$. By @eq:dlgc-legendre-parity, $\bigl(\frac{h}{p}\bigr) = (-1)^x$, $\bigl(\frac{c_1}{p}\bigr) = (-1)^r$ and $\bigl(\frac{h^r}{p}\bigr) = (-1)^{xr}$. So the symbol of $h^r$ is $-1$ exactly when the symbols of $h$ and $c_1$ are both $-1$, and it can be computed from $pk$ and $c_1$. The symbol is multiplicative, so
$$ \Bigl( \frac{m}{p} \Bigr) = \Bigl( \frac{c_2}{p} \Bigr) \Bigl( \frac{h^r}{p} \Bigr) . $$
By Euler's criterion each symbol is one power with exponent $(p-1)/2$, so three powers suffice, with $O(\log p)$ multiplications.

The adversary sends $m_0 = 1$, whose symbol is $+1$, and $m_1 = g$, whose symbol is $-1$ because $g$ is a primitive root. It computes the symbol of the message in the challenge and returns $b' = 0$ for $+1$ and $b' = 1$ for $-1$. It is always right, so its advantage is $\lvert 1 - \frac12 \rvert = \frac12$.
:::

::: solution exr:dlgc-pohlig-hellman
Let $h = 1000$. For the part modulo 32, write $x \equiv x_0 + 2 x_1 + 4 x_2 + 8 x_3 + 16 x_4$. The element $\gamma = 5^{1008} \bmod 2017 = 2016 = -1$ has order 2. At step $i$, raise $h \cdot 5^{-(\text{digits found})}$ to the power $2016/2^{i+1}$. The result is $1$ for the digit 0 and $-1$ for the digit 1:

- $1000^{1008} \equiv -1$, so $x_0 = 1$;
- $(1000 \cdot 5^{-1})^{504} \equiv 1$, so $x_1 = 0$;
- $(1000 \cdot 5^{-1})^{252} \equiv -1$, so $x_2 = 1$;
- $(1000 \cdot 5^{-5})^{126} \equiv -1$, so $x_3 = 1$;
- $(1000 \cdot 5^{-13})^{63} \equiv -1$, so $x_4 = 1$.

So $x \equiv 1 + 4 + 8 + 16 = 29 \pmod{32}$.

For the part modulo 9, the element $\gamma = 5^{672} \bmod 2017 = 294$ has order 3. First $1000^{672} \equiv 1$, so the first digit is 0. Then $1000^{224} \equiv 294 = \gamma^1$, so the second digit is 1, and $x \equiv 3 \pmod 9$.

For the part modulo 7, the element $\gamma = 5^{288} \bmod 2017 = 1879$ has order 7, and $1000^{288} \equiv 891 = \gamma^2$. So $x \equiv 2 \pmod 7$.

Join them. Among $29, 61, 93, \ldots$, which are $29$ modulo 32, the first that is $3$ modulo 9 is $93$. So $x \equiv 93 \pmod{288}$. Since $93 \equiv 2 \pmod 7$, we get $x \equiv 93 \pmod{2016}$, and indeed $5^{93} \equiv 1000 \pmod{2017}$.

The largest prime factor of $2016$ is 7, so the whole logarithm costs a few dozen operations. If all prime factors of the order are small, the cost stays small even when the order is large. By @prop:eccr-pohlig-hellman the logarithm in any cyclic group is only as hard as in its subgroup of largest prime order. The exchange needs a group whose order has a large prime factor.
:::

::: solution exr:dlgc-index-target
The program gives $1777 \cdot 7^{36} \equiv 972 = 2^2 \cdot 3^5 \pmod{2039}$. So
$$ \log 1777 \equiv 2 L_2 + 5 L_3 - 36 = 2688 + 6390 - 36 = 9042 \equiv 890 \pmod{2038} . $$
As in @ex:dlgc-index-calculus, $\log 4 = 650$, and $4^y = 1777$ gives $650 y \equiv 890 \pmod{2038}$. Divide by 2: $325 y \equiv 445 \pmod{1019}$. Since $325 \cdot 301 = 97825 = 96 \cdot 1019 + 1$, we get $y \equiv 445 \cdot 301 \equiv 456 \pmod{1019}$. This is the secret exponent $b$ of @ex:dlgc-exchange.
:::

::: solution exr:dlgc-safe-prime
1. The group $(\mathbb{Z}/p\mathbb{Z})^\times$ is cyclic of order $2q$. A cyclic group has exactly one subgroup of each order that divides its order. The map $y \mapsto y^2$ is a homomorphism with kernel $\{1, -1\}$, so its image $\mathbb{G}$ has $2q/2 = q$ elements. So $\mathbb{G}$ is the only subgroup of order $q$. If $y = z^2$, then $y^q = z^{p-1} = 1$ by Fermat's theorem. The polynomial $Y^q - 1$ has at most $q$ roots modulo the prime $p$, and the $q$ squares are roots. So its roots are exactly the squares.
2. Since $q$ is odd, $(-1)^q = -1 \ne 1$ modulo $p > 2$, so $-1 \notin \mathbb{G}$ by part 1. For $m \in \{1, \ldots, q\}$ we have $(m^q)^2 = m^{p-1} = 1$, so $m^q = \pm 1$, and $(p - m)^q \equiv (-1)^q m^q = -m^q$. So exactly one of $m^q$ and $(p - m)^q$ is 1, and exactly one of $m$ and $p - m$ lies in $\mathbb{G}$. Encode $m$ as $m$ if $m^q \equiv 1$, and as $p - m$ if not. Since $m \le q$ and $p - m \ge q + 1$, decode $y$ as $y$ if $y \le q$, and as $p - y$ if $y > q$.
3. Here $q = 1019$. Since $3^{1019} \equiv 1 \pmod{2039}$, the integer 3 is encoded as 3. Since $7^{1019} \equiv -1$, the integer 7 is encoded as $2039 - 7 = 2032$, and $2032^{1019} \equiv 1$.
:::

::: solution exr:dlgc-squares
Let $S$ be the algorithm for squares, and write $X = g^a$ and $Y = g^b$.

1. Since $(a + b)^2 - a^2 - b^2 = 2ab$, three calls give $W = S(XY)\, S(X)^{-1} S(Y)^{-1} = g^{2ab}$. Since $q$ is odd, $2$ has the inverse $(q + 1)/2$ modulo $q$, and $W^{(q+1)/2} = g^{ab}$.
2. For an element $T = g^t$, draw a fresh uniform $u$ and set $S'(T) = S(T g^u)\, T^{-2u}\, g^{-u^2}$. The input $T g^u$ is uniform whatever $T$ is, so $S$ succeeds on it with probability $\varepsilon$. Then $S(T g^u) = g^{(t + u)^2} = g^{t^2} T^{2u} g^{u^2}$, and $S'(T) = g^{t^2}$. Use $S'$ in place of $S$ in part 1. Each of the three calls fails with probability $1 - \varepsilon$, so by the union bound all three succeed with probability at least $1 - 3(1 - \varepsilon) = 3\varepsilon - 2$. This holds for every input $(X, Y)$.
3. Let $\mathcal{C}$ solve the computational problem with advantage $\varepsilon$. Given $X = g^a$, draw independent uniform $u$ and $v$, and run $\mathcal{C}$ on $(X g^u, X g^v) = (g^{a+u}, g^{a+v})$. The exponents $a + u$ and $a + v$ are independent and uniform, so $\mathcal{C}$ sees its own input law. With probability $\varepsilon$ it returns $V = g^{(a+u)(a+v)} = g^{a^2} X^{u+v} g^{uv}$. Return $V X^{-(u+v)} g^{-uv} = g^{a^2}$. This succeeds with probability $\varepsilon$ for every $X$.
:::

::: solution exr:dlgc-hashed-elgamal
Draw the exponent $r$ of the challenge at the start; the adversary sees nothing about $r$ before the challenge, so the game does not change. Let $Z^* = g^{xr}$, and treat $H$ as a table filled with fresh uniform strings when a new point is asked.

Game $G_0$ is the real game. The key is $pk = g^x$. On $m_0, m_1$ the challenger draws $b$ and sends $(g^r, H(Z^*) \oplus m_b)$. The oracle $H$ answers all queries before and after the challenge from its table.

Game $G_1$ is the same, except that the challenge is $(g^r, k \oplus m_b)$ for a fresh uniform $k \in \{0,1\}^\ell$, and a query at $Z^*$ gets its own fresh value from the table, independent of $k$.

Let $E$ be the event that $\mathcal{A}$ asks $H$ at $Z^*$, at any time. Run both games with the same $x$, $r$, $b$, coins of $\mathcal{A}$ and table values, and let $k$ be the value of $H(Z^*)$ in $G_0$. Until $E$ happens the two games show $\mathcal{A}$ the same strings, so they agree until $E$, and $E$ has the same probability in both. By @lem:secd-difference,
$$ \Bigl\lvert \Pr[b' = b \text{ in } G_0] - \Pr[b' = b \text{ in } G_1] \Bigr\rvert \le \Pr[E \text{ in } G_1] . $$
In $G_1$ the string $k \oplus m_b$ is uniform and independent of $b$ and of everything else that $\mathcal{A}$ sees. So $\Pr[b' = b \text{ in } G_1] = \frac12$, and $\mathrm{Adv}(\mathcal{A}) \le \Pr[E \text{ in } G_1]$.

The adversary $\mathcal{B}$ gets $(X, Y) = (g^x, g^r)$ with $x, r$ uniform. It sends $pk = X$ to $\mathcal{A}$. It keeps its own table for $H$ and answers every query, before and after the challenge, by the table, with fresh uniform strings for new points. On $m_0, m_1$ it draws $b$ and a uniform $k$, and sends $(Y, k \oplus m_b)$. These are exactly the laws of $G_1$: the key and $c_1$ are uniform, the table is an independent random function, and $k$ is independent of the table. At the end $\mathcal{B}$ returns one of the at most $Q$ points that $\mathcal{A}$ asked, chosen uniformly. If $E$ happens, then $Z^* = g^{xr}$ is among them, and $\mathcal{B}$ picks it with probability at least $1/Q$. So $\mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B}) \ge \Pr[E \text{ in } G_1]/Q$, and $\mathrm{Adv}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B})$. The extra work of $\mathcal{B}$ is the table and one random choice.
:::

::: solution exr:dlgc-generic-cdh
Follow the proof of @thm:dlgc-generic-bound. In game $\mathsf{G}_0$ the oracle keeps pairs $(F_k, s_k)$, where $F_k = a_k + b_k X + c_k Y$, and it starts with the three pairs for $1$, $X$ and $Y$. It answers a call with $F = F_i \pm F_j$ by the old string $s_k$ if $F(x, y) = F_k(x, y)$ for some $k$, and by a fresh unused string if not. In game $\mathsf{G}_1$ the test is $F = F_k$ as polynomials, and $x$ and $y$ are drawn at the end. Let $E$ be the event that two different polynomials on the final list of $\mathsf{G}_1$ agree at $(x, y)$. The games agree until $E$. The list has at most $m + 3$ entries, so at most $(m + 3)(m + 2)/2$ pairs. The difference of two different entries is a nonzero polynomial of total degree at most 1, which vanishes at the uniform point $(x, y)$ with probability at most $1/q$. So $\Pr[E] \le (m + 3)(m + 2)/(2q)$.

Now let $s$ be the string that the algorithm returns, and suppose that $E$ does not happen, so the two games have the same list and the same $s$. There are two cases.

- The string $s$ is some $s_k$ on the list. In $\mathsf{G}_0$ it stands for $F_k(x, y)$, and since $\sigma$ is injective, $s = \sigma(xy)$ holds exactly when $F_k(x, y) = xy$. The polynomial $F_k - XY$ is nonzero of total degree 2. In $\mathsf{G}_1$ the list and $s$ do not depend on $(x, y)$, so this happens with probability at most $2/q$.
- The string $s$ is not on the list. If $xy = F_k(x, y)$ for some $k$, then $\sigma(xy) = s_k \ne s$. If not, then $\sigma(xy)$ is a string not yet used, and it is uniform among at least $q - (m + 3)$ such strings. So $s = \sigma(xy)$ with probability at most $1/(q - m - 3)$.

Together the probability of a win is at most
$$ \frac{(m + 3)(m + 2)}{2q} + \frac{2}{q} + \frac{1}{q - m - 3} . $$
So, as for the logarithm, about $\sqrt{q}$ operations are needed for a fair chance.
:::

::: solution exr:dlgc-light-fails
The adversary sends two different messages $m_0, m_1$ and gets the challenge $(u_1, u_2, e, v)$. It asks for the decryption of $(u_1, u_2, e g_1, v)$. This differs from the challenge since $g_1 \ne 1$, so the query is allowed. All four parts lie in $\mathbb{G}$, and the test $v = u_1^{x_1} u_2^{x_2}$ does not look at $e$, so it passes as for the challenge. The answer is $e g_1 (u_1^{z_1} u_2^{z_2})^{-1} = g_1 m_b$. The adversary divides by $g_1$, compares with $m_0$ and $m_1$, and is always right. Its advantage is $\frac12$.

In the full scheme the same query has $\alpha' = H^s(u_1, u_2, e g_1)$. If $\alpha' \ne \alpha = H^s(u_1, u_2, e)$, the honest pair of the challenge gives the test value
$$ u_1^{x_1 + y_1 \alpha'} u_2^{x_2 + y_2 \alpha'} = c^r d^{r \alpha'} = v \, d^{r(\alpha' - \alpha)} , $$
which differs from $v$ unless $d^r = 1$, that is, unless $r = 0$ or $d = 1$. So the receiver refuses the query, except with probability at most $2/q$. If $\alpha' = \alpha$, the two triples are different inputs with the same hash, so the adversary has found a collision of $H^s$.
:::

::: solution exr:dlgc-cramer-shoup-full
Step 1. The distinguisher $\mathcal{B}_1$ gets $(X, Y, Z) = (g^w, g^r, Z)$. It sets $g_1 = g$ and $g_2 = X$, draws $x_1, x_2, y_1, y_2, z_1, z_2$ and a hash key $s$, and publishes $c$, $d$, $h$ and $s$. It knows the whole secret key, so it answers every query, before and after the challenge, by the rule of decryption. On $m_0, m_1$ it draws $b$ and sends
$$ (u_1^*, u_2^*, e^*, v^*) = \bigl( Y, \; Z, \; Y^{z_1} Z^{z_2} m_b, \; Y^{x_1 + y_1 \alpha^*} Z^{x_2 + y_2 \alpha^*} \bigr), \qquad \alpha^* = H^s(Y, Z, e^*) . $$
It returns 1 if $b' = b$. In the first world the challenge is an honest encryption of $m_b$, so as in the proof of @thm:dlgc-cramer-shoup, $\mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}_1) + \lvert P_1 - \frac12 \rvert$, where $P_1$ is the probability of $b' = b$ in the second world.

Step 2. In the second world $Z = g_1^{c'}$ with $c'$ uniform. Let $E$ be the event $c' = wr$, with $\Pr[E] = 1/q$. Call a query honest if $\log u_2 = w \log u_1$. Game 1 is the second world. Game 2 is the same, except that every dishonest query gets $\bot$. Let $F$ be the event that some dishonest query passes the test. The games agree until $F$.

Fix $w$, $r$ and $c'$ with $c' \ne wr$; they are independent of the six key exponents, of $s$ and of the coins of $\mathcal{A}$. In Game 2, honest answers depend on the key only through $c$, $d$ and $h$, and the challenge adds $e^*$ and $v^*$. So the view of $\mathcal{A}$ depends on $(x_1, x_2, y_1, y_2)$ only through the linear forms
$$ f_1 = x_1 + w x_2, \quad f_2 = y_1 + w y_2, \quad f_3 = r x_1 + c' x_2 + \alpha^* (r y_1 + c' y_2) , $$
where $f_3 = \log v^*$ enters only after the challenge. Given the view, the four exponents are uniform on the solutions of these equations. A dishonest query with $\log u_1 = t$, $\log u_2 = t_2 \ne wt$ and hash $\alpha$ passes exactly when $f_4 = t x_1 + t_2 x_2 + \alpha (t y_1 + t_2 y_2)$ equals $\log v$. There are four cases.

- A query before the challenge. The forms $f_1, f_2, f_4$ are independent, since the minor in $x_1, x_2, y_1$ is $w t - t_2 \ne 0$. So the query passes with probability $1/q$.
- A query after the challenge with $(u_1, u_2, e) = (u_1^*, u_2^*, e^*)$. Then $v \ne v^*$, while the test value is $v^*$, so it never passes.
- A query after the challenge with another triple and $\alpha = \alpha^*$. Call this event $C$.
- A query after the challenge with $\alpha \ne \alpha^*$. The matrix of $f_1, f_2, f_3, f_4$ has the determinant $-(c' - wr)(t_2 - wt)(\alpha - \alpha^*) \ne 0$, so the query passes with probability $1/q$.

The union bound gives $\Pr[F \wedge \text{not } E] \le \Pr[C \text{ in Game 2}] + Q/q$. The collision finder $\mathcal{B}_2$ gets $s$, draws everything else itself, including $w$, and runs Game 2; it can tell honest queries by the test $u_2 = u_1^w$. When $C$ happens it returns the two triples with the same hash. So $\Pr[C \text{ in Game 2}] \le \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2)$.

Step 3. In Game 2, given $c' \ne wr$, the view depends on $(z_1, z_2)$ only through $\eta = z_1 + w z_2$ and $k = r z_1 + c' z_2$, and $e^* = g_1^k m_b$. As in the light proof, $k$ is uniform and independent of $\eta$, of the other exponents and of $b$. So $e^*$ is uniform and independent of $b$. The value $v^*$ is a function of $e^*$, $s$, $w$, $r$, $c'$ and $x_1, x_2, y_1, y_2$. So the law of the whole view does not depend on $b$, and $\Pr[b' = b \wedge \text{not } E \text{ in Game 2}] = \frac12 \Pr[\text{not } E]$.

Put the steps together. Split $\Pr[b' = b \text{ in Game 1}]$ by $E$. The part with $E$ differs from $\frac12 \Pr[E]$ by at most $\frac12 \Pr[E] = 1/(2q)$. The part without $E$ differs from the same part in Game 2 by at most $\Pr[F \wedge \text{not } E]$. So
$$ \Bigl\lvert P_1 - \tfrac12 \Bigr\rvert \le \frac{1}{2q} + \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2) + \frac{Q}{q} \le \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2) + \frac{Q + 1}{q} , $$
and Step 1 gives the bound. Both $\mathcal{B}_1$ and $\mathcal{B}_2$ run in the time of $\mathcal{A}$ plus $O(Q)$ powers.
:::

::: solution exr:dlgc-relations
Write $\ell = \ln p$ and $\ell_2 = \ln \ln p$, so $B = e^{(c + o(1)) \sqrt{\ell \ell_2}}$. Then
$$ u = \frac{\ln p}{\ln B} = \frac{1 + o(1)}{c} \sqrt{\ell / \ell_2} , $$
which tends to infinity and is below $\ell^{1/2}$ for large $p$. Since $\ln u = \frac12 \ell_2 (1 + o(1))$, we get $u \ln u = \frac{1 + o(1)}{2c} \sqrt{\ell \ell_2}$. So a power $r^k \bmod p$ is smooth with probability $u^{-u(1 + o(1))} = L_p[1/2, 1/(2c)]^{-1}$.

Relations. We need about $\pi(B) \le B = L_p[1/2, c]$ relations, and each needs $L_p[1/2, 1/(2c)]$ trials on average. A trial is one multiplication modulo $p$ and one test of smoothness, so it costs $L_p[1/2, o(1)]$. The product is $L_p[1/2, c + 1/(2c)]$.

Linear algebra. The system has $n \approx \pi(B) \le L_p[1/2, c]$ unknowns. Each relation has at most $\log_2 p$ nonzero entries, so the system is sparse, and it costs $n^{2 + o(1)} = L_p[1/2, 2c]$ operations modulo $p - 1$.

Total. The cost is $L_p[1/2, \max(c + 1/(2c), 2c)]$. The function $c + 1/(2c)$ has its least value $\sqrt{2}$ at $c = 1/\sqrt{2}$, and there $2c = \sqrt{2}$ as well. For $c < 1/\sqrt{2}$ the first term is above $\sqrt{2}$, and for $c > 1/\sqrt{2}$ the second is. So $c = 1/\sqrt{2}$ is the best choice, with the total $L_p[1/2, \sqrt{2}]$. The last step, which finds one smooth value $t r^s$, needs $L_p[1/2, 1/(2c)]$ trials and costs less.

Trial division. A test by division with the $\pi(B)$ primes up to $B$ costs $L_p[1/2, c]$ operations. Then the relations cost $L_p[1/2, 2c + 1/(2c)]$, which is always more than the linear algebra. Its least value is at $c = 1/2$, and the total becomes $L_p[1/2, 2]$. So a fast test of smoothness matters for the constant. The elliptic curve method of T4 gives such a test, by a heuristic count.
:::

::: solution exr:dlgc-compute
The program gives the following counts. The jumps for 572 are those of both kangaroos. The mean and the largest count are over the targets where the setting succeeds.

| $(k, N)$ | Jumps for 572 | Found 123 | Failures of 1019 | Mean jumps | Most jumps |
| --- | --- | --- | --- | --- | --- |
| $(5, 20)$ | 215 | yes | 0 | 122.7 | 221 |
| $(6, 32)$ | 166 | no | 802 | 56.5 | 80 |
| $(7, 48)$ | 102 | yes | 0 | 89.3 | 123 |
| $(8, 64)$ | 77 | yes | 2 | 113.8 | 164 |

The means are $3.84\sqrt{q}$, $2.80\sqrt{q}$ and $3.57\sqrt{q}$ for the three good settings. The setting $(6, 32)$ fails on 802 of the 1019 targets.

The jump from a place depends only on the place. So the wild path from a target is a fixed sequence, and two wild paths that meet once go on together. The paths of the 1019 targets therefore merge into a few long paths, like streets into a highway. A target fails when its path runs past the trap without landing on a tame place, and every target whose path joins a bad highway fails with it. For $(6, 32)$ the tame kangaroo goes only the distance 266, with a mean jump of $8.3$. The program shows that all 802 failing paths pass through the element 1034, then 1550 and 1556. From there the common path jumps over all places of the tame path. So one unlucky path decides 802 targets at once, and the failures are not independent trials. A failure count over the targets does not measure the chance of success for one target. A new choice of jump sizes, as in step 9 of @alg:dlgc-kangaroo, gives a new set of paths.
:::

::: solution exr:dlgc-lean
```lean
example {G : Type*} [Group G] (g : G) (a b : ℕ) (h : orderOf g = 1019) :
    g ^ a = g ^ b ↔ a % 1019 = b % 1019 := by
  rw [pow_eq_pow_iff_modEq, h]
  exact Iff.rfl
```
The first rewrite turns the equation of powers into `a ≡ b [MOD orderOf g]`, and the second puts in the order 1019. The relation `Nat.ModEq n a b` is defined as `a % n = b % n`, so the two sides are the same statement and `Iff.rfl` closes the goal.
:::
