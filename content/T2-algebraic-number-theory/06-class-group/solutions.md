---
title: Solutions
---

## Check yourself

::: answer chk:fcls-opening
1. The values $1$ in the columns $-d$ are at $d = 2, 3, 7, 11, 19, 43$.
2. $6 = 2 \cdot 3 = -(\sqrt{-6})^2$. The norms are $4$, $9$ and $6$. An element of norm $2$ or $3$ would solve $x^2 + 6y^2 = 2$ or $3$, which has no solution. So $2$, $3$ and $\sqrt{-6}$ are irreducible.
3. The solution $1^2 + 26 = 3^3$. Here $(1 + \sqrt{-26})$ is the third power of an ideal that is not principal, so there is a class of order $3$, and $3$ divides $h_K = 6$.
:::

::: answer chk:fcls-finite
1. For $\mathbb{Q}(\sqrt{-11})$ we have $d_K = -11$ and $M_K = \frac2\pi\sqrt{11} = 2.111\ldots$. The polynomial $t^2 - t + 3$ of $\frac12(1 + \sqrt{-11})$ has no root modulo $2$, so $2$ is inert, and there is no ideal of norm $2$. So $\mathcal{O}_K$ is the only ideal below the bound. For $\mathbb{Q}(\sqrt{13})$ we have $M_K = \frac12\sqrt{13} = 1.802\ldots < 2$.
2. Then $\mathfrak{c}$ is in the class $c^{-1}$. Every class is the inverse of a class, so when $c$ runs through all classes, $c^{-1}$ does too. So the small ideals still meet every class.
3. The order divides $4$ and $6$, so it divides $2$. It is $1$ or $2$.
:::

::: answer chk:fcls-by-hand
1. Both $2$ and $\omega$ are in $\mathfrak{p}_2$, so $2 + \omega \in \mathfrak{p}_2$. The norm is $4 + 2 + 6 = 12$. The number is not divisible by $2$, so $\mathfrak{p}_2^2$ divides its ideal and $\mathfrak{p}_2'$ does not. Since $2 + \omega = 3 - (1 - \omega)$, it is in $\mathfrak{p}_3'$. So $(2 + \omega) = \mathfrak{p}_2^2\mathfrak{p}_3'$. The class is $c^2 \cdot c = c^3 = 1$, as it must be.
2. The number is in $\mathfrak{p}_3$ and is not divisible by $3$. So $(1 + \sqrt{10}) = \mathfrak{p}_3^2$.
3. From $(5) = \mathfrak{p}_5\mathfrak{p}_{25}$ we get $[\mathfrak{p}_{25}] = [\mathfrak{p}_5]^{-1} = c^{-1} = c^2$.
:::

::: answer chk:fcls-machine
1. The second generator is $-2$ times the first one, so the first one generates $G$, and $3 \cdot (-2) = -6$ gives $G \cong \mathbb{Z}/6$. The element of order $2$ is $(3, 0)$. The elements of order $3$ are $(2, 0)$ and its inverse. So we must show that $\mathfrak{p}_1^3$ and $\mathfrak{p}_1^2$ are not principal. Since $(2, 1)$ is a relation, $\mathfrak{p}_2$ can replace $\mathfrak{p}_1^2$.
2. The class number divides $12$, so it is $1$, $2$, $3$, $4$, $6$ or $12$. Without a further proof none of them is excluded.
3. $\operatorname{Cl}(K)$ is a quotient of $G$, and the only quotient of the trivial group is trivial.
:::

::: answer chk:fcls-equations
1. The numbers of the form $3a^2 \pm 1$ up to $30$ are $2, 4, 11, 13, 26, 28$. The numbers $4$ and $28$ are not squarefree, $11 \equiv 3 \pmod 4$, and $26$ has the class number $6$. So the answer is $d = 2$ and $d = 13$.
2. It is used twice. The ring of integers is $\mathbb{Z}[\sqrt{-d}]$ only for squarefree $d$. And an odd prime that divides both factors would have a square that divides $d$.
3. The ring is $\mathbb{Z}[i]$ with $h_K = 1$. As before $y$ is odd and the factors are coprime. The units are now $\pm1$ and $\pm i$, and all of them are cubes, since $i = (-i)^3$. So $b(3a^2 - b^2) = 1$ again. For $b = 1$ we get $3a^2 = 2$, which is impossible. For $b = -1$ we get $3a^2 = 0$. So $a = 0$, and the only solution is $(0, 1)$.
:::

::: answer chk:fcls-s-integers
1. $\mathcal{O}_{K,S} = \mathbb{Z}[\frac16]$, the fractions whose denominators have no prime factors except $2$ and $3$. The units are $\pm2^a3^b$ with $a, b \in \mathbb{Z}$.
2. $S = \{\mathfrak{p}_3\}$, since $[\mathfrak{p}_3]$ generates the class group (@ex:fcls-minus-14). The class of $\mathfrak{p}_2$ has the order $2$ and does not generate the group of order $4$. In fact $\mathfrak{p}_3$ does not become principal for $S = \{\mathfrak{p}_2\}$. A generator would make $\mathfrak{p}_3\mathfrak{p}_2^k$ principal for an integer $k$, but its class is $c^{1 + 2k} \neq 1$.
3. Yes. This is the ring for $S = \{\mathfrak{p}_3, \mathfrak{p}_3'\}$, and $[\mathfrak{p}_3] = [\mathfrak{p}_2]$ generates the class group, because $\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$.
:::

::: answer chk:fcls-second-proof
1. $C = 1 + 1 = 2$, so $m = 2$ and $T = 4$. But $\mathbb{Z}[i]$ has a division with remainder for the norm, so $T = 1$ is possible.
2. The number $t$ depends on $a$. We need one integer that works for all $a \in \mathfrak{a}$, and $T!$ is a multiple of each $t \leq T$.
3. In the step $ta - wb \in \mathfrak{a}$ the factor $w$ is any element of $\mathcal{O}_K$, and not only an integer of $\mathbb{Z}$.
:::

## Exercises

::: solution exr:fcls-minus-7
Here $d_K = -7$ and $M_K = \frac2\pi\sqrt7 = 1.684\ldots < 2$. So the only ideal of norm at most $M_K$ is $\mathcal{O}_K$, and $h_K = 1$ by @thm:fcls-finite.
:::

::: solution exr:fcls-minus-6
We have $\mathcal{O}_K = \mathbb{Z}[\sqrt{-6}]$, $d_K = -24$ and $M_K = \frac2\pi\sqrt{24} = 3.118\ldots$. The primes $2$ and $3$ divide $d_K$, so they are ramified, and the generators are the classes of $\mathfrak{p}_2 = (2, \sqrt{-6})$ and $\mathfrak{p}_3 = (3, \sqrt{-6})$.

*Relations.* $\mathfrak{p}_2^2 = (2)$ and $\mathfrak{p}_3^2 = (3)$. The number $\sqrt{-6}$ has the norm $6$ and lies in both primes, so $(\sqrt{-6}) = \mathfrak{p}_2\mathfrak{p}_3$. So $[\mathfrak{p}_3] = [\mathfrak{p}_2]$, and $h_K \leq 2$.

*The order is not smaller.* A generator $x + y\sqrt{-6}$ of $\mathfrak{p}_2$ has $x^2 + 6y^2 = 2$. This forces $y = 0$ and $x^2 = 2$, which is impossible. So $h_K = 2$.
:::

::: solution exr:fcls-minus-two
The number $2$ is squarefree and $2 \not\equiv 3 \pmod 4$. The class number of $\mathbb{Q}(\sqrt{-2})$ is $1$, because $M_K < 2$. And $2 = 3 \cdot 1^2 - 1$, so $a = 1$. Then $y = 1 + 2 = 3$ and $x = \pm1(1 - 6) = \mp5$. There are no other solutions.

The proof in T1 is the same proof with numbers in place of ideals. The ring $\mathbb{Z}[\sqrt{-2}]$ has unique factorization, so coprime factors of a cube are cubes up to units, and the step with $\mathfrak{a}$ is not needed. The equation $b(3a^2 - 2b^2) = 1$ is the same.
:::

::: solution exr:fcls-minus-163
Here $d_K = -163$ and $M_K = \frac2\pi\sqrt{163}$. Since $163 < 169$ and $\pi > 3$, we have $M_K < \frac23 \cdot 13 < 9$. So it is enough to find the primes of norm at most $8$. They lie over $2$, $3$, $5$ and $7$. The minimal polynomial of $\omega = \frac12(1 + \sqrt{-163})$ is $t^2 - t + 41$. For $t = 0, 1, 2, 3, 4, 5, 6$ its values are $41, 41, 43, 47, 53, 61, 71$. None is divisible by $2$, $3$, $5$ or $7$. So the polynomial has no root modulo these primes, and they are inert (@thm:ramk-kummer-dedekind). Their norms are $4$, $9$, $25$ and $49$. The only prime of norm at most $8$ is the principal ideal $(2)$. By @prop:fcls-generators, $h_K = 1$.
:::

::: solution exr:fcls-generators
1. Let $c$ be a class. By @thm:fcls-finite it contains an ideal $\mathfrak{c}$ of $\mathcal{O}_K$ with $\operatorname{N}\mathfrak{c} \leq M_K$. Write $\mathfrak{c} = \mathfrak{q}_1\cdots\mathfrak{q}_r$ with primes $\mathfrak{q}_i$, where $r = 0$ for $\mathfrak{c} = \mathcal{O}_K$. The norm is multiplicative, and each $\operatorname{N}\mathfrak{q}_i$ is a positive integer. So $\operatorname{N}\mathfrak{q}_i \leq \operatorname{N}\mathfrak{c} \leq M_K$, and each $\mathfrak{q}_i$ is one of the $\mathfrak{p}_j$. So $c = [\mathfrak{q}_1]\cdots[\mathfrak{q}_r]$ is a product of the classes $[\mathfrak{p}_j]$.
2. The class map from the fractional ideals to $\operatorname{Cl}(K)$ is a homomorphism, so the left side is the class of $\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_k^{e_k}$. The class of a fractional ideal is $1$ exactly when the ideal is $(\alpha)$ with $\alpha \in K^\times$ (@def:dede-class-group).
:::

::: solution exr:fcls-minus-21
Since $-21 \equiv 3 \pmod 4$, we have $\mathcal{O}_K = \mathbb{Z}[\sqrt{-21}]$, $d_K = -84$ and $M_K = \frac2\pi\sqrt{84} = 5.834\ldots$. The primes $2$ and $3$ are ramified, with $\mathfrak{p}_2 = (2, 1 + \sqrt{-21})$ and $\mathfrak{p}_3 = (3, \sqrt{-21})$. Since $-21 \equiv 2^2 \pmod 5$, the prime $5$ splits into $\mathfrak{p}_5 = (5, 2 + \sqrt{-21})$ and $\mathfrak{p}_5' = (5, 2 - \sqrt{-21})$.

*Relations.* $\mathfrak{p}_2^2 = (2)$ and $\mathfrak{p}_3^2 = (3)$. The number $2 + \sqrt{-21}$ has the norm $25$, lies in $\mathfrak{p}_5$ and is not divisible by $5$. So $(2 + \sqrt{-21}) = \mathfrak{p}_5^2$, and $[\mathfrak{p}_5'] = [\mathfrak{p}_5]^{-1} = [\mathfrak{p}_5]$. The number $3 + \sqrt{-21}$ has the norm $30$. So its ideal is the product of $\mathfrak{p}_2$, $\mathfrak{p}_3$ and one of the two primes over $5$. So $[\mathfrak{p}_5] = [\mathfrak{p}_2][\mathfrak{p}_3]$. The group consists of $1$, $[\mathfrak{p}_2]$, $[\mathfrak{p}_3]$ and $[\mathfrak{p}_2\mathfrak{p}_3]$, and all squares are $1$.

*The order is not smaller.* The values of $x^2 + 21y^2$ below $21$ are the squares $0, 1, 4, 9, 16$. So $2$, $3$ and $6$ are not norms, and $\mathfrak{p}_2$, $\mathfrak{p}_3$ and $\mathfrak{p}_2\mathfrak{p}_3$ are not principal. So the four classes are different, and the group is $\mathbb{Z}/2 \times \mathbb{Z}/2$.
:::

::: solution exr:fcls-minus-47
We have $\omega^2 - \omega + 12 = 0$, $\operatorname{N}(x + y\omega) = x^2 + xy + 12y^2$ and $M_K = \frac2\pi\sqrt{47} = 4.364\ldots$. The polynomial $t^2 - t + 12$ is $t(t - 1)$ modulo $2$ and modulo $3$, so both primes split. The generators are the classes of the primes over $2$ and $3$, and the two primes over one prime number have inverse classes.

*Relations.* $\operatorname{N}(\omega) = 12$. The number $\omega$ is not divisible by $2$, so only one of the two primes over $2$ divides $(\omega)$. So $(\omega) = \mathfrak{q}^2\mathfrak{r}$ with a prime $\mathfrak{q}$ over $2$ and a prime $\mathfrak{r}$ over $3$. So $[\mathfrak{r}] = [\mathfrak{q}]^{-2}$, and $c = [\mathfrak{q}]$ generates the group. Next, $\operatorname{N}(4 + \omega) = 16 + 4 + 12 = 32$, and $4 + \omega$ is not divisible by $2$. So $(4 + \omega)$ is the fifth power of a prime over $2$, and $c^5 = 1$.

*The order is not smaller.* If $\mathfrak{q}$ is principal, then $x^2 + xy + 12y^2 = 2$, that is, $(2x + y)^2 + 47y^2 = 8$. So $y = 0$ and $4x^2 = 8$, which is impossible. So $c \neq 1$. Since $5$ is a prime, $c$ has the order $5$.
:::

::: solution exr:fcls-minus-146
The number $146 = 2 \cdot 73$ is squarefree and $146 \equiv 2 \pmod 4$. The class number $16$ is not divisible by $3$. So @thm:fcls-cubes applies. We have $146 = 3 \cdot 49 - 1$, so $a = 7$. Then $y = 49 + 146 = 195$ and $x = \pm7(49 - 438) = \mp2723$. So the integer solutions are $(\pm2723, 195)$. Check: $2723^2 + 146 = 7414729 + 146 = 7414875 = 195^3$.
:::

::: solution exr:fcls-cbrt-2
Let $\theta = \sqrt[3]{2}$. Since $2 \not\equiv \pm1 \pmod 9$, the ring of integers is $\mathbb{Z}[\theta]$ and $d_K = -108$ (@prop:nrmd-pure-cubic). There is one pair of complex embeddings, so
$$ M_K = \frac4\pi \cdot \frac{6}{27}\sqrt{108} = 2.940\ldots . $$
The only prime number up to the bound is $2$, and $x^3 - 2 \equiv x^3 \pmod 2$. So $(2) = (2, \theta)^3 = (\theta)^3$, and the only prime of norm at most $2$ is the principal ideal $(\theta)$. So $h_K = 1$.
:::

::: solution exr:fcls-sqrt-82
1. We have $\mathcal{O}_K = \mathbb{Z}[\sqrt{82}]$, $d_K = 328$ and $M_K = \frac12\sqrt{328} = 9.055\ldots$. The prime $2$ is ramified. Since $82 \equiv 1 \pmod 3$, the prime $3$ splits into $\mathfrak{p}_3$ and $\mathfrak{p}_3' = (3, 1 - \sqrt{82})$. Since $82 \equiv 2 \pmod 5$ and $82 \equiv 5 \pmod 7$ are not squares, $5$ and $7$ are inert, with the norms $25$ and $49$. So the generators are the classes of $\mathfrak{p}_2$, $\mathfrak{p}_3$ and $\mathfrak{p}_3'$, and $[\mathfrak{p}_3'] = [\mathfrak{p}_3]^{-1}$.

 The number $1 + \sqrt{82}$ has the norm $-81$. It lies in $\mathfrak{p}_3$ and is not divisible by $3$, so $(1 + \sqrt{82}) = \mathfrak{p}_3^4$. The number $10 + \sqrt{82} = 9 + (1 + \sqrt{82})$ has the norm $18$. It also lies in $\mathfrak{p}_3$ and is not divisible by $3$, so $(10 + \sqrt{82}) = \mathfrak{p}_2\mathfrak{p}_3^2$. So $[\mathfrak{p}_2] = [\mathfrak{p}_3]^{-2}$. So $[\mathfrak{p}_3]$ generates the group, and its fourth power is $1$.
2. It is enough to show that $\mathfrak{p}_3^2$ is not principal. Its norm is $n = 9$. The number $\varepsilon = 9 + \sqrt{82} = 18.05\ldots$ has the norm $81 - 82 = -1$, so it is a unit. If $\mathfrak{p}_3^2$ is principal, it has a generator $\gamma = x + y\sqrt{82}$ with $2\lvert y\rvert\sqrt{82} < 2\sqrt{9\varepsilon}$. So $\lvert y\rvert < \sqrt{9 \cdot 18.06/82} < 1.41$, and $y \in \{-1, 0, 1\}$. For $y = \pm1$ we need $x^2 = 82 \pm 9$, that is, $91$ or $73$, and these are not squares. For $y = 0$ we get $x^2 = 9$ and $\gamma = \pm3$. But $(3) = \mathfrak{p}_3\mathfrak{p}_3'$ is different from $\mathfrak{p}_3^2$. So $\mathfrak{p}_3^2$ is not principal, the order of $[\mathfrak{p}_3]$ is $4$, and $\operatorname{Cl}(K)$ is cyclic of order $4$.
3. The element $3$ has the norm $9$. So the equation $x^2 - 82y^2 = 9$ has a solution in integers, and so it has a solution modulo every number. The norm cannot see that $3$ generates another ideal.
:::

::: solution exr:fcls-hurwitz
Let $\omega_1, \dots, \omega_n$ be an integral basis, let $C$ be as in @eq:fcls-hurwitz-constant, let $m \geq C$ be an integer and let $T = m^n$. Put $\gamma = a/b \in K$.

*The pigeonhole.* For $k = 0, 1, \dots, m^n$ write $k\gamma = w_k + \rho_k$, where $w_k \in \mathcal{O}_K$ has the integer parts of the coordinates of $k\gamma$, and $\rho_k = \sum_i r_{k,i}\omega_i$ with rational numbers $0 \leq r_{k,i} < 1$. The point $(r_{k,1}, \dots, r_{k,n})$ is in the cube $[0, 1)^n$. Cut this cube into the $m^n$ cubes with the side $1/m$ of the form $\prod_i[j_i/m, (j_i + 1)/m)$. There are $m^n + 1$ points, so two of them, for $k < l$, are in the same small cube. Put $t = l - k$ and $w = w_l - w_k$. Then $1 \leq t \leq m^n = T$ and
$$ t\gamma - w = \rho_l - \rho_k = \sum_i s_i\omega_i \quad \text{with} \quad \lvert s_i\rvert < \frac1m . $$

*The norm.* For each embedding $\sigma$ of $K$ in $\mathbb{C}$ we have
$$ \lvert\sigma(t\gamma - w)\rvert \leq \sum_i\lvert s_i\rvert\,\lvert\sigma(\omega_i)\rvert < \frac1m\sum_i\lvert\sigma(\omega_i)\rvert \leq \frac Cm \leq 1 . $$
The middle inequality is strict, because $\sigma(\omega_i) \neq 0$ for all $i$. The norm is the product of the $n$ conjugates (@prop:nrmd-embeddings), so $\lvert\operatorname{N}(t\gamma - w)\rvert < 1$. We multiply by $\lvert\operatorname{N}(b)\rvert$ and get $\lvert\operatorname{N}(ta - wb)\rvert < \lvert\operatorname{N}(b)\rvert$. The number $T$ depends only on the basis, and not on $a$ and $b$.
:::

::: solution exr:fcls-all-principal
The finite abelian group $\operatorname{Cl}(K)$ is a product of cyclic groups. So there are ideals $\mathfrak{a}_1, \dots, \mathfrak{a}_r$ of $\mathcal{O}_K$ whose classes have the orders $m_1, \dots, m_r$ with $m_1\cdots m_r = h_K$, and each class is a product $\prod_i[\mathfrak{a}_i]^{k_i}$. Let $\mathfrak{a}_i^{m_i} = (\alpha_i)$ with $\alpha_i \in \mathcal{O}_K$. We regard $K$ as a subfield of $\mathbb{C}$, choose a root $\beta_i$ of $x^{m_i} - \alpha_i$ in $\mathbb{C}$, and put $L = K(\beta_1, \dots, \beta_r)$. In each step the degree is at most $m_i$, so $[L : K] \leq m_1\cdots m_r = h_K$.

*The ideals $\mathfrak{a}_i$.* By @thm:idfn-ideal-numbers, $\mathfrak{a}_i\mathcal{O}_{K(\beta_i)} = \beta_i\mathcal{O}_{K(\beta_i)}$, and so $\mathfrak{a}_i\mathcal{O}_L = \beta_i\mathcal{O}_L$. We repeat the reason. In $\mathcal{O}_L$ we have $(\mathfrak{a}_i\mathcal{O}_L)^{m_i} = \alpha_i\mathcal{O}_L = (\beta_i\mathcal{O}_L)^{m_i}$. For each prime $\mathfrak{P}$ of $L$ the exponents satisfy $m_iv_{\mathfrak{P}}(\mathfrak{a}_i\mathcal{O}_L) = m_iv_{\mathfrak{P}}(\beta_i)$. We cancel $m_i$, and by unique factorization the ideals themselves are equal, and not only their powers.

*All ideals.* Let $\mathfrak{a}$ be an ideal of $\mathcal{O}_K$. The zero ideal is principal. Otherwise $\mathfrak{a} = \alpha\prod_i\mathfrak{a}_i^{k_i}$ with $\alpha \in K^\times$ and $k_i \geq 0$. So $\mathfrak{a}\mathcal{O}_L = \alpha\prod_i\beta_i^{k_i}\mathcal{O}_L$ is principal. The generator is in $\mathcal{O}_L$, because the ideal is contained in $\mathcal{O}_L$.
:::

::: solution exr:fcls-fails-26
1. We have $a = 3$, so $y = 9 + 26 = 35$ and $x = \pm3(9 - 78) = \mp207$. Indeed $207^2 + 26 = 42849 + 26 = 42875 = 35^3$.
2. The class number is $6$, and $3 \mid 6$, so the hypothesis $3 \nmid h_K$ fails. For the pair $(1, 3)$ the first steps are correct: $(1 + \sqrt{-26}) = \mathfrak{a}^3$ with $\operatorname{N}\mathfrak{a} = 3$. The false sentence is "So $\mathfrak{a}$ is principal". A generator $u + v\sqrt{-26}$ would have the norm $u^2 + 26v^2 = 3$, which is impossible. So $[\mathfrak{a}]$ has the order $3$.
3. The steps before this sentence do not use the class number. So every solution gives $(x + \sqrt{-d}) = \mathfrak{a}^3$, and $[\mathfrak{a}]^3 = 1$. If $[\mathfrak{a}] = 1$, then the rest of the proof applies, and the solution is given by @eq:fcls-cubes-solution. So for any other solution $[\mathfrak{a}] \neq 1$, and its order is $3$.
:::

::: solution exr:fcls-zeta-11
1. For $p \neq 11$ the residue degree $f$ of the primes over $p$ is the order of $p$ modulo $11$ (@thm:ramk-cyclotomic). It divides $10$. If $f = 1$, then $p \equiv 1 \pmod{11}$. Up to $58$ the only such prime is $23$, since $12$, $34$, $45$ and $56$ are not primes. If $f = 2$, then $p \equiv -1 \pmod{11}$ and $p^2 \leq 58$, so $p \leq 7$, and there is no such prime. If $f \geq 5$, then $p^f \leq 58$ gives $p = 2$ and $f = 5$, since $2^{10}$ and $3^5$ are too large. But $2^5 = 32 \equiv -1 \pmod{11}$, so the order of $2$ is $10$. Over $11$ there is one prime $(1 - \zeta)$, of norm $11$. Over $23$ there are ten primes, all of norm $23$.
2. Let $r_1, r_2, r_3$ be the roots of $f = x^3 + x + 1$. The norm is the product of $f(\zeta^k)$ for $k = 1, \dots, 10$. So
$$ \operatorname{N}(1 + \zeta + \zeta^3) = \prod_{k=1}^{10}\prod_{j=1}^3(\zeta^k - r_j) = \prod_{j=1}^3\frac{r_j^{11} - 1}{r_j - 1} , $$
because $\prod_k(r - \zeta^k) = (r^{11} - 1)/(r - 1)$ and $10$ is even. The denominators have the product $\prod_j(r_j - 1) = -f(1) = -3$. Let $s_j = r_j^{11}$. From $r^3 = -r - 1$ the power sums $P_n = \sum_jr_j^n$ satisfy $P_{n+3} = -P_{n+1} - P_n$, with $P_0 = 3$, $P_1 = 0$ and $P_2 = -2$. Going up we find $P_{11} = 0$, and going down $P_{-11} = -67$. The product of the $s_j$ is $(r_1r_2r_3)^{11} = -1$. So $\sum_{i<j}s_is_j = s_1s_2s_3\sum_js_j^{-1} = 67$, and
$$ \prod_j(s_j - 1) = s_1s_2s_3 - \sum_{i<j}s_is_j + \sum_js_j - 1 = -1 - 67 + 0 - 1 = -69 . $$
So the norm is $-69/-3 = 23$.
3. An ideal whose norm is a prime number is a prime. So $(1 + \zeta + \zeta^3)$ is one of the primes over $23$. The Galois group permutes the primes over $23$ transitively (@thm:ramk-transitive), and it maps principal ideals to principal ideals. So all ten primes are principal. The prime over $11$ is principal too. So all generators of @prop:fcls-generators are trivial, and $h_K = 1$.
:::

::: solution exr:fcls-nagell
1. We have $D \equiv 7 \pmod 8$, so $-D \equiv 1 \pmod 8$. So $\alpha$ is an integer of $K$. Its norm is $(1 + D)/4 = 2^m$. The coordinates of $\alpha$ in the basis $1, \alpha$ are $0$ and $1$, so $\alpha$ is not divisible by $2$. The prime $2$ splits, $(2) = \mathfrak{p}\mathfrak{p}'$ (@prop:ramk-quadratic). All prime factors of $(\alpha)$ lie over $2$, and not both primes occur, since otherwise $2$ divides $\alpha$. So $(\alpha)$ is a power of one of them, say of $\mathfrak{p}$, and the norm shows that the exponent is $m$.
2. By part 1 the order $k$ of $[\mathfrak{p}]$ divides $m$. Assume $k < m$, and let $\mathfrak{p}^k = (\beta)$ with $\beta = \frac12(x + y\sqrt{-D})$. Then $x^2 + Dy^2 = 4 \cdot 2^k = 2^{k+2} \leq 2^{m+1}$. But $D = 2^{m+2} - 1 > 2^{m+1}$, so $y = 0$ and $\beta = x/2$ is a rational integer. Then $(\beta) = \mathfrak{p}^k$ is equal to its conjugate $\mathfrak{p}'^k$. This contradicts unique factorization, since $\mathfrak{p} \neq \mathfrak{p}'$ and $k \geq 1$. So the order is $m$. The half integers matter here: $\alpha$ itself is not in $\mathbb{Z}[\sqrt{-D}]$, and the equation for $\beta$ has $4 \cdot 2^k$ on the right side.
3. The fields are $\mathbb{Q}(\sqrt{-15})$, $\mathbb{Q}(\sqrt{-31})$ and $\mathbb{Q}(\sqrt{-127})$. So $2 \mid h_K$, $3 \mid h_K$ and $5 \mid h_K$, and the class numbers are at least $2$, $3$ and $5$. These are the true values. In each case the prime over $2$ generates the class group. For larger $m$ the class number can be a proper multiple of $m$. For $m = 6$ the field $\mathbb{Q}(\sqrt{-255})$ has the class number $12$.
:::

::: solution exr:fcls-cohen-lenstra
1. The product is less than its first factor $1 - \frac1p$, so $c_p > \frac1p$. For the other bound let $x_k = p^{-k}$, let $P_n = \prod_{k \leq n}(1 - x_k)$ and let $g_n = P_n - (1 - x_1 - \dots - x_n)$. Then $g_1 = 0$ and $g_n = g_{n-1} + x_n(1 - P_{n-1}) > g_{n-1}$. So the limit of $g_n$ is positive, and $c_p < \sum_{k \geq 1}p^{-k} = \frac{1}{p - 1}$. The product converges fast. For $p = 3$ the factors up to $k = 8$ give $c_3 = 0.440$. In the same way $c_5 = 0.240$ and $c_7 = 0.163$.
2. The function `Classes` or the reduced forms of Chapter 8 give the following numbers.

| Bound for $\lvert d_K\rvert$ | Fields | $3 \mid h_K$ | $5 \mid h_K$ | $7 \mid h_K$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $305$ | $84$, or $0.275$ | $52$, or $0.170$ | $30$, or $0.098$ |
| $10^4$ | $3043$ | $1041$, or $0.342$ | $617$, or $0.203$ | $411$, or $0.135$ |
| $3 \cdot 10^4$ | $9125$ | $3290$, or $0.361$ | $1942$, or $0.213$ | $1236$, or $0.135$ |
| conjecture | | $0.440$ | $0.240$ | $0.163$ |

 The shares are still below the conjectured values, and from $10^3$ to $10^4$ all three grow. This does not contradict the conjecture, but it is also no proof.
3. Let $D = \lvert d_K\rvert$, and let $p$ be the least prime number that divides $d_K$. It is ramified, so $(p) = \mathfrak{p}^2$ with a prime $\mathfrak{p}$ of norm $p$. We show that $\mathfrak{p}$ is not principal. Then $[\mathfrak{p}]$ has the order $2$, and $h_K$ is even. A generator $\frac12(x + y\sqrt{d_K})$ would give $x^2 + Dy^2 = 4p$. The case $y = 0$ is impossible, because $4p$ is not a square. So $D \leq 4p$. Let $q > p$ be another prime divisor of $d_K$. If $p = 2$, then $d_K$ is a multiple of $4q$ with $q \geq 3$, so $D \geq 12 > 8$. If $p \geq 3$, then $q \geq 5$, so $D \geq pq \geq 5p > 4p$. Both cases contradict $D \leq 4p$.

 So for $p = 2$ the behavior is governed by the number of prime divisors of $d_K$, and the share of the fields with even class number tends to $1$. The conjecture is about the part of the class group that no such rule explains.
:::

::: solution exr:fcls-compute
The program is `Group` in @alg:fcls-class-group, called with a search size that doubles until the group is finite and has the order that `Classes` gives. There are $243$ fields, $122$ imaginary ones (with $d = -1$) and $121$ real ones. All groups are cyclic except in the following $37$ cases.

| Group | $d$ |
| --- | --------- |
| $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $-195$, $-190$, $-177$, $-133$, $-130$, $-102$, $-93$, $-85$, $-78$, $-70$, $-57$, $-42$, $-33$, $-30$, $-21$, $130$, $170$, $195$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/4$ | $-154$, $-145$, $-141$, $-138$, $-114$, $-77$, $-69$, $-66$, $-65$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/6$ | $-186$, $-182$, $-174$, $-170$, $-129$, $-110$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/8$ | $-185$, $-161$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$ | $-165, -105$ |

The orders are checked with the reduced forms of Chapter 8, in the function `ClassNumber` of the package `quadratic`. The two programs share no code, and they agree for all $243$ fields. The test `TestTable` of the package `classgroup` repeats this.
:::

::: solution exr:fcls-lean
```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.RingTheory.PrincipalIdealDomain

/-- Every element of the ideal `(2, 1 + √-5)` has an even sum of coordinates. -/
lemma even_of_mem (z : ℤ√(-5)) (hz : z ∈ Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩}) :
    Even (z.re + z.im) := by
  rcases Ideal.mem_span_pair.mp hz with ⟨a, b, rfl⟩
  refine ⟨a.re + a.im + b.re - 2 * b.im, ?_⟩
  simp
  ring

example : ¬ (Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩}).IsPrincipal := by
  rintro ⟨g, hg⟩
  have hgI : g ∈ Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩} := by
    rw [hg]; exact Submodule.mem_span_singleton_self g
  have h2 : (2 : ℤ√(-5)) ∈ Submodule.span (ℤ√(-5)) {g} := by
    rw [← hg]; exact Ideal.subset_span (by simp)
  have h1 : (⟨1, 1⟩ : ℤ√(-5)) ∈ Submodule.span (ℤ√(-5)) {g} := by
    rw [← hg]; exact Ideal.subset_span (by simp)
  obtain ⟨u, hu⟩ := Submodule.mem_span_singleton.mp h2
  obtain ⟨v, hv⟩ := Submodule.mem_span_singleton.mp h1
  -- the norms: N(u) N(g) = 4 and N(v) N(g) = 6
  have n2 := congrArg Zsqrtd.norm hu
  have n1 := congrArg Zsqrtd.norm hv
  simp only [smul_eq_mul, Zsqrtd.norm_mul] at n2 n1
  have e2 : Zsqrtd.norm (2 : ℤ√(-5)) = 4 := rfl
  have e1 : Zsqrtd.norm (⟨1, 1⟩ : ℤ√(-5)) = 6 := rfl
  rw [e2] at n2
  rw [e1] at n1
  have hn : ∀ z : ℤ√(-5), Zsqrtd.norm z = z.re ^ 2 + 5 * z.im ^ 2 := by
    intro z; simp [Zsqrtd.norm_def]; ring
  rw [hn, hn] at n2 n1
  have hev := even_of_mem g hgI
  obtain ⟨k, hk⟩ := hev
  -- the norm of g divides 2, so it is 1 or 2
  have hg1 : g.re ^ 2 + 5 * g.im ^ 2 ∣ 2 := by
    have a : g.re ^ 2 + 5 * g.im ^ 2 ∣ 4 := ⟨u.re ^ 2 + 5 * u.im ^ 2, by linarith⟩
    have b : g.re ^ 2 + 5 * g.im ^ 2 ∣ 6 := ⟨v.re ^ 2 + 5 * v.im ^ 2, by linarith⟩
    have := dvd_sub b a
    norm_num at this
    exact this
  have hpos : 0 ≤ g.re ^ 2 + 5 * g.im ^ 2 := by positivity
  have hle := Int.le_of_dvd (by norm_num) hg1
  have him : g.im = 0 := by nlinarith [sq_nonneg g.re, sq_nonneg g.im]
  rw [him] at hg1 hle hk
  have hre : g.re ^ 2 ≤ 2 := by simpa using hle
  have : g.re = 1 ∨ g.re = -1 ∨ g.re = 0 := by
    have : -1 ≤ g.re ∧ g.re ≤ 1 := by constructor <;> nlinarith
    omega
  rcases this with h | h | h <;> simp [h] at hg1 hk <;> omega
```

The lemma says that $x + y$ is even for every $x + y\sqrt{-5}$ in the ideal. If $g$ generates the ideal, then $\operatorname{N}(g)$ divides the norms $4$ and $6$ of the two generators, so it divides $2$. From $x^2 + 5y^2 \leq 2$ we get $y = 0$ and $\lvert x\rvert \leq 1$. Then $x + y$ even gives $x = 0$, and $0$ does not divide $2$.
:::
