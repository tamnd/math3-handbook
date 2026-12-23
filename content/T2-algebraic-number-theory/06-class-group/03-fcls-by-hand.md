---
title: Class groups by hand
---

The ideals of norm at most $M_K$ represent all classes. We need fewer ideals than these, because each of them is a product of primes, and the primes already carry all the information. In this section we compute seven class groups with paper and pencil.

## Generators and relations

::: proposition prop:fcls-generators (Generators of the class group) {lean="none: the generators and the relations of the class group from the primes of small norm need the factorization of small ideals and a reduction of the lattice of relations, which Mathlib does not have"}
Let $\mathfrak{p}_1, \dots, \mathfrak{p}_k$ be the primes of $K$ with norm at most $M_K$.

1. The classes $[\mathfrak{p}_1], \dots, [\mathfrak{p}_k]$ generate $\operatorname{Cl}(K)$.
2. For integers $e_1, \dots, e_k$ we have $[\mathfrak{p}_1]^{e_1}\cdots[\mathfrak{p}_k]^{e_k} = 1$ exactly when $\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_k^{e_k} = (\alpha)$ for some $\alpha \in K^\times$.
:::

@exr:fcls-generators asks for the proof. The condition is on the norm of the prime, and not on the prime number below it. If $p \leq M_K$ but the prime $\mathfrak{p}$ over $p$ has the norm $p^f > M_K$, then we can leave $\mathfrak{p}$ out. @fig:fcls-bound shows the primes that remain for the seven fields of this section.

::: figure fig:fcls-bound {fig=t2-fcls-bound width=0.8}
The primes of norm at most $M_K$ for seven fields. The vertical mark in each row is the bound $M_K$, and each dot is one prime at the place of its norm. Two dots above each other are two conjugate primes. For $\mathbb{Q}(\zeta_7)$ no prime lies below the bound.
:::

So a class group is computed in two halves.

- **Upper half.** Factor $p\mathcal{O}_K$ for the prime numbers $p \leq M_K$ with @thm:ramk-kummer-dedekind, and list the primes of norm at most $M_K$. Then look for elements whose norm has only small prime factors. Each of them gives a relation. The relations bound the group from above.
- **Lower half.** Show that certain products of the primes are not principal. If $\mathfrak{a} = (\alpha)$, then $\operatorname{N}(\alpha) = \pm\operatorname{N}\mathfrak{a}$ (@prop:idfn-norm-principal). So $\mathfrak{a}$ is not principal when this norm equation has no solution in $\mathcal{O}_K$.

Both halves are needed. The first one by itself never shows that a group is not trivial.

## Imaginary quadratic fields

@ex:fcls-minus-5 did the field $\mathbb{Q}(\sqrt{-5})$: one prime, the relation $\mathfrak{p}_2^2 = (2)$, and the equation $a^2 + 5b^2 = 2$ without solutions. The next field has elements with half integers.

::: example ex:fcls-minus-23 (The field $\mathbb{Q}(\sqrt{-23})$ has class number $3$)
Let $\omega = \frac12(1 + \sqrt{-23})$, so $\mathcal{O}_K = \mathbb{Z}[\omega]$ and $\omega^2 - \omega + 6 = 0$. The norm is $\operatorname{N}(x + y\omega) = x^2 + xy + 6y^2$, and $M_K = \frac2\pi\sqrt{23} = 3.053\ldots$. The polynomial $t^2 - t + 6$ is $t(t - 1)$ modulo $2$ and modulo $3$. So $2$ and $3$ split, and the primes of norm at most $3$ are
$$ \mathfrak{p}_2 = (2, \omega), \quad \mathfrak{p}_2' = (2, 1 - \omega), \quad \mathfrak{p}_3 = (3, \omega), \quad \mathfrak{p}_3' = (3, 1 - \omega) . $$

*Relations.* The products $\mathfrak{p}_2\mathfrak{p}_2' = (2)$ and $\mathfrak{p}_3\mathfrak{p}_3' = (3)$ are principal. The number $\omega$ has the norm $6$ and lies in $\mathfrak{p}_2$ and in $\mathfrak{p}_3$, so $(\omega) = \mathfrak{p}_2\mathfrak{p}_3$. With $c = [\mathfrak{p}_2]$ we get $[\mathfrak{p}_2'] = [\mathfrak{p}_3] = c^{-1}$ and $[\mathfrak{p}_3'] = c$. So $c$ generates the group. The number $1 + \omega$ has the norm $8$. It is not divisible by $2$, so its ideal is not a multiple of $\mathfrak{p}_2\mathfrak{p}_2'$, and it is the third power of one of the two primes. Since $1 + \omega = 2 - (1 - \omega)$ is in $\mathfrak{p}_2'$, we have $(1 + \omega) = \mathfrak{p}_2'^3$. So $c^3 = 1$.

*The order is not smaller.* If $\mathfrak{p}_2 = (x + y\omega)$, then $x^2 + xy + 6y^2 = 2$. Four times this is $(2x + y)^2 + 23y^2 = 8$, so $y = 0$ and $4x^2 = 8$, which is impossible. So $c \neq 1$, and $\operatorname{Cl}(K)$ is cyclic of order $3$.
:::

The equation $x^2 + xy + 6y^2 = 2$ covers all integers of the field, also those with half integers as coordinates. The equation $a^2 + 23b^2 = 2$ covers only $\mathbb{Z}[\sqrt{-23}]$, and it proves nothing about $\mathcal{O}_K$. The three classes also have a geometric meaning, which @fig:fcls-minus-23 shows.

::: figure fig:fcls-minus-23 {fig=t2-fcls-minus-23 width=0.9}
The three classes of $\mathbb{Q}(\sqrt{-23})$ as shapes of lattices: the ideals $\mathcal{O}_K$, $\mathfrak{p}_2$ and $\mathfrak{p}_2'$ in the complex plane, drawn with cells of the same area. Two ideals of one class have the same shape up to a turn and a change of scale. The shapes of $\mathfrak{p}_2$ and $\mathfrak{p}_2'$ are mirror images.
:::

Multiplication by a number $\lambda$ turns and stretches the plane. So the ideals of one class are the lattices of one shape, and there are three shapes.

::: example ex:fcls-minus-14 (The field $\mathbb{Q}(\sqrt{-14})$ has a cyclic class group of order $4$)
Here $\mathcal{O}_K = \mathbb{Z}[\sqrt{-14}]$, $d_K = -56$ and $M_K = 4.764\ldots$. The prime $2$ is ramified, $(2) = \mathfrak{p}_2^2$ with $\mathfrak{p}_2 = (2, \sqrt{-14})$. The prime $3$ splits, since $-14 \equiv 1 \pmod 3$, into $\mathfrak{p}_3 = (3, 1 + \sqrt{-14})$ and $\mathfrak{p}_3' = (3, 1 - \sqrt{-14})$. There are no other primes of norm at most $4$.

*Relations.* The number $2 + \sqrt{-14}$ has the norm $18 = 2 \cdot 3^2$. It is not divisible by $3$, and $2 + \sqrt{-14} = 3 - (1 - \sqrt{-14})$ is in $\mathfrak{p}_3'$. So $(2 + \sqrt{-14}) = \mathfrak{p}_2\mathfrak{p}_3'^2$. With $c = [\mathfrak{p}_3]$ this gives $[\mathfrak{p}_2] = c^2$. So $c$ generates the group, and $c^4 = [\mathfrak{p}_2]^2 = 1$.

*The order is not smaller.* The equation $x^2 + 14y^2 = 2$ has no solution, so $\mathfrak{p}_2$ is not principal and $c^2 \neq 1$. A divisor of $4$ that does not divide $2$ is $4$. So $\operatorname{Cl}(K)$ is cyclic of order $4$.
:::

The fourth power of $\mathfrak{p}_3$ has the generator $5 + 2\sqrt{-14}$ of norm $81$ (@exr:idfn-minus-14). In @fig:fcls-minus-14 the powers of $\mathfrak{p}_3$ go around a cycle.

::: figure fig:fcls-minus-14 {fig=t2-fcls-minus-14 width=0.65}
The class group of $\mathbb{Q}(\sqrt{-14})$ as a cycle of length $4$. Each arrow is a multiplication by $c = [\mathfrak{p}_3]$. Beside each class stand the powers of $\mathfrak{p}_3$ and the small primes that lie in it, with $\mathfrak{p}_5 = (5, 1 + \sqrt{-14})$.
:::

::: example ex:fcls-minus-30 (The class group of $\mathbb{Q}(\sqrt{-30})$ is $\mathbb{Z}/2 \times \mathbb{Z}/2$)
Here $\mathcal{O}_K = \mathbb{Z}[\sqrt{-30}]$, $d_K = -120$ and $M_K = 6.973\ldots$. The primes $2$, $3$ and $5$ divide $d_K$, so they are ramified, and the primes of norm at most $6$ are $\mathfrak{p}_2$, $\mathfrak{p}_3$ and $\mathfrak{p}_5$ with $\mathfrak{p}_p = (p, \sqrt{-30})$.

*Relations.* The squares are $(2)$, $(3)$ and $(5)$. The number $\sqrt{-30}$ has the norm $30$ and lies in all three primes, so $(\sqrt{-30}) = \mathfrak{p}_2\mathfrak{p}_3\mathfrak{p}_5$. So $[\mathfrak{p}_5] = [\mathfrak{p}_2][\mathfrak{p}_3]$, and the group consists of $1$, $[\mathfrak{p}_2]$, $[\mathfrak{p}_3]$ and $[\mathfrak{p}_2\mathfrak{p}_3]$.

*The order is not smaller.* The form $x^2 + 30y^2$ has only the squares $0, 1, 4, 9, 16, 25$ as values below $30$. So it does not take the values $2$, $3$ and $6$, and the ideals $\mathfrak{p}_2$, $\mathfrak{p}_3$ and $\mathfrak{p}_2\mathfrak{p}_3$ are not principal. The four classes are different, and each has a square equal to $1$.
:::

So $\mathbb{Q}(\sqrt{-14})$ and $\mathbb{Q}(\sqrt{-30})$ have the same class number and different class groups.

## A real quadratic field

In a real field the norm equation $x^2 - dy^2 = m$ is harder, because its left side takes positive and negative values for large $x$ and $y$. A bound on the variables no longer comes for free. Often a congruence helps.

::: example ex:fcls-sqrt-10 (The field $\mathbb{Q}(\sqrt{10})$ has class number $2$)
Here $\mathcal{O}_K = \mathbb{Z}[\sqrt{10}]$, $d_K = 40$ and $M_K = \frac12\sqrt{40} = 3.162\ldots$. The prime $2$ is ramified, with $\mathfrak{p}_2 = (2, \sqrt{10})$. The prime $3$ splits into $\mathfrak{p}_3 = (3, 1 + \sqrt{10})$ and $\mathfrak{p}_3' = (3, 1 - \sqrt{10})$.

*Relations.* We have $\mathfrak{p}_2^2 = (2)$ and $\mathfrak{p}_3\mathfrak{p}_3' = (3)$. The number $4 + \sqrt{10} = 3 + (1 + \sqrt{10})$ has the norm $6$ and lies in $\mathfrak{p}_2$ and in $\mathfrak{p}_3$, so $(4 + \sqrt{10}) = \mathfrak{p}_2\mathfrak{p}_3$. All classes are $1$ or $[\mathfrak{p}_2]$, and $[\mathfrak{p}_2]^2 = 1$.

*The order is not smaller.* A generator $x + y\sqrt{10}$ of $\mathfrak{p}_2$ satisfies $x^2 - 10y^2 = \pm2$. The sign is free, because the norm of an ideal is positive and the norm of a generator need not be. Modulo $5$ this gives $x^2 \equiv \pm2$. But the squares modulo $5$ are $0$, $1$ and $4$. So $\mathfrak{p}_2$ is not principal, and $h_K = 2$.
:::

## Two fields of higher degree

::: example ex:fcls-cbrt-7 (The field $\mathbb{Q}(\sqrt[3]{7})$ has class number $3$)
Let $\theta = \sqrt[3]{7}$. Since $7 \not\equiv 1, 8 \pmod 9$, the ring of integers is $\mathbb{Z}[\theta]$ with $d_K = -27 \cdot 49 = -1323$ (@prop:nrmd-pure-cubic). So
$$ M_K = \frac4\pi \cdot \frac{6}{27}\sqrt{1323} = 10.29\ldots . $$
We factor $x^3 - 7$ modulo $2$, $3$, $5$ and $7$, as in @exr:ramk-cbrt7:

- $(2) = \mathfrak{p}_2\mathfrak{p}_4$ with $\mathfrak{p}_2 = (2, \theta + 1)$ of norm $2$ and $\mathfrak{p}_4 = (2, \theta^2 + \theta + 1)$ of norm $4$;
- $(3) = \mathfrak{p}_3^3$ with $\mathfrak{p}_3 = (3, \theta - 1)$ of norm $3$;
- $(5) = \mathfrak{p}_5\mathfrak{p}_{25}$ with $\mathfrak{p}_5 = (5, \theta - 3)$ of norm $5$ and a prime $\mathfrak{p}_{25}$ of norm $25$;
- $(7) = (\theta)^3$, where $(\theta)$ has the norm $7$.

The norm of $\mathfrak{p}_{25}$ is more than the bound, so we leave it out. The prime $(\theta)$ is principal. The generators are the classes of $\mathfrak{p}_2$, $\mathfrak{p}_3$, $\mathfrak{p}_4$ and $\mathfrak{p}_5$.

*Relations.* The norm of $a + b\theta + c\theta^2$ is
$$ \operatorname{N}(a + b\theta + c\theta^2) = a^3 + 7b^3 + 49c^3 - 21abc . $$ {#eq:fcls-norm-cbrt-7}
So the numbers $-1 + \theta$, $1 + \theta$ and $2 + \theta$ have the norms $6$, $8$ and $15$.

- $(-1 + \theta) = \mathfrak{p}_2\mathfrak{p}_3$, because these are the only primes of the norms $2$ and $3$.
- $(1 + \theta) = \mathfrak{p}_2^3$. Indeed $1 + \theta$ is in $\mathfrak{p}_2$. If it were also in $\mathfrak{p}_4$, it would be a multiple of $2$, and it is not. So $\mathfrak{p}_2$ is the only prime factor.
- $(2 + \theta) = \mathfrak{p}_3\mathfrak{p}_5$, because these are the only primes of the norms $3$ and $5$.

With $c = [\mathfrak{p}_2]$ we get $c^3 = 1$ and $[\mathfrak{p}_3] = c^{-1}$, then $[\mathfrak{p}_4] = c^{-1}$ from $(2)$, and $[\mathfrak{p}_5] = [\mathfrak{p}_3]^{-1} = c$. So $c$ generates the group.

*The order is not smaller.* By @eq:fcls-norm-cbrt-7 the norm of an element is congruent to $a^3$ modulo $7$. The cubes modulo $7$ are $0$, $1$ and $-1$. So no element has the norm $2$ or $-2$, and $\mathfrak{p}_2$ is not principal. So $\operatorname{Cl}(K)$ is cyclic of order $3$ (@fig:fcls-cubic).
:::

::: figure fig:fcls-cubic {fig=t2-fcls-cubic width=0.8}
The primes over $2$, $3$, $5$ and $7$ in $\mathbb{Q}(\sqrt[3]{7})$, sorted by their classes $1$, $c$ and $c^2$. Each row is a prime number, and its product with multiplicities is $1$ in the class group. The class of the prime of norm $25$ follows from its row, although its norm is above the bound.
:::

::: example ex:fcls-zeta-7 (The field $\mathbb{Q}(\zeta_7)$ has class number $1$)
The degree is $6$, there are three pairs of complex embeddings, and $\lvert d_K \rvert = 7^5 = 16807$ (@ex:nrmd-cyclotomic). So $M_K = (\frac4\pi)^3\frac{720}{46656}\sqrt{16807} = 4.129\ldots$. Let $\mathfrak{p}$ be a prime over $p \neq 7$ with the residue degree $f$. The polynomial $x^7 - 1$ has no double root modulo $p$, so $\zeta_7$ still has the order $7$ in the field $\mathcal{O}_K/\mathfrak{p}$ with $p^f$ elements. Hence $7$ divides $p^f - 1$, and $f$ is a multiple of $3$ for $p = 2$ and of $6$ for $p = 3$. So the primes over $2$ have at least the norm $8$, and the primes over $3$ at least the norm $3^6 = 729$. (@thm:ramk-cyclotomic says more: $f$ is the order of $p$ modulo $7$.) No prime of $K$ has a norm of at most $4$. The class group is generated by the empty set, and $h_K = 1$.
:::

The next table collects the seven fields. The last column gives the equation or the congruence that shows that the group is not smaller.

| Field | $M_K$ | Relations besides $p\mathcal{O}_K$ | Group | Why not smaller |
| --- | --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt{-5})$ | $2.847$ | none | $\mathbb{Z}/2$ | $a^2 + 5b^2 \neq 2$ |
| $\mathbb{Q}(\sqrt{-23})$ | $3.053$ | $\omega$, $1 + \omega$ | $\mathbb{Z}/3$ | $x^2 + xy + 6y^2 \neq 2$ |
| $\mathbb{Q}(\sqrt{10})$ | $3.162$ | $4 + \sqrt{10}$ | $\mathbb{Z}/2$ | $x^2 \not\equiv \pm2 \pmod 5$ |
| $\mathbb{Q}(\sqrt{-14})$ | $4.764$ | $2 + \sqrt{-14}$ | $\mathbb{Z}/4$ | $x^2 + 14y^2 \neq 2$ |
| $\mathbb{Q}(\sqrt{-30})$ | $6.973$ | $\sqrt{-30}$ | $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $x^2 + 30y^2 \neq 2, 3, 6$ |
| $\mathbb{Q}(\sqrt[3]{7})$ | $10.291$ | $-1 + \theta$, $1 + \theta$, $2 + \theta$ | $\mathbb{Z}/3$ | $a^3 \not\equiv \pm2 \pmod 7$ |
| $\mathbb{Q}(\zeta_7)$ | $4.129$ | none | trivial | nothing to show |

::: check chk:fcls-by-hand
1. In $\mathbb{Q}(\sqrt{-23})$, which of the primes $\mathfrak{p}_2$ and $\mathfrak{p}_2'$ contains $\omega + 2$? Find the factorization of $(2 + \omega)$, and check it against the classes.
2. In $\mathbb{Q}(\sqrt{10})$ the number $1 + \sqrt{10}$ has the norm $-9$. Factor its ideal.
3. In $\mathbb{Q}(\sqrt[3]{7})$, find the class of the prime of norm $25$ over $5$.
:::
