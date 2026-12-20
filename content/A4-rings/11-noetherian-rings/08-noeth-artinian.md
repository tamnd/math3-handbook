---
title: The descending chain condition
---

## Artinian rings

Turn the chain condition upside down.

::: definition def:noeth-artinian (Artinian ring)
A ring $R$ is an **Artinian ring** if every descending chain of ideals $I_1 \supseteq I_2 \supseteq I_3 \supseteq \cdots$ stops: there is an $n$ with $I_m = I_n$ for all $m \geq n$. A module is *Artinian* if every descending chain of submodules stops.
:::

::: lean def:noeth-artinian
:::

The integers are Noetherian, and they are not Artinian. The chain
$$ 2\mathbb{Z} \supsetneq 4\mathbb{Z} \supsetneq 8\mathbb{Z} \supsetneq 16\mathbb{Z} \supsetneq \cdots $$
never stops, as @fig:noeth-artinian shows. Each ideal in it has index $2$ in the one before. Any prime $p$ gives such a chain with $p^k \mathbb{Z}$.

::: figure fig:noeth-artinian {fig=a4-noeth-artinian width=0.85}
The descending chain $2\mathbb{Z} \supsetneq 4\mathbb{Z} \supsetneq 8\mathbb{Z} \supsetneq 16\mathbb{Z}$ in $\mathbb{Z}$, with the integers from $0$ to $32$ on each row. Row $k$ marks the multiples of $2^k$, half of the marks of the row above. The chain goes on with $32\mathbb{Z}$, $64\mathbb{Z}$, and so on, and it never stops.
:::

The same argument works in every domain that is not a field.

::: proposition prop:noeth-artinian-domain (An Artinian domain is a field)
Let $R$ be an Artinian domain. Then $R$ is a field.
:::

::: proof
Let $a \in R$ be nonzero. The chain $(a) \supseteq (a^2) \supseteq (a^3) \supseteq \cdots$ stops, so $(a^n) = (a^{n+1})$ for some $n$. Then $a^n = r a^{n+1}$ for some $r \in R$, and $a^n (1 - ra) = 0$. Since $R$ is a domain and $a^n \neq 0$, we get $ra = 1$. So $a$ is a unit.
:::

::: lean prop:noeth-artinian-domain
:::

A quotient $R/I$ of an Artinian ring is Artinian, by the correspondence of @thm:rquo-correspondence, as in @prop:noeth-quotient. If $P$ is a prime ideal of an Artinian ring $R$, then $R/P$ is an Artinian domain, and so a field. So in an Artinian ring every prime ideal is maximal.

## Examples

::: proposition prop:noeth-artinian-examples (Finite and finite-dimensional rings)
1. Every finite ring is Artinian and Noetherian.
2. Let $F$ be a field and $R$ a ring that contains $F$ as a subring and has finite dimension as a vector space over $F$. Then $R$ is Artinian and Noetherian. In particular $F[x]/(f)$ is Artinian and Noetherian for every nonzero $f \in F[x]$.
:::

::: proof
1. In a strict chain of ideals of a finite ring, the number of elements changes at each step. So a strict chain in either direction has fewer than $|R|$ steps.
2. Every ideal of $R$ is a subspace over $F$, since it is closed under multiplication by the elements of $F \subseteq R$. A strict inclusion of subspaces changes the dimension. So a strict chain in either direction has at most $\dim_F R$ steps. The ring $F[x]/(f)$ has dimension $\deg f$ over $F$.
:::

::: lean prop:noeth-artinian-examples
:::

So $\mathbb{Z}/n$ for $n \geq 1$, the fields, $F[x]/(x^2)$ and $\mathbb{C}[x, y]/(x^2, y^3)$ are Artinian. The ring $F[x]$ is not, since $(x) \supsetneq (x^2) \supsetneq \cdots$ never stops.

In every example the Artinian ring is also Noetherian. This is a theorem: an Artinian ring, commutative with $1$ as in this chapter, is Noetherian. A7 proves it, together with a description of these rings as finite products of Artinian rings with one prime ideal each.

::: pitfall pit:noeth-pruefer (Artinian modules need not be Noetherian)
The theorem is about rings, and it fails for modules. Let $p$ be a prime and let $M$ be the $\mathbb{Z}$-module $\mathbb{Z}[\tfrac1p]/\mathbb{Z}$. Its elements are the classes of the fractions $a/p^k$. Let $M_k$ be the submodule of the classes of the multiples of $1/p^k$, a cyclic group of order $p^k$. If a submodule $N$ contains the class of $a/p^k$ with $p \nmid a$, choose $u$ with $ua \equiv 1 \pmod{p^k}$. Then $u \cdot a/p^k$ is $1/p^k$ plus an integer, so $N \supseteq M_k$. If the exponents $k$ of the elements of $N$ have no bound, then $N = M$. Otherwise $N = M_k$ for the largest $k$. So the submodules of $M$ are $M$ and the $M_k$:
$$ 0 = M_0 \subsetneq M_1 \subsetneq M_2 \subsetneq \cdots \subsetneq M . $$
A descending chain of these must stop, and the ascending chain of the $M_k$ does not. So $M$ is Artinian and not Noetherian.
:::

::: check chk:noeth-artinian
1. Find a strict chain of ideals of $\mathbb{Z}/12$ that is as long as possible.
2. Which of $\mathbb{Q}$, $\mathbb{Z}[x]$, $\mathbb{Z}/8 \times \mathbb{Z}/9$ and $\mathbb{Q}[x]/(x^3)$ are Artinian?
3. Find the prime ideals of $\mathbb{Q}[x]/(x^2(x - 1))$, and check that they are maximal.
:::
