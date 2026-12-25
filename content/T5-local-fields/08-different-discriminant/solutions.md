---
title: Solutions
---

## Check yourself

::: answer chk:ldif-opening
1. The discriminant $-108 = -2^2 \cdot 3^3$ has the primes $2$ and $3$. For $p = 2$ the polynomial $x^3 - 2$ is Eisenstein and gives the exponent $2$. For $p = 3$ we use $(x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6$. It is Eisenstein with the same discriminant, so the exponent is $3$. The field has the discriminant $-108$.
2. The first power of $3$ divides the discriminant of the field, and $3^3$ divides $-27m^2$ exactly.
3. The discriminant of $x^2 + 5$ is $-20$. At $5$ this polynomial is Eisenstein, with the exponent $1$. At $2$ the polynomial $(x + 1)^2 + 5 = x^2 + 2x + 6$ is Eisenstein, with the exponent $2$. So the local parts are $2^2$ and $5$.
:::

::: answer chk:ldif-different
1. Let $\omega = \frac{1 + \sqrt5}2$. Then $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\omega) = 1$ and $\operatorname{Tr}(\omega^2) = \operatorname{Tr}(\omega + 1) = 3$. The determinant is $2 \cdot 3 - 1 = 5$, a unit. So $\mathfrak{d}_{L/K} = \mathbb{Z}_2$, and $\mathfrak{D}_{L/K} = \mathcal{O}_L$.
2. Let $L = \mathbb{Q}_2(\sqrt5)$, which is unramified. The uniformizer $\sqrt3 - 1$ of $M$ has the polynomial $x^2 + 2x - 2$ over $L$, so $1, \sqrt3$ is a basis of $\mathcal{O}_M$ over $\mathcal{O}_L$. As in @ex:ldif-two-fields we get $d(M/L) = 2$. So $d(M/\mathbb{Q}_2) = 2 + 1 \cdot 0 = 2$.
3. No. By rule 3 with $m = 0$ the trace of $\mathcal{O}_L$ is $\pi^r\mathcal{O}_K$ with $r = \lfloor d/e \rfloor \geq 1$.
:::

::: answer chk:ldif-derivative
1. $x^3 - 5$ is Eisenstein, and the derivative $3\Pi^2$ has the valuation $2$. So $d = 2$.
2. $\mathcal{O}_L = \mathbb{Z}_p[\zeta]$, and the conjugates of $\zeta$ are the $\zeta^a$ with $1 \leq a \leq p - 1$. For $a \neq 1$ the difference $\zeta - \zeta^a = \zeta(1 - \zeta^{a - 1})$ has the valuation $1$. There are $p - 2$ of them.
3. For $x^2 + x + 1$ with the root $\zeta_3$. The derivative is $2\zeta_3 + 1 = \sqrt{-3}$, a unit, and the extension is unramified. For $x^2 + 3$ the derivative is $2\sqrt{-3}$, with the valuation $1$.
:::

::: answer chk:ldif-hilbert
1. The sum begins with $G_0$. So $d = 1 + 1 = 2$. The group $G_{-1}$ does not count. The tower gave $2$ too.
2. $G_0 = \dots = G_t$ have the order $p$, and $G_{t + 1} = 1$. So $d = (p - 1)(t + 1)$.
3. Here $L = \mathbb{Q}_3(\zeta_9)$ and $H = \{\pm1\}$. The extension $L/M$ is tame with $e = 2$, so $d(L/M) = 1$, and $d(M/\mathbb{Q}_3) = \frac{9 - 1}2 = 4$.
:::

::: answer chk:ldif-exponent
1. The smallest terms are $4$ for $i = 1$, then $4 + 2 = 6$ for $i = 3$, and $8 + 3 = 11$ for $i = 4$. So $d$ is $4$, $6$ and $11$, respectively.
2. The terms for $i = 1, 2, 4, 5$ are $6v(a_i) + i - 1$, the term for $i = 3$ is at least $12 + 2$, and the term for $i = 6$ is $6 + 5 = 11$. So the exponents are $6$, $7$, $9$, $10$ and $11$.
3. By @thm:ldif-exponent $d$ is $2$ or $3$, since $v_L(2) = 2$. The exponent of the discriminant is $f \cdot d$. So the powers are $2^6$ and $2^9$. Both occur, for $\sqrt3$ and $\sqrt2$ adjoined to the unramified extension of degree $3$.
:::

::: answer chk:ldif-local-global
1. Over $2$ there is one place with $e = 2$, $f = 2$ and $d = 2$, by @chk:ldif-hilbert with $\sqrt{-1}$ for $\sqrt3$. It gives $2^4$. Over $5$ the number $-1$ is a square, so there are two places with the completion $\mathbb{Q}_5(\sqrt5)$, each with $f = 1$ and $d = 1$. They give $5^2$. The field has two pairs of complex embeddings, so the discriminant is $2^4 \cdot 5^2 = 400$.
2. We have $-104 = -2^3 \cdot 13$. The exponents in $d_E$ are odd too, by @thm:nrmd-index. So $13$ occurs once. The exponent of $2$ is $1$ or $3$. Then $2$ is ramified, and not with $e = 3$, because this gives the exponent $2$. So there is a place with $e = 2$. It is wild, and $d \geq 2$. So the exponent is $3$, and $d_E = -104$.
3. By Hensel's lemma $h = (x - c)q(x)$ over $\mathbb{Z}_p$, where $q(x) \equiv (x - 1)^2$, and $\operatorname{Res}(x - c, q)$ is a unit. So $v_p(\operatorname{disc}q) = 1$. Hence $q(x)$ belongs to a ramified quadratic extension. There is one place with $e = 2$ and one with $e = f = 1$.
:::

::: answer chk:ldif-pure
1. $2^6 = 64 \equiv 15 \pmod{49}$, so $s = 7$. The sign is $(-1)^3$, and $d_E = -7^7 \cdot 2^6$. For $\sqrt[5]{10}$ we have $5 \mid m$, so $s = 9$ and $d_E = 5^9 \cdot 2^4$.
2. The solutions of $m^4 \equiv 1 \pmod{25}$ are $\pm1$ and $\pm7$. So $m = 7, 18, 24$.
3. We compare $\pm p^pm^{p - 1}$ with @eq:ldif-pure. For a prime $q \neq p$ that divides $m$ the exponents agree exactly if $v_q(m) = 1$. For $p \mid m$ they are $p + (p - 1)v_p(m)$ and $2p - 1$, so again $v_p(m) = 1$ is the condition. For $p \nmid m$ we need $m^{p - 1} \not\equiv 1 \pmod{p^2}$. So $m$ must be squarefree, and this last condition must hold if $p \nmid m$.
:::

::: answer chk:ldif-finite
1. The bound is $2^{2 \cdot 2 - 1} = 8$. The fields are $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$ and $\mathbb{Q}(\sqrt{-2})$, with the discriminants $-4$, $8$ and $-8$.
2. $D = 4 \cdot 729 - 27 \cdot 36 = 1944 = 2^3 \cdot 3^5$. For $p = 2$ we have $h(x) \equiv x(x + 1)^2$, and $D = 4 \cdot 486$ with an even $D' = 486$, so $s_2 = 3$. For $p = 3$ the polynomial is already Eisenstein. The term with $i = 1$ is $3 \cdot 2 = 6$, and the one with $i = 3$ is $3 + 2 = 5$. So $s_3 = 5$ and $d_E = 1944$.
3. The prime $5$ is tame, since $e \leq 3$. So the exponent is $2$ for $e = 3$ and $1$ for $e = 2$. By @eq:geon-lower $\lvert d_E \rvert \geq (\frac\pi4)^2 \cdot \frac{81}4 > 12$, and this excludes $\pm5$. By @thm:nrmd-stickelberger $d_E$ is $0$ or $1$ modulo $4$, and $-25 \equiv 3$. The number $25$ is a square, so it would belong to a cyclic cubic field in which $5$ is totally ramified. By @cor:lrmg-structure $3$ would divide $5 - 1$. So there is no such field.
:::

## Exercises

::: solution exr:ldif-quartic-five
The polynomial $x^4 - 5$ is Eisenstein, and the derivative $4\Pi^3$ has the valuation $3$. The extension is tame, so @thm:ldif-exponent also gives $e - 1 = 3$. Hence $\mathfrak{D} = \Pi^3\mathcal{O}_L$ and $\mathfrak{d} = 5^3\mathbb{Z}_5$. In general $n\Pi^{n - 1}$ has the valuation $n - 1$, because $n$ is a unit. So $\mathfrak{d} = p^{n - 1}\mathbb{Z}_p$.
:::

::: solution exr:ldif-quadratic
*Odd $p$.* If $p \mid m$, then $x^2 - m$ is Eisenstein over $\mathbb{Z}_p$. The extension is tame with $e = 2$, and the exponent is $1$. If $p \nmid m$, then the discriminant $4m$ of the polynomial is a unit, and the exponent is $0$.

*$p = 2$.* For $m \equiv 1 \pmod 4$ the polynomial $x^2 - x - \frac{m - 1}4$ has the odd discriminant $m$, so the exponent is $0$. For $m \equiv 3 \pmod 4$ the polynomial $(x + 1)^2 - m = x^2 + 2x + 1 - m$ is Eisenstein. The terms in @eq:ldif-eisenstein are $2$ and $3$, so the exponent is $2$. For even $m$ the polynomial $x^2 - m$ is Eisenstein, only the term $3$ is there, and the exponent is $3$.

So $\lvert d_E \rvert$ is $\lvert m \rvert$ for $m \equiv 1 \pmod 4$ and $4\lvert m \rvert$ for $m \equiv 3$. For even $m$ it is $8 \cdot \frac{\lvert m \rvert}2 = 4\lvert m \rvert$. The sign is the sign of $m$, because the field has a pair of complex embeddings exactly for $m < 0$. This is the result of T2.
:::

::: solution exr:ldif-zeta-sixteen
By @thm:lunr-cyclotomic $\mathcal{O}_L = \mathbb{Z}_2[\zeta]$. The derivative $8\zeta^7$ has the valuation $v_L(8) = 3 \cdot 8 = 24$.

By @prop:lrmg-cyclotomic $\lvert G_i \rvert$ is $8$ for $i = 0, 1$, it is $4$ for $i = 2, 3$, it is $2$ for $4 \leq i \leq 7$, and $1$ after that. So $d = 2 \cdot 7 + 2 \cdot 3 + 4 \cdot 1 = 24$.
:::

::: solution exr:ldif-cbrt-twelve
Let $h(x) = x^3 - 12$. Over $\mathbb{Q}_2$ the polygon has one side of slope $-\frac23$. So $e = 3$, the extension is tame, and the exponent is $2$. Over $\mathbb{Q}_3$ the polynomial is Eisenstein, and only the term $3 + 2 = 5$ is there. No other prime divides $\operatorname{disc}h = -27 \cdot 144 = -2^4 \cdot 3^5$. So $d_E = -2^2 \cdot 3^5 = -972$. The quotient is $4$, and the index is $2$. The missing integer is $\frac12\sqrt[3]{12}^{\,2} = \sqrt[3]{18}$.
:::

::: solution exr:ldif-quadratic-eisenstein
The term with $i = 1$ is $2v_2(a)$, and the one with $i = 2$ is $v_L(2) + 1 = 3$. So $d = \min(2v_2(a), 3)$. This is $2$ for $v_2(a) = 1$ and $3$ for $v_2(a) \geq 2$, also for $a = 0$.

The four fields $\mathbb{Q}_2(\sqrt c)$ with even $c$ have the polynomials $x^2 - c$, so they belong to the second case. $\mathbb{Q}_2(\sqrt3)$ and $\mathbb{Q}_2(\sqrt7)$ have the polynomials $x^2 + 2x - 2$ and $x^2 + 2x - 6$ and belong to the first case. All Eisenstein polynomials of one field are in the same case, since $d$ depends only on the field.
:::

::: solution exr:ldif-trace
By rule 3 of @prop:ldif-rules with $m = 0$ the trace of $\mathcal{O}_L$ is $\pi^r\mathcal{O}_K$ with $r = \lfloor \frac{d(L/K)}e \rfloor$. For a tame extension $d(L/K) = e - 1$, so $r = 0$. For a wild extension $d(L/K) \geq e$, so $r \geq 1$.
:::

::: solution exr:ldif-composite
1. Let $\mathfrak{P}$ be a prime of $E$ over $p$, and let $F_1$ and $F_2$ be the completions of $E_1$ and $E_2$ at the primes under $\mathfrak{P}$. The field $F_1F_2$ is complete, contains $E$ and lies in $E_\mathfrak{P}$. So $E_\mathfrak{P} = F_1F_2$. We may suppose that $p \nmid d_2$. Then $F_2/\mathbb{Q}_p$ is unramified, and $E_\mathfrak{P}/F_1$ is unramified by part 2 of @prop:lunr-composite. So $d(E_\mathfrak{P}/F_1) = 0$ and $e(E_\mathfrak{P}/F_1) = 1$, and the rule for towers gives $d(E_\mathfrak{P}/\mathbb{Q}_p) = d(F_1/\mathbb{Q}_p)$. On the right side the exponent of $\mathfrak{P}$ is $1 \cdot d(F_1/\mathbb{Q}_p) + e(E_\mathfrak{P}/F_2) \cdot 0$. This is the same number.
2. Take norms. By @thm:ramk-different-norm the norm of $\mathfrak{D}_{E/\mathbb{Q}}$ is $\lvert d_E \rvert$. For an ideal $\mathfrak{a}$ of $\mathcal{O}_{E_1}$ the norm of $\mathfrak{a}\mathcal{O}_E$ is the power of the norm of $\mathfrak{a}$ with the exponent $[E : E_1]$. For a prime ideal this is the formula $\sum ef = [E : E_1]$.
3. $\mathbb{Q}(\zeta_3)$ has the discriminant $-3$, and $\mathbb{Q}(\zeta_5)$ has the discriminant $5^3$. The composite has the degree $8$. So $\lvert d_E \rvert = 3^4 \cdot (5^3)^2 = 3^4 \cdot 5^6 = 1265625$. There are four pairs of complex embeddings, and the sign is $+$.
:::

::: solution exr:ldif-fifth-roots
We use @thm:ldif-pure with $p = 5$. The sign is $+$. Modulo $25$ the fourth powers of $2, 3, 4, 6, 7, 8, 9$ are $16, 6, 6, 21, 1, 21, 11$. So $s = 3$ only for $m = 7$, and $s = 9$ for $m = 5$ and $m = 10$.

| $m$ | discriminant | $m$ | discriminant |
| --- | --- | --- | --- |
| $2, 4, 8$ | $5^5 \cdot 2^4 = 50000$ | $6$ | $5^5 \cdot 6^4 = 4050000$ |
| $3, 9$ | $5^5 \cdot 3^4 = 253125$ | $7$ | $5^3 \cdot 7^4 = 300125$ |
| $5$ | $5^9 = 1953125$ | $10$ | $5^9 \cdot 2^4 = 31250000$ |

Since $\sqrt[5]4 = \sqrt[5]2^{\,2}$ and $\sqrt[5]8 = \sqrt[5]2^{\,3}$, the first three fields are equal, and so are the fields for $3$ and $9$. The others are different, because their discriminants are.
:::

::: solution exr:ldif-outside-two
1. By @thm:geon-ramified-prime $\lvert d_E \rvert > 1$ for $n \geq 2$. So a prime divides $d_E$, and it is ramified.
2. By @exr:ldif-quadratic no odd prime divides $m$. So $m = -1, 2, -2$, with the discriminants $-4$, $8$ and $-8$.
3. If $e = 3$ for the prime over $2$, then the exponent of $2$ in $d_E$ is $2$. If there is a place with $e = 2$, then $f = 1$, and $d \leq 2 - 1 + 2 = 3$. The other place is $\mathbb{Q}_2$. So $\lvert d_E \rvert \leq 8$ in all cases. But for $n = 3$ we have $r_2 \leq 1$, and @eq:geon-lower gives $\lvert d_E \rvert \geq (\frac\pi4)^2(\frac{27}6)^2 > 12$.
:::

::: solution exr:ldif-upper-cyclotomic
The order of $G^v$ is $p^{n - 1}(p - 1)$ for $-1 < v \leq 0$ and $p^{n - m}$ for $m - 1 < v \leq m$ with $1 \leq m \leq n$. After that it is $1$. So the integral is
$$ 1 - \frac1{p^{n - 1}(p - 1)} + \sum_{m = 1}^n \Bigl( 1 - \frac1{p^{n - m}} \Bigr) = n + 1 - \frac1{p^{n - 1}(p - 1)} - \frac{p^n - 1}{p^{n - 1}(p - 1)} = n + 1 - \frac p{p - 1} . $$
This is $n - \frac1{p - 1}$. Multiply by $e = p^{n - 1}(p - 1)$. For $p^n = 9$ we get $3 \cdot (4 - 1) = 9$, and for $p^n = 16$ we get $8 \cdot 3 = 24$.
:::

::: solution exr:ldif-bound-reached
1. Let $\Pi$ be a root of $x^e - \pi$ and $L = K(\Pi)$. In @eq:ldif-eisenstein only the term with $i = e$ is finite, and it is $v_L(e) + e - 1$.
2. Let $n = p^c$ and $E = \mathbb{Q}(\sqrt[n]p)$. The discriminant of $x^n - p$ is $\pm n^np^{n - 1}$, a power of $p$ up to the sign. So $E$ is unramified outside $p$. The polynomial is Eisenstein, so there is one place over $p$, with $d = n - 1 + n \cdot c$ by part 1. This is $n(1 + c) - 1$, and $c = \log_pn$.
3. The largest exponent for the degree $n$ is $n(1 + v_p(n)) - 1$ by @thm:ldif-exponent. It equals the bound if and only if $v_p(n) = \lfloor \log_pn \rfloor$. Let $c$ be this number. Then $p^c \mid n$ and $n < p^{c + 1}$. So these are the numbers $n = ap^c$ with $1 \leq a < p$ and $c \geq 0$.
:::

::: solution exr:ldif-degree-p
1. For $1 \leq i < p$ the number $i$ is a unit, so the term with $i$ is $p\,v_p(a_i) + i - 1$ with $v_p(a_i) \geq 1$. The term with $i = p$ is $2p - 1$. The terms below $2p - 1$ are those with $v_p(a_i) = 1$. So $d \in \{p, p + 1, \dots, 2p - 1\}$. All of them occur: $x^p + px^i + p$ gives $p + i - 1$ for $1 \leq i \leq p - 1$, and $x^p - p$ gives $2p - 1$.
2. A Galois extension of degree $p$ is cyclic. If it is totally ramified, it has one break $t \geq 1$, and $d = (p - 1)(t + 1)$. Let $p$ be odd. For $t \geq 2$ we have $d \geq 3(p - 1) \geq 2p$, which is too large. So $t = 1$ and $d = 2p - 2$. This occurs for the field of degree $p$ in $\mathbb{Q}_p(\zeta_{p^2})$. For $p = 2$ each quadratic extension is Galois, and $d$ is $2$ or $3$.
:::

::: solution exr:ldif-s3
$E = \mathbb{Q}(\zeta_3, \sqrt[3]m)$ has the degree $6$ and three pairs of complex embeddings, so $d_E < 0$. A prime that does not divide $3m$ does not divide the discriminants of $x^3 - m$ and $x^2 + x + 1$. So it is unramified.

*$q \mid m$, $q \neq 3$.* The completion of $E$ is the composite of $\mathbb{Q}_q(\sqrt[3]m)$, which is totally ramified of degree $3$, with the unramified field $\mathbb{Q}_q(\zeta_3)$. So $e = 3$, and the place is tame with $d = 2$. All places over $q$ have the same numbers, and the sum of the $ef$ is $6$. So the sum of the $f \cdot d$ is $\frac63 \cdot 2 = 4$.

*$q = 3$.* Let $M = \mathbb{Q}_3(\sqrt[3]m)$. If $m \not\equiv \pm1 \pmod 9$, then $M$ has the degree $3$, and $d(M/\mathbb{Q}_3)$ is $5$ for $3 \mid m$ and $3$ otherwise, by the proof of @thm:ldif-pure. The completion $L = M(\zeta_3)$ contains $\mathbb{Q}_3(\zeta_3)$ with $e = 2$, so $e(L/\mathbb{Q}_3) = 6$, and there is one place. $L/M$ is tame with $e = 2$. By the rule for towers $d(L/\mathbb{Q}_3) = 1 + 2d(M/\mathbb{Q}_3)$, and this is $11$ or $7$. If $m \equiv \pm1 \pmod 9$, then $m$ is a cube in $\mathbb{Q}_3$. All completions are $\mathbb{Q}_3(\zeta_3)$ with $d = 1$ and $f = 1$. There are three of them, so $a = 3$.

For $m = 2$ we get $-3^7 \cdot 2^4$, as in @ex:ldif-sextic.
:::

::: solution exr:ldif-noether
1. By @thm:lunr-tame $L = K(\Pi)$ with a uniformizer $\Pi$ and $\Pi^e = \pi' \in K$. There is a generator $\sigma$ of $G$ with $\sigma(\Pi) = \zeta\Pi$, where $\zeta \in K$ has the order $e$. Let $y = 1 + \Pi + \dots + \Pi^{e - 1}$. Then
$$ \sigma^i(y) = \sum_{j = 0}^{e - 1} \zeta^{ij}\Pi^j \quad \text{for } 0 \leq i < e . $$
The $\Pi^j$ are a basis of $\mathcal{O}_L$. So we must show that the determinant of $A = (\zeta^{ij})$ is a unit. Let $B = (\zeta^{-jk})$. The entry $(i, k)$ of $AB$ is $\sum_j \zeta^{(i - k)j}$. It is $e$ for $i = k$ and $0$ otherwise. So $\det A \cdot \det B = e^e$. This is a unit, because $L/K$ is tame, and both factors are in $\mathcal{O}_K$.
2. Write $1 = \sum_\sigma a_\sigma\sigma(y)$ with $a_\sigma \in \mathcal{O}_K$. If we apply $\tau \in G$, the left side does not change. Since the coefficients are unique, all $a_\sigma$ are equal to one $a$. So $1 = a\operatorname{Tr}_{L/K}(y)$, and the trace of $y$ is a unit. Hence $\operatorname{Tr}_{L/K}(\mathcal{O}_L) = \mathcal{O}_K$, and $L/K$ is tame by @exr:ldif-trace.
:::

::: solution exr:ldif-index
1. The discriminant of $g(X)$ is $\det(\operatorname{Tr}(x^{i + j}))$ for $0 \leq i, j < n$. In a basis $w_1, \dots, w_n$ of $\mathcal{O}_L$ this matrix is $MTM^{\mathsf T}$ with $T = (\operatorname{Tr}(w_iw_j))$. So $\operatorname{disc}g = (\det M)^2\det T$, and $\det T$ generates $\mathfrak{d}_{L/K}$.
2. The discriminant of $x^2 - 5$ is $20$, with the valuation $2$, and $\mathbb{Q}_2(\sqrt5)$ is unramified. So $j = 1$. The element $\frac{1 + \sqrt5}2$ is missing. The discriminant of $x^3 - 12$ has the valuation $4$, and the field has the exponent $2$. So $j = 1$ again. The element $\frac12\sqrt[3]{12}^{\,2}$ is missing. Its valuation is $\frac43 - 1 = \frac13$.
:::

::: solution exr:ldif-conductors
1. The group $G^v$ changes only at the upper breaks, and it is still the larger group at the break itself. So $v(\chi)$ is a break or $-1$. The breaks of an abelian extension are whole numbers by @thm:lrmg-hasse-arf.
2. The order of $G^v$ is $p^2$ for $-1 < v \leq v_1$ and $p$ for $v_1 < v \leq v_2$. So
$$ d(L/K) = p^2v_K(\mathfrak{D}_{L/K}) = (p^2 - 1)(v_1 + 1) + (p^2 - p)(v_2 - v_1) . $$
Of the $p^2$ homomorphisms one is trivial, $p - 1$ others are trivial on the subgroup of order $p$ and have $c(\chi) = v_1 + 1$, and $p^2 - p$ have $c(\chi) = v_2 + 1$. The sum is $(p - 1)(v_1 + 1) + (p^2 - p)(v_2 + 1)$. If we write $v_2 + 1 = (v_1 + 1) + (v_2 - v_1)$, this is the same number.
3. By part 1 of @prop:ldif-rules $v_K(\mathfrak{d}_{L/K}) = f \cdot d(L/K) = \lvert G \rvert \cdot v_K(\mathfrak{D}_{L/K})$. So by @eq:ldif-upper
$$ v_K(\mathfrak{d}_{L/K}) = \int_{-1}^\infty \Bigl( \lvert G \rvert - \frac{\lvert G \rvert}{\lvert G^v \rvert} \Bigr) dv . $$
The number $\lvert G/G^v \rvert$ counts the $\chi \in \hat G$ that are trivial on $G^v$. So the integrand is the number of the $\chi$ that are not trivial on $G^v$. For $v > -1$ these are the $\chi \neq 1$ with $v \leq v(\chi)$. Each of them contributes $v(\chi) + 1 = c(\chi)$ to the integral.
4. The group has the order $6$ with $\lvert G^0 \rvert = 6$ and $\lvert G^1 \rvert = 3$. The trivial $\chi$ has $c = 0$. One other $\chi$ is trivial on $G^1$, with $v(\chi) = 0$ and $c(\chi) = 1$. The remaining four have $v(\chi) = 1$ and $c(\chi) = 2$. The sum is $1 + 8 = 9$.
:::

::: solution exr:ldif-compute-cubic
A monic cubic polynomial over $\mathbb{Z}$ is irreducible over $\mathbb{Q}$ if none of the divisors of $d$ is a root. Of the $198$ polynomials $159$ are irreducible. For $132$ of them $\operatorname{disc}h = d_E$, and $\mathbb{Z}[x]/(h)$ is the ring of integers. For the other $27$ the quotient $\operatorname{disc}h/d_E$ is a square $j^2$ with the index $j$: it is $2$ for $21$ polynomials, $3$ for $4$, and $4$ and $5$ once each.

There are $114$ different discriminants. Those with $\lvert d_E \rvert \leq 100$ are
$$ -23, \quad -31, \quad -44, \quad 49, \quad -59, \quad -76, \quad 81, \quad -83, \quad -87 . $$
All of them are $0$ or $1$ modulo $4$, as Stickelberger's theorem says. The squares $49$ and $81$ belong to cyclic fields, in $\mathbb{Q}(\zeta_7)$ and $\mathbb{Q}(\zeta_9)$.
:::

::: solution exr:ldif-lean-gaussian
```lean
import Mathlib.RingTheory.DedekindDomain.Different
import Mathlib.NumberTheory.NumberField.Basic
import Mathlib.Tactic.LinearCombination

open Polynomial NumberField

theorem two_mem_different (L : Type*) [Field L] [NumberField L] (x : 𝓞 L)
    (hx : Algebra.adjoin ℚ {(x : L)} = ⊤) (hm : minpoly ℤ x = X ^ 2 + 1) :
    (2 : 𝓞 L) ∈ differentIdeal ℤ (𝓞 L) := by
  have h := aeval_derivative_mem_differentIdeal ℤ ℚ L x hx
  have hr : x ^ 2 + 1 = 0 := by
    have := minpoly.aeval ℤ x
    rw [hm] at this
    simpa using this
  have hd : derivative (X ^ 2 + 1 : ℤ[X]) = X + X := by simp [two_mul]
  rw [hm, hd, map_add, aeval_X, ← two_mul] at h
  have h3 := Ideal.mul_mem_left _ (-x) h
  have h4 : -x * (2 * x) = 2 := by linear_combination (-2) * hr
  rwa [h4] at h3
```

The derivative of $X^2 + 1$ is $2X$, so the theorem of Mathlib gives that $2x$ is in the different. An ideal contains all multiples of its elements, and $-x \cdot 2x = 2$ because $x^2 = -1$.
:::
