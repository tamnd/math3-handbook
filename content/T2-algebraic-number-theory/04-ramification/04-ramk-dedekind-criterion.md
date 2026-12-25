---
title: When the index is divisible by p
---

@thm:ramk-kummer-dedekind asks for the index of $a$ before it can be used. To compute the index we needed the search of Chapter 2, over many candidates. Dedekind found that the polynomial $f(x)$ itself answers the question, with one division. In this section we prove his test, and we meet a field where the test fails for every generator.

## Dedekind's criterion

We keep the notation: $f(x)$ is the minimal polynomial of $a \in \mathcal{O}_K$, $K = \mathbb{Q}(a)$, and
$$ f(x) = h_1(x)^{e_1} \cdots h_r(x)^{e_r} + p\,u(x) , $$ {#eq:ramk-criterion-setup}
where the $h_i(x)$ are monic with integer coefficients and their reductions $\bar h_i(x)$ are irreducible and different.

::: theorem thm:ramk-criterion (Dedekind's criterion) {lean="none: Mathlib does not have the criterion of Dedekind in this form, and the proof is a long computation with polynomials over the field with p elements"}
The prime $p$ divides the index $[\mathcal{O}_K : \mathbb{Z}[a]]$ exactly when for some $i$ both $e_i \geq 2$ and $\bar h_i(x)$ divides $\bar u(x)$ in $\mathbb{F}_p[x]$.
:::

So **Dedekind's criterion** looks only at the repeated factors. If $\bar f(x)$ has none, then $p$ does not divide the index. The theorem also shows that the answer does not depend on the choice of the lifts $h_i(x)$.

::: proof
Let $R = \mathbb{Z}[a]$ and $P(x) = h_1(x)^{e_1} \cdots h_r(x)^{e_r}$, so that $P(a) = -p\,u(a)$.

*The condition is sufficient.* Let $e_1 \geq 2$ and let $\bar h_1(x)$ divide $\bar u(x)$. Put $Q(x) = P(x)/h_1(x)$ and $z = Q(a)/p$. The polynomial $Q(x)$ is monic of degree less than $n$. So in the basis $1, a, \dots, a^{n-1}$ the number $z$ has the coordinate $1/p$, and $z \notin R$. We show that $z$ is an integer of $K$. Let $M = pR + h_1(a)R$. Then
$$ z \cdot p = Q(a) \in M , \qquad z \cdot h_1(a) = P(a)/p = -u(a) \in M . $$
The first holds because $e_1 \geq 2$, so $h_1(x)$ divides $Q(x)$. The second holds because $u(x)$ is $h_1(x)$ times a polynomial, up to a polynomial in $p\mathbb{Z}[x]$. So $zM \subseteq M$. The group $M$ is finitely generated and not $0$, and it lies in a field. So it is a faithful module over $\mathbb{Z}[z]$, and $z$ is integral over $\mathbb{Z}$ (A7, @thm:intx-integral-criteria). Now $z \in \mathcal{O}_K$, $z \notin R$ and $pz \in R$. The group $\mathcal{O}_K/R$ has an element of order $p$, so $p$ divides its order.

*The condition is necessary.* Suppose that $p$ divides the index, but that for every $i$ either $e_i = 1$ or $\bar h_i(x)$ does not divide $\bar u(x)$. By Cauchy's theorem there is $z \in \mathcal{O}_K$ with $z \notin R$ and $pz \in R$. Let $\mathfrak{c} = \{s \in R : sz \in R\}$. This is an ideal of $R$ that contains $p$ and not $1$. So it lies in a maximal ideal $M$ of $R$ with $p \in M$. As in Step 2 of the proof of @thm:ramk-kummer-dedekind, applied to $R/pR \cong \mathbb{F}_p[x]/(\bar f(x))$, we have $M = pR + h_i(a)R$ for some $i$. We show that the maximal ideal of the local ring $R_M$ is principal.

- Let $e_i = 1$, and put $Q(x) = P(x)/h_i(x)$. Then $\bar h_i(x)$ does not divide $\bar Q(x)$, so $Q(a) \notin M$. From $h_i(a)Q(a) = -p\,u(a)$ we get $h_i(a) \in pR_M$. So $p$ generates the maximal ideal.
- Let $e_i \geq 2$. Then $\bar h_i(x)$ does not divide $\bar u(x)$, so $u(a) \notin M$. From $p\,u(a) = -P(a)$ we get $p \in h_i(a)R_M$. So $h_i(a)$ generates the maximal ideal.

In both cases one element generates the maximal ideal of $R_M$. The ring $R$ is Noetherian, so $R_M$ is a Noetherian local domain. By A7, @lem:dede-powers, its nonzero ideals are the powers of its maximal ideal. So its dimension is $1$, and it is a discrete valuation ring and integrally closed (A7, @thm:dede-dvr). The number $z$ is integral over $R_M$ and lies in its field of fractions $K$, so $z = w/s$ with $w \in R$ and $s \in R \setminus M$. Then $sz = w \in R$, so $s \in \mathfrak{c} \subseteq M$. This is a contradiction.
:::

::: example ex:ramk-criterion-pure (Pure cubic polynomials at 3)
Let $f(x) = x^3 - m$ with $m$ cube-free, $m > 1$. Modulo $3$ it is $(x - m)^3$, because $m^3 \equiv m$. Here
$$ x^3 - m = (x - m)^3 + 3u(x) , \qquad u(x) = mx^2 - m^2x + \frac{m^3 - m}{3} , $$
and $\bar h_1(x) = x - m$ divides $\bar u(x)$ exactly when $u(m) = (m^3 - m)/3$ is divisible by $3$. So $3$ divides the index of $\sqrt[3]{m}$ exactly when $m^3 \equiv m \pmod 9$, that is, when $m \equiv 0, 1$ or $8 \pmod 9$. For $m = 2$ the index is prime to $3$. For $m = 10$ it is not, and the proof produces the missing integer $z = (\theta - 10)^2/3$. It differs from the integer $(1 + \theta + \theta^2)/3$ of Chapter 2 by the element $33 - 7\theta$ of $\mathbb{Z}[\theta]$.
:::

## A field without a good generator

If $p$ divides the index of $a$, we can try another generator of the field. For $\sqrt[3]{10}$ this helps, because $\mathcal{O}_K = \mathbb{Z}[b]$ with $b = (1 + \theta + \theta^2)/3$ (@ex:nfld-power-basis). Dedekind found a field where nothing helps [@dedekind1878].

Let $a$ be a root of $x^3 - x^2 - 2x - 8$ and $K = \mathbb{Q}(a)$. By @ex:nrmd-dedekind an integral basis is $1, a, c$ with $c = (a^2 + a)/2$, and $d_K = -503$. The criterion confirms that the index of $a$ is even: modulo $2$ the polynomial is $x^2(x + 1)$, and
$$ x^3 - x^2 - 2x - 8 = x^2(x + 1) + 2(-x^2 - x - 4) , $$
where $x$ divides $x^2 + x$. So we cannot factor $2$ with $a$. We compute in $\mathcal{O}_K$ directly.

::: proposition prop:ramk-no-power-basis (Dedekind's cubic field) {lean="none: the cubic field of Dedekind needs explicit computations of its integers and of the splitting of 2, which Mathlib does not have"}
Let $K$ be the field above.

1. The prime $2$ splits completely in $K$.
2. If $b \in \mathcal{O}_K$ and $K = \mathbb{Q}(b)$, then the index of $b$ is even. So $K$ has no power integral basis.
:::

::: proof
1. From $a^3 = a^2 + 2a + 8$ we get the products
$$ a^2 = 2c - a , \qquad ac = 4 + 2c , \qquad c^2 = 6 + 2a + 3c . $$ {#eq:ramk-dedekind-table}
Modulo $2$ they are $a^2 = a$, $ac = 0$ and $c^2 = c$. So a homomorphism from $\mathcal{O}_K$ to $\mathbb{F}_2$ is given by values of $a$ and $c$ in $\mathbb{F}_2$ whose product is $0$. The values $(a, c)$ are $(0, 0)$, $(1, 0)$ and $(0, 1)$. The kernels of these three homomorphisms are three different primes of norm $2$. Since $[K : \mathbb{Q}] = 3$, @thm:ramk-fundamental leaves no room for others, and all $e_i$ and $f_i$ are $1$.
2. Suppose that the index of $b$ is odd. By @thm:ramk-kummer-dedekind the minimal polynomial of $b$ has three different factors of degree $1$ modulo $2$. But $\mathbb{F}_2[x]$ has only two monic polynomials of degree $1$, $x$ and $x + 1$.
:::

The argument is in @fig:ramk-index, and nothing in it is special to $2$.

::: figure fig:ramk-index {fig=t2-ramk-index width=0.85}
Why the index is always even. The field has three primes of norm $2$, and an integer $b$ of odd index would send them to three different roots in $\mathbb{F}_2$. There are only two elements, so two primes send $b$ to the same one.
:::

If a prime $p$ splits completely in a field of degree $n > p$, then $p$ divides the index of every integer $b$ with $K = \mathbb{Q}(b)$. Hensel studied the primes that divide every index [@hensel1894]. In the other direction, large primes make no trouble. The primes $59$, $73$, $79$ and $97$ split completely in Dedekind's field, as $2$ does. For them the index of $a$ is prime to $p$, and $f(x)$ has three different roots. Modulo $59$ these are $11$, $20$ and $29$. No odd prime below $59$ splits completely in this field.

::: check chk:ramk-criterion
1. Use the criterion to show that the index of a root of $x^3 - x - 1$ is not divisible by any prime $p \neq 23$, and then that it is $1$.
2. For $f(x) = x^2 - d$ with $d \equiv 1 \pmod 4$ and $p = 2$, find $u(x)$ for $h_1(x) = x - 1$, and compare the criterion with the quadratic fields.
3. Does the prime $2$ divide every index in a cubic field in which $(2) = \mathfrak{p}\mathfrak{q}$ with norms $2$ and $4$?
:::
