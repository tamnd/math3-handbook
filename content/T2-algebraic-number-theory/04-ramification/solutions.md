---
title: Solutions
---

## Check yourself

::: answer chk:ramk-opening
1. Modulo $20$ these primes are $1$, $3$ and $9$. So all three congruences have a solution.
2. $13^2 = 169 = 6 \cdot 29 - 5$. The primes are $(29, \sqrt{-5} - 13)$ and $(29, \sqrt{-5} + 13)$.
3. One in both cases, $x = 0$ for $p = 2$ and $x = 2$ for $p = 3$.
:::

::: answer chk:ramk-efg
1. All $e_i$ are $1$, so the $f_i$ add to $4$. The lists are $4$; $1, 3$; $2, 2$; $1, 1, 2$ and $1, 1, 1, 1$.
2. $e_1 + e_2 = 5$, so the pairs are $(1, 4)$, $(2, 3)$, $(3, 2)$ and $(4, 1)$. In each pair at least one number is greater than $1$, so $\mathfrak{p}$ is ramified.
3. Let $\mathfrak{p}$ be a prime of $K$ over $p$, and $\mathfrak{P}$ a prime of $L$ over $\mathfrak{p}$. The numbers $e$ and $f$ of $\mathfrak{P}$ over $p$ are $1$, and they are multiples of those of $\mathfrak{p}$. So all primes of $K$ over $p$ have $e = f = 1$.
:::

::: answer chk:ramk-kummer-dedekind
1. Here $d = -7$. The prime $2$ splits completely, because $-7 \equiv 1 \pmod 8$. Also $11$ does, because $-7 \equiv 4 = 2^2$. The primes $3$ and $5$ are inert, because $-7 \equiv 2 \pmod 3$ and $-7 \equiv 3 \pmod 5$ are not squares. The prime $7$ is ramified.
2. The product is $x^3 + 11x^2 + 33x + 20 \equiv x^3 - 2$. The discriminant of $x^2 + 7x + 5$ is $29 \equiv 7$, and the squares modulo $11$ are $0, 1, 3, 4, 5, 9$. So the factor is irreducible. The primes are $(11, \theta + 4)$ of norm $11$ and $(11, \theta^2 + 7\theta + 5)$ of norm $121$.
3. Let $x = a + bi$ with $x\mathbb{Z}[i] \subseteq \mathbb{Z}[2i]$. Then $x$ and $ix = -b + ai$ are in $\mathbb{Z}[2i]$, so $b$ and $a$ are even. Conversely $2\mathbb{Z}[i] \subseteq \mathbb{Z}[2i]$. So the conductor is $2\mathbb{Z}[i]$.
:::

::: answer chk:ramk-criterion
1. The discriminant of the polynomial is $-23$. For $p \neq 23$ it is not $0$ modulo $p$. So there is no repeated factor, and $p$ does not divide the index $m$. By @thm:nrmd-index $m^2$ divides $23$. So $m = 1$.
2. $x^2 - d = (x - 1)^2 + 2u(x)$ with $u(x) = x - \frac{1 + d}{2}$. The polynomial $x - 1$ divides $\bar u(x)$ exactly when $u(1) = \frac{1 - d}{2}$ is even, that is, when $d \equiv 1 \pmod 4$. This is the case in which the index of $\sqrt d$ is $2$.
3. No. In this case $\mathcal{O}_K/2\mathcal{O}_K \cong \mathbb{F}_2 \times \mathbb{F}_4 \cong \mathbb{F}_2[x]/(x(x^2 + x + 1))$. Let $b \in \mathcal{O}_K$ correspond to the class of $x$. Then $1, b, b^2$ are a basis of $\mathcal{O}_K$ modulo $2$. So they are independent over $\mathbb{Q}$, and the matrix that expresses them in an integral basis has an odd determinant. Its absolute value is the index of $b$.
:::

::: answer chk:ramk-discriminant
1. Only $23$. Modulo $23$ we have $x^3 - x - 1 \equiv (x - 10)^2(x - 3)$. The two primes have $e = 2$ and $e = 1$, both with $f = 1$.
2. $-283 = m^2d_K$ with the index $m$, and $283$ is prime. So $m = 1$ and $d_K = -283$, and only $283$ is ramified.
3. $21 \equiv 1 \pmod 4$, so $d_K = 21$, and $3$ and $7$ are ramified. $15 \equiv 3 \pmod 4$, so $d_K = 60$, and $2$, $3$ and $5$ are ramified.
:::

::: answer chk:ramk-different
1. An integral basis is $1, \omega$ with $\omega = (1 + \sqrt5)/2$. Let $\alpha = x + y\sqrt5$. Then $\operatorname{Tr}(\alpha) = 2x = a$ and $\operatorname{Tr}(\alpha\omega) = x + 5y = b$ must be integers. So $\sqrt5\,\alpha = 5y + x\sqrt5 = \frac{(2b - a) + a\sqrt5}{2}$ is an arbitrary integer of the field, because $2b - a \equiv a \pmod 2$. The dual is $\frac{1}{\sqrt5}\mathcal{O}_K$, and the different is $(\sqrt5)$ with the norm $5 = d_K$.
2. Here $e = p - 1$ is not divisible by $p$. So the exponent is $p - 2$. The norm of $(1 - \zeta_p)$ is $p$, no other prime is ramified, and $\operatorname{N}\mathfrak{D} = p^{p-2}$. This is the absolute value of the discriminant.
3. The discriminant of the polynomial is also $-44$, so the index is $1$. Modulo $2$ the polynomial is $(x + 1)^3$. So $e = 3$, and the exponent is $2$, because $2 \nmid 3$. Modulo $11$ it is $(x - 3)^2(x - 6)$. So $e = 2$ and $e = 1$, with the exponents $1$ and $0$. The norm of the different is $2^2 \cdot 11 = 44$.
:::

::: answer chk:ramk-galois
1. $e > 1$ and $efg = 6$ give $(2, 1, 3)$, $(2, 3, 1)$, $(3, 1, 2)$, $(3, 2, 1)$ and $(6, 1, 1)$.
2. The prime $2$ is ramified in $\mathbb{Q}(i)$ and inert in $\mathbb{Q}(\sqrt5)$. So $e = f = 2$ and $g = 1$. Hence $D$ is the whole group, and $I = \operatorname{Gal}(L/\mathbb{Q}(\sqrt5))$. The prime $5$ is ramified in $\mathbb{Q}(\sqrt5)$ and splits in $\mathbb{Q}(i)$. So $e = g = 2$ and $f = 1$, and $D = I = \operatorname{Gal}(L/\mathbb{Q}(i))$.
3. The fixed field of $A_3$ is $\mathbb{Q}(\omega)$. In it $7 = (3 + \omega)(2 - \omega)$, because $\omega^2 = -1 - \omega$. The two factors generate primes of norm $7$, and each of them is inert in $L$.
:::

::: answer chk:ramk-frobenius
1. The order of $2$ modulo $15$ is $4$, and $\varphi(15) = 8$. So $f = 4$ and $g = 2$. The order of $7$ modulo $20$ is $4$, since $7^2 \equiv 9$ and $9^2 \equiv 1$. So $f = 4$ and $g = 2$ again.
2. $\sqrt2 = \zeta_8 + \zeta_8^{-1}$, up to the choice of $\zeta_8$. It is fixed by $\sigma_a$ for $a \equiv \pm 1 \pmod 8$, and $\sigma_{\pm 3}$ changes its sign. So the primes $p \equiv \pm 1 \pmod 8$ split completely.
3. The orders are $f = 2$, $3$ and $1$. The classes are the $3$ transpositions, the $2$ cycles of length $3$, and the identity.
:::

::: answer chk:ramk-shapes
1. $p$ splits completely in $K$ exactly when it does in the Galois closure, that is, when its Frobenius class is the identity. The density is $1/n!$.
2. In a Galois extension of degree $3$ an unramified prime splits completely or is inert. The group has one element of order $1$ and two of order $3$. The shares are $\frac13$ and $\frac23$.
3. $109 = 1^2 + 27 \cdot 2^2$ and $127 = 10^2 + 27 \cdot 1^2$.
:::

## Exercises

::: solution exr:ramk-sqrt-5
The ring is $\mathbb{Z}[a]$ with $a = \sqrt{-5}$ and $f(x) = x^2 + 5$, so every $p$ is allowed. Modulo $2$ we have $f(x) \equiv (x + 1)^2$, so $(2) = (2, a + 1)^2$ with $e = 2$, $f = 1$. Modulo $3$ we have $f(x) \equiv x^2 - 1 = (x - 1)(x + 1)$, so $(3) = (3, a - 1)(3, a + 1)$, both with $e = f = 1$. Modulo $5$ we have $f(x) \equiv x^2$, so $(5) = (5, a)^2 = (a)^2$ with $e = 2$, $f = 1$.
:::

::: solution exr:ramk-sqrt-10
The ring is $\mathbb{Z}[\sqrt{10}]$, because $10 \equiv 2 \pmod 4$. The squares modulo $7$ are $0, 1, 2, 4$, and $10 \equiv 3$. So $(7)$ is a prime of norm $49$. Modulo $13$ we have $6^2 = 36 \equiv 10$. So
$$ (13) = (13, \sqrt{10} - 6)(13, \sqrt{10} + 6) . $$
If one factor were $(x + y\sqrt{10})$, then its norm would give $x^2 - 10y^2 = \pm 13$, so $x^2 \equiv \pm 3 \pmod 5$. The squares modulo $5$ are $0, 1, 4$. So the factors are not principal.
:::

::: solution exr:ramk-zeta-7
The powers $2$, $4$, $8 \equiv 1$ show that $2$ has the order $3$ modulo $7$. So $f = 3$ and $g = 6/3 = 2$. Modulo $2$,
$$ x^6 + x^5 + x^4 + x^3 + x^2 + x + 1 \equiv (x^3 + x + 1)(x^3 + x^2 + 1) . $$
The factors have no root in $\mathbb{F}_2$, so they are irreducible of degree $3$. The ring of integers is $\mathbb{Z}[\zeta_7]$, and @thm:ramk-kummer-dedekind gives two primes with $f = 3$.
:::

::: solution exr:ramk-sqrt-23
$-23 \equiv 1 \pmod 4$, so $d_K = -23$, and only $23$ is ramified, $(23) = (\sqrt{-23})^2$. Since $-23 \equiv 1 \pmod 8$, $2$ splits completely. Since $-23 \equiv 1 \pmod 3$, so does $3$. Since $-23 \equiv 2 \pmod 5$ is not a square, $5$ is inert.
:::

::: solution exr:ramk-cbrt7
Let $\theta = \sqrt[3]{7}$. The discriminant of $x^3 - 7$ is $-27 \cdot 49$, so only $3$ and $7$ can divide the index. By @ex:ramk-criterion-pure $3$ does not, since $7 \not\equiv 0, 1, 8 \pmod 9$. For $p = 7$ we have $f(x) = x^3 + 7 \cdot (-1)$, and $x$ does not divide $u(x) = -1$. So the index is $1$. Now

- $x^3 - 7 \equiv (x + 1)(x^2 + x + 1) \pmod 2$, so $(2) = (2, \theta + 1)(2, \theta^2 + \theta + 1)$ with norms $2$ and $4$;
- $x^3 - 7 \equiv (x + 2)^3 \pmod 3$, so $(3) = (3, \theta + 2)^3$;
- $x^3 - 7 \equiv (x + 2)(x^2 + 3x + 4) \pmod 5$, and the discriminant $-7 \equiv 3$ of the second factor is not a square, so $(5)$ is a product of primes of norms $5$ and $25$;
- $x^3 - 7 \equiv x^3 \pmod 7$, so $(7) = (7, \theta)^3 = (\theta)^3$.
:::

::: solution exr:ramk-cbrt10
With $\theta^3 = 10$ one computes $b^2 = (7 + 4\theta + \theta^2)/3$ and $b^3 = (19 + 7\theta + 4\theta^2)/3$. So $b^3 - b^2 - 3b - 3 = 0$, because the coefficients of $\theta$ and $\theta^2$ cancel and $\frac{19 - 7}{3} - 1 - 3 = 0$. The number $b$ is not rational, so its degree is $3$, and $x^3 - x^2 - 3x - 3$ is its minimal polynomial. Modulo $3$ it is $x^2(x - 1)$. Since the index of $b$ is $1$,
$$ (3) = (3, b)^2(3, b - 1) . $$
So $3$ is ramified, but not totally ramified. The factorization $x^3 - 10 \equiv (x - 1)^3$ says nothing about this, because $3$ divides the index of $\theta$.
:::

::: solution exr:ramk-tower
Let $\mathfrak{a}$ be a fractional ideal of $L$, and let $T = \operatorname{Tr}_{L/K}(\mathfrak{a})$, an $\mathcal{O}_K$-module. A fractional ideal is contained in $\mathfrak{D}_{L/F}^{-1}$ exactly when its traces are in $\mathcal{O}_F$, because it is closed under multiplication by $\mathcal{O}_L$. The same holds for $L/K$ and $K/F$. The trace is transitive and linear over $K$. So the following are equivalent:

- $\mathfrak{a} \subseteq \mathfrak{D}_{L/F}^{-1}$;
- $\operatorname{Tr}_{K/F}(T) \subseteq \mathcal{O}_F$;
- $T \subseteq \mathfrak{D}_{K/F}^{-1}$;
- $\mathfrak{D}_{K/F}T \subseteq \mathcal{O}_K$;
- $\operatorname{Tr}_{L/K}(\mathfrak{D}_{K/F}\mathfrak{a}) \subseteq \mathcal{O}_K$;
- $\mathfrak{D}_{K/F}\mathfrak{a} \subseteq \mathfrak{D}_{L/K}^{-1}$;
- $\mathfrak{a} \subseteq (\mathfrak{D}_{L/K} \cdot \mathfrak{D}_{K/F}\mathcal{O}_L)^{-1}$.

(If $T = 0$, then all of them hold.) So the two fractional ideals $\mathfrak{D}_{L/F}^{-1}$ and $(\mathfrak{D}_{L/K} \cdot \mathfrak{D}_{K/F}\mathcal{O}_L)^{-1}$ contain the same fractional ideals, and they are equal.

For $F = \mathbb{Q}$ we take norms. By @thm:ramk-different-norm and @cor:ramk-norm-extension,
$$ \lvert d_L \rvert = \operatorname{N}\mathfrak{D}_L = \operatorname{N}\mathfrak{D}_{L/K} \cdot (\operatorname{N}\mathfrak{D}_K)^{[L : K]} = \operatorname{N}\mathfrak{D}_{L/K} \cdot \lvert d_K \rvert^{[L : K]} . $$
The norm of the ideal $\mathfrak{D}_{L/K}$ is a positive integer, so $d_K^{[L : K]}$ divides $d_L$.
:::

::: solution exr:ramk-composite
Let $N$ be a Galois extension of $\mathbb{Q}$ that contains $KL$, with the group $G$, and let $H_K$ and $H_L$ be the subgroups that fix $K$ and $L$. Let $\mathfrak{P}$ be a prime of $N$ over $p$. By @prop:ramk-split-subfield, $D(\mathfrak{P}) \subseteq H_K$ and $D(\mathfrak{P}) \subseteq H_L$. The intersection $H_K \cap H_L$ is the group that fixes $KL$. So $D(\mathfrak{P}) \subseteq \operatorname{Gal}(N/KL)$ for every $\mathfrak{P}$ over $p$, and the same proposition says that $p$ splits completely in $KL$.
:::

::: solution exr:ramk-i-sqrt5
By @exr:ramk-composite and @chk:ramk-efg, $p$ splits completely in $L = \mathbb{Q}(i, \sqrt5)$ exactly when it does in $\mathbb{Q}(i)$ and in $\mathbb{Q}(\sqrt5)$. This means $p \equiv 1 \pmod 4$ and $p \equiv \pm 1 \pmod 5$, that is, $p \equiv 1, 9 \pmod{20}$.

For $p = 2$ we have $e = f = 2$, $g = 1$, and for $p = 5$ we have $e = g = 2$, $f = 1$ (@chk:ramk-galois). Every other prime is unramified, because $d_L = 400$. Its decomposition group is cyclic, and the group of $L$ is a product of two groups of order $2$. So if $p$ does not split completely, then $f = 2$ and $g = 2$. An inert prime would have a cyclic decomposition group of order $4$, and there is none.
:::

::: solution exr:ramk-eisenstein
1. Let $a^n = -(c_{n-1}a^{n-1} + \dots + c_1a + c_0)$, where $p$ divides all $c_i$ and $p^2 \nmid c_0$. Let $\mathfrak{p}$ be a prime of $K$ over $p$, with the valuation $v$ and the ramification index $e = v(p)$. Then $a^n \in p\mathcal{O}_K$, so $v(a) \geq 1$. We have $v(c_0) = e$, and $v(c_ia^i) \geq e + i\,v(a) > e$ for $i \geq 1$. So $n\,v(a) = v(a^n) = e$. Since $e \leq n$, we get $e = n$ and $v(a) = 1$. So $p$ is totally ramified.
2. The norm of $a\mathcal{O}_K = \mathfrak{p}\mathfrak{b}$, where $\mathfrak{p} \nmid \mathfrak{b}$, is $p \cdot \operatorname{N}\mathfrak{b}$, and $p \nmid \operatorname{N}\mathfrak{b}$, because $\mathfrak{p}$ is the only prime over $p$. So $p$ divides $\operatorname{N}(a)$ exactly once. Let $g(x)$ be the characteristic polynomial of the multiplication by $a$ on $K$. Its reduction is the characteristic polynomial of the multiplication by $a$ on $\mathcal{O}_K/p\mathcal{O}_K = \mathcal{O}_K/\mathfrak{p}^n$. This map is nilpotent, since $a^n \in \mathfrak{p}^n$. So $\bar g(x) = x^n$, and $p$ divides all coefficients of $g(x)$ after the first. The constant term is $\pm\operatorname{N}(a)$. So $g(x)$ is Eisenstein at $p$. It is irreducible with the root $a$, so it is the minimal polynomial of $a$, and $[\mathbb{Q}(a) : \mathbb{Q}] = n$.
:::

::: solution exr:ramk-decomposition
1. If $\sigma \notin D$, then $\sigma\mathfrak{P} \neq \mathfrak{P}$. So by the Chinese remainder theorem there is $a \in \mathcal{O}_L$ in the class $\bar a$ modulo $\mathfrak{P}$ with $a \in \sigma\mathfrak{P}$ for all $\sigma \notin D$. The polynomial $h(x) = \prod_{\sigma \in G}(x - \sigma(a))$ has coefficients in $\mathcal{O}_K$. For $\sigma \notin D$ also $\sigma^{-1} \notin D$, so $a \in \sigma^{-1}\mathfrak{P}$ and $\sigma(a) \in \mathfrak{P}$. Let $m$ be the number of these $\sigma$. Modulo $\mathfrak{P}$ we have $\bar h(x) = x^m\prod_{\sigma \in D}(x - \bar\sigma(\bar a))$, where $\bar\sigma$ is the action of $\sigma$ on $\ell$. The coefficients of $\bar h(x)$ are in $k$, and $\bar a$ is a root. Let $\gamma \in \operatorname{Gal}(\ell/k)$. Then $\gamma(\bar a)$ is a root too, and it is not $0$. So $\gamma(\bar a) = \bar\sigma(\bar a)$ for some $\sigma \in D$. Since $\bar a$ generates $\ell^\times$, $\gamma = \bar\sigma$. So the homomorphism is surjective.

   The orbit of $\mathfrak{P}$ has $g$ elements, so $\lvert D \rvert = \lvert G \rvert/g = ef$. The group $\operatorname{Gal}(\ell/k)$ is cyclic of order $f$, and the kernel is $I$. So $D/I$ is cyclic of order $f$, and $\lvert I \rvert = e$.

2. The group of $L/L^D$ is $D$. It permutes the primes of $L$ over $\mathfrak{P} \cap L^D$ transitively, and it fixes $\mathfrak{P}$. So $\mathfrak{P}$ is the only one. Let $e'$ and $f'$ belong to $\mathfrak{P}$ over $\mathfrak{P} \cap L^D$. Then $e'f' = \lvert D \rvert = ef$. By @eq:ramk-tower-ef $e'$ divides $e$ and $f'$ divides $f$. So $e' = e$ and $f' = f$, and the numbers of $\mathfrak{P} \cap L^D$ over $\mathfrak{p}$ are $1$ and $1$.

3. Let $\ell'$ be the residue field of $\mathfrak{P} \cap L^I$. The group of $L/L^I$ is $I$, and it is also the decomposition group and the inertia group of $\mathfrak{P}$ in this extension. By part 1, $I \to \operatorname{Gal}(\ell/\ell')$ is surjective. But every element of $I$ acts as the identity on $\ell$. So $\ell = \ell'$, and $\mathfrak{P}$ has the residue degree $1$ over $\mathfrak{P} \cap L^I$. Its ramification index is $\lvert I \rvert = e = [L : L^I]$, so $\mathfrak{P} \cap L^I$ is totally ramified in $L$. With part 2 and @eq:ramk-tower-ef, $\mathfrak{P} \cap L^I$ has the numbers $1$ and $f$ over $\mathfrak{P} \cap L^D$. Since $[L^I : L^D] = \lvert D \rvert/\lvert I \rvert = f$, the prime $\mathfrak{P} \cap L^D$ is inert in $L^I$.
:::

::: solution exr:ramk-unramified
1. We have $L = \mathbb{Q}(i, \sqrt5)$ and $d_L = 400$, so a prime over $p \neq 2, 5$ is unramified over $\mathbb{Q}$, and also over $K$. Let $\mathfrak{P}$ be a prime of $L$ over $2$. Since $2$ is unramified in $\mathbb{Q}(\sqrt5)$, the ramification index of $\mathfrak{P}$ over $2$ is at most $[L : \mathbb{Q}(\sqrt5)] = 2$. But it is already $2$ in $K$. So it is $1$ from $K$ to $L$. For $5$ use $\mathbb{Q}(i)$ in the same way.
2. The norms on $K$ are $x^2 + 5y^2$. A prime of norm $2$, $3$ or $7$ is not principal, because $x^2 + 5y^2$ is none of these numbers. The primes $2$, $3$ and $7$ are inert in $\mathbb{Q}(\sqrt5)$, so every prime of $L$ over them has an even residue degree. In $K$ their primes have residue degree $1$. So these primes of $K$ are inert in $L$.

   The other primes are principal. They are $(\sqrt{-5})$, $(11)$ and the two primes $(3 \pm 2\sqrt{-5})$ over $29$. The prime $5$ splits in $\mathbb{Q}(i)$, so $L$ has at least two primes over it, and $(\sqrt{-5})$ splits completely. The prime $11$ splits in $\mathbb{Q}(\sqrt5)$, so $(11)$ splits completely in $L$. The prime $29$ is $9$ modulo $20$ and splits completely in $L$ (@exr:ramk-i-sqrt5), and so do its factors in $K$.
:::

::: solution exr:ramk-frobenius-23
1. By @prop:ramk-cycles we count the roots modulo $p$. There is none for $p = 2, 3, 13, 29, 31$. So the polynomial is irreducible, the cycle length is $3$, and $f = 3$, $g = 2$ in $L$. For $p = 5, 7, 11, 17, 19$ there is exactly one root, $2$, $5$, $6$, $5$ and $6$. So a Frobenius element is a transposition, and $f = 2$, $g = 3$.
2. The number $f$ is even exactly when the Frobenius elements are transpositions, that is, odd permutations. The square root of the discriminant is the product of the differences $a_i - a_j$ for $i < j$, and an odd permutation changes its sign. So $f$ is even exactly when the Frobenius element of $p$ on $\mathbb{Q}(\sqrt{-23})$ is not $1$. By @thm:ramk-reciprocity with $q = 23$ and $q^* = -23$ this means that $p$ is not a square modulo $23$. This also holds for $p = 2$, by the proof of the theorem. The squares modulo $23$ are $1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18$, and they contain $2$, $3$, $13$, $29 \equiv 6$ and $31 \equiv 8$.
3. In the cubic field $(23) = \mathfrak{p}^2\mathfrak{q}$ (@chk:ramk-discriminant). So $e$ is even and $g \geq 2$. From $efg = 6$ we get $e = 2$, $f = 1$ and $g = 3$.
:::

::: solution exr:ramk-three-quadratics
None of $13$, $17$ and $221 = 13 \cdot 17$ is a square in $\mathbb{Q}$, so there is no rational root. For $p = 2$ take $x = 1$. Modulo $13$ we have $17 \equiv 2^2$, and modulo $17$ we have $13 \equiv 8^2$. For another $p$, if $13$ and $17$ are not squares modulo $p$, then their product $221$ is a square, because the Legendre symbol is multiplicative.

Let $L = \mathbb{Q}(\sqrt{13}, \sqrt{17})$. Its group has order $4$ and is not cyclic. An unramified prime has a cyclic decomposition group $D$, so $\lvert D \rvert \leq 2$. The ramified primes are $13$ and $17$. For them $\lvert D \rvert = ef = 2$, since $13$ splits in $\mathbb{Q}(\sqrt{17})$ and $17$ splits in $\mathbb{Q}(\sqrt{13})$. So the field $L^D$ contains one of $\mathbb{Q}(\sqrt{13})$, $\mathbb{Q}(\sqrt{17})$ and $\mathbb{Q}(\sqrt{221})$, and $p$ splits in it by @prop:ramk-split-subfield. This gives a root of one of the three factors.
:::

::: solution exr:ramk-infinitely-many
Let $L$ be the Galois closure of $K$, and $L = \mathbb{Q}(a)$ with an integer $a$ and its minimal polynomial $f(x)$.

*A prime $p$ that divides some value $f(m)$ and does not divide $\operatorname{disc} f$ splits completely in $K$.* Such a $p$ does not divide the index of $a$, and $p$ is unramified. The polynomial $\bar f(x)$ has a root, so some prime of $L$ over $p$ has $f = 1$. By @thm:ramk-transitive all of them have $e = f = 1$. So $p$ splits completely in $L$, and then in $K$.

*Infinitely many primes divide values of $f(x)$.* If $f(0) = 0$, then $f(x) = x$, and this is clear. Otherwise let $c = f(0)$, and suppose that only $p_1, \dots, p_s$ divide values. Let $P$ be their product. Then $f(cPt) = c\,(1 + P\,w(t))$, where $w(t)$ is a polynomial with integer coefficients that is not constant. For a large integer $t$ the number $1 + P\,w(t)$ is not $\pm 1$. It has a prime divisor, and this is none of the $p_i$. This is a contradiction. Only finitely many primes divide $\operatorname{disc} f$, so the claim follows.
:::

::: solution exr:ramk-root-everywhere
1. If $p = 3$, then $1$ is a root of $x^2 + x + 1$. If $p \equiv 1 \pmod 3$, then $\mathbb{F}_p^\times$ has an element of order $3$, and this is a root of $x^2 + x + 1$. If $p \equiv 2 \pmod 3$, then cubing is a bijection of $\mathbb{F}_p$, and $x^3 = 2$ has a solution. There is no rational root.
2. First we simplify $f$. If $c$ is the leading coefficient and $n$ the degree, then $c^{n-1}f(x/c)$ is monic with integer coefficients. If $r$ is a root of $f$ modulo $p$, then $cr$ is a root of the new polynomial, and no root is rational. We may also remove repeated irreducible factors. So let $f$ be monic with distinct roots, with the splitting field $L$ and the group $G$. For $\sigma \in G$ there is by Chebotarev's theorem a prime $p \nmid \operatorname{disc} f$ with $\sigma$ in its Frobenius class. Since $f$ has a root modulo $p$, it has a factor of degree $1$. By @prop:ramk-cycles $\sigma$ has a cycle of length $1$.
3. Let $f$ be as in 2. If $f$ is irreducible of degree $n \geq 2$, then $G$ is transitive on the roots. By Burnside's lemma (A3, @thm:act-burnside) an element of $G$ has $1$ fixed root on average. The identity has $n > 1$, so some element has none. This contradicts 2. So $f$ is reducible, and it has no factor of degree $1$. In degree $2$ and $3$ this is impossible, and in degree $4$ there are two different factors of degree $2$. Let $H_1$ and $H_2$ be the subgroups of $G$ that fix the roots of the first and of the second factor. They are proper subgroups. An element of $G$ that fixes one root of a quadratic factor fixes both. So by 2 every element of $G$ is in $H_1$ or in $H_2$. A group is not the union of two proper subgroups: take $\sigma \notin H_1$ and $\tau \notin H_2$. Then $\sigma \in H_2$ and $\tau \in H_1$, and $\sigma\tau$ is in neither. So the degree is at least $5$.
:::

::: solution exr:ramk-compute-23
There are $1229$ primes below $10000$, so $1228$ remain. The function `Frobenius` of @alg:ramk-frobenius gives

| shape | primes | share | predicted |
| --- | --- | --- | --- |
| splits completely | 193 | 0.1572 | 0.1667 |
| norms $p$ and $p^2$ | 627 | 0.5106 | 0.5000 |
| inert | 408 | 0.3322 | 0.3333 |

The group is $S_3$, because the discriminant $-23$ is not a square. The first five primes that split completely are $59$, $101$, $167$, $173$ and $211$.
:::

::: solution exr:ramk-lean
The product of two ideals with one generator is generated by the product of the generators. For the second part, $(2 + i) = (2 - i)$ would give $2 + i = (2 - i)c$. The real and the imaginary part of $c = a + bi$ satisfy $2 = 2a + b$ and $1 = 2b - a$. So $5a = 3$, which is impossible, and `omega` finds this.

```lean
import Mathlib

example :
    Ideal.span {(5 : GaussianInt)} =
        Ideal.span {(⟨2, 1⟩ : GaussianInt)} *
          Ideal.span {(⟨2, -1⟩ : GaussianInt)} ∧
      Ideal.span {(⟨2, 1⟩ : GaussianInt)} ≠
        Ideal.span {(⟨2, -1⟩ : GaussianInt)} := by
  constructor
  · rw [Ideal.span_singleton_mul_span_singleton]
    congr 2
  · intro h
    have h1 : (⟨2, 1⟩ : GaussianInt) ∈
        Ideal.span {(⟨2, -1⟩ : GaussianInt)} :=
      h ▸ Ideal.mem_span_singleton_self _
    obtain ⟨c, hc⟩ := Ideal.mem_span_singleton.mp h1
    have hre := congrArg Zsqrtd.re hc
    have him := congrArg Zsqrtd.im hc
    simp only [Zsqrtd.re_mul, Zsqrtd.im_mul] at hre him
    omega
```
:::
