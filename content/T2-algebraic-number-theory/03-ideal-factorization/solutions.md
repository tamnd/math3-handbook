---
title: Solutions
---

## Check yourself

::: answer chk:idfn-opening
1. $2 - \sqrt{-26} = 3 - (1 + \sqrt{-26})$. So each of the pairs $3, 1 + \sqrt{-26}$ and $3, 2 - \sqrt{-26}$ consists of combinations of the other.
2. No. $\mathfrak{q}^2\mathfrak{q}' = \mathfrak{q} \cdot (3) = 3\mathfrak{q}$. If $3\mathfrak{q} = (\gamma)$, then $\gamma \in (3)$ and $\mathfrak{q} = (\gamma/3)$, but $\mathfrak{q}$ is not principal.
3. Let $\delta = 4 + \sqrt{-5}$, so $\delta\delta' = 21$. The product is $(21, 3\delta, 7\delta, \delta^2)$. All generators are multiples of $\delta$, and $7\delta - 2 \cdot 3\delta = \delta$. So the product is $(4 + \sqrt{-5})$.
:::

::: answer chk:idfn-dedekind
1. The ideals that contain $2$ divide $(2) = \mathfrak{p}_2^2$. They are $(1)$, $\mathfrak{p}_2$ and $(2)$. The ideals that contain $1 + \sqrt{-5}$ divide $\mathfrak{p}_2\mathfrak{p}_3$. They are $(1)$, $\mathfrak{p}_2$, $\mathfrak{p}_3$ and $(1 + \sqrt{-5})$.
2. The sum has the smaller exponents and the intersection the larger ones. So the sum is $\mathfrak{p}_2$ and the intersection is $\mathfrak{p}_2^2\mathfrak{p}_3 = 2\mathfrak{p}_3$. Neither is principal. The norms $2$ and $3$ are not values of $a^2 + 5b^2$, so $\mathfrak{p}_2$ and $\mathfrak{p}_3$ have no generator. A generator $\gamma$ of $2\mathfrak{p}_3$ would give the generator $\gamma/2$ of $\mathfrak{p}_3$.
3. The second one, the units. For example $(-1)(-4) = 2^2$. In $\mathbb{Z}$ every ideal is principal, so the first obstacle is absent, and $a$ is a square or the negative of a square.
:::

::: answer chk:idfn-norm
1. $\operatorname{N}\mathfrak{p}_2 = 2$ and $\operatorname{N}\mathfrak{p}_3 = 3$ by A7, @prop:dede-quadratic-primes. The norm is multiplicative, so $\operatorname{N}(\mathfrak{p}_2^3\mathfrak{p}_3) = 8 \cdot 3 = 24$.
2. The quotient by $(2)$ is $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, so $d_1 = d_2 = 2$. The norm of $(1 + \sqrt{-5})$ is $6 = d_1d_2$ with $d_1 \mid d_2$, so $d_1^2 \mid 6$ and $d_1 = 1$, $d_2 = 6$.
3. No. The norm divides $\operatorname{N}(1 + 2i) = 5$. Since $5 = (1 + 2i)(1 - 2i)$, the ideal is $(1 + 2i)$, of norm $5$.
:::

::: answer chk:idfn-computing
1. In the coordinates of $\sqrt{-5}, 1$ the ideal $(3)$ has the rows $(3, 0)$ and $(0, 3)$. For $\mathfrak{p}_7$ we have $7 \mid 3^2 + 5$, so $\mathfrak{p}_7 = \mathbb{Z}7 + \mathbb{Z}(3 + \sqrt{-5})$ with the rows $(1, 3)$ and $(0, 7)$.
2. $ac^2 = 4$ gives $c = 2, a = 1, b = 0$, which is the ideal $(2)$, or $c = 1, a = 4$ with $4 \mid b^2 + 5$. For $b = 0, 1, 2, 3$ the values of $b^2 + 5$ are $5, 6, 9, 14$, and $4$ divides none of them. So $(2)$ is the only one.
3. The elements $\theta, \theta^2, \theta^3 = 2$ are a basis of $(\theta)$. In the coordinates of $\theta^2, \theta, 1$ the matrix has the diagonal $1, 1, 2$ and zeros elsewhere. It is in Hermite normal form, and the norm is $2$.
:::

::: answer chk:idfn-classes
1. The class $[\mathfrak{q}]$ has order $3$ and $[\mathfrak{t}]$ has order $2$ in an abelian group, so $[\mathfrak{q}\mathfrak{t}]$ has order $6$. It generates the group.
2. Yes. The norms $3$ and $7$ are not values of $a^2 + 5b^2$, so neither prime is principal. In a group of order $2$ the product of two elements different from $1$ is $1$.
3. Here $t = 0$, $m = 26$ and $\operatorname{N}\mathfrak{t} = 2$. The loop runs while $104v^2 \leq 8$, so only $v = 0$ occurs. Then $s = 2$ is the integer part of $\sqrt 8$, and the candidates are $u = 1$ and $u = -1$. Their norm is $1$ and not $2$, so there is no generator.
:::

::: answer chk:idfn-elements
1. $(30) = (2)(3)(5) = \mathfrak{p}_2^2\,\mathfrak{p}_3\,\mathfrak{p}_3'\,(\sqrt{-5})^2$. The prime $(\sqrt{-5})$ of norm $5$ is principal, and the four others are not. So every length is $2 + 4/2 = 4$.
2. $(2) = \mathfrak{t}^2$ is not a prime ideal, so $2$ is not a prime element. It is irreducible, because $\mathfrak{t}$ is not principal.
3. The first is isomorphic to $\mathcal{O}_K \oplus \mathfrak{p}_2\mathfrak{p}_3$, and $\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$ is principal. So it is free. The second is in the form of @eq:idfn-steinitz with the class $[\mathfrak{p}_2] \neq 1$, so it is not free.
:::

::: answer chk:idfn-ideal-numbers
1. $(2, \sqrt{-6})^2 = (4, 2\sqrt{-6}, -6)$ contains $6 - 4 = 2$, and all its generators are multiples of $2$. So it is $(2)$, and $\sqrt 2$ is an ideal number for the ideal.
2. The square of $(7 + 3\sqrt{-5})/\sqrt 2$ is $(49 - 45 + 42\sqrt{-5})/2 = 2 + 21\sqrt{-5}$. This is an algebraic integer, so the quotient is one, and $7 + 3\sqrt{-5} \in \mathfrak{p}_2$. In fact $7 + 3\sqrt{-5} = 4 + 3(1 + \sqrt{-5})$.
3. Up to a unit. If $\beta\mathcal{O}_L = \beta_1\mathcal{O}_L$, then $\beta_1/\beta$ is a unit of $\mathcal{O}_L$, and every unit multiple of $\beta$ is an ideal number for $\mathfrak{a}$ too.
:::

::: answer chk:idfn-equations
1. In the use of @lem:idfn-power-principal: the class group has order $2$, and $2$ is prime to the exponent $3$. For squares the step fails. The equation $y^2 + 5 = x^2$ has the solution $(3, 2)$, and $(2 + \sqrt{-5}) = \mathfrak{p}_3'^2$, where $\mathfrak{p}_3'$ is not principal.
2. For $d = 7$ the number $x$ can be even, since $y^2 \equiv -7 \equiv 1 \pmod 4$ has solutions. For $y = 1$ the numbers $1 + \sqrt{-7}$ and $1 - \sqrt{-7}$ are both divisible by $2$ in the ring of integers, because $(1 \pm \sqrt{-7})/2$ are integers. So the two ideals are not coprime.
3. $\varepsilon = -3 + \sqrt{-26}$. Its norm is $9 + 26 = 35 = x$, and $a^3 - 78a = -27 + 234 = 207$ for $a = -3$.
:::

## Exercises

::: solution exr:idfn-norm-three
Since $3 \mid 1^2 + 5$, @prop:idfn-quadratic-ideals shows that $\mathbb{Z}3 + \mathbb{Z}(1 + \sqrt{-5})$ is an ideal of norm $3$. It contains both generators and is contained in $\mathfrak{p}_3$, so it is $\mathfrak{p}_3$.

The norm of $\mathfrak{p}_3^2$ is $9$. Let $\alpha = 1 + \sqrt{-5}$. The ideal contains $9$, $3\alpha$ and $\alpha^2 = -4 + 2\sqrt{-5}$, so it contains $3\alpha - \alpha^2 = 7 + \sqrt{-5}$. Now $9 \mid 7^2 + 5 = 54$, so $\mathbb{Z}9 + \mathbb{Z}(7 + \sqrt{-5})$ is an ideal of norm $9$ inside $\mathfrak{p}_3^2$, and the two are equal. The matrix has the rows $(1, 7)$ and $(0, 9)$. The element $2 - \sqrt{-5} = 9 - (7 + \sqrt{-5})$ of the ideal has the norm $4 + 5 = 9$, so it is a generator.
:::

::: solution exr:idfn-minus-six
1. $\mathfrak{a}^2 = (4, 2\sqrt{-6}, -6)$ contains $6 - 4 = 2$, and all generators are multiples of $2$. So $\mathfrak{a}^2 = (2)$ and $(\operatorname{N}\mathfrak{a})^2 = 4$, so $\operatorname{N}\mathfrak{a} = 2$. A generator would have the norm $a^2 + 6b^2 = 2$, which is impossible.
2. $\mathfrak{b}^2 = (9, 3\sqrt{-6}, -6)$ contains $9 - 6 = 3$, so $\mathfrak{b}^2 = (3)$. The ideal $\mathfrak{a}\mathfrak{b} = (6, 2\sqrt{-6}, 3\sqrt{-6}, -6)$ contains $\sqrt{-6}$, which divides all four generators, so $\mathfrak{a}\mathfrak{b} = (\sqrt{-6})$. Hence $(6) = \mathfrak{a}\mathfrak{a}\mathfrak{b}\mathfrak{b}$. The grouping $\mathfrak{a}^2 \cdot \mathfrak{b}^2$ is $2 \cdot 3$, and the grouping $\mathfrak{a}\mathfrak{b} \cdot \mathfrak{a}\mathfrak{b}$ is $(\sqrt{-6})^2$ up to the unit $-1$.
:::

::: solution exr:idfn-prime-norm
Let $\operatorname{N}\mathfrak{a}$ be a prime number. Then $\mathfrak{a} \neq \mathcal{O}_K$, so $\mathfrak{a}$ has at least one prime factor. The norm is the product of the norms of the prime factors, and each of these is greater than $1$. So there is exactly one factor, and $\mathfrak{a}$ is prime.

The converse is false. In $\mathbb{Z}[i]$ the ideal $(3)$ is prime of norm $9$ by A7, @prop:dede-quadratic-primes, because $-1$ is not a square modulo $3$.
:::

::: solution exr:idfn-gauss-four
We use @prop:idfn-quadratic-ideals with $\omega = i$. The ideals are given by $ac^2$ and $a \mid b^2 + 1$. For the norm $4$, $c = 2$ and $a = 1$ gives $(2)$. For $c = 1$ and $a = 4$ we need $4 \mid b^2 + 1$, which never holds. So $(2) = (1 + i)^2$ is the only ideal of norm $4$. For the norm $5$, $c = 1$ and $5 \mid b^2 + 1$ gives $b = 2$ and $b = 3$. These are the ideals $(2 + i)$ and $\mathbb{Z}5 + \mathbb{Z}(3 + i) = (2 - i)$, since $2 - i = 5 - (3 + i)$ has norm $5$.
:::

::: solution exr:idfn-primes
1. By @exr:nfld-infinitely-many-primes, $\mathfrak{p}$ contains exactly one prime number $p$. The ideal $\mathfrak{p} \cap \mathbb{Z}$ of $\mathbb{Z}$ contains $p\mathbb{Z}$ and does not contain $1$. Since $p\mathbb{Z}$ is a maximal ideal, the two are equal.
2. By the same exercise $\mathfrak{p}$ is maximal, so $\mathcal{O}_K/\mathfrak{p}$ is a field. It is finite by @cor:nfld-ideal-rank. The kernel of $\mathbb{Z} \to \mathcal{O}_K/\mathfrak{p}$ is $p\mathbb{Z}$, so the field contains $\mathbb{F}_p$ and has $p^f$ elements with $f \geq 1$. Since $p\mathcal{O}_K \subseteq \mathfrak{p}$, the field is a quotient of $\mathcal{O}_K/p\mathcal{O}_K$. This group has $p^n$ elements, because $\mathcal{O}_K \cong \mathbb{Z}^n$. So $f \leq n$.
3. A prime $\mathfrak{p}$ contains $p$ exactly when $\mathfrak{p} \supseteq p\mathcal{O}_K$, and by @prop:idfn-divides this holds exactly when $\mathfrak{p}$ divides $p\mathcal{O}_K$. The ideal $p\mathcal{O}_K$ has finitely many prime factors. It has at least one, because $p\mathcal{O}_K \neq \mathcal{O}_K$: the quotient has $p^n > 1$ elements.
:::

::: solution exr:idfn-norm-inside
Let $m = \operatorname{N}\mathfrak{a}$. The additive group $\mathcal{O}_K/\mathfrak{a}$ has $m$ elements, so $m$ times each of its elements is $0$. For the coset of $1$ this says $m \in \mathfrak{a}$.

The norm need not be the least positive integer in $\mathfrak{a}$. The ideal $(2)$ of $\mathbb{Z}[i]$ has norm $4$ and contains $2$.
:::

::: solution exr:idfn-finite
Let $m \leq X$ be a positive integer. An ideal $\mathfrak{a}$ of norm $m$ contains $m$, so $m\mathcal{O}_K \subseteq \mathfrak{a} \subseteq \mathcal{O}_K$. The quotient $\mathcal{O}_K/m\mathcal{O}_K$ is finite, so it has finitely many subgroups, and $\mathfrak{a}$ is the preimage of one of them. So there are finitely many ideals of norm $m$. There are finitely many $m \leq X$.
:::

::: solution exr:idfn-pid-gcd
1. Since $g \in (a, b)$, we have $g = ra + sb$. Since $a, b \in (g)$, $g$ divides $a$ and $b$. If $d$ divides $a$ and $b$, then $d$ divides $ra + sb = g$. So $g$ is a greatest common divisor.
2. The norms are $4$ and $6$. The norm of a common divisor divides both, so it is $1$ or $2$. The value $2$ is not of the form $a^2 + 5b^2$, so every common divisor is a unit, and $1$ is a greatest common divisor. The numbers $2r + (1 + \sqrt{-5})s$ form the ideal $\mathfrak{p}_2$ of norm $2$, which does not contain $1$.
:::

::: solution exr:idfn-prime-to-six
Take $\mathfrak{p}_7 = (7, 3 + \sqrt{-5})$, of norm $7$. It is a prime over $7$ by A7, @prop:dede-quadratic-primes, since $3^2 \equiv -5 \pmod 7$. The number $7$ is not of the form $a^2 + 5b^2$, so $\mathfrak{p}_7$ is not principal. The class group has order $2$, so $\mathfrak{p}_7 \sim \mathfrak{p}_2$.

To find $\lambda$, note that $3 + \sqrt{-5} = 2 + (1 + \sqrt{-5})$ is in $\mathfrak{p}_2$ and in $\mathfrak{p}_7$, and its norm is $14$. The two primes are different, so $(3 + \sqrt{-5}) \subseteq \mathfrak{p}_2\mathfrak{p}_7$, and both have norm $14$. So $\mathfrak{p}_2\mathfrak{p}_7 = (3 + \sqrt{-5})$. With $\mathfrak{p}_2^2 = (2)$ we get $2\mathfrak{p}_7 = \mathfrak{p}_2^2\mathfrak{p}_7 = (3 + \sqrt{-5})\mathfrak{p}_2$. So $\mathfrak{p}_7 = \lambda\mathfrak{p}_2$ with $\lambda = (3 + \sqrt{-5})/2$. The other solutions are the products with $-1$.
:::

::: solution exr:idfn-minus-13
Since $-13 \equiv 3 \pmod 4$, the ring of integers is $R = \mathbb{Z}[\sqrt{-13}]$. Let $y^2 + 13 = x^3$, and put $\delta = y + \sqrt{-13}$ and $\delta' = y - \sqrt{-13}$.

A prime $\mathfrak{p}$ that divides $(\delta)$ and $(\delta')$ contains $x$ and $2\sqrt{-13}$. So the prime number $p \in \mathfrak{p}$ divides $x$ and $52$. If $p = 2$, then $y^2 \equiv -13 \equiv 3 \pmod 4$, which is impossible. If $p = 13$, then $13 \mid y$ and $13^2 \mid x^3 - y^2 = 13$, which is false. So the ideals are coprime, and $(\delta) = \mathfrak{a}^3$ by @prop:idfn-product-power.

The class group has order $2$, which is prime to $3$, so $\mathfrak{a}$ is principal by @lem:idfn-power-principal. The units of $R$ are $\pm 1$, and both are cubes. So $\delta = (a + b\sqrt{-13})^3$ with integers $a, b$, and
$$ y = a^3 - 39ab^2, \qquad 1 = b(3a^2 - 13b^2) . $$
So $b = \pm 1$ and $3a^2 = 13 \pm 1$ with the same sign. For $b = 1$, $3a^2 = 14$ is impossible. For $b = -1$, $3a^2 = 12$ gives $a = \pm 2$. Then $x = a^2 + 13b^2 = 17$ and $y = a^3 - 39a = \mp 70$. Conversely $70^2 + 13 = 4913 = 17^3$.
:::

::: solution exr:idfn-units-modulo
1. Let $\mathfrak{a} = \prod \mathfrak{p}_i^{k_i}$. By A7, @prop:dede-crt, the map from $\mathcal{O}_K/\mathfrak{a}$ to the product of the rings $\mathcal{O}_K/\mathfrak{p}_i^{k_i}$ is surjective. It is injective, because an element that is in all $\mathfrak{p}_i^{k_i}$ is in $\mathfrak{a}$ by @prop:idfn-divides. So it is an isomorphism of rings, and the numbers of units multiply. Consider $\mathcal{O}_K/\mathfrak{p}^k$. If $x \notin \mathfrak{p}$, then $x\mathcal{O}_K + \mathfrak{p}^k$ is divisible by no prime, because such a prime would contain $\mathfrak{p}^k$ and so be $\mathfrak{p}$. So $x\mathcal{O}_K + \mathfrak{p}^k = \mathcal{O}_K$, and $x$ is a unit modulo $\mathfrak{p}^k$. If $x \in \mathfrak{p}$, then $x$ is no unit modulo $\mathfrak{p}^k$. So the number of units is $\operatorname{N}\mathfrak{p}^k$ minus the number of elements of $\mathfrak{p}/\mathfrak{p}^k$, which is $\operatorname{N}\mathfrak{p}^{k-1}$ by @thm:idfn-norm-multiplicative. This is $\operatorname{N}\mathfrak{p}^k\bigl(1 - \frac{1}{\operatorname{N}\mathfrak{p}}\bigr)$, and the product over $i$ is the claim.
2. Let $\varphi(\mathfrak{a})$ be this number. If $x\mathcal{O}_K$ and $\mathfrak{a}$ are coprime, then $x^{\varphi(\mathfrak{a})} \equiv 1 \pmod{\mathfrak{a}}$. The coset of $x$ is a unit, and its order divides the order of the group of units.
3. $(6) = \mathfrak{p}_2^2\,\mathfrak{p}_3\,\mathfrak{p}_3'$ has norm $36$, and $36 \cdot \frac12 \cdot \frac23 \cdot \frac23 = 8$.
:::

::: solution exr:idfn-class-prime-to
Let $c$ be a class, and let $\mathfrak{a}$ be an ideal of $\mathcal{O}_K$ in the class $c^{-1}$. Let $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ be the primes that divide $\mathfrak{b}$. By the second part of A7, @prop:dede-crt, there is a nonzero $\alpha \in \mathfrak{a}$ with $v_{\mathfrak{p}_i}(\alpha) = v_{\mathfrak{p}_i}(\mathfrak{a})$ for all $i$. (If $r = 0$, take any nonzero $\alpha \in \mathfrak{a}$.) Then $\alpha\mathfrak{a}^{-1}$ is an ideal of $\mathcal{O}_K$, since $\alpha \in \mathfrak{a}$. It is in the class $c$, and its exponent at each $\mathfrak{p}_i$ is $0$. So it is coprime to $\mathfrak{b}$.
:::

::: solution exr:idfn-minus-14
The ring $\mathbb{Z}[\sqrt{-14}]$ is the ring of integers, since $-14 \equiv 2 \pmod 4$. The norm is $a^2 + 14b^2$, and its values up to $27$ are $0, 1, 4, 9, 14, 15, 16, 18, 23, 25$. The equation $5^2 + 14 \cdot 2^2 = 81$ gives the second factorization.

1. A factor of $3$ that is not a unit and not associated to $3$ has the norm $3$, which is not a value. So $3$ is irreducible. If $5 \pm 2\sqrt{-14}$ is a product of two elements that are not units, then their norms are $3$ and $27$, or $9$ and $9$. The value $3$ does not occur, and $9$ occurs only for $\pm 3$. But $3$ does not divide $5 \pm 2\sqrt{-14}$. So these two numbers are irreducible.
2. We have $1^2 \equiv -14 \pmod 3$. By A7, @prop:dede-quadratic-primes, $\mathfrak{p}$ and its conjugate $\mathfrak{p}'$ are the primes over $3$, they are different, and $\mathfrak{p}\mathfrak{p}' = (3)$. The ideal $(5 + 2\sqrt{-14})$ has norm $3^4$, so it is $\mathfrak{p}^i\mathfrak{p}'^{4-i}$ for some $i$. It is not contained in $(3) = \mathfrak{p}\mathfrak{p}'$, so it is $\mathfrak{p}^4$ or $\mathfrak{p}'^4$. Now $5 + 2\sqrt{-14} = 3 + 2(1 + \sqrt{-14})$ is in $\mathfrak{p}$, so it is $\mathfrak{p}^4$. The order of $[\mathfrak{p}]$ divides $4$. If $\mathfrak{p}^2$ were principal, its generator would have norm $9$, so $\mathfrak{p}^2 = (3) = \mathfrak{p}\mathfrak{p}'$ and $\mathfrak{p} = \mathfrak{p}'$, which is false. So the order is $4$.
:::

::: solution exr:idfn-extension
The inclusion $\mathfrak{a} \subseteq \mathfrak{a}\mathcal{O}_L \cap K$ follows from the definition. Let $x \in \mathfrak{a}\mathcal{O}_L \cap K$. For each $y \in \mathfrak{a}^{-1}$ the product $xy$ is in $K$, and
$$ xy \in \mathfrak{a}^{-1}\mathfrak{a}\mathcal{O}_L = \mathcal{O}_L . $$
So $xy$ is an algebraic integer in $K$, that is, $xy \in \mathcal{O}_K$. Hence $x\mathfrak{a}^{-1} \subseteq \mathcal{O}_K$. Multiplication by $\mathfrak{a}$ gives $x\mathcal{O}_K \subseteq \mathfrak{a}$, so $x \in \mathfrak{a}$.

If $\mathfrak{a}\mathcal{O}_L = \mathfrak{b}\mathcal{O}_L$, then the intersections with $K$ are equal, so $\mathfrak{a} = \mathfrak{b}$.
:::

::: solution exr:idfn-gcd
1. Let $\mathfrak{g} = (a, b)$, a nonzero ideal with $\mathfrak{g}^m$ principal for some $m \geq 1$. By @thm:idfn-ideal-numbers there are a number field $L \supseteq K$ and $g \in \mathcal{O}_L$ with $\mathfrak{g}\mathcal{O}_L = g\mathcal{O}_L$. Since $a, b \in g\mathcal{O}_L$, $g$ divides both. The ideal $\mathfrak{g}\mathcal{O}_L$ is the set of all $ra + sb$ with $r, s \in \mathcal{O}_L$, and it contains $g$.
2. A common divisor of $a$ and $b$ in $\mathcal{O}_L$ divides every $ra + sb$, and so $g$.
3. Let $\alpha = 1 + \sqrt{-5}$ and $\gamma = \alpha/\sqrt 2$, which is an integer by @ex:idfn-sqrt-2. We write $2$ in the generators $4$, $2\alpha$, $\alpha^2$ of $\mathfrak{p}_2^2 = (2)$. Since $\alpha^2 = -4 + 2\sqrt{-5}$,
$$ 2 = 2\alpha - \alpha^2 - 4 . $$
Division by $\sqrt 2$ gives $\sqrt 2 = \sqrt 2\,\alpha - \gamma\alpha - 2\sqrt 2$. So $r = -\sqrt 2$ and $s = \sqrt 2 - \gamma$ work.
:::

::: solution exr:idfn-carlitz-converse
1. Let $\mathfrak{p} \in c$ and $\mathfrak{r} \in c^{-1}$ be primes. The ideals $\mathfrak{p}^m$, $\mathfrak{r}^m$ and $\mathfrak{p}\mathfrak{r}$ are principal. Let $\pi$, $\rho$ and $\sigma$ be generators. The product of $i$ factors $\mathfrak{p}$ has the class $c^i$, which is not $1$ for $0 < i < m$. So $\pi$ is irreducible, and $\rho$ too. The ideals $\mathfrak{p}$ and $\mathfrak{r}$ are not principal, so $\sigma$ is irreducible. Now $(\pi)(\rho) = \mathfrak{p}^m\mathfrak{r}^m = (\sigma)^m$. So $\pi\rho$ is a unit times $\sigma^m$. The unit can be joined to one factor $\sigma$. So $\pi\rho$ has factorizations of the lengths $2$ and $m$, and $m \geq 3$.
2. Let $c_1 \neq c_2$ be two classes different from $1$. Then $c_3 = c_1c_2$ is not $1$, because $c_1c_2 = 1$ would give $c_2 = c_1^{-1} = c_1$. Let $\mathfrak{p}_i$ be a prime in $c_i$. The product $\mathfrak{p}_1\mathfrak{p}_2\mathfrak{p}_3$ has the class $c_3^2 = 1$, so it has a generator $\tau$. No single $\mathfrak{p}_i$ is principal. A product of two of them has the class of the third, since $c_3^{-1} = c_3$ and so on, and it is not principal. So $\tau$ is irreducible. Each $\mathfrak{p}_i^2$ has a generator $\pi_i$, which is irreducible. Then $\tau^2$ is a unit times $\pi_1\pi_2\pi_3$, with factorizations of the lengths $2$ and $3$.
3. Suppose that $\operatorname{Cl}(K)$ is finite with more than two elements. Each class has a finite order. If one order is at least $3$, part 1 applies. If not, all $c^2 = 1$ and part 2 applies. In both cases one integer has factorizations of two lengths, so $\mathcal{O}_K$ is not half-factorial.
4. No element of $\mathbb{Z}[\sqrt{-26}]$ has norm $5$, so $5$ is irreducible, and $(5) = \mathfrak{r}\mathfrak{r}'$ with $\mathfrak{r} = (5, 2 + \sqrt{-26})$, by A7, @prop:dede-quadratic-primes. We have $109^2 + 26 \cdot 12^2 = 11881 + 3744 = 15625 = 5^6$, so
$$ 5^6 = (109 + 12\sqrt{-26})(109 - 12\sqrt{-26}) . $$
The left side has length $6$. The ideal $(109 + 12\sqrt{-26})$ has norm $5^6$ and is not contained in $(5)$, so it is $\mathfrak{r}^6$ or $\mathfrak{r}'^6$. The class of $\mathfrak{r}$ has the order $6$: the powers $\mathfrak{r}^2$ and $\mathfrak{r}^3$ are not principal. A generator of $\mathfrak{r}^2$ would have norm $25$, so it would be $\pm 5$, but $\mathfrak{r}^2 \neq \mathfrak{r}\mathfrak{r}'$. A generator of $\mathfrak{r}^3$ would have norm $125$, but $a^2 + 26b^2 = 125$ has no solution, since $125$, $99$ and $21$ are not squares. As in part 1, both factors on the right are irreducible. So $15625$ has the lengths $2$ and $6$.
:::

::: solution exr:idfn-compute
Let $\omega = (1 + \sqrt{-23})/2$, so $\omega^2 = \omega - 6$ and $\operatorname{N}(b + \omega) = b^2 + b + 6$. By @prop:idfn-quadratic-ideals the ideals of norm at most $50$ come from the triples with $ac^2 \leq 50$, $0 \leq b < a$ and $a \mid b^2 + b + 6$. Two ideals $\mathfrak{a}$ and $\mathfrak{b}$ are in one class exactly when $\mathfrak{a}\mathfrak{b}'$ is principal (@lem:idfn-conjugate), and @alg:idfn-generator decides this. The package `examples/T2/ideals` has the function `Classes`. It finds $98$ ideals in $3$ classes. The class of $(1)$ has $32$ ideals, and the classes of $\mathfrak{c} = (2, \omega)$ and $\mathfrak{c}' = (2, 1 + \omega)$ have $33$ each.

@prop:idfn-class-bound gives the number of classes without the long list. The bound is $\sqrt{23/3} < 3$, and the ideals of norm at most $2$ are $(1)$, $\mathfrak{c}$ and $\mathfrak{c}'$. The norm of $u + v\omega$ is $u^2 + uv + 6v^2$, and $4$ times it is $(2u + v)^2 + 23v^2$. This is never $8$, so $\mathfrak{c}$ is not principal. The number $-2 + \omega \in \mathfrak{c}$ has norm $4 - 2 + 6 = 8$, and it is not a multiple of $2$. Since $\mathfrak{c}\mathfrak{c}' = (2)$, it generates $\mathfrak{c}^3$. So $[\mathfrak{c}]$ has order $3$.

The numbers $m \leq 50$ that are norms of ideals and not of elements are $2, 3, 13, 29, 31, 41, 46, 47, 50$.
:::

::: solution exr:idfn-lean
```lean
import Mathlib.RingTheory.Ideal.Norm.AbsNorm
import Mathlib.NumberTheory.Zsqrtd.GaussianInt
import Mathlib.RingTheory.DedekindDomain.PID

/-- The basis `1, i` of the Gaussian integers. -/
noncomputable def basisOneI : Module.Basis (Fin 2) ℤ GaussianInt :=
  .ofEquivFun
    { toFun := fun z => ![z.re, z.im]
      invFun := fun v => ⟨v 0, v 1⟩
      map_add' := fun x y => by ext i; fin_cases i <;> simp
      map_smul' := fun c x => by ext i; fin_cases i <;> simp
      left_inv := fun x => by simp
      right_inv := fun v => by ext i; fin_cases i <;> simp }

example (a : GaussianInt) :
    Ideal.absNorm (Ideal.span {a}) = (a.re ^ 2 + a.im ^ 2).natAbs := by
  have : Module.Free ℤ GaussianInt := .of_basis basisOneI
  have : Module.Finite ℤ GaussianInt := .of_basis basisOneI
  rw [Ideal.absNorm_span_singleton, Algebra.norm_eq_matrix_det basisOneI, Matrix.det_fin_two]
  simp [Algebra.leftMulMatrix_eq_repr_mul, basisOneI]
  ring_nf
```

The two `have` lines tell Lean that $\mathbb{Z}[i]$ is a free abelian group with a finite basis. The rewriting turns the norm of the ideal into the determinant of the matrix of $z \mapsto az$ in the basis $1, i$. The matrix has the rows $x, -y$ and $y, x$, and its determinant is $x^2 + y^2$.
:::
