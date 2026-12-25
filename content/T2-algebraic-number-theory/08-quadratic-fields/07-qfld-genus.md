---
title: Genus theory
---

A class of forms takes many values, and a congruence cannot see them all. This section finds the part of the class that a congruence can see. The first tool is a theorem on conics. It was stated in T1, where only one direction was proved.

## Legendre's theorem

::: theorem thm:qfld-legendre (Legendre's conditions suffice) {lean="none: the theorem of Legendre on ternary quadratic equations needs a lattice argument of Minkowski with many congruences, which Mathlib does not have"}
Let $a$, $b$, $c$ be nonzero integers, squarefree and pairwise coprime, that do not all have the same sign. Suppose that $-bc$ is a square modulo $\lvert a \rvert$, $-ca$ is a square modulo $\lvert b \rvert$, and $-ab$ is a square modulo $\lvert c \rvert$. Then $ax^2 + by^2 + cz^2 = 0$ has a solution in integers, not all zero.
:::

The necessity of the conditions is part of @thm:dio-legendre.

::: proof
The conditions do not change if we permute the coefficients or change all signs. So let $a > 0$ and $b, c < 0$. Let $f = ax^2 + by^2 + cz^2$.

*A special case.* If $b = c = -1$, then $-1$ is a square modulo $a$. So no prime $q \equiv 3 \pmod 4$ divides $a$, and by @thm:sqs-two-squares we have $a = y^2 + z^2$. The solution is $(1, y, z)$. From now on $bc \neq 1$.

*Linear forms.* Let $p$ be a prime that divides $a$, and let $k^2 \equiv -bc \pmod p$. Then
$$ bf \equiv (by)^2 + bcz^2 \equiv (by - kz)(by + kz) \pmod p , $$
and $b$ is invertible modulo $p$. So there is a linear form $L_p(x, y, z)$ with integer coefficients such that $p \mid f(x, y, z)$ whenever $p \mid L_p(x, y, z)$. In the same way we find $L_p$ for the primes that divide $b$ or $c$. The number $abc$ is squarefree. So if $p \mid L_p(x, y, z)$ for all $p \mid abc$, then $abc \mid f(x, y, z)$.

*The box.* Consider the integer points with
$$ 0 \leq x \leq \sqrt{bc}, \qquad 0 \leq y \leq \sqrt{\lvert ca \rvert}, \qquad 0 \leq z \leq \sqrt{\lvert ab \rvert} . $$
Their number is greater than $\sqrt{bc}\sqrt{\lvert ca \rvert}\sqrt{\lvert ab \rvert} = abc$. The residues of the values $L_p$ modulo $p$, for all $p \mid abc$, have only $\prod p = abc$ possibilities. So two different points have the same residues. Their difference $(x, y, z) \neq 0$ satisfies $abc \mid f(x, y, z)$ and
$$ x^2 \leq bc, \qquad y^2 \leq \lvert ca \rvert, \qquad z^2 \leq \lvert ab \rvert . $$

*The size.* The number $bc > 1$ is squarefree, so $x^2 < bc$ and $f \leq ax^2 < abc$. On the other side $f \geq by^2 + cz^2 \geq -2abc$. Equality would need $y^2 = \lvert ca \rvert$ and $z^2 = \lvert ab \rvert$. These numbers are squarefree, so $a = 1$ and $b = c = -1$, which we have excluded. So $f = 0$ or $f = -abc$. In the first case we are done. In the second case we use the identity
$$ a(xz + by)^2 + b(yz - ax)^2 + c(z^2 + ab)^2 = (z^2 + ab)(f + abc) . $$ {#eq:qfld-legendre-identity}
The right side is $0$. If $z^2 + ab \neq 0$, this is a solution. If $z^2 = -ab$, then the squarefree number $-ab$ is $1$, so $a = 1$ and $b = -1$, and $(1, 1, 0)$ is a solution.
:::

## The characters of a class

Let $d = d_1 \cdots d_t$ be a fundamental discriminant with its prime discriminants. The next lemma is the reason for the congruences.

::: lemma lem:qfld-norm-character (Norms of elements) {lean="none: the lemma is stated through prime discriminants, which Mathlib does not have"}
Let $\gamma \in \mathcal{O}_K$ have a norm $n > 0$ that is prime to $d$. Then $\chi_{d_i}(n) = 1$ for all $i$.
:::

::: proof
We have $4n = x^2 - dy^2$. If $d_i = q^*$ for an odd prime $q$, then $4n \equiv x^2 \pmod q$, so $\left(\frac nq\right) = 1$. Let $d = 4m$. Then $n = x^2 - my^2$ is odd. If $m \equiv 3 \pmod 4$, then $d_i = -4$, and one of $x$, $y$ is even, so $n \equiv 1 \pmod 4$. If $m$ is even, then $x$ is odd. For even $y$ we get $n \equiv 1 \pmod 8$. For odd $y$ we get $n \equiv 1 - m \pmod 8$. If $d_i = 8$, then $m/2 \equiv 1 \pmod 4$ and $1 - m \equiv -1$, and $\chi_8(-1 + 8k) = 1$. If $d_i = -8$, then $m/2 \equiv -1 \pmod 4$ and $1 - m \equiv 3$, and $\chi_{-8}(3) = 1$.
:::

Every form $f$ of discriminant $d$ has a positive value prime to $d$. Indeed, for each prime $p \mid d$ one of $f(1, 0) = a$, $f(0, 1) = c$ and $f(1, 1) = a + b + c$ is prime to $p$, because $f$ is primitive. By the Chinese remainder theorem there is $(x, y)$ with $f(x, y)$ prime to $d$. We may add multiples of $d$ to $x$ and $y$ and so make $f(x, y) > 0$, since the vectors with $f > 0$ contain discs of any size.

Let $C$ be a narrow class, and let $n$ be such a value of the form of $C$. We define
$$ \psi_i(C) = \chi_{d_i}(n), \qquad i = 1, \dots, t . $$ {#eq:qfld-genus-characters}
By @lem:qfld-values the values $n$ are the norms of the ideals of $\mathcal{O}_K$ in $C$. If $\mathfrak{a}$ and $\mathfrak{b}$ are two such ideals, then $\mathfrak{a}\mathfrak{b}' = (\gamma)$ with $\operatorname{N}(\gamma) = \operatorname{N}\mathfrak{a}\operatorname{N}\mathfrak{b} > 0$. So $\chi_{d_i}(\operatorname{N}\mathfrak{a}) = \chi_{d_i}(\operatorname{N}\mathfrak{b})$ by the lemma, and $\psi_i$ is well defined. It is a homomorphism from $\operatorname{Cl}^+(K)$ to $\{1, -1\}$. The product of all $\psi_i(C)$ is $\chi_d(\operatorname{N}\mathfrak{a})$. This is $1$, since $\operatorname{N}\mathfrak{a}$ is a product of primes $p$ that split and squares of primes that are inert.

::: definition def:qfld-genus (Genus) {lean="none: the genus characters act on the classes of binary quadratic forms, which Mathlib does not have"}
Two classes of forms of discriminant $d$ are in the same genus if all $\psi_i$ have the same values on them. The **genus of a form** is the set of the classes that are in the same genus as its class. The **principal genus** is the genus of the principal form, that is, the group of the classes with $\psi_i(C) = 1$ for all $i$. An **ambiguous class** is a narrow class $C$ with $C^2 = 1$.
:::

::: theorem thm:qfld-genus (Gauss's theorem on genera) {lean="none: the proof uses the genus characters of forms and the theorem of Legendre, and Mathlib has neither"}
Let $d$ be a fundamental discriminant and let $t$ be the number of primes that divide $d$.

1. The principal genus is the group of the squares $C^2$ in $\operatorname{Cl}^+(K)$.
2. There are exactly $2^{t-1}$ ambiguous classes.
3. There are exactly $2^{t-1}$ genera, and each of them has $h^+(d)/2^{t-1}$ classes. All sign vectors $(\psi_1, \dots, \psi_t)$ with product $1$ occur.
:::

::: proof
*Part 1.* A square is in the kernel of each $\psi_i$. Conversely, let $\psi_i(C) = 1$ for all $i$. Take an ideal $\mathfrak{a}$ of $\mathcal{O}_K$ in $C$ with $n = \operatorname{N}\mathfrak{a}$ prime to $d$, and write $n = n_0s^2$ with $n_0$ squarefree. Let $K = \mathbb{Q}(\sqrt m)$ with $m$ squarefree. We apply @thm:qfld-legendre to
$$ X^2 - mY^2 - n_0Z^2 = 0 . $$
The coefficients are squarefree, pairwise coprime, and not all of the same sign. We need that $n_0$ is a square modulo $\lvert m \rvert$. For an odd prime $q \mid m$ this is $\chi_{q^*}(n) = 1$, modulo $2$ everything is a square, and the Chinese remainder theorem joins the primes. We also need that $m$ is a square modulo $n_0$. A prime $p \mid n_0$ divides $\operatorname{N}\mathfrak{a}$ to an odd power, so it is not inert. It does not divide $d$, so it splits, and $m$ is a square modulo $p$.

So there is a solution. In it $Z \neq 0$, because $m$ is not a square. Then $\gamma = s(X + Y\sqrt m)/Z$ has the norm $n$, and $\mathfrak{b} = \gamma^{-1}\mathfrak{a}$ is an ideal in $C$ of norm $1$. In its factorization the inert and the ramified primes have the exponent $0$, and for each prime that splits the exponents of $\mathfrak{p}$ and $\mathfrak{p}'$ have the sum $0$. So $\mathfrak{b} = \mathfrak{c}/\mathfrak{c}'$ for an ideal $\mathfrak{c}$. The class of $\mathfrak{c}'$ is inverse to the class of $\mathfrak{c}$. Hence $C = ([\mathfrak{c}]^+)^2$.

*Part 2.* For $d = -3$ and $d = -4$ we have $t = 1$ and $h(d) = 1$, so let $d \neq -3, -4$. Let $\mathfrak{r}_1, \dots, \mathfrak{r}_t$ be the ramified primes, with $\mathfrak{r}_i^2 = (p_i)$. Their classes are ambiguous. So we have a homomorphism
$$ (\mathbb{Z}/2)^t \to \{\text{ambiguous classes}\}, \qquad (e_1, \dots, e_t) \mapsto [\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t}]^+ . $$ {#eq:qfld-ambiguous}
We show that it is surjective and that its kernel has order $2$.

Let $C = [\mathfrak{a}]^+$ be ambiguous. Since $\mathfrak{a}'$ is in $C^{-1} = C$, we have $\mathfrak{a}' = \lambda\mathfrak{a}$ with $\operatorname{N}(\lambda) > 0$, and the norms give $\operatorname{N}(\lambda) = 1$. Put $\mu = 1 + \lambda$ if $\lambda \neq -1$, and $\mu = \sqrt d$ if $\lambda = -1$. From $\lambda\lambda' = 1$ we get $\mu = \lambda\mu'$. So $(\mu\mathfrak{a})' = \mu'\lambda\mathfrak{a} = \mu\mathfrak{a}$. If $\operatorname{N}(\mu) < 0$, we replace $\mu$ by $\sqrt d\,\mu$. This changes the sign of the norm, and the ideal is still its own conjugate. So $C$ contains an ideal $\mathfrak{b} = \mathfrak{b}'$. In its factorization $\mathfrak{p}$ and $\mathfrak{p}'$ have equal exponents. Hence $\mathfrak{b} = r\,\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t}$ with a rational number $r > 0$ and $e_i \in \{0, 1\}$, and $C$ is in the image.

For the kernel, let $\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t} = (\beta)$ with $\operatorname{N}(\beta) > 0$. Then $(\beta') = (\beta)$, so $\beta' = u\beta$ with a unit $u$ of norm $1$. We may multiply $\beta$ by a unit $v$ of norm $1$, and then $u$ is multiplied by $v'/v = v^{-2}$. For $d < 0$ we have $u = \pm 1$. For $d > 0$ we have $u\beta^2 = \operatorname{N}(\beta) > 0$, so $u$ is a power of $\eta$, and we can reach $u = 1$ or $u = \eta$. So there are two cases for $u$. If $\beta$ and $\beta_1$ belong to the same $u$, then $\beta/\beta_1$ is its own conjugate, so it is rational. Two products of different ramified primes cannot differ by a rational factor, so $\beta$ and $\beta_1$ give the same vector $(e_i)$. Hence the kernel has at most two elements.

It has a second element besides $0$. For $d < 0$ let $\beta = \sqrt d$, and for $d > 0$ let $\beta = 1 + \eta'$, which has $\beta' = \eta\beta$ and $\operatorname{N}(\beta) = 2 + \eta + \eta' > 0$. In both cases $(\beta) = (\beta')$, so $(\beta) = r\,\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t}$ as above, and $(e_i)$ is in the kernel. If all $e_i$ were $0$, then $\beta = rv$ with a unit $v$, of norm $1$ since $\operatorname{N}(\beta) > 0$, and $\beta'/\beta = v^{-2}$. But $\beta'/\beta$ is $-1$ or $\eta$, and neither is the square of a unit of norm $1$ in $K$.

*Part 3.* In a finite abelian group the number of elements with $C^2 = 1$ is the index of the group of squares, because both belong to the map $C \mapsto C^2$. So the principal genus has index $2^{t-1}$ by Parts 1 and 2. The genera are its cosets. They have different sign vectors with product $1$, and there are $2^{t-1}$ such vectors.
:::

## Primes in a genus

::: corollary cor:qfld-genus-primes (What a congruence decides) {lean="none: the proof uses the theorem of Gauss on genera, which Mathlib does not have"}
Let $p$ be a prime that does not divide $d$. If $\chi_d(p) = -1$, no form of discriminant $d$ takes the value $p$. If $\chi_d(p) = 1$, then $p$ is a value of a form of exactly one genus. It is the genus with $\psi_i = \chi_{d_i}(p)$ for all $i$.
:::

::: proof
If $p$ is inert, there is no ideal of norm $p$. If $p$ splits, then $p = \operatorname{N}\mathfrak{p}$, and @lem:qfld-values gives a form with the value $p$. For each such form $\psi_i(C) = \chi_{d_i}(p)$ by definition.
:::

::: corollary cor:qfld-five (Primes $x^2 + 5y^2$) {lean="none: the proof uses the theorem of Gauss on genera, which Mathlib does not have"}
Let $p$ be a prime that does not divide $20$. Then $p = x^2 + 5y^2$ has a solution exactly when $p \equiv 1$ or $9 \pmod{20}$, and $p = 2x^2 + 2xy + 3y^2$ has a solution exactly when $p \equiv 3$ or $7 \pmod{20}$.
:::

::: proof
Here $-20 = 5 \cdot (-4)$, so $t = 2$ and there are two genera. Since $h(-20) = 2$, each genus has one class. The principal genus takes the primes with $\chi_5(p) = \chi_{-4}(p) = 1$, that is, $p \equiv \pm 1 \pmod 5$ and $p \equiv 1 \pmod 4$. The other genus takes the primes with $\chi_5(p) = \chi_{-4}(p) = -1$, that is, $p \equiv \pm 2 \pmod 5$ and $p \equiv 3 \pmod 4$.
:::

The same works whenever each genus has one class. For $d = -84$ we have $t = 3$, so there are four genera, and $h(-84) = 4$. So each of the four forms of @ex:qfld-group-84 has its own residues modulo $84$. For $d = 12$ the two genera are the classes of $x^2 - 3y^2$ and $3y^2 - x^2$. The first form takes the primes $p \equiv 1 \pmod{12}$, and the second form takes the primes $p \equiv 11 \pmod{12}$.

::: example ex:qfld-genus-56 (Two genera with two classes)
Let $d = -56 = (-7) \cdot 8$. The group is cyclic of order $4$, generated by the class $C$ of $[3, 2, 5]$. The squares are $1$ and $C^2$. So the principal genus consists of $[1, 0, 14]$ and $[2, 0, 7]$, and the other genus consists of $[3, 2, 5]$ and $[3, -2, 5]$. The value $3$ gives $\psi_1(C) = \left(\frac 37\right) = -1$ and $\psi_2(C) = \chi_8(3) = -1$, as it must be. @fig:qfld-genus shows the group.
:::

::: figure fig:qfld-genus {fig=t2-qfld-genus width=0.9}
The class group for $d = -56$ in its two genera. Below each genus are the residues modulo $56$ of the primes that its forms take. An arrow is the multiplication by the class of $[3, 2, 5]$.
:::

::: check chk:qfld-genus
1. How many genera are there for $d = -104$ and for $d = -420$? How many classes has each genus for $d = -104$?
2. Which residues modulo $84$ have the primes $p = x^2 + 21y^2$ that do not divide $84$?
3. Decide with @thm:qfld-legendre whether $3x^2 + 5y^2 = 7z^2$ and $5x^2 + 7y^2 = 3z^2$ have nonzero solutions.
:::
