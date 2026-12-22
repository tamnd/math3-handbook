---
title: Solutions
---

## Check yourself

::: answer chk:cyfd-opening
1. $x^3 + y^3 = (x + y)(x + \zeta_3 y)(x + \zeta_3^2 y)$. For $x = 2$, $y = 1$ the first factor is $3$, and the product of the other two is $4 - 2 + 1 = 3$. The product is $9 = 8 + 1$.
2. For $T = -x/y$ we get $T^p - 1 = -\frac{x^p}{y^p} - 1$ only for odd $p$. The formula $x^p - y^p = \prod_i(x - \zeta^i y)$ holds for every $p$.
3. The number $-4$ is $-1 \cdot 2^2$, and the unit $-1$ is not a square in $\mathbb{Z}$. The correct conclusion is that each factor is a unit times a square.
:::

::: answer chk:cyfd-integers
1. For $n = 16$ it is $\frac{16^8}{2^8} = 2^{24} = 16777216$. For $n = 20$ it is $\frac{20^8}{2^8 \cdot 5^2} = 4000000$. Both signs are $+$, since $\varphi(n)/2 = 4$.
2. Yes. $\zeta_5 + \zeta_5^4 = 2\cos\frac{2\pi}{5} = \frac{\sqrt5 - 1}{2}$, so the number is $1 + \zeta_5 + \zeta_5^4$.
3. The lemma needs that one of the coefficients is $0$. Here all are $1$, and the sum is $0$.
:::

::: answer chk:cyfd-splitting
1. For $p = 2$: $e = 2$, $f = 4$, $g = 1$. For $p = 3$ and $p = 7$: $e = 1$, $f = 4$, $g = 2$. For $p = 5$: $e = 4$, $f = 1$, $g = 2$.
2. This field belongs to $H = \{1, -1\}$. So these are the primes $p \equiv \pm1 \pmod 7$.
3. The order of $7$ modulo $5$ is $4$, so the only prime over $7$ has the norm $7^4$. An element of norm $7$ would generate a prime of norm $7$.
:::

::: answer chk:cyfd-units
1. $u/\bar u = \zeta_7$, and $2r \equiv 1 \pmod 7$ gives $r = 4$. Then $\varepsilon = \zeta_7^{-4} + \zeta_7^{-3} = \zeta_7^3 + \zeta_7^4 = 2\cos\frac{6\pi}{7}$.
2. No. The quotient $\lambda/\bar\lambda$ is $-\zeta$, and this is not a power of $\zeta$. The lemma is about units, and $\lambda$ is not a unit.
3. $u = \zeta_5(1 + \zeta_5)$ and $u/\bar u = \zeta_5^3$. So $r = 4$ and $\varepsilon = \zeta_5^{-3} + \zeta_5^{-2} = \zeta_5^2 + \zeta_5^3 = -\frac{1 + \sqrt5}{2}$.
:::

::: answer chk:cyfd-regular
1. The quotient $\frac{5 + \zeta_3}{3}$ is near $2$, and the remainder is $5 + \zeta_3 - 6 = -\lambda$. Since $\lambda$ divides $3$, a greatest common divisor is $\lambda = 1 - \zeta_3$.
2. The order of the class of $\mathfrak{a}$ divides $23$ and $3$, so it is $1$.
3. In the last step. The ideal $\mathfrak{p}^{11}$ is principal exactly when the order $3$ of its class divides $11$.
:::

::: answer chk:cyfd-first-case
1. By Fermat's little theorem $x^p \equiv x \pmod p$, so the congruence modulo $p$ is $x + y \equiv z$. It has the solution $1 + 1 \equiv 2$ with $p \nmid xyz$.
2. In Step 1, to see that the three numbers are not all equal modulo $p$ and that $p \nmid x + y$, and in Step 5 for $k = 0$ and $k \geq 2$.
3. For $x = y = 1$ the numbers $1 + \zeta^i$ with $i \neq 0$ are units, so there is no common factor. For $x = 2$, $y = 3$ we have $2 + 3\zeta^i = 5 - 3(1 - \zeta^i)$, and all five numbers are divisible by $\lambda$.
:::

::: answer chk:cyfd-exponent-three
1. $x + y = 9$ has $v = 4$. The norm of $1 + 8\omega$ is $1 - 8 + 64 = 57 = 3 \cdot 19$, so $v = 1$, and the same is true for the conjugate $1 + 8\omega^2$. The sum is $6 = v(513)$, since $513 = 27 \cdot 19$.
2. The descent leads from $u = 1$ to an equation with another unit $u_1$. If the theorem were only about $u = 1$, then the new equation would not be a counterexample to it.
3. Modulo $9$ the left side is $0$ or $\pm2$, and the right side is $\pm3$. The differences are $\pm3$, $\pm1$ and $\pm5$, and $9$ divides none of them.
:::

::: answer chk:cyfd-criterion
1. Modulo $7$ we have $B_1 = -\frac12 = 3$. For $k = 2$ the equation is $1 + 3B_1 + 3B_2 = 0$, so $3B_2 = -10 = 4$ and $B_2 = 6$. With $B_3 = 0$ the equation for $k = 4$ is $1 + 5B_1 + 10B_2 + 5B_4 = 0$. So $5B_4 = -76 = 1$ and $B_4 = 3$. Neither class is $0$, so $7$ is regular.
2. It is irregular, because $16 \leq 3617 - 3$.
3. For $11$ we need $B_2, \dots, B_8$, whose numerators are $\pm1$. For $13$ we need also $B_{10}$ with the numerator $5$. The number $B_{12}$ is not needed.
:::

::: answer chk:cyfd-jacobi
1. The powers $3^0, \dots, 3^5$ are $1, 3, 2, 6, 4, 5$. So $\chi = 1$ at $1, 6$, $\chi = \omega$ at $3, 4$ and $\chi = \omega^2$ at $2, 5$. The products $\chi(t)\chi(1 - t)$ for $t = 2, 3, 4, 5, 6$ are $\omega^2, 1, \omega^2, 1, \omega^2$. The sum is $2 + 3\omega^2 = -1 - 3\omega$, with the norm $1 - 3 + 9 = 7$.
2. $244 = 1^2 + 27 \cdot 3^2$ and $1 \equiv 1 \pmod 3$. So $A = 1$ and $\lvert B \rvert = 3$, and there are $61 - 2 + 1 = 60$ points.
3. $11 \equiv 2 \pmod 3$, so there are $11$ points.
:::

::: answer chk:cyfd-after
1. The exponents $\lfloor 2a/5 \rfloor$ are $0, 0, 1, 1$. We have $\sigma_3^{-1} = \sigma_2$ and $\sigma_4^{-1} = \sigma_4$. So the ideal is $\sigma_2(\mathfrak{a})\sigma_4(\mathfrak{a})$.
2. The exponents are $0$ and $1$, so it is $\sigma_2(\mathfrak{a}) = \bar{\mathfrak{a}}$. All ideals of $\mathbb{Z}[\zeta_3]$ are principal, so this is no new information.
3. The indices are $k = 62$ and $k = 110$, so the groups are $C_{95}$ and $C_{47}$. The theorem says nothing about $C_i$ with even $i$.
:::

## Exercises

::: solution exr:cyfd-norm-seven
The conjugates of $1 - \zeta_7$ are $1 - \zeta_7^a$ for $1 \leq a \leq 6$, and these are the numbers $1 - r$ for the roots $r$ of $\Phi_7(x) = 1 + x + \dots + x^6$. So the norm is $\Phi_7(1) = 7$. Each quotient $\frac{1 - \zeta_7^a}{1 - \zeta_7}$ is a unit by @eq:cyfd-ratio. So $7 = \prod_a(1 - \zeta_7^a)$ is a unit times $(1 - \zeta_7)^6$.
:::

::: solution exr:cyfd-disc-fifteen
Here $\varphi(15) = 8$. The formula gives $\frac{15^8}{3^{8/2} \cdot 5^{8/4}} = \frac{3^8 \cdot 5^8}{3^4 \cdot 5^2} = 3^4 \cdot 5^6 = 81 \cdot 15625 = 1265625$ with the sign $(-1)^4 = 1$. The second way uses $\mathbb{Q}(\zeta_3)$ with the discriminant $-3$ and the degree $2$, and $\mathbb{Q}(\zeta_5)$ with the discriminant $125$ and the degree $4$. So the discriminant is $(-3)^4 \cdot 125^2 = 81 \cdot 15625$. The ramified primes are $3$ and $5$.
:::

::: solution exr:cyfd-split-five
The order of $2$ modulo $5$ is $4$, so $2$ is inert, and the only prime over it is $(2)$ with the norm $16$. Since $11 \equiv 1 \pmod 5$, the prime $11$ splits completely, into four primes of norm $11$. By @ex:cyfd-factor-five the element $2 + \zeta_5$ has the norm $11$. So its conjugates $2 + \zeta_5$, $2 + \zeta_5^2$, $2 + \zeta_5^3$ and $2 + \zeta_5^4$ generate primes of norm $11$. The Galois group acts transitively on the four primes, so each prime occurs once.
:::

::: solution exr:cyfd-forty-nine
We have $1 + 2^7 = 129 = 2 \cdot 49 + 31$ and $3^7 = 2187 = 44 \cdot 49 + 31$. So the equation $x^7 + y^7 = z^7$ has the solution $(1, 2, 3)$ modulo $49$, and $7 \nmid 1 \cdot 2 \cdot 3$. A congruence modulo $49$ therefore cannot give a contradiction, as it does modulo $9$ and $25$ for the exponents $3$ and $5$.
:::

::: solution exr:cyfd-one-plus-zeta
Let $\zeta = \zeta_n$. We have $1 + \zeta = \frac{1 - \zeta^2}{1 - \zeta}$. Since $n$ is odd, $\zeta = (\zeta^2)^{(n+1)/2}$. So the inverse $\frac{1 - \zeta}{1 - \zeta^2} = 1 + \zeta^2 + \dots + \zeta^{2 \cdot \frac{n-1}{2}}$ is also in $\mathbb{Z}[\zeta]$.

Let $r = \frac{n+1}{2}$. Then $1 + \zeta = \zeta^r(\zeta^{-r} + \zeta^{1-r})$, and $1 - r \equiv r \pmod n$. So the second factor is $\zeta^r + \zeta^{-r}$, a real number.

For even $n$ we write $1 + \zeta_n = 1 - (-\zeta_n)$. If $4 \mid n$, then $-\zeta_n$ has the order $n$. If $n = 2m$ with odd $m$, then it has the order $m$. By @lem:cyfd-lambda and @exr:cyfd-one-minus-zeta the number $1 - \xi$ for a root of unity $\xi$ of order $j > 1$ is a unit exactly when $j$ is not a prime power. So $1 + \zeta_n$ is not a unit exactly for $n = 2$ (where it is $0$), for $n = 2^k$ with $k \geq 2$, and for $n = 2q$ with a power $q > 1$ of an odd prime.
:::

::: solution exr:cyfd-one-minus-zeta
We have $\frac{x^n - 1}{x - 1} = \prod_{d \mid n,\, d > 1}\Phi_d(x)$, and for $x = 1$ this gives $n = \prod_{d \mid n,\, d > 1}\Phi_d(1)$. If $d = p^i$ is a prime power, then $\Phi_d(1) = p$. For each prime $p$ that divides $n$ exactly $a$ times, there are $a$ such divisors $d = p, \dots, p^a$. So the prime powers give together the factor $n$. Hence the product of $\Phi_d(1)$ over all other divisors is $1$. These numbers are integers, so each of them is $\pm1$. If $n$ is not a prime power, then $\operatorname{N}(1 - \zeta_n) = \Phi_n(1) = \pm1$, and $1 - \zeta_n$ is a unit by @prop:nrmd-units.
:::

::: solution exr:cyfd-discriminant
1. By @thm:cyfd-integers and @prop:nrmd-power-basis the absolute value of the discriminant is $\lvert\operatorname{N}(\Phi_q'(\zeta_q))\rvert$. The equation gives $\lvert\operatorname{N}(\Phi_q'(\zeta_q))\rvert = \frac{q^m}{\lvert\operatorname{N}(\zeta_q^{q/p} - 1)\rvert}$. The number $\zeta_q^{q/p} = \zeta_p$ is a primitive $p$-th root of unity. Its field $\mathbb{Q}(\zeta_p)$ has the degree $p - 1$, and the norm of $\zeta_p - 1$ from this field is $\pm p$. The degree of $\mathbb{Q}(\zeta_q)$ over it is $\frac{m}{p-1} = \frac qp$. So the norm from $\mathbb{Q}(\zeta_q)$ is $\pm p^{q/p}$.
2. By part 1 and $\frac qp = \frac{\varphi(q)}{p-1}$ the absolute value is right for prime powers $q > 2$. It is also right for $q = 2$, where both sides are $1$. Now let $n = qm$ as in the proof of @thm:cyfd-integers. The discriminant is $d_K^{\varphi(m)}d_L^{\varphi(q)}$. With $\varphi(q)\varphi(m) = \varphi(n)$ its absolute value is
$$ \frac{q^{\varphi(n)}}{p^{\varphi(n)/(p-1)}} \cdot \frac{m^{\varphi(n)}}{\prod_{\ell \mid m}\ell^{\varphi(n)/(\ell-1)}} = \frac{n^{\varphi(n)}}{\prod_{\ell \mid n}\ell^{\varphi(n)/(\ell-1)}} , $$
where $\ell$ runs over primes. For $n \geq 3$ the field has no real embedding, because no conjugate of $\zeta_n$ is real. So $r_2 = \frac{\varphi(n)}{2}$, and @prop:nrmd-sign gives the sign.
:::

::: solution exr:cyfd-small-units
1. The four numbers $\lvert\sigma_a(x)\rvert^2$ are positive, and their product is $\operatorname{N}(x)^2 \geq 1$. The arithmetic mean is at least the geometric mean, so $\frac{T(x)}{4} \geq 1$.
2. By Section 4 the units are $u = \pm\zeta_5^j\gamma^k$ with $\gamma = \frac{1 + \sqrt5}{2}$. The conjugates $\sigma_1, \sigma_4$ fix $\gamma$, and $\sigma_2, \sigma_3$ send it to $-\gamma^{-1}$. So $T(u) = 2(\gamma^{2k} + \gamma^{-2k})$. For $k = 0$ this is $4$. For $k = \pm1$ it is $2 \cdot 3 = 6$, because $\gamma^2 + \gamma^{-2} = (\gamma - \gamma^{-1})^2 + 2 = 3$. For $k = \pm2$ it is $2(3^2 - 2) = 14$, and for larger $\lvert k \rvert$ it is larger. So the units with $T(u) < 14$ are $\pm\zeta_5^j$, $\pm\zeta_5^j\gamma$ and $\pm\zeta_5^j\gamma^{-1}$. There are $30$ of them.
:::

::: solution exr:cyfd-eleven
1. If $11 \nmid a$, then $(a^5)^2 = a^{10} \equiv 1 \pmod{11}$, so $a^5 \equiv \pm1$. Suppose that $11 \nmid xyz$. Then $x^5 + y^5$ is $0$ or $\pm2$ modulo $11$, and $z^5$ is $\pm1$. This is impossible.
2. If $29 \nmid a$, then $a^7$ is a root of $t^4 = 1$ in $\mathbb{F}_{29}$. Since $12^2 = 144 \equiv -1$, the roots are $\pm1$ and $\pm12$. The sums of two of them are $0$, $\pm2$, $\pm11$, $\pm13$ and $\pm24$, and $24 \equiv -5$. None of these is $\pm1$ or $\pm12$ modulo $29$.
:::

::: solution exr:cyfd-b32
1. $37 \cdot 208360028141 = 7709321041217$, and $32 \leq 37 - 3$. By Kummer's criterion $37$ is irregular.
2. For $17$ we need the numerators of $B_2, \dots, B_{14}$, which are $\pm1$, $5$, $-691$ and $7$. We have $691 = 40 \cdot 17 + 11$, so $17$ divides none of them. For $19$ we need also $3617 = 190 \cdot 19 + 7$, and $691 = 36 \cdot 19 + 7$. For $23$ we need the numerators up to $B_{20}$. The remainders of $691$, $3617$, $43867$ and $174611$ modulo $23$ are $1$, $6$, $6$ and $18$. None is $0$, so all three primes are regular.
3. The criterion uses the indices up to $p - 3 = 34$. For $k = p - 1 = 36$ the coefficient $k + 1 = 37$ in @eq:cyfd-bernoulli is $0$ modulo $37$, and by the theorem of von Staudt and Clausen $37$ divides the denominator of $B_{36}$.
:::

::: solution exr:cyfd-euclidean-five
1. If we add the term $a = 0$, then $\sum_{a=0}^{4}\bigl\lvert\sum_i x_i\zeta_5^{ai}\bigr\rvert^2 = \sum_{i,j}x_ix_j\sum_{a=0}^{4}\zeta_5^{a(i-j)} = 5\sum_i x_i^2$. The term for $a = 0$ is $(\sum_i x_i)^2$. So $T(x) = 5\sum x_i^2 - (\sum x_i)^2$. In this expression each $x_i^2$ has the coefficient $4$ and each $x_ix_j$ with $i < j$ the coefficient $-2$. This is $\sum_{i<j}(x_i - x_j)^2$.
2. Put the fractional parts of the $x_i$ on a circle of length $1$. The five points divide the circle into five gaps, and one gap has at least the length $\frac15$. Cut the circle in this gap. Then all points are in an interval of length at most $\frac45$ on the line, and they differ from the $x_i$ by integers.
3. A change of the $x_i$ by integers changes $x$ by an element $\kappa$ of $\mathbb{Z}[\zeta_5]$. The function $\sum_{i<j}(x_i - x_j)^2$ is convex in each variable, so on the interval it is largest when each $x_i$ is one of the two ends. With $k$ points at one end the sum is $k(5 - k)\frac{16}{25} \leq 6 \cdot \frac{16}{25} = \frac{96}{25}$. By the inequality of the arithmetic and geometric means
$$ \lvert\operatorname{N}(x - \kappa)\rvert = \Bigl(\prod_{a=1}^{4}\lvert\sigma_a(x - \kappa)\rvert^2\Bigr)^{1/2} \leq \Bigl(\frac{T(x - \kappa)}{4}\Bigr)^2 \leq \Bigl(\frac{24}{25}\Bigr)^2 < 1 . $$
Every element of $\mathbb{Q}(\zeta_5)$ has the form $\sum x_i\zeta_5^i$. So for $\alpha, \beta \in \mathbb{Z}[\zeta_5]$ with $\beta \neq 0$ we take $x = \alpha/\beta$ and multiply by $\lvert\operatorname{N}(\beta)\rvert$. This is the division with remainder.
:::

::: solution exr:cyfd-jacobi
(a) $J(\chi_0, \chi_0) = \sum_t 1 = p$, and $J(\chi_0, \chi) = \sum_t\chi(1 - t) = 0$. The sum $J(\chi, \chi_0)$ is $\sum_t\chi(t) = 0$.

(b) The term for $t = 1$ is $0$. For $t \neq 1$ we have $\chi(t)\bar\chi(1 - t) = \chi\bigl(\frac{t}{1 - t}\bigr)$. The map $t \mapsto s = \frac{t}{1-t}$ is a bijection from $\mathbb{F}_p \setminus \{1\}$ to $\mathbb{F}_p \setminus \{-1\}$, with the inverse $s \mapsto \frac{s}{1+s}$. So the sum is $\sum_{s \neq -1}\chi(s) = 0 - \chi(-1)$.

For (c) and (d) let $\chi$ and $\psi$ be nontrivial. Then
$$ g(\chi)g(\psi) = \sum_{r \in \mathbb{F}_p}\Bigl(\sum_{s \in \mathbb{F}_p}\chi(s)\psi(r - s)\Bigr)\zeta_p^r . $$
For $r \neq 0$ we put $s = rt$, and the inner sum is $\chi(r)\psi(r)J(\chi, \psi)$. For $r = 0$ it is $\psi(-1)\sum_{s \neq 0}\chi(s)\psi(s)$.

(c) Let $\psi = \bar\chi$. For $r \neq 0$ the inner sum is $J(\chi, \bar\chi) = -\chi(-1)$, and for $r = 0$ it is $\chi(-1)(p - 1)$. Since $\sum_{r \neq 0}\zeta_p^r = -1$, the product is $\chi(-1) + \chi(-1)(p - 1) = \chi(-1)p$. Moreover $\overline{g(\chi)} = \sum_t\bar\chi(t)\zeta_p^{-t} = \chi(-1)g(\bar\chi)$, by the substitution $t \mapsto -t$. So $\lvert g(\chi)\rvert^2 = \chi(-1)^2p = p$.

(d) If $\chi\psi \neq \chi_0$, then the inner sum for $r = 0$ is $0$. So $g(\chi)g(\psi) = J(\chi, \psi)\sum_{r \neq 0}\chi(r)\psi(r)\zeta_p^r = J(\chi, \psi)g(\chi\psi)$. By (c) all three Gauss sums have the absolute value $\sqrt p$, so $\lvert J(\chi, \psi)\rvert = \sqrt p$.
:::

::: solution exr:cyfd-quadratic-subfield
1. The Galois group is cyclic of even order $p - 1$. So it has exactly one subgroup of index $2$, and there is exactly one quadratic subfield $E = \mathbb{Q}(\sqrt d)$ with a squarefree $d \neq 1$. A prime $\ell \neq p$ is unramified in $\mathbb{Q}(\zeta_p)$, so it is unramified in $E$. By @thm:ramk-discriminant only $p$ divides $d_E$. So $d_E$ is odd, and $d_E = d \equiv 1 \pmod 4$. The only prime factor of $d$ is $p$, so $d = p$ or $d = -p$. Exactly one of these two is $1$ modulo $4$, and it is $p^*$.
2. The group $(\mathbb{Z}/8\mathbb{Z})^\times$ is a product of two groups of order $2$, so it has three subgroups of index $2$. Only $2$ can ramify in the subfields. So $d$ has no odd prime factor, and $d$ is $-1$, $2$ or $-2$. Since there are three subfields, all three numbers occur. The subfields are $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$ and $\mathbb{Q}(\sqrt{-2})$.
:::

::: solution exr:cyfd-two-forms
1. We have $\operatorname{N}(x - y\omega) = x^2 + xy + y^2$. Modulo $3$ this is $(x - y)^2$, so it is $0$ or $1$. So a prime of this form is $3$ or is $1$ modulo $3$. Conversely, $3 = 1 + 1 + 1$. If $p \equiv 1 \pmod 3$, then $p$ splits completely in $\mathbb{Q}(\omega)$, and a prime over $p$ has the norm $p$. It is principal by @prop:cyfd-euclidean. Its generator $x - y\omega$ has the norm $p$.
2. If $p = x^2 + 3y^2$, then $p \equiv x^2 \pmod 3$. So $p = 3$ or $p \equiv 1 \pmod 3$. Conversely, $3 = 0^2 + 3 \cdot 1^2$. For $p \equiv 1 \pmod 3$ let $\alpha = a + b\omega$ have the norm $p$. Then $\omega\alpha = -b + (a - b)\omega$ and $\omega^2\alpha = (b - a) - a\omega$. The coefficients of $\omega$ are $b$, $a - b$ and $-a$. Their sum is $0$, so they are not all odd. Hence one of the three numbers is $c + 2e\omega = (c - e) + e\sqrt{-3}$ with integers $c$ and $e$. Its norm is $p = (c - e)^2 + 3e^2$.
:::

::: solution exr:cyfd-infinitely-many
1. For $n = 2k$ the formula gives $\lvert B_n \rvert = \frac{2 \cdot n!}{(2\pi)^n}\zeta(n) \geq \frac{2 \cdot n!}{(2\pi)^n}$, where $\zeta$ is the zeta function. So $\left\lvert\frac{B_n}{n}\right\rvert \geq \frac{2(n-1)!}{(2\pi)^n}$, and this goes to infinity, because the factorial grows faster than every power.
2. Let $M = 2(p_1 - 1)\cdots(p_s - 1)$. By part 1 there is a multiple $n$ of $M$ with $\left\lvert\frac{B_n}{n}\right\rvert > 1$. The numerator of $\frac{B_n}{n}$ in lowest terms is not $\pm1$ and not $0$. So it has a prime factor $p$. If $p - 1$ divides $n$, then $p$ divides the denominator of $B_n$ by the theorem of von Staudt and Clausen, and it cannot divide the numerator of $\frac{B_n}{n}$. So $p - 1 \nmid n$. This excludes $p_1, \dots, p_s$, and also $2$ and $3$, because $n$ is even. Let $m$ be the remainder of $n$ modulo $p - 1$. It is even and not $0$, so $2 \leq m \leq p - 3$. By Kummer's congruence $\frac{B_m}{m} \equiv \frac{B_n}{n} \equiv 0 \pmod p$. So $p$ divides the numerator of $B_m$, and $p$ is irregular by the criterion. It is not in the list. So no finite list contains all irregular primes.
:::

::: solution exr:cyfd-class-number-one
1. Let $L = \mathbb{Q}(\zeta_n)$ and $K = \mathbb{Q}(\sqrt{-23}) \subseteq \mathbb{Q}(\zeta_{23}) \subseteq L$. Let $\mathfrak{p}$ be a prime of $K$ over $2$. Suppose that $\mathfrak{p}\mathcal{O}_L = (\alpha)$. Each $\sigma \in \operatorname{Gal}(L/K)$ maps $\mathfrak{p}\mathcal{O}_L$ to itself. So $\beta = \prod_\sigma\sigma(\alpha)$ is in $\mathcal{O}_K$, and $\beta\mathcal{O}_L = \mathfrak{p}^h\mathcal{O}_L$ with $h = [L : K] = \varphi(n)/2$. By @lem:idfn-extension $\mathfrak{p}^h = (\beta)$. So $3$ divides $h$, against $3 \nmid \varphi(n)$. The ideal $\mathfrak{p}\mathcal{O}_L$ is not principal.
2. We have $-47 \equiv 1 \pmod 8$, so $(2) = \mathfrak{p}\mathfrak{p}'$ in $K = \mathbb{Q}(\sqrt{-47})$. The equation $a^2 + 47b^2 = 8$ has no solution, so $\mathfrak{p}$ is not principal. The number $\frac{9 + \sqrt{-47}}{2}$ has the norm $\frac{81 + 47}{4} = 32$ and is not divisible by $2$. So it generates $\mathfrak{p}^5$ or $\mathfrak{p}'^5$, and the class of $\mathfrak{p}$ has the order $5$. The degree of $\mathbb{Q}(\zeta_{47})$ over $K$ is $23$, and $5 \nmid 23$. As in part 1, $\mathfrak{p}\mathcal{O}_L$ is not principal.
3. In $K = \mathbb{Q}(\sqrt{-31})$ the primes over $2$ have classes of order $3$, since $a^2 + 31b^2 = 8$ has no solution and $\frac{1 + \sqrt{-31}}{2}$ has the norm $8$. But the degree of $\mathbb{Q}(\zeta_{31})$ over $K$ is $15$, a multiple of $3$. So the norm argument gives no contradiction. By the theorem of Masley and Montgomery the ring has no unique factorization, but this needs a different proof.
4. This part is a reading project. Look for a lower bound for the class number, or for a factor of it, that grows with $n$, and for the way in which the remaining finite list is treated. The class number formula of Chapter 10 is the background.
:::

::: solution exr:cyfd-compute-irregular
Use @alg:cyfd-irregular for the $167$ odd primes below $1000$. There are $64$ irregular primes.

| Range | Irregular primes |
|---|---|
| from $0$ to $250$ | $37$, $59$, $67$, $101$, $103$, $131$, $149$, $157$, $233$ |
| from $250$ to $500$ | $257$, $263$, $271$, $283$, $293$, $307$, $311$, $347$, $353$, $379$, $389$, $401$, $409$, $421$, $433$, $461$, $463$, $467$, $491$ |
| from $500$ to $750$ | $523$, $541$, $547$, $557$, $577$, $587$, $593$, $607$, $613$, $617$, $619$, $631$, $647$, $653$, $659$, $673$, $677$, $683$, $691$, $727$ |
| from $750$ to $1000$ | $751$, $757$, $761$, $773$, $797$, $809$, $811$, $821$, $827$, $839$, $877$, $881$, $887$, $929$, $953$, $971$ |

The primes with three indices are $491$ with $292, 336, 338$, then $617$ with $20, 174, 338$, and $647$ with $236, 242, 554$. Two indices have the eleven primes $157$, $353$, $379$, $467$, $547$, $587$, $631$, $673$, $691$, $809$ and $929$. For example $691$ has $12$ and $200$. Of the $166$ primes from $5$ on, $102$, $50$, $11$ and $3$ have $0$, $1$, $2$ and $3$ indices. The shares are $0.614$, $0.301$, $0.066$ and $0.018$. The Poisson distribution has $0.607$, $0.303$, $0.076$ and $0.013$.
:::

::: solution exr:cyfd-lean
The statement `cube` is a check of the nine classes: in $\mathbb{Z}/9\mathbb{Z}$, either $3a = 0$ or $a^3 = \pm 1$. In `key`, if $3a$, $3b$ or $3c$ is $0$, then $3abc = 0$. If not, $a^3 + b^3 = c^3$ is a relation $\pm 1 \pm 1 = \pm 1$, and it is false modulo $9$. So $9 \mid 3xyz$, and $3 \mid xyz$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

theorem first_case_three (x y z : ℤ) (h : ¬ (3 : ℤ) ∣ x * y * z) :
    x ^ 3 + y ^ 3 ≠ z ^ 3 := by
  intro e
  have cube : ∀ a : ZMod 9, 3 * a = 0 ∨ a ^ 3 = 1 ∨ a ^ 3 = -1 := by
    decide
  have key : ∀ a b c : ZMod 9, a ^ 3 + b ^ 3 = c ^ 3 →
      3 * (a * b * c) = 0 := by
    intro a b c e
    rcases cube a with ha | ha | ha
    · linear_combination (b * c) * ha
    all_goals rcases cube b with hb | hb | hb
    any_goals linear_combination (a * c) * hb
    all_goals rcases cube c with hc | hc | hc
    any_goals linear_combination (a * b) * hc
    all_goals
      rw [ha, hb, hc] at e
      exact absurd e (by decide)
  have e9 : (x : ZMod 9) ^ 3 + (y : ZMod 9) ^ 3 = (z : ZMod 9) ^ 3 := by
    exact_mod_cast congrArg (Int.cast : ℤ → ZMod 9) e
  have h9 : ((3 * (x * y * z) : ℤ) : ZMod 9) = 0 := by
    push_cast
    exact key x y z e9
  have d : (9 : ℤ) ∣ 3 * (x * y * z) :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 9).mp h9
  omega
```
:::
