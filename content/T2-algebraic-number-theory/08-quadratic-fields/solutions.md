---
title: Solutions
---

## Check yourself

::: answer chk:qfld-opening
1. $61 = 4^2 + 5 \cdot 3^2$ and $109 = 8^2 + 5 \cdot 3^2$. For the second form, $(x, y) = (4, 1)$ gives $32 + 8 + 3 = 43$ and $(x, y) = (-1, 5)$ gives $2 - 10 + 75 = 67$.
2. $5 = 0^2 + 5 \cdot 1^2$ has the first form, and $2 = 2 \cdot 1^2$ has the second form. The other forms do not take these values: $x^2 + 5y^2 \neq 2$, and $2x^2 + 2xy + 3y^2 = 5$ would give $(2x + y)^2 + 5y^2 = 10$, which has no solution.
3. The primes $\mathfrak{p}$ and $\mathfrak{q}$ above $p$ and $q$ are not principal. The group has two classes, so $\mathfrak{p}\mathfrak{q}$ is principal, with a generator $x + y\sqrt{-5}$ of norm $pq$. For $21$ we have $21 = 4^2 + 5 \cdot 1^2$.
:::

::: answer chk:qfld-character
1. $-24 = 4 \cdot (-6)$ for $\mathbb{Q}(\sqrt{-6})$, $21$ for $\mathbb{Q}(\sqrt{21})$, and $60 = 4 \cdot 15$ for $\mathbb{Q}(\sqrt{15})$. The others are not fundamental: $-28 = 4 \cdot (-7)$ with $-7 \equiv 1 \pmod 4$, and $-9$ and $45$ are not squarefree.
2. $-24 = (-3) \cdot 8$, $60 = (-3) \cdot 5 \cdot (-4)$ and $-104 = 13 \cdot (-8)$.
3. Here $d = 40 = 5 \cdot 8$. The prime $2$ is ramified. For $3$ both factors are $-1$, so it splits. For $11$ we have $\chi_5(11) = 1$ and $\chi_8(11) = -1$, so it is inert. A prime splits when both factors are equal. These are the residues $1, 9, 31, 39$ with the values $1$ and $3, 13, 27, 37$ with the values $-1$.
:::

::: answer chk:qfld-norm-euclidean
1. The quotient is $\frac58 - \frac58\sqrt{-7}$. The integer $\kappa = \frac{1 - \sqrt{-7}}{2}$ is near, and $\kappa(1 + \sqrt{-7}) = 4$. So the remainder is $1$, of norm $1$.
2. The point $\frac{1 + \sqrt{-5}}{2}$ has norm distance at least $\frac{1 + 5}{4} = \frac32$ from all integers. The theorem says that $\mathbb{Q}(\sqrt{-5})$ is not norm-Euclidean, and this point is the reason.
3. The point $\frac{1 + \sqrt{-3}}{2}$ has the distance $1$ from $0$, $1$, $\sqrt{-3}$ and $1 + \sqrt{-3}$, and all other elements are farther away. The theorem is about $\mathcal{O}_K$, and this point is in $\mathcal{O}_K$.
:::

::: answer chk:qfld-forms
1. Here $d = -104$ and $a = 3$, $b = 2$, $c = (4 + 104)/12 = 9$. The form $[3, 2, 9]$ is reduced.
2. $[3, 4, 6] \sim [3, -2, 5]$ by the shift with $k = -1$, and $[3, -4, 6] \sim [3, 2, 5]$. These are two different reduced forms. The second step of @eq:qfld-steps carries $[5, 4, 5]$ to $[5, -4, 5]$.
3. The values up to $10$ are $2, 3, 4, 6, 8, 9$. Let $\mathfrak{p} = \mathbb{Z}2 + \mathbb{Z}\frac{1 + \sqrt{-23}}{2}$. The number $\frac{3 + \sqrt{-23}}{2}$ has norm $8$ and is not divisible by $2$, so it generates $\mathfrak{p}^3$ or $\mathfrak{p}'^3$. So the cube of the class of $\mathfrak{p}$ is $1$, and $\mathfrak{p}'^2$ has norm $4$ and is in the class of $\mathfrak{p}$.
:::

::: answer chk:qfld-composition
1. $e = \gcd(2, 2, 0) = 2$ with $u = 1$, $v = w = 0$. So $A = 1$ and $B \equiv 2 \cdot (-1)/2 \equiv 1 \pmod 2$. The product is $[1, 1, 6]$, as it must be for opposite forms.
2. $e = 1$ with $w = 1$, $A = 4$ and $B \equiv (1 - 47)/2 = -23 \equiv 1 \pmod 8$. The form $[4, 1, 3]$ is equivalent to $[3, -1, 4]$, which is reduced.
3. With $a_1 = a_2 = 1$, $B = 0$, $C = 5$ we get $X = 4 \cdot 1 - 5 \cdot 1 \cdot 1 = -1$ and $Y = 4 \cdot 1 + 1 \cdot 1 = 5$. Indeed $1 + 5 \cdot 25 = 126$.
:::

::: answer chk:qfld-real
1. For $d = 24$ the value $y = 1$ gives $20$ and $28$, and $y = 2$ gives $92$ and $100 = 10^2$. So $\varepsilon = 5 + 2\sqrt 6$. For $d = 60$ and $y = 1$ we get $56$ and $64 = 8^2$. So $\varepsilon = 4 + \sqrt{15}$.
2. The number $b$ is odd and $b < \sqrt{13}$. For $b = 1$ we need $ac = -3$ and $\lvert a + c \rvert < 1$, which is impossible. For $b = 3$ we have $ac = -1$. So the cycle is $[1, 3, -1], [-1, 3, 1]$, and the product is $\bigl(\frac{3 + \sqrt{13}}{2}\bigr)^2$. This is $\varepsilon^2 = \eta$, since $\varepsilon$ has norm $-1$.
3. No, since $2$ is not a square modulo $5$. The first cycle contains $[-1, 6, 1]$, so $x^2 - 10y^2$ takes the value $-1$, for example at $(3, 1)$. The second cycle contains $[2, 4, -3]$ and $[3, 4, -2]$, so the value $3$ occurs, for example at $(1, 1)$.
:::

::: answer chk:qfld-genus
1. $-104 = 13 \cdot (-8)$ has $t = 2$, so there are $2$ genera with $6/2 = 3$ classes each. For $-420$ we have $t = 4$ and $8$ genera.
2. The form $x^2 + 21y^2$ is the only class of the principal genus. So the condition is $\chi_{-4}(p) = \chi_{-3}(p) = \chi_{-7}(p) = 1$, that is, $p \equiv 1 \pmod{12}$ and $p \equiv 1, 2, 4 \pmod 7$. These are the residues $1$, $25$ and $37$.
3. For the first equation $-bc = 35 \equiv 2$ must be a square modulo $3$, and it is not. So there is no nonzero solution. For $5x^2 + 7y^2 - 3z^2 = 0$ we need that $21 \equiv 1$ is a square modulo $5$, $15 \equiv 1$ modulo $7$, and $-35 \equiv 1$ modulo $3$. All hold, and $(1, 1, 2)$ is a solution.
:::

::: answer chk:qfld-limits
1. $71 = 2 \cdot 2^2 + 7 \cdot 3^2$ and $127 = 1^2 + 14 \cdot 3^2$.
2. The square roots of $8$ modulo $71$ are $\pm 24$. So $x^2$ would be $23$ or $-25$. Neither is a square modulo $71$. So $71$ is not $x^2 + 14y^2$.
3. A value prime to $20$ is $1$ or $9$ modulo $20$ for $x^2 + 5y^2$, and $3$ or $7$ for $2x^2 + 2xy + 3y^2$, by the characters $\chi_5$ and $\chi_{-4}$. The proposition is about forms in one genus, and these are in two genera.
:::

::: answer chk:qfld-euler
1. The values are $17, 19, 23, 29, 37, 47, 59, 73, 89, 107, 127, 149, 173, 199, 227, 257$, all primes. Here $q = 17$ and $q - 2 = 15$, so $h(-67) = 1$.
2. For each multiple $n$ of $41$ the value is divisible by $41$. If a prime $p$ divides $n^2 + n + 41 = \operatorname{N}(n + \omega)$, then there is an ideal of norm $p$, since $p \nmid n + \omega$. It is principal because $h(-163) = 1$. So $4p = (2x + y)^2 + 163y^2$ with $y \neq 0$, and $p \geq 41$.
3. For $n = 10$ the value is $121 = 11^2$ and for $n = 11$ it is $143 = 11 \cdot 13$. For $n = 12$ it is the prime $167$.
:::

## Exercises

::: solution exr:qfld-list
An odd $d \equiv 1 \pmod 4$ must be squarefree and not $1$. This gives $-19, -15, -11, -7, -3, 5, 13, 17$ for the fields $\mathbb{Q}(\sqrt d)$. An even $d = 4m$ needs $\lvert m \rvert \leq 5$, squarefree, $m \equiv 2, 3 \pmod 4$. This gives $m = -5, -2, -1, 2, 3$ and $d = -20, -8, -4, 8, 12$ for the fields $\mathbb{Q}(\sqrt m)$. There are $13$ fundamental discriminants in all.
:::

::: solution exr:qfld-split-23
By @ex:qfld-chi-23 the primes $2$ and $3$ split, and $5$ and $7$ are inert. For $p = 2$ and $b = 1$ we have $(1 + 23)/8 = 3$, so the form is $[2, 1, 3]$. For $p = 3$ and $b = 1$ we have $(1 + 23)/12 = 2$, so the form is $[3, 1, 2] \sim [2, -1, 3]$. The conjugate ideals have the opposite forms.
:::

::: solution exr:qfld-reduce
The discriminant is $121 - 140 = -19$. The shift with $k = -1$ gives $[7, -3, 1]$, the exchange gives $[1, 3, 7]$, and the shift with $k = -1$ gives $[1, 1, 5]$. This is reduced. The first shift replaces $x$ by $x - y$. So the value of $7x^2 + 11xy + 5y^2$ at $(-1, 1)$ is the value of $[7, -3, 1]$ at $(0, 1)$, which is $1$. Indeed $7 - 11 + 5 = 1$.
:::

::: solution exr:qfld-39
We need $a \leq \sqrt{13} < 4$ and $b$ odd. For $b = \pm 1$ we have $ac = 10$, which gives $[1, 1, 10]$, $[2, 1, 5]$ and $[2, -1, 5]$. For $b = \pm 3$ we have $ac = 12$ with $a \geq 3$, which gives $[3, 3, 4]$. So $h(-39) = 4$.

The class $C$ of $[2, 1, 5]$ has the square with $e = 1$, $w = 1$, $A = 4$ and $B \equiv (1 - 39)/2 = -19 \equiv 5 \pmod 8$. This is $[4, 5, 4] \sim [4, -3, 3] \sim [3, 3, 4]$. It is not the principal class, so $C$ has order $4$ and the group is cyclic.
:::

::: solution exr:qfld-norm-nine
Since $10 \equiv 1 \pmod 3$, we have $(3) = \mathfrak{p}\mathfrak{p}'$ with $\mathfrak{p} \neq \mathfrak{p}'$. The ideals of norm $9$ are $(3)$, $\mathfrak{p}^2$ and $\mathfrak{p}'^2$. The number $1 + \sqrt{10}$ has norm $-9$ and is not divisible by $3$, so it generates $\mathfrak{p}^2$ or $\mathfrak{p}'^2$, and its conjugate generates the other one. The unit $\varepsilon = 3 + \sqrt{10}$ has norm $-1$. So $(1 + \sqrt{10})(3 + \sqrt{10}) = 13 + 4\sqrt{10}$ is a generator of norm $9$, and $13 - 4\sqrt{10}$ generates the conjugate ideal.

The units of norm $1$ are $\pm\eta^n$ with $\eta = \varepsilon^2 = 19 + 6\sqrt{10}$. So the solutions are given by
$$ x + y\sqrt{10} = \pm 3\eta^n, \quad \pm(13 + 4\sqrt{10})\eta^n, \quad \pm(13 - 4\sqrt{10})\eta^n, \qquad n \in \mathbb{Z} . $$
For example $(13 - 4\sqrt{10})\eta = 7 + 2\sqrt{10}$, and $49 - 40 = 9$.
:::

::: solution exr:qfld-six
Here $d = -24 = (-3) \cdot 8$. For the reduced forms we have $a \leq \sqrt 8 < 3$ and $b$ even. They are $[1, 0, 6]$ and $[2, 0, 3]$; for $a = b = 2$ the number $c = 28/8$ is not an integer. So $h(-24) = 2$, and there are two genera with one class each.

By @cor:qfld-genus-primes a prime $p \nmid 24$ is $x^2 + 6y^2$ exactly when $\chi_{-3}(p) = \chi_8(p) = 1$. This means $p \equiv 1 \pmod 3$ and $p \equiv \pm 1 \pmod 8$, that is, $p \equiv 1$ or $7 \pmod{24}$. The form $2x^2 + 3y^2$ takes the primes with both values $-1$: $p \equiv 2 \pmod 3$ and $p \equiv \pm 3 \pmod 8$, that is, $p \equiv 5$ or $11 \pmod{24}$. It also takes the primes $2$ and $3$.
:::

::: solution exr:qfld-sqrt-three
The integers are $\mathbb{Z}[\sqrt 3]$. Let $\xi = r + s\sqrt 3 \in K$. Choose integers $x, y$ with $\lvert r - x \rvert \leq \frac12$ and $\lvert s - y \rvert \leq \frac12$, and put $\kappa = x + y\sqrt 3$. Then
$$ -\frac34 \leq \operatorname{N}(\xi - \kappa) = (r - x)^2 - 3(s - y)^2 \leq \frac14 , $$
so $\lvert \operatorname{N}(\xi - \kappa) \rvert < 1$.
:::

::: solution exr:qfld-cycles-60
The number $b$ is even with $b^2 < 60$, and $\lvert ac \rvert = (60 - b^2)/4$ is $14$ for $b = 2$, $11$ for $b = 4$ and $6$ for $b = 6$. The condition $b > \lvert a + c \rvert$ fails for $14 = 1 \cdot 14 = 2 \cdot 7$ and for $11 = 1 \cdot 11$. For $6 = 1 \cdot 6 = 2 \cdot 3$ it holds, since $5 < 6$ and $1 < 6$. So there are eight reduced forms. The right neighbor of $[a, 6, c]$ is $[c, 6, a]$, because $6 \equiv -6 \pmod{2c}$ for $c \mid 6$. The cycles are
$$ \begin{gathered} [1, 6, -6], [-6, 6, 1]; \qquad [-1, 6, 6], [6, 6, -1]; \\ [2, 6, -3], [-3, 6, 2]; \qquad [-2, 6, 3], [3, 6, -2] . \end{gathered} $$
So $h^+(60) = 4$. The unit $\varepsilon = 4 + \sqrt{15}$ has norm $1$, so $h(60) = 2$. Since $60 = (-3) \cdot 5 \cdot (-4)$ has three prime divisors, there are $4$ genera, each with one class.
:::

::: solution exr:qfld-narrow
The map $[\mathfrak{a}]^+ \mapsto [\mathfrak{a}]$ is a surjective homomorphism from $\operatorname{Cl}^+(K)$ to $\operatorname{Cl}(K)$. Its kernel consists of the narrow classes of the principal ideals $(\lambda)$. If $\operatorname{N}(\lambda) > 0$, this class is $1$. If $\operatorname{N}(\lambda) < 0$, then $(\lambda) = \lambda/\sqrt d \cdot (\sqrt d)$ and $\operatorname{N}(\lambda/\sqrt d) = -\operatorname{N}(\lambda)/d > 0$, so it is the class of $(\sqrt d)$. So the kernel is $\{1, [(\sqrt d)]^+\}$.

The class of $(\sqrt d)$ is $1$ exactly when this ideal has a generator $u\sqrt d$ of positive norm, with a unit $u$. Since $\operatorname{N}(u\sqrt d) = -d\operatorname{N}(u)$, this means that there is a unit of norm $-1$. All units are $\pm\varepsilon^k$ with the norm $\operatorname{N}(\varepsilon)^k$, so it means $\operatorname{N}(\varepsilon) = -1$. In this case the kernel has one element and $h^+(d) = h(d)$. Otherwise it has two elements and $h^+(d) = 2h(d)$.
:::

::: solution exr:qfld-lucky
In each case $b$ is odd and $\lvert b \rvert \leq a \leq \sqrt{\lvert d \rvert/3}$. For $d = -43$ we have $a \leq 3$, and $ac = (b^2 + 43)/4$ is $11$ or $13$. For $d = -67$ we have $a \leq 4$, and $ac$ is $17$ or $19$ for $\lvert b \rvert = 1, 3$. For $d = -163$ we have $a \leq 7$, and $ac$ is $41, 43, 47$ or $53$. All these numbers are primes, and $a < c$, so $a = 1$. Then $b = 1$, and there is one reduced form.

The theorem says that $n^2 + n + 11$ is prime for $0 \leq n \leq 9$, $n^2 + n + 17$ for $0 \leq n \leq 15$, and $n^2 + n + 41$ for $0 \leq n \leq 39$.
:::

::: solution exr:qfld-composition
Let $s = (b_1 + b_2)/2$. The numbers $b_1, b_2, d$ have the same parity, so $s$ and $(b_1b_2 + d)/2$ are integers. The ideal $\mathfrak{a}_1\mathfrak{a}_2$ is generated over $\mathbb{Z}$ by the four products
$$ a_1a_2, \quad \frac{a_1b_2 + a_1\sqrt d}{2}, \quad \frac{a_2b_1 + a_2\sqrt d}{2}, \quad \frac{\frac{b_1b_2 + d}{2} + s\sqrt d}{2} . $$
By @prop:idfn-quadratic-ideals this ideal is $c\bigl(\mathbb{Z}A + \mathbb{Z}\frac{B + \sqrt d}{2}\bigr)$ with integers $c, A \geq 1$ and $B$. The coefficients of $\frac{\sqrt d}{2}$ in its elements are the multiples of $c$. By the list they are the multiples of $\gcd(a_1, a_2, s) = e$. So $c = e$. The norm is $e^2A = \operatorname{N}\mathfrak{a}_1\operatorname{N}\mathfrak{a}_2 = a_1a_2$, so $A = a_1a_2/e^2$.

We combine the last three products with the coefficients $u$, $v$, $w$ and get the element
$$ \frac12\Bigl(ua_1b_2 + va_2b_1 + w\frac{b_1b_2 + d}{2}\Bigr) + e\frac{\sqrt d}{2} $$
of the ideal. The elements with the coefficient $e$ are $e\frac{B + \sqrt d}{2} + eAk$ with $k \in \mathbb{Z}$. The comparison gives the congruence for $B$ modulo $2A$. By @ex:qfld-form-of-ideal the form of the ideal is $[A, B, (B^2 - d)/(4A)]$, since the factor $e > 0$ has positive norm and does not change the narrow class.
:::

::: solution exr:qfld-order-two
The class $C$ of $[a, b, c]$ has $C^2 = 1$ exactly when $C = C^{-1}$, that is, $[a, b, c] \sim [a, -b, c]$. If $b = 0$ the two forms are equal. If $a = b$, the shift with $k = -1$ carries $[a, a, c]$ to $[a, -a, c]$. If $a = c$, the exchange carries $[a, b, a]$ to $[a, -b, a]$.

Conversely, suppose that none of the three conditions holds. A reduced form with $\lvert b \rvert = a$ has $b = a$, so $0 < \lvert b \rvert < a < c$. Then $[a, -b, c]$ is also reduced, and it is a different form. By @thm:qfld-reduced the forms are not equivalent.
:::

::: solution exr:qfld-negative-unit
Here $d = p$ and $t = 1$, so by @thm:qfld-genus there is only one ambiguous class, the identity. The ideal $(\sqrt p)$ has the square $(p)$ with $\operatorname{N}(p) > 0$, so its narrow class is ambiguous. Hence $(\sqrt p) = (u\sqrt p)$ with a unit $u$ and $\operatorname{N}(u\sqrt p) = -p\operatorname{N}(u) > 0$. So $\operatorname{N}(u) = -1$. As $u = \pm\varepsilon^k$, we get $\operatorname{N}(\varepsilon) = -1$, and $h^+(p) = h(p)$ by @prop:qfld-narrow. A group without elements of order $2$ has odd order, so $h(p)$ is odd.
:::

::: solution exr:qfld-principal-genus
We have $-56 = (-7) \cdot 8$, and by @ex:qfld-genus-56 the principal genus consists of the classes of $x^2 + 14y^2$ and $2x^2 + 7y^2$. The second form takes the values $2$ and $7$. For a prime $p \nmid 56$ @cor:qfld-genus-primes gives the condition $\chi_{-7}(p) = \chi_8(p) = 1$. This means $p \equiv 1, 2, 4 \pmod 7$ and $p \equiv 1, 7 \pmod 8$. The Chinese remainder theorem gives the six residues $1, 9, 25$ (for $1$ modulo $8$) and $15, 23, 39$ (for $7$ modulo $8$).
:::

::: solution exr:qfld-5460
By @prop:idfn-class-bound every class contains an ideal of $\mathcal{O}_K$ of norm at most $\sqrt{1820} < 43$. This ideal is a product of prime ideals of norm at most $42$. So these primes generate the class group.

The primes $2, 3, 5, 7, 13$ are ramified, and their ideals have the squares $(p)$. The residues of $d$ modulo $11, 17, 19, 23, 29, 31, 41$ are $7, 14, 12, 14, 21, 27, 34$. None of them is a square, so these primes are inert and their ideals are principal. The remaining prime is $37$. Since $4^2 + 5460 = 4 \cdot 37 \cdot 37$, there is the form $[37, 4, 37]$, and it belongs to a prime ideal above $37$. It is reduced with $a = c$, so by @exr:qfld-order-two its class has order at most $2$. The conjugate ideal has the inverse class.

So the class group is generated by elements of order at most $2$, and every class is ambiguous. Since $t = 5$, @thm:qfld-genus gives $h(d) = 2^4 = 16$ and $16$ genera. So each genus has one class.
:::

::: solution exr:qfld-real-euclidean
*Parts 1 and 2.* In both cases $\mathcal{O}_K = \mathbb{Z}[\sqrt m]$. Suppose that $K$ is norm-Euclidean. For $\xi = \frac tm\sqrt m$ there are integers $z, x$ with $\bigl\lvert \operatorname{N}\bigl(z + (x - \frac tm)\sqrt m\bigr) \bigr\rvert < 1$. We multiply by $m$ and put $X = mx - t$. Then
$$ \lvert X^2 - mz^2 \rvert < m, \qquad X^2 - mz^2 \equiv t^2 \pmod m . $$
In Part 1 the numbers in the class of $t^2$ with absolute value less than $m$ are $t^2 - 5m$ and $t^2 - 6m$. So $X^2 - t^2$ is $m(z^2 - 5)$ or $m(z^2 - 6)$. Modulo $8$ we have $t^2 \equiv 1$ and $X^2 \equiv 0, 1, 4$, so the left side is $7$, $0$ or $3$. On the right side $z^2 - 5$ is $3$, $4$ or $7$ and $z^2 - 6$ is $2$, $3$ or $6$. For $m \equiv 3 \pmod 8$ the products are $1, 4, 5$ and $6, 1, 2$. For $m \equiv 7 \pmod 8$ they are $5, 4, 1$ and $6, 5, 2$. None of them is $0$, $3$ or $7$. This is a contradiction.

In Part 2 the numbers are $t^2 - 2m$ and $t^2 - 3m$, so $X^2 - t^2$ is $m(z^2 - 2)$ or $m(z^2 - 3)$. The left side is again $7$, $0$ or $3$ modulo $8$. The right side is even, so it must be $0$ modulo $8$. But $m \equiv 2 \pmod 4$, and neither $z^2 - 2$ nor $z^2 - 3$ is divisible by $4$. This is a contradiction.

*Part 3.* An open interval of length greater than $2$ contains an odd integer. For $m \geq 88$ we have $\sqrt{6m} - \sqrt{5m} > 2$, and for $m \geq 40$ we have $\sqrt{3m} - \sqrt{2m} > 2$. So only small $m$ remain. For $m \equiv 3 \pmod 4$ we take $t = 9$ for $15$, $t = 11$ for $23$, $t = 13$ for $31$, $t = 15$ for $39, 43$, $t = 17$ for $51, 55$, $t = 19$ for $67, 71$, and $t = 21$ for $79, 83, 87$. For $m \equiv 2 \pmod 4$ we take $t = 5$ for $10$, $t = 7$ for $22$, and $t = 9$ for $30, 34, 38$. The squarefree numbers that are left are $3, 7, 11, 19, 35, 47, 59$ and $2, 6, 14, 26$.

The fields with $m = 14, 26, 35, 47, 59$ need other arguments. For the others with $m \equiv 2, 3 \pmod 4$, for example for $m = 2$ and $3$, one shows that they are norm-Euclidean. For $m = 2$ the estimate of @exr:qfld-sqrt-three gives $\lvert \operatorname{N}(\xi - \kappa) \rvert \leq \frac12$. We do not prove the full list @eq:qfld-euclidean-list. In the literature the field with $m = 97$ was on the list for ten years, until Barnes and Swinnerton-Dyer removed it in 1952 [@lemmermeyer1995].
:::

::: solution exr:qfld-table
The functions `Fundamental` and `Reduced` of the package `quadratic` do this. There are $3043$ fundamental discriminants. The class number $1$ occurs for the $9$ discriminants of @thm:qfld-class-number-one, the class number $2$ for the $18$ discriminants in @sec:qfld-euler, and the class number $3$ for $16$ discriminants, from $-23$ to $-907$. The largest class number is $139$, at $d = -9239$.
:::

::: solution exr:qfld-lean
```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.Tactic.Linarith

example (x : ℤ√(-5)) : IsUnit x ↔ x = 1 ∨ x = -1 := by
  rw [← Zsqrtd.norm_eq_one_iff' (by norm_num)]
  constructor
  · intro h
    rw [Zsqrtd.norm_def] at h
    have him : x.im = 0 := by
      by_contra hne
      have : 0 < x.im * x.im := mul_self_pos.mpr hne
      nlinarith [mul_self_nonneg x.re]
    have hre : (x.re - 1) * (x.re + 1) = 0 := by
      rw [him] at h
      linarith
    rcases mul_eq_zero.mp hre with h1 | h1
    · left
      ext
      · simp only [Zsqrtd.re_one]; linarith
      · simpa using him
    · right
      ext
      · simp only [Zsqrtd.re_neg, Zsqrtd.re_one]; linarith
      · simpa using him
  · rintro (rfl | rfl) <;> simp [Zsqrtd.norm_def]
```

The unit $x$ has norm $1$, so $x_1^2 + 5x_2^2 = 1$ for its two coordinates. If the second coordinate `x.im` is not $0$, its square is at least $1$ and the sum is at least $5$. So it is $0$, and $(x_1 - 1)(x_1 + 1) = 0$.
:::
