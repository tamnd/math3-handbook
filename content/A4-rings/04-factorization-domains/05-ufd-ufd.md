---
title: Unique factorization domains
---

The fundamental theorem of arithmetic (@thm:fundamental-theorem-arithmetic) has two parts: every integer $n \geq 2$ is a product of primes, and the product is unique up to order. In a domain, "up to order" becomes "up to order and associates", since $6 = 2 \cdot 3 = (-2)(-3)$.

## The definition

::: definition def:ufd-ufd (Unique factorization domain)
A **unique factorization domain**, or UFD, is a domain $R$ with two properties.

1. Every nonzero element $a$ of $R$ that is not a unit is a product $a = p_1 p_2 \cdots p_n$ of irreducible elements.
2. If also $a = q_1 q_2 \cdots q_m$ with irreducible $q_j$, then $m = n$, and after a change of the order of the $q_j$, $q_i \sim p_i$ for each $i$.
:::

::: lean def:ufd-ufd
:::

$\mathbb{Z}$ is a UFD by F1, and $F[x]$ is a UFD by @prop:minp-unique-factorization. The ring $\mathbb{Z}[\sqrt{-5}]$ satisfies part 1, since the norm of a factor is smaller than the norm of the product (@exr:ufd-factor-length). It fails part 2, by @prop:ufd-sqrt-minus-five.

In a UFD, collect the associate factors. Choose one irreducible element from each class of associates, as in @ex:ufd-associates. Then each nonzero $a$ is
$$ a = u \, p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k} $$
with a unit $u$, distinct chosen irreducibles $p_j$ and exponents $e_j \geq 1$, and this form is unique up to the order of the factors.

## Irreducible elements are prime

Unique factorization is the same as Euclid's lemma, once factorizations exist.

::: proposition prop:ufd-ufd-irreducible-prime (Irreducible elements of a UFD are prime)
In a UFD every irreducible element is prime.
:::

::: proof
Let $p$ be irreducible and $p \mid ab$, so $ab = pc$. If $a = 0$ or $b = 0$, then $p$ divides it. If $a$ is a unit, then $p \mid b = a^{-1}pc$, and the case of a unit $b$ is the same. Otherwise factor $a$, $b$ and $c$ into irreducibles (with no factors for a unit $c$). Then
$$ (a_1 \cdots a_r)(b_1 \cdots b_s) = p \, (c_1 \cdots c_t) , $$
up to a unit factor, which we absorb into one of the irreducibles. Both sides are factorizations of $ab$, so $p$ is an associate of some $a_i$ or some $b_j$. Then $p$ divides $a$ or $b$.
:::

::: lean prop:ufd-ufd-irreducible-prime
:::

::: proposition prop:ufd-prime-criterion (A test for unique factorization)
Let $R$ be a domain in which every nonzero nonunit is a product of irreducible elements, and every irreducible element is prime. Then $R$ is a UFD.
:::

::: proof
We prove part 2 of @def:ufd-ufd by induction on $n$. Let $p_1 \cdots p_n = q_1 \cdots q_m$ with all factors irreducible. Then $p_n$ is prime and divides the product of the $q_j$. So it divides one of them, and after a change of order, $p_n \mid q_m$. Since $q_m$ is irreducible and $p_n$ is not a unit, $q_m = u p_n$ with a unit $u$. Cancel $p_n$:
$$ p_1 \cdots p_{n-1} = (u q_1) q_2 \cdots q_{m-1} . $$
If $n = 1$, the left side is $1$, so $m = 1$, since a product of irreducibles is not a unit. Otherwise the induction hypothesis applies, since $uq_1$ is irreducible.
:::

::: lean prop:ufd-prime-criterion
:::

In a UFD, gcds exist (@exr:ufd-lcm). If $a = u \prod p_j^{e_j}$ and $b = v \prod p_j^{f_j}$, with exponents $0$ allowed, then $\gcd(a, b) = \prod p_j^{\min(e_j, f_j)}$, as for integers in F1.

## Chains of principal ideals

To show that a PID is a UFD, we need factorizations to exist. Splitting an element again and again must stop. In ideals, each proper factor gives a larger principal ideal, so the question is whether a chain of larger and larger ideals can go on for ever.

::: lemma lem:ufd-ascending-principal (Ascending chains in a PID)
Let $R$ be a PID, and let $I_1 \subseteq I_2 \subseteq I_3 \subseteq \cdots$ be ideals of $R$. Then there is an $n$ with $I_m = I_n$ for all $m \geq n$.
:::

::: proof
Let $I$ be the union of all the $I_k$. It is an ideal: if $a \in I_k$ and $b \in I_l$, then both lie in $I_{\max(k, l)}$, so $a - b$ and $ra$ lie in $I$. Since $R$ is a PID, $I = (d)$. The generator $d$ lies in some $I_n$. Then for $m \geq n$,
$$ I = (d) \subseteq I_n \subseteq I_m \subseteq I , $$
so $I_m = I_n$.
:::

::: lean lem:ufd-ascending-principal
:::

In $\mathbb{Z}$ a chain of principal ideals stops because each strict step divides the generator by a number larger than 1. @fig:ufd-chain shows such a chain.

::: figure fig:ufd-chain {fig=a4-ufd-chain width=0.9}
The chain of principal ideals $(360) \subset (120) \subset (40) \subset (20) \subset (10) \subset (5) \subset (1)$ of $\mathbb{Z}$. Each step divides the generator by one prime, shown on the right. Each row marks the positive elements of the ideal up to 360, so each row has more marks than the one above it. The chain stops at $(1) = \mathbb{Z}$ after six steps, one for each prime factor of $360 = 2^3 \cdot 3^2 \cdot 5$.
:::

## A PID is a UFD

::: theorem thm:ufd-pid-ufd (A PID is a UFD)
Every principal ideal domain is a unique factorization domain.
:::

::: proof
First, every nonzero nonunit $a$ is a product of irreducibles. Suppose that $a_0$ is a nonzero nonunit that is not such a product. Then $a_0$ is not irreducible, so $a_0 = bc$ with $b$ and $c$ not units. If $b$ and $c$ were both products of irreducibles, so would be $a_0$. So one of them, call it $a_1$, is not. Then $(a_0) \subseteq (a_1)$, and the inclusion is strict: if $(a_0) = (a_1)$, then $a_0 \sim a_1$ by @prop:ufd-associates-ideal, and the other factor would be a unit. Repeat with $a_1$ in place of $a_0$, and so on. This gives a chain $(a_0) \subsetneq (a_1) \subsetneq (a_2) \subsetneq \cdots$ that never stops, against @lem:ufd-ascending-principal.

Second, every irreducible element is prime, by @prop:ufd-pid-irreducible-maximal. So $R$ is a UFD by @prop:ufd-prime-criterion.
:::

::: lean thm:ufd-pid-ufd
:::

With @thm:ufd-euclidean-pid this gives the chain of classes of domains in @fig:ufd-hierarchy:
$$ \text{fields} \subset \text{Euclidean domains} \subset \text{PIDs} \subset \text{UFDs} \subset \text{domains} . $$
Each inclusion is strict. The ring $\mathbb{Z}$ is Euclidean and not a field. The ring $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ is a PID and not Euclidean. The ring $\mathbb{Z}[x]$ is a UFD and not a PID: Chapter 5 proves that $R[x]$ is a UFD when $R$ is one, and $(2, x)$ is not principal. The ring $\mathbb{Z}[\sqrt{-5}]$ is a domain and not a UFD.

::: figure fig:ufd-hierarchy {fig=a4-ufd-hierarchy width=0.9}
The classes of domains as nested boxes, from the fields inside to all domains outside. Each band names examples that lie in it and in no smaller class. The fields hold $\mathbb{Q}$ and $\mathbb{F}_p$, and the Euclidean domains hold $\mathbb{Z}$, $F[x]$ and $\mathbb{Z}[i]$. The PIDs hold $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$, the UFDs hold $\mathbb{Z}[x]$ and $F[x, y]$, and the domains hold $\mathbb{Z}[\sqrt{-5}]$.
:::

::: check chk:ufd-ufd
1. Write the factorization of $-360$ in $\mathbb{Z}$ in the form $u \, p_1^{e_1} \cdots p_k^{e_k}$.
2. Factor $x^4 - 1$ into irreducibles in $\mathbb{Q}[x]$, in $\mathbb{R}[x]$ and in $\mathbb{C}[x]$.
3. In $\mathbb{Z}$, find a chain of principal ideals that starts at $(72)$, ends at $\mathbb{Z}$ and has as many steps as possible.
4. Use the exponents to find $\gcd(x^3 - x, x^3 + x^2)$ in $\mathbb{Q}[x]$.
:::
