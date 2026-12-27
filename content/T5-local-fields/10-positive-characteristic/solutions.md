---
title: Solutions
---

## Check yourself

::: answer chk:lpos-opening
1. There are $3^3 = 27$ elements. Now $t^3 + t = t(t^2 + 1)$, and $t^2 + 1$ is irreducible. By the Chinese remainder theorem there are $(3 - 1)(9 - 1) = 16$ units.
2. By the unique factorization $f = ct^n$ with $c \in \mathbb{F}_5^\times$ and $n \in \mathbb{Z}$. The analog is $\pm5^n$.
3. For example $a = t^p$. The derivative of $\sum a_it^i$ is $\sum ia_it^{i - 1}$. It is $0$ exactly if $a_i = 0$ for all $i$ with $p \nmid i$. So these are the polynomials in $t^p$.
:::

::: answer chk:lpos-places
1. We have $t^3 + t = t(t^2 + 1) = t(t + 2)(t + 3)$ over $\mathbb{F}_5$. So $t$, $t + 2$, $t + 3$ and $\infty$ are ramified.
2. The prime factors of $g$ must be $t$ only, and its degree must be odd. So $g = ct$. Up to squares there are two choices of $c$, and we get $F(\sqrt t)$ and $F(\sqrt{ct})$ with $c$ not a square.
3. @thm:lext-tensor needs that $x^2 - g$ is separable. Hensel's lemma for $x^2 - u$ needs that $2$ is not $0$ in the residue field. For even $q$ both fail.
:::

::: answer chk:lpos-artin-schreier
1. The term $t^{-9}$ moves to $t^{-3}$ and gives $2t^{-3}$. This moves to $2t^{-1}$. The reduced form is $2t^{-1} + 2$. The break is $1$ and the exponent is $2 \cdot 2 = 4$.
2. The reduced elements with $m \leq 2$ are $j + a_1t^{-1} + a_2t^{-2}$, and there are $27$. We omit $0$. The elements $a$ and $-a$ give the same field. So there are $\frac{26}2 = 13$ extensions.
3. Yes. The element $t$ has only positive powers of $t$, so it is in $\wp(K)$, and both right sides are in the same class.
:::

::: answer chk:lpos-reciprocity
1. Then $\frac{q - 1}2$ is even, and $\left(\frac PQ\right) = \left(\frac QP\right)$ for all $P$ and $Q$.
2. Modulo $t$ the polynomial is $1$, so the first symbol is $1$. Reciprocity has the sign $+$ for $q = 5$, so the second one is $1$ too. The discriminant is $1 - 4 = -3 = 2$, and $2$ is not a square modulo $5$. So $t^2 + t + 1$ is irreducible.
3. For $P \neq t$ we have $\left(\frac tP\right) = (-1)^{\deg P}\left(\frac Pt\right) = (-1)^{\deg P}\chi(P(0))$. In $\mathbb{F}_3$ this is $1$ exactly if $P(0) = (-1)^{\deg P}$. For $P = t$ the class of $t$ is $0$, and this is a square.
:::

::: answer chk:lpos-zeta
1. $N_1 = 2$, $N_2 = 1$. From $8 = 2 + 3N_3$ we get $N_3 = 2$, with the polynomials $t^3 + t + 1$ and $t^3 + t^2 + 1$. From $16 = 2 + 2 + 4N_4$ we get $N_4 = 3$.
2. By @eq:lpos-count $nN_n = q^n - \sum dN_d$ with the sum over the divisors $d < n$. Here $0 \leq dN_d \leq q^d$ and $d \leq \frac n2$. The sum of the powers $q^j$ with $j \leq \frac n2$ is at most $2q^{n/2}$, because $q \geq 2$. For $q^{n/2} > 2$ the left side is positive. The other cases are $n = 1$ and $q^n = 4$ with $n = 2$, and there $N_1 = q$ and $N_2 = 1$.
3. For $g = t$ the degree of $L$ is at most $0$, so $L(u, t) = 1$. For $g = c$ the symbol is $(-1)^{\deg a}$ by @eq:lpos-constant, and $L(u, c) = \sum q^n(-u)^n = \frac1{1 + qu}$. This is not a polynomial.
:::

::: answer chk:lpos-carlitz
1. We have $C_{t^2}(x) = t(tx + x^3) + (tx + x^3)^3 = t^2x + (t + t^3)x^3 + x^9$. So $C_{t^2 + 1}(x) = (t^2 + 1)x + t(t^2 + 1)x^3 + x^9 \equiv x^9$ modulo $t^2 + 1$.
2. $C_P(x) = (t - c)x + x^q$. So $\Lambda_P$ consists of $0$ and the $q - 1$ roots of $x^{q - 1} = -(t - c)$. The field $F(\Lambda_P) = F(\sqrt[q - 1]{-(t - c)})$ is a Kummer extension, because $\mathbb{F}_q$ contains the roots of unity of order $q - 1$.
3. The product is $\lambda^3(t + \lambda)(t + 1 + \lambda) = \lambda^3(\lambda^2 + \lambda + t^2 + t) = \lambda^3(\lambda^2 + \lambda + P + 1)$. With $\lambda^3 = P(\lambda + 1)$ this is $P$ times
$$ (\lambda + 1)(\lambda^2 + \lambda + P + 1) = \lambda^3 + P\lambda + P + 1 = 1 . $$
So the product is $P$.
:::

::: answer chk:lpos-c2
1. The square of a nonzero element is $1$. So the sum is $0$ if no entry or all three entries are nonzero. This gives $1 + 8 = 9$ zeros, and $9$ is divisible by $3$.
2. The condition is $3(3N + 5) < 10(N + 1)$, so $N > 5$, and $N = 6$ is enough.
3. The form $N_{\ell/k}(x) - ay^d$ has $d + 1 > d$ variables, so it has a nontrivial zero $(x, y)$. If $y = 0$, then $N_{\ell/k}(x) = 0$ and $x = 0$, a contradiction. So $y \neq 0$, and $a$ is the norm of $\frac xy$.
:::

::: answer chk:lpos-terjanian
1. The values are $-1$, $1 - 2 = -1$, $3 + 3 - 3 = 3$ and $-1 + 3 - 3 = -1$. All are $3$ modulo $4$.
2. Over $\mathbb{Q}_2$ it has none. We showed that $f \not\equiv 0 \pmod 4$ at each point with an odd entry. In $\mathbb{R}$ it has one: $f$ has the value $-1$ and the value $3$ at nonzero points. We join the two points by a path that does not meet $0$, and use the intermediate value theorem.
3. No. The form $x_1^2 + \dots + x_n^2$ of degree $2$ has only the trivial zero for each $n$.
:::

::: answer chk:lpos-computing
1. The term $t^{-8}$ moves to $t^{-4}$ and cancels there. The term $t^{-6}$ moves to $t^{-3}$. The result is $t^{-5} + t^{-3}$, with the break $5$ and the exponent $6$.
2. The degrees $2$ and $3$ give the sign $+$. Modulo $t^2 + t + 2$ we have $t^2 = 2t + 1$ and $t^3 = 2t^2 + t = 2t + 2$, so the other polynomial becomes $4t + 3 = t$. The degrees $1$ and $2$ give the sign $+$ again. Modulo $t$ the polynomial $t^2 + t + 2$ is $2$, and $\chi(2) = -1$. So the symbol is $-1$.
3. The number of solutions is $5 + a_1$. So the largest number is $9$ and the smallest is $1$.
:::

## Exercises

::: solution exr:lpos-reduce
The term $t^{-4}$ moves to $t^{-2}$ and cancels there. The term $t$ is in $\wp(K)$. So the reduced form is $0$, and the equation has its roots in $K$.

For $z = \sum_{n \geq 0} t^{2^n}$ we have $z^2 = z - t$, so $z^2 + z = t$. Further $\wp(t^{-2}) = t^{-4} + t^{-2}$. So the solutions are $y = t^{-2} + t + t^2 + t^4 + t^8 + \cdots$ and $y + 1$.
:::

::: solution exr:lpos-splitting
The values of $t^2 + 2$ at $0, 1, 2, 3, 4$ are $2, 3, 1, 1, 3$. The squares in $\mathbb{F}_5^\times$ are $1$ and $4$. So the places $t - 2$ and $t - 3$ split, and $t$, $t - 1$ and $t - 4$ are inert. The degree is even with the leading coefficient $1$, so $\infty$ splits. No place of degree $1$ is ramified, since there is no root.

The coefficient $a_1$ is the sum of the symbols, $2 - 3 = -1$. The degree of $L$ is at most $1$. So $L(u, t^2 + 2) = 1 - u$, in agreement with part 2 of @prop:lpos-zeta.
:::

::: solution exr:lpos-symbol
*Reciprocity.* Modulo $t^2 + t + 2$ we have $t^2 + 1 \equiv -t - 1 = -(t + 1)$. The constant $-1$ is a square modulo a polynomial of even degree. The degrees $1$ and $2$ give the sign $+$. At $t = -1$ the value of $t^2 + t + 2$ is $2$, and $\chi(2) = -1$. So the symbol is $-1$.

*The field with nine elements.* Let $t^2 = 2t + 1$. Then $t^2 + 1 = 2t + 2$. Its square is $t^2 + 2t + 1 = t + 2$, and the square of this is $t^2 + 4t + 4 = 3t + 2 = -1$. So the fourth power is $-1$, and by Euler's criterion the symbol is $-1$.
:::

::: solution exr:lpos-ct2
From $C_{t^{n + 1}}(x) = t\,C_{t^n}(x) + C_{t^n}(x)^q$ we get
$$ \begin{aligned} C_{t^2}(x) &= t^2x + (t + t^q)x^q + x^{q^2} , \\ C_{t^3}(x) &= t^3x + (t^2 + t^{q + 1} + t^{2q})x^q + (t + t^q + t^{q^2})x^{q^2} + x^{q^3} . \end{aligned} $$
For $q = 2$ we add $C_t(x) = tx + x^2$ and $x$. With $P = t^3 + t + 1$ this is
$$ C_P(x) = Px + (t^4 + t^3 + t^2 + 1)x^2 + (t^4 + t^2 + t)x^4 + x^8 . $$
The inner coefficients are $(t + 1)P$ and $tP$.
:::

::: solution exr:lpos-count
1. A separable extension of degree $2$ is cyclic. For $p = 2$ the only $i \in \mathbb{F}_2^\times$ is $1$. So by @thm:lpos-artin-schreier the extensions correspond to the reduced elements $a \neq 0$. For a break of at most $m$ there are two choices for the constant and two for each odd order up to $m$. The number of these orders is $\lceil \frac m2 \rceil$. So there are $2^{1 + \lceil m/2 \rceil} - 1$ extensions.
2. For even $m$ there is none. For odd $m$ the coefficient of $t^{-m}$ is $1$, and the constant and $\frac{m - 1}2$ other coefficients are free. This gives $2^{(m + 1)/2}$ extensions.
3. The exponent is $d(L) = m + 1$ by @eq:lpos-different, so the term is $2^{-(d(L) - 1)} = 2^{-m}$. The sum over all odd $m$ is
$$ \sum_{m \text{ odd}} 2^{\frac{m + 1}2} \cdot 2^{-m} = \sum_{m \text{ odd}} 2^{\frac{1 - m}2} = 1 + \frac12 + \frac14 + \dots = 2 . $$
:::

::: solution exr:lpos-two-types
The polynomial $x^p - t$ is Eisenstein, so $K(\Pi)$ is totally ramified of degree $p$ and $\Pi$ is a uniformizer. The element $t^{-1}$ is reduced, so $K(y)$ is totally ramified of degree $p$ with the break $1$. There $v_L(y) = -1$, and $\Pi' = \frac1y$ is a uniformizer.

- *Automorphisms.* In $K(\Pi)$ the polynomial $x^p - t = (x - \Pi)^p$ has only one root. So only the identity is an automorphism over $K$. The field $K(y)$ is cyclic, and it has $p$ automorphisms.
- *Trace.* $K(\Pi)/K$ is inseparable, so the trace is the map $0$. $K(y)/K$ is separable, so the trace is linear over $K$ and not $0$. Its image is $K$.
- *Power series.* In the first field $t = \Pi^p$. In the second one $t = \frac1{y^p - y} = \frac{\Pi'^p}{1 - \Pi'^{p - 1}} = \Pi'^p(1 + \Pi'^{p - 1} + \Pi'^{2(p - 1)} + \cdots)$.

As fields both are isomorphic to $\mathbb{F}_p((X))$. They are not isomorphic over $K$, because one of them is separable over $K$ and the other is not. The difference lies only in the series that embeds $K$. The derivative of $\Pi^p$ is $0$, and that of the second series is not.
:::

::: solution exr:lpos-minus-one
1. $-1 = 1 = 1^2$, so $s = 1$.
2. By Hensel's lemma $-1$ is a square in $K$ exactly if it is one in $\mathbb{F}_q$. This holds for $q \equiv 1 \pmod 4$, and then $s = 1$. Let $q \equiv 3 \pmod 4$. By @cor:lpos-common-zero there are $x, y, z \in \mathbb{F}_q$, not all $0$, with $x^2 + y^2 + z^2 = 0$. Since $-1$ is not a square, $z \neq 0$. So $a^2 + b^2 = -1$ for some $a, b \in \mathbb{F}_q$, and one of them is not $0$, say $a$. We lift $b$ to any $b' \in \mathcal{O}_K$, and by Hensel's lemma $-1 - b'^2$ is a square in $K$. So $s = 2$.
3. A sum of three squares with the value $-1$ would give a nontrivial zero of $x^2 + y^2 + z^2 + w^2$ in $\mathbb{Q}_2$, and so a primitive one in $\mathbb{Z}_2^4$. The squares modulo $8$ are $0$, $1$ and $4$. The number of odd entries must be even. With two odd entries the sum is $2$ or $6$ modulo $8$, and with four it is $4$. So there is no primitive zero modulo $8$, and $s \geq 4$. The number $-7$ is $1$ modulo $8$, so $-7 = w^2$ with $w \in \mathbb{Z}_2$. Then $-1 = 4 + 1 + 1 + w^2$, and $s = 4$.
4. Let $\zeta = \zeta_3$. Then $-1 = \zeta + \zeta^2 = (\zeta^2)^2 + \zeta^2$, because $\zeta^4 = \zeta$. If $-1$ were a square, the field would be $\mathbb{Q}_2(i)$. But this field is ramified over $\mathbb{Q}_2$, and $\mathbb{Q}_2(\zeta_3)$ is not. So $s = 2$.
:::

::: solution exr:lpos-l-small
By part 1 of @prop:lpos-zeta the degree of $L$ is at most $\deg g - 1$, and the constant term is $1$. For degree $1$ we get $L(u, g) = 1$. For degree $2$ the polynomial has the form $1 + a_1u$, and it is divisible by $1 - \chi(c)u$. So $L(u, g) = 1 - \chi(c)u$.

The number of solutions is the sum of $1 + \chi(g(x))$, and this is $q + a_1 = q - \chi(c)$.
:::

::: solution exr:lpos-carlitz-infinity
We have $C_t(x) = tx + x^q$, so $\lambda^{q - 1} = -t$. Hence $F(\lambda) = F(\sqrt[q - 1]{-t})$, and it is also $\mathbb{F}_q(\lambda)$. For $q = 2$ it is $F$. In general the polynomial $x^{q - 1} + t$ is Eisenstein at $t$, so $t$ is totally ramified.

At $\infty$ the element $\frac1t$ is a uniformizer, and $\frac1\lambda$ is a root of $x^{q - 1} + \frac1t$. This is an Eisenstein polynomial over $F_\infty$. So $\infty$ is totally ramified with $e = q - 1$. This is prime to $p$, so the ramification is tame. The whole Galois group $\mathbb{F}_q^\times$ with $\lambda \mapsto c\lambda$ belongs to the place $\infty$.

For $\mathbb{Q}(\zeta_p)$ with odd $p$ the group of the real place consists of the identity and complex conjugation $\zeta \mapsto \zeta^{-1}$. In $(\mathbb{Z}/p)^\times$ this is $\{\pm1\}$. In both cases we get the units of the ring, $\mathbb{Z}^\times$ and $A^\times$.
:::

::: solution exr:lpos-warning
1. The norm of $z$ is the product of its conjugates $z^{q^i} = \sum x_j\omega_j^{q^i}$ with $0 \leq i < d$. This is a product of $d$ linear forms in the $x_j$, and it is a form of degree $d$. Its coefficients do not change under $a \mapsto a^q$, so they are in $\mathbb{F}_q$. The norm of $z \neq 0$ is not $0$, so there is only the trivial zero.
2. The norm $\mathbb{F}_{q^d}^\times \to \mathbb{F}_q^\times$ is $z \mapsto z^{(q^d - 1)/(q - 1)}$, and it is onto, since $\mathbb{F}_{q^d}^\times$ is cyclic of order $q^d - 1$. So there are $\frac{q^d - 1}{q - 1} = 1 + q + \dots + q^{d - 1}$ zeros. This is $1$ modulo $p$. Here the degree $d$ is equal to the number of variables, so the hypothesis in @thm:lpos-chevalley-warning cannot be weaker.
3. We divide the variables into blocks of $d_1, \dots, d_m$ and take as $f_i$ the norm form of $\mathbb{F}_{q^{d_i}}$ in the variables of the block $i$. If all $f_i$ are $0$, then all blocks are $0$.
:::

::: solution exr:lpos-frobenius
1. Modulo $Q$ the polynomial $C_P(x)$ has the derivative $P \not\equiv 0$. So it has $q^d$ different zeros, where $d = \deg P$, in an algebraic closure of $\ell$. In $M$ we have $C_P(x) = \prod (x - \lambda)$ over $\lambda \in \Lambda_P$. We reduce this at $w$, and the classes of the $\lambda$ are the zeros. So they are different.
2. By part 3 of @lem:lpos-carlitz for $Q$ we have $C_Q(\lambda) \equiv \lambda^{\lvert Q \rvert}$ at $w$. By the choice of $\varphi$ also $\varphi(\lambda) \equiv \lambda^{\lvert Q \rvert}$. Both $\varphi(\lambda)$ and $C_Q(\lambda)$ are in $\Lambda_P$ and have the same class. By part 1 they are equal. So $\varphi = \sigma_Q$.
3. The place $Q$ is unramified, so the group of the automorphisms that keep $w$ is isomorphic to $\operatorname{Gal}(\ell/(A/Q))$ (@thm:lext-decomposition). It is generated by $\varphi$ and has the order $f$. By @thm:lpos-carlitz the order of $\sigma_Q$ is the order of $Q$ in $(A/P)^\times$. So all places over $Q$ have $f = 1$ exactly if $Q \equiv 1 \pmod P$. This is the analog of the primes $\ell \equiv 1 \pmod p$ for $\mathbb{Q}(\zeta_p)$.
:::

::: solution exr:lpos-reciprocity-again
1. Each nonzero class modulo $P$ is $cb$ with exactly one $c \in \mathbb{F}_q^\times$ and one monic $b$ of degree less than $d$. Let $s = \frac{q^d - 1}{q - 1}$ be the number of these $b$. The nonzero zeros of $C_P(x)$ are the $c\,C_b(\lambda)$. By @eq:lpos-carlitz-eisenstein their product is $P$, because the degree $q^d - 1$ is even. The product of all $c \in \mathbb{F}_q^\times$ is $-1$. So
$$ P = \prod_{c, b} c\,C_b(\lambda) = (-1)^sw^{q - 1} . $$
Now $s = 1 + q + \dots + q^{d - 1}$ has $d$ odd terms, so $(-1)^s = (-1)^d$. Hence $w^{q - 1} = (-1)^dP = P^*$, and $w^{(q - 1)/2}$ is a square root of $P^*$.
2. The polynomial $P^*$ is not a square in $F$. So $\sigma \mapsto \frac{\sigma(\sqrt{P^*})}{\sqrt{P^*}}$ is a homomorphism of $\operatorname{Gal}(M/F)$ onto $\{\pm1\}$. The group is isomorphic to $(A/P)^\times$, which is cyclic of even order. The map $b \mapsto \left(\frac bP\right)$ is also a homomorphism onto $\{\pm1\}$, and there is only one.
3. Let $\varphi = \sigma_Q$ and the residue field $\ell$ of a place over $Q$ be as in @exr:lpos-frobenius. In $\ell$ we have
$$ \varphi(\sqrt{P^*}) \equiv (\sqrt{P^*})^{\lvert Q \rvert} = (P^*)^{\frac{\lvert Q \rvert - 1}2}\sqrt{P^*} \equiv \left(\frac{P^*}Q\right)\sqrt{P^*} . $$
The class of $\sqrt{P^*}$ is not $0$, and $1 \neq -1$ in $\ell$. So with part 2 $\left(\frac QP\right) = \left(\frac{P^*}Q\right)$. By @eq:lpos-constant $\left(\frac{(-1)^d}Q\right) = \chi(-1)^{d\deg Q}$, and $\chi(-1) = (-1)^{\frac{q - 1}2}$. So $\left(\frac QP\right) = (-1)^{\frac{q - 1}2\deg P\deg Q}\left(\frac PQ\right)$, and this is the reciprocity law.
:::

::: solution exr:lpos-power-classes
1. Let $m < n$ be prime to $p$, and suppose that $\frac{1 + t^m}{1 + t^n} = z^p$. The left side is $1 + t^m + \cdots$. So $z$ is a unit with the constant term $1$, and $z = 1 + at^k + \cdots$ with $a \neq 0$ and $k \geq 1$. Then $z^p = 1 + a^pt^{pk} + \cdots$, and $m = pk$. This is a contradiction. So the elements $1 + t^m$ with $p \nmid m$ are in different classes.
2. Let $m < n$. The breaks are at least $1$, so both extensions are totally ramified. By @thm:lrmg-norm-index the group $N_{L/K}(L^\times)$ contains $U_K^{(m + 1)}$, and so it contains $U_K^{(n)}$. The group $N_{M/K}(M^\times)$ does not contain $U_K^{(n)}$.
3. By @cor:lpos-infinitely-many there is an extension with the break $m$ for each $m \geq 1$ with $p \nmid m$. The norm groups have the index $p$, and by part 2 they are different. A subgroup of index $p$ in $\mathbb{Q}_p^\times$ contains $\mathbb{Q}_p^{\times p}$. By @cor:lcdv-units-qp the quotient is a vector space over $\mathbb{F}_p$ of dimension $2$ for odd $p$ and $3$ for $p = 2$. So there are $p + 1$ subgroups of index $p$ for odd $p$, and $7$ for $p = 2$.
:::

::: solution exr:lpos-global-lang
1. Let $f$ be a form of degree $d$ in $n > d^2$ variables. We multiply it by a common denominator. Then the coefficients are polynomials of degree at most some $r$. If the $x_i$ are polynomials of degree at most $N$, then $f(x)$ is a polynomial in $t$ of degree at most $dN + r$. So $f(x) = 0$ consists of $dN + r + 1$ equations of degree $d$ in the $n(N + 1)$ coefficients. For large $N$ we have $d(dN + r + 1) < n(N + 1)$, and @cor:lpos-common-zero gives a nontrivial zero.
2. Let $f$ have coefficients in $\mathbb{F}_q[[t]]$. For $m \geq 1$ let $f_m$ be the form with the coefficients of $f$ cut off after $t^{m - 1}$. By part 1 it has a nontrivial zero in $F$, and this is trivial for $f_m = 0$. We multiply the zero by a power of $t$. Then it is primitive in $\mathbb{F}_q[[t]]^n$. It is a primitive zero of $f$ modulo $t^m$. Now @prop:lhen-compactness gives a nontrivial zero of $f$.
3. For example $(x^2 + y^2) + t(z^2 + w^2)$. Here $-1$ is not a square in $\mathbb{F}_3$. By @ex:lpos-sharp with $u = -1$ the form has only the trivial zero in $\mathbb{F}_3((t))$, and so also in $\mathbb{F}_3(t)$.
:::

::: solution exr:lpos-nine
1. The extension is unramified of degree $3$, so $v_p(N(z)) = 3v_L(z)$ for $z \in L^\times$, and this is divisible by $3$. Let
$$ f = N(x_1, x_2, x_3) + pN(x_4, x_5, x_6) + p^2N(x_7, x_8, x_9) . $$
The valuations of the three terms are $\infty$ or lie in the classes $0$, $1$ and $2$ modulo $3$. So the finite ones are different, and the valuation of the sum is the smallest of them. The sum is $0$ only if all three norms are $0$, that is, only for the trivial zero. So $9 = 3^2$ variables are not enough for cubic forms.
2. We have $\theta^3 = -\theta - 1$. The norm of $a + b\theta + c\theta^2$ is the determinant of the multiplication by this element. In the basis $1, \theta, \theta^2$ the images of the basis are
$$ a + b\theta + c\theta^2 , \qquad -c + (a - c)\theta + b\theta^2 , \qquad -b - (b + c)\theta + (a - c)\theta^2 . $$
The determinant is $a^3 - b^3 + c^3 + ab^2 + ac^2 - 2a^2c - bc^2 + 3abc$.
3. Let $L/K$ be unramified of degree $d$ and $N$ the norm form of a basis of $L$ over $K$. Then $\sum_{i = 0}^{d - 1} \pi^iN(x_{i1}, \dots, x_{id})$ has degree $d$ and $d^2$ variables. The valuations of the terms are in the different classes $i$ modulo $d$ or $\infty$. So there is only the trivial zero.
:::

::: solution exr:lpos-weil-cubic
1. The monic polynomials of degree $1$ are $t - x$, and $\left(\frac g{t - x}\right) = \chi(g(x))$.
2. We write $\psi(b) = \left(\frac bg\right)$, and $G(r) = \sum_b \psi(b)e(c_2(rb))$ for a class $r$, so $G = G(1)$. For a unit $r$ we replace $b$ by $r^{-1}b$ and get $G(r) = \psi(r)G$. Let $r$ be divisible by a prime factor $P$ of $g$. As in the proof of @prop:lpos-zeta there is a unit $h$ with $h \equiv 1$ modulo $\frac gP$ and $\psi(h) = -1$. Then $rh \equiv r$ modulo $g$. We replace $b$ by $hb$ and get $G(r) = -G(r) = 0$.

Let $E$ be the number of units modulo $g$. So $\sum_r \lvert G(r) \rvert^2 = E\lvert G \rvert^2$. On the other hand, this sum is
$$ \sum_{b, b'} \psi(b)\psi(b')\sum_r e(c_2(r(b - b'))) . $$
For $b \neq b'$ the map $r \mapsto c_2(r(b - b'))$ is linear and not $0$: if the remainder of $b - b'$ has the degree $j \leq 2$, then $r = t^{2 - j}$ gives a nonzero value. So the inner sum is $0$. For $b = b'$ it is $q^3$. Hence $E\lvert G \rvert^2 = Eq^3$, and $\lvert G \rvert = q^{3/2}$.

Now we sort the classes $b$ by $c = c_2(b)$. For $c = 0$ the sum of $\psi(b)$ over $\deg b \leq 1$ is $0$: we replace $b$ by $c'b$ with a constant $c'$ that is not a square, and $\psi(c') = \chi(c')^3 = -1$. For $c \neq 0$ we have $b = ca$ with a monic $a$ of degree $2$, and $\psi(b) = \chi(c)\psi(a)$. So
$$ G = \Bigl( \sum_{c \in \mathbb{F}_q^\times} \chi(c)e(c) \Bigr) \cdot \sum_{\substack{a \text{ monic} \\ \deg a = 2}} \left(\frac ag\right) . $$
By reciprocity with the degrees $3$ and $2$ the second factor is $a_2$. The first factor is a Gauss sum over $\mathbb{F}_q$. The same computation with $\mathbb{F}_q$ in the place of $A/(g)$ shows that its absolute value is $\sqrt q$. So $\lvert a_2 \rvert = q$, and $\alpha\beta = a_2$.

3. Let $A_k = \mathbb{F}_{q^k}[t]$, and let $P \in A$ be monic and irreducible of degree $n$. Let $m = \gcd(n, k)$. In $A_k$ the polynomial $P$ is a product of $m$ different irreducible polynomials $P'$ of degree $\frac nm$. The residue field of $P'$ has the degree $\frac km$ over $A/(P)$. An element of $A/(P)$ that is not a square becomes a square exactly if this degree is even. So $\left(\frac g{P'}\right) = z^{k/m}$ with $z = \left(\frac gP\right)$. The factors of the $P'$ in the product of Euler at $u^k$ are together
$$ \bigl( 1 - z^{k/m}u^{kn/m} \bigr)^{-m} = \prod_{\omega^k = 1} \bigl( 1 - z(\omega u)^n \bigr)^{-1} , $$
because $\omega^n$ goes $m$ times through the roots of unity with $x^{k/m} = 1$. The product over all $P$ shows that the L-function over $\mathbb{F}_{q^k}$ at $u^k$ is
$$ \prod_{\omega^k = 1} L(\omega u, g) = \prod_{\omega^k = 1} (1 - \alpha\omega u)(1 - \beta\omega u) = (1 - \alpha^ku^k)(1 - \beta^ku^k) . $$
4. By part 1 and part 3 the number of solutions in $\mathbb{F}_{q^k}$ is $q^k - (\alpha^k + \beta^k)$. So $\lvert \alpha^k + \beta^k \rvert \leq Cq^{k/2}$ for all $k$. Let $\lvert \alpha \rvert \geq \lvert \beta \rvert$, and suppose that $\lvert \alpha \rvert > \sqrt q$. Since $\lvert \alpha\beta \rvert = q$, we have $\lvert \beta \rvert < \sqrt q$. Then $\lvert \alpha \rvert^k \leq Cq^{k/2} + \lvert \beta \rvert^k \leq (C + 1)q^{k/2}$ for all $k$. For large $k$ this is false. So $\lvert \alpha \rvert \leq \sqrt q$, and $\lvert \alpha\beta \rvert = q$ gives $\lvert \alpha \rvert = \lvert \beta \rvert = \sqrt q$. Then $\lvert \alpha^k + \beta^k \rvert \leq 2q^{k/2}$, so $C = 2$ is possible. A rough bound with any constant is enough for the exact result, because it holds over all fields $\mathbb{F}_{q^k}$.
:::

::: solution exr:lpos-compute-l
1. There are $7^3 - 7^2 = 294$ polynomials, and always $a_2 = 7$.

| Value $a_1$ | $0$ | $\pm1$ | $\pm2$ | $\pm3$ | $\pm4$ | $\pm5$ |
| --- | --- | --- | --- | --- | --- | --- |
| number of $g$ for each sign | $42$ | $28$ | $42$ | $21$ | $28$ | $7$ |

The bound of Weil is $\lvert a_1 \rvert \leq 2\sqrt7 = 5.29\dots$, and the largest possible whole number $5$ occurs.

2. There are $3^5 - 3^4 = 162$ polynomials with $32$ different L-functions. Always $a_3 = 3a_1$ and $a_4 = 9$. The coefficient $a_1$ goes from $-3$ to $3$, and $a_2$ from $-2$ to $7$. The relations say that
$$ L(u, g) = 9u^4 L\Bigl( \frac1{3u}, g \Bigr) . $$
So with $u$ also $\frac1{3u}$ is a zero. This map sends the circle $\lvert u \rvert = 3^{-1/2}$ to itself, and on the circle it is complex conjugation. The relations do not show that the zeros lie on the circle. A program can check this for each of the $32$ polynomials.
:::

::: solution exr:lpos-lean
```lean
import Mathlib.FieldTheory.ChevalleyWarning
import Mathlib.RingTheory.MvPolynomial.Homogeneous

open MvPolynomial

theorem exists_nontrivial_zero {K σ : Type*} [Field K] [Fintype K]
    [Fintype σ] {d : ℕ} (f : MvPolynomial σ K)
    (hf : f.IsHomogeneous d) (hd : d ≠ 0) (h : d < Fintype.card σ) :
    ∃ x : σ → K, x ≠ 0 ∧ eval x f = 0 := by
  classical
  obtain ⟨p, hp⟩ := CharP.exists K
  have h0 : eval (0 : σ → K) f = 0 := by
    rw [MvPolynomial.eval_zero]
    exact hf.coeff_eq_zero (by simpa using hd.symm)
  have hdvd : p ∣ Fintype.card { x : σ → K // eval x f = 0 } :=
    char_dvd_card_solutions p (lt_of_le_of_lt hf.totalDegree_le h)
  have hprime : p.Prime :=
    (CharP.char_is_prime_or_zero K p).resolve_right (CharP.char_ne_zero_of_finite K p)
  by_contra hne
  have hone : Fintype.card { x : σ → K // eval x f = 0 } = 1 := by
    rw [Fintype.card_eq_one_iff]
    refine ⟨⟨0, h0⟩, fun y => Subtype.ext ?_⟩
    by_contra hy
    exact hne ⟨y.1, hy, y.2⟩
  rw [hone] at hdvd
  exact hprime.one_lt.ne' (Nat.dvd_one.mp hdvd)
```
If $0$ were the only zero, the number of zeros would be $1$. By the theorem of Chevalley and Warning this number is divisible by the prime $p$.
:::
