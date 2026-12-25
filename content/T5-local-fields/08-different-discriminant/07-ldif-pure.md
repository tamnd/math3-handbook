---
title: Pure fields of prime degree
---

T2 found the integers of $\mathbb{Q}(\sqrt[3]m)$ with some effort. For $\sqrt[5]m$ or $\sqrt[7]m$ an integral basis is a long computation. The discriminant is easy now, for all odd primes at once.

::: theorem thm:ldif-pure (Discriminants of pure fields of prime degree) {lean="none: the proof is long and is left to a later pass"}
Let $p$ be an odd prime, and let $m > 1$ be a whole number that is not divisible by the $p$-th power of a prime. Let $E = \mathbb{Q}(\sqrt[p]m)$. Then $[E : \mathbb{Q}] = p$ and
$$ d_E = (-1)^{\frac{p - 1}2}\, p^s \prod_{q \mid m,\ q \neq p} q^{p - 1} , \qquad s = \begin{cases} 2p - 1 & \text{if } p \mid m , \\ p - 2 & \text{if } p \nmid m \text{ and } m^{p - 1} \equiv 1 \pmod{p^2} , \\ p & \text{otherwise.} \end{cases} $$ {#eq:ldif-pure}
:::

::: proof
Let $a = \sqrt[p]m$ and $h(x) = x^p - m$.

*Primes $q$ that divide $m$.* Let $r = v_q(m)$, so $1 \leq r \leq p - 1$. The Newton polygon of $h(x)$ over $\mathbb{Q}_q$ has one side of the slope $-\frac rp$, and this fraction is reduced. So each root has the valuation $\frac rp$, and $\mathbb{Q}_q(a)$ is totally ramified of degree $p$. In particular $h(x)$ is irreducible over $\mathbb{Q}_q$ and over $\mathbb{Q}$. Such a prime exists because $m > 1$. If $q \neq p$, the extension is tame, and $d = p - 1$ by @thm:ldif-exponent.

*The case $q = p$.* Choose whole numbers $u, w \geq 0$ with $ur - wp = 1$. The element $\Pi = \frac{a^u}{p^w}$ has the valuation $v_p(\Pi) = \frac{ur}p - w = \frac1p$. So it is a uniformizer, and $\Pi^p = \frac{m^u}{p^{wp}} = c$ is a number with $v_p(c) = 1$. The minimal polynomial of $\Pi$ is $x^p - c$. In @eq:ldif-eisenstein only the term with $i = p$ is finite, and $d = p + p - 1 = 2p - 1$.

*The case $p \nmid m$ and $m^{p - 1} \equiv 1 \pmod{p^2}$.* For odd $p$ the map $u \mapsto u^p$ is an isomorphism of $1 + p\mathbb{Z}_p$ with $1 + p^2\mathbb{Z}_p$, by part 2 of @lem:lcdv-p-power with $n = 1 > \frac1{p - 1}$. So $m^{p - 1} = u^p$ for some $u \in \mathbb{Z}_p$, and $m = m^p/m^{p - 1} = c^p$ with the unit $c = \frac mu$. With a root of unity $\zeta$ of order $p$ we get
$$ x^p - m = (x - c) \cdot \prod_{j = 1}^{p - 1}(x - c\zeta^j) . $$
By @thm:lunr-cyclotomic the numbers $c\zeta^j$ are conjugate over $\mathbb{Q}_p$. So the completions of $E$ over $p$ are $\mathbb{Q}_p$ and $\mathbb{Q}_p(\zeta)$. The second one is tame with $e = p - 1$ and $f = 1$, and $s = p - 2$.

*The case $p \nmid m$ and $m^{p - 1} \not\equiv 1 \pmod{p^2}$.* We consider
$$ h(x + m) = x^p + \sum_{i = 1}^{p - 1} \binom pi m^{p - i}x^i + m^p - m . $$ {#eq:ldif-pure-shift}
The constant term $m(m^{p - 1} - 1)$ is divisible by $p$ and not by $p^2$. All other coefficients except that of $x^p$ are divisible by $p$. So this is an Eisenstein polynomial. The coefficient of $x$ is $pm^{p - 1}$, with the valuation $1$. In @eq:ldif-eisenstein the term with $i = 1$ is $p$, and all others are larger. Hence $d = p$.

*Other primes.* The discriminant of $x^p - m$ is $\pm p^pm^{p - 1}$. So a prime that does not divide $pm$ is unramified.

*The sign.* The field has one real embedding and $\frac{p - 1}2$ pairs of complex ones. By @prop:nrmd-sign the sign is $(-1)^{\frac{p - 1}2}$.
:::

For $p = 3$ the theorem is @prop:nrmd-pure-cubic. There the case $s = 1$ is the case $m \equiv \pm1 \pmod 9$, and this is the condition $m^2 \equiv 1 \pmod 9$. @fig:ldif-pure shows the exponents for small $m$.

::: figure fig:ldif-pure {fig=t5-ldif-pure width=0.95}
The exponent of $3$ in the discriminant of $\mathbb{Q}(\sqrt[3]m)$ for the cube-free $m$ from $2$ to $60$. It is $5$ if $3$ divides $m$, it is $1$ for $m \equiv \pm1 \pmod 9$, and it is $3$ for all other $m$. The hollow points are those with the exponent $1$. The pattern has the period $9$, except for the gaps at the multiples of $8$ and of $27$.
:::

::: example ex:ldif-fifth-root-seven (The field $\mathbb{Q}(\sqrt[5]7)$)
Let $p = 5$ and $m = 7$. We have $7^2 = 49 \equiv -1 \pmod{25}$, so $7^4 \equiv 1 \pmod{25}$. The number $7$ is a fifth power in $\mathbb{Z}_5$. So $s = 3$, and
$$ d_E = 5^3 \cdot 7^4 = 300125 . $$
The discriminant of $x^5 - 7$ is $5^5 \cdot 7^4$. So the index of $\mathbb{Z}[\sqrt[5]7]$ in $\mathcal{O}_E$ is $5$. For $m = 2$ we have $2^4 = 16$, and $16 \not\equiv 1 \pmod{25}$. So $\mathbb{Q}(\sqrt[5]2)$ has the discriminant $5^5 \cdot 2^4 = 50000$, and its ring of integers is $\mathbb{Z}[\sqrt[5]2]$.
:::

The condition $m^{p - 1} \equiv 1 \pmod{p^2}$ is a rare event. For a fixed $p$ it holds for $p - 1$ of the $p(p - 1)$ classes of units modulo $p^2$, because these classes form the cyclic group $(\mathbb{Z}/p^2)^\times$. For $m = 2$ the smallest prime $p$ with this property is $1093$, and the next one is $3511$. So the exponent of $1093$ in the discriminant of $\mathbb{Q}(\sqrt[1093]2)$ is $1091$, and for all smaller odd primes the exponent of $p$ in the discriminant of $\mathbb{Q}(\sqrt[p]2)$ is $p$.

::: pitfall pit:ldif-pure (Three hypotheses)
The number $m$ must have no $p$-th power as a factor. If it has one, divide by it first: $\mathbb{Q}(\sqrt[3]{54}) = \mathbb{Q}(\sqrt[3]2)$. The degree must be a prime: for $x^4 - m$ the slope can be $-\frac24$, and then the extension need not be totally ramified. And $p$ must be odd: for $p = 2$ the map $u \mapsto u^2$ on $1 + 2\mathbb{Z}_2$ is not an isomorphism with $1 + 4\mathbb{Z}_2$, and the quadratic fields have their own rule modulo $4$.
:::

::: check chk:ldif-pure
1. Compute the discriminants of $\mathbb{Q}(\sqrt[7]2)$ and of $\mathbb{Q}(\sqrt[5]{10})$.
2. Find all $m$ with $2 \leq m < 25$ for which $5$ has the exponent $3$ in the discriminant of $\mathbb{Q}(\sqrt[5]m)$.
3. For which odd primes $p$ and which $m$ is $\mathbb{Z}[\sqrt[p]m]$ the ring of integers of $\mathbb{Q}(\sqrt[p]m)$?
:::
