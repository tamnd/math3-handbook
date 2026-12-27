---
title: Abelian groups in practice
---

Every unit modulo 7 is a power of 3:
$$ 3^1 = 3, \quad 3^2 = 2, \quad 3^3 = 6, \quad 3^4 = 4, \quad 3^5 = 5, \quad 3^6 = 1 \pmod 7 . $$
So $U(7)$ is cyclic of order 6. Modulo 8 every unit $u$ has $u^2 = 1$, since $1^2 = 1$, $3^2 = 9$, $5^2 = 25$ and $7^2 = 49$ are all $1$ modulo 8. So $U(8)$ is not cyclic, and $U(8) \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. This section finds the structure of every group $U(n)$. The main tool is the largest order of an element.

## The exponent

::: definition def:fab-exponent (Exponent)
The **exponent** of a finite group $G$ is the least integer $m \geq 1$ such that $g^m = e$ for every $g \in G$. In additive notation the condition is $mg = 0$.
:::

::: lean def:fab-exponent
:::

The exponent is the least common multiple of the orders of the elements, since $g^m = e$ exactly when the order of $g$ divides $m$ (@prop:grp-order-divides). By Lagrange's theorem (@thm:cos-lagrange) every order divides $|G|$, so the exponent divides $|G|$. The exponent of $S_3$ is $\operatorname{lcm}(1, 2, 3) = 6 = |S_3|$, but $S_3$ has no element of order 6. For abelian groups this cannot happen.

::: proposition prop:fab-exponent-element (The exponent is an order)
Let $G$ be a finite abelian group with invariant factors $d_1 \mid \dots \mid d_t$. Then the exponent of $G$ is $d_t$, and $G$ has an element of order $d_t$. So $G$ is cyclic exactly when its exponent is $|G|$.
:::

::: proof
Write $G = \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$. Each $d_i$ divides $d_t$, so $d_t g = 0$ for every $g$, and the exponent divides $d_t$. The element $(0, \dots, 0, 1)$ has order $d_t$, so the exponent is $d_t$. The group is cyclic when it has an element of order $|G|$, that is, when $d_t = |G|$.
:::

::: lean prop:fab-exponent-element
:::

@exr:fab-exponent-element gives a second proof, which does not use the structure theorem.

## Finite groups of units in a field

The groups $U(p)$ for a prime $p$ are the nonzero elements of the field $\mathbb{Z}/p$ under multiplication. We use one fact about polynomials over a field $F$: a polynomial of degree $e \geq 1$ with coefficients in $F$ has at most $e$ roots in $F$.

::: proposition prop:fab-field-cyclic (Finite subgroups of a field are cyclic)
Let $F$ be a field, and let $H$ be a finite subgroup of the group $F^\times$ of the nonzero elements of $F$ under multiplication. Then $H$ is cyclic. In particular $U(p)$ is cyclic for every prime $p$.
:::

::: proof
The group $H$ is abelian. Let $e$ be its exponent. Every $h \in H$ satisfies $h^e = 1$, so it is a root of $x^e - 1$. This polynomial has at most $e$ roots, so $|H| \leq e$. Since $e$ divides $|H|$, we get $e = |H|$, and $H$ is cyclic by @prop:fab-exponent-element.
:::

::: lean prop:fab-field-cyclic
:::

A generator of $U(p)$ is called a *primitive root* modulo $p$. The proof shows that a primitive root exists, but it does not find one. In practice we try $2, 3, \dots$ in turn: $a$ is a primitive root exactly when $a^{(p-1)/q} \neq 1$ for every prime $q$ that divides $p - 1$. For $p = 7$ the primes are $2$ and $3$, and $3^3 = 6$ and $3^2 = 2$, so $3$ is a primitive root, as at the start. The number $2$ is not, since $2^3 = 1$.

## The groups of units

By @cor:sdp-units-crt, if $n = 2^a p_1^{a_1} \cdots p_k^{a_k}$ with distinct odd primes $p_i$, then
$$ U(n) \cong U(2^a) \times U(p_1^{a_1}) \times \dots \times U(p_k^{a_k}) . $$
So it is enough to find $U(p^k)$ for prime powers. The group $U(p^k)$ has $\varphi(p^k) = p^{k-1}(p - 1)$ elements (@def:euler-phi).

::: proposition prop:fab-units-structure (The groups of units modulo a prime power)
1. If $p$ is an odd prime and $k \geq 1$, then $U(p^k)$ is cyclic of order $p^{k-1}(p - 1)$.
2. $U(2)$ is trivial and $U(4) \cong \mathbb{Z}/2$. For $k \geq 3$,
   $$ U(2^k) = \langle -1 \rangle \times \langle 5 \rangle \cong \mathbb{Z}/2 \times \mathbb{Z}/2^{k-2} . $$
:::

::: lean prop:fab-units-structure
:::

The proof of part 1 needs the order of $1 + p$.

::: lemma lem:fab-one-plus-p (Powers of $1 + p$)
Let $p$ be an odd prime. For every $j \geq 0$,
$$ (1 + p)^{p^j} \equiv 1 + p^{j+1} \pmod{p^{j+2}} . $$
:::

::: proof
For $j = 0$ both sides are $1 + p$. Suppose that $(1 + p)^{p^j} = 1 + p^{j+1} u$ with $u \equiv 1 \pmod p$. Raise both sides to the power $p$ with the binomial theorem:
$$ (1 + p^{j+1} u)^p = 1 + p \cdot p^{j+1} u + \binom{p}{2} p^{2j+2} u^2 + \dots + p^{p(j+1)} u^p . $$
Since $p$ is odd, $p$ divides $\binom{p}{2} = p(p-1)/2$, so the third term is divisible by $p^{2j+3}$. The later terms are divisible by $p^{3j+3}$. Both exponents are at least $j + 3$. So the power is $1 + p^{j+2} u$ modulo $p^{j+3}$, and $p^{j+2} u \equiv p^{j+2}$ modulo $p^{j+3}$, since $u \equiv 1 \pmod p$.
:::

::: lean lem:fab-one-plus-p
:::

::: proof
Proof of @prop:fab-units-structure. Part 1. If $k = 1$, this is @prop:fab-field-cyclic. Let $k \geq 2$. By @lem:fab-one-plus-p with $j = k - 1$, $(1 + p)^{p^{k-1}} \equiv 1 \pmod{p^k}$, and with $j = k - 2$, $(1 + p)^{p^{k-2}} \equiv 1 + p^{k-1} \not\equiv 1 \pmod{p^k}$. So the order of $1 + p$ in $U(p^k)$ divides $p^{k-1}$ and does not divide $p^{k-2}$. It is $p^{k-1}$.

Let $g$ be a primitive root modulo $p$, and let $m$ be the order of $g$ in $U(p^k)$. If $g^m \equiv 1 \pmod{p^k}$, then also modulo $p$, so $p - 1$ divides $m$. By @prop:grp-order-of-power, $h = g^{m/(p-1)}$ has order $p - 1$ in $U(p^k)$. The orders $p - 1$ and $p^{k-1}$ of $h$ and $1 + p$ are coprime, and $U(p^k)$ is abelian, so $h(1 + p)$ has order $p^{k-1}(p - 1)$ (@prop:sdp-order-lcm). This is $|U(p^k)|$, so $U(p^k)$ is cyclic.

Part 2. $U(2) = \{1\}$ and $U(4) = \{1, 3\}$. For $k \geq 3$, @exr:fab-units-two shows that $5$ has order $2^{k-2}$ modulo $2^k$. Every power of $5$ is $1$ modulo 4, and there are exactly $2^{k-2}$ residues modulo $2^k$ that are $1$ modulo 4. So $\langle 5 \rangle$ is the set of these residues. The unit $-1$ is $3$ modulo 4, so $\langle -1 \rangle \cap \langle 5 \rangle = \{1\}$. The two subgroups have $2 \cdot 2^{k-2} = 2^{k-1} = |U(2^k)|$ products, and $U(2^k)$ is abelian. By @thm:sdp-internal-direct, $U(2^k)$ is their internal direct product.
:::

::: corollary cor:fab-units-cyclic (When is $U(n)$ cyclic?)
The group $U(n)$ is cyclic exactly when $n$ is $1$, $2$, $4$, $p^k$ or $2p^k$ for an odd prime $p$ and $k \geq 1$.
:::

::: proof
For these $n$ the group is cyclic by @prop:fab-units-structure, since $U(2p^k) \cong U(2) \times U(p^k) \cong U(p^k)$. A cyclic group has at most one element of order 2. If $n$ is not on the list, then either $8$ divides $n$, or $n = m_1 m_2$ with coprime $m_1, m_2 \geq 3$. In the first case $U(2^a)$ with $a \geq 3$ is a factor, and it has three elements of order 2. In the second case $U(n) \cong U(m_1) \times U(m_2)$, and $-1$ is an element of order 2 in each factor, since $m_i \geq 3$. If $x$ and $y$ have order 2, then $(x, 1)$, $(1, y)$ and $(x, y)$ are three elements of order 2 in the product. In both cases $U(n)$ is not cyclic.
:::

::: lean cor:fab-units-cyclic
:::

@fig:fab-units shades the numbers $n \leq 60$ for which $U(n)$ is cyclic. They thin out as $n$ grows, since most large $n$ are products of two coprime factors at least 3.

::: figure fig:fab-units {fig=a3-fab-units width=0.8}
The numbers $n \leq 60$. The cell of $n$ is shaded when $U(n)$ is cyclic, that is, when $n$ is $1$, $2$, $4$, $p^k$ or $2p^k$ for an odd prime $p$.
:::

::: example ex:fab-units (Groups of units)
1. $U(72) \cong U(8) \times U(9) \cong (\mathbb{Z}/2 \times \mathbb{Z}/2) \times \mathbb{Z}/6$. The elementary divisors are $2, 2, 2, 3$, the invariant factors are $2, 2, 6$, and the exponent is $6$. So $u^6 \equiv 1 \pmod{72}$ for every $u$ coprime to 72, which is sharper than Euler's theorem $u^{24} \equiv 1$.
2. $U(100) \cong U(4) \times U(25) \cong \mathbb{Z}/2 \times \mathbb{Z}/20$, with exponent 20. So $u^{20} \equiv 1 \pmod{100}$ for $u$ coprime to 10, and the last two digits of $u^{20}$ are $01$.
3. $U(54) \cong U(2) \times U(27)$ is cyclic of order 18. One can check that $5$ generates it.
:::

Euler's theorem (@prop:euler-theorem) says $u^{\varphi(n)} \equiv 1 \pmod n$. The examples show that the exponent of $U(n)$, often much smaller than $\varphi(n)$, also works. The exponent of $U(n)$ is called the Carmichael function of $n$.

::: check chk:fab-applications
1. Find the exponent of $\mathbb{Z}/4 \times \mathbb{Z}/6 \times \mathbb{Z}/10$, and an element of that order.
2. Show that $2$ is a primitive root modulo 11.
3. Write $U(45)$ and $U(50)$ as products of cyclic groups, and decide which is cyclic.
:::
