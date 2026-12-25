---
title: What survives for elements
---

We now go back from ideals to numbers. How different can two factorizations of one integer $\alpha$ of $K$ be? The ideal $(\alpha)$ has one factorization into primes, and the class group decides how the primes combine into numbers.

## Factorizations are groupings

Every nonzero $\alpha \in \mathcal{O}_K$ that is not a unit is a product of [[irreducible-element|irreducible elements]]. If $\alpha$ is not irreducible, then $\alpha = \beta\gamma$ with $\lvert\operatorname{N}(\beta)\rvert$ and $\lvert\operatorname{N}(\gamma)\rvert$ smaller than $\lvert\operatorname{N}(\alpha)\rvert$ and greater than $1$, and induction on the norm finishes the proof. Let
$$ (\alpha) = \mathfrak{p}_1\mathfrak{p}_2 \cdots \mathfrak{p}_r . $$ {#eq:idfn-element}
A divisor of $\alpha$ generates a product of some of the $\mathfrak{p}_i$. So a factorization of $\alpha$ is a way to sort $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ into groups with a principal product, such that no smaller part of a group has a principal product. This has three consequences.

- $\alpha$ is irreducible exactly when $r \geq 1$ and no product of some but not all of the $\mathfrak{p}_i$, with at least one factor, is principal.
- $\alpha$ has only finitely many factorizations into irreducible elements, up to units and order.
- $\alpha$ is a prime element exactly when $(\alpha)$ is a prime ideal, that is, $r = 1$.

By A7, @prop:dede-class-trivial, $\mathcal{O}_K$ is a [[unique-factorization-domain|unique factorization domain]] exactly when every ideal is principal, that is, when $\operatorname{Cl}(K)$ is trivial.

::: example ex:idfn-no-gcd (No greatest common divisor)
In $\mathbb{Z}[\sqrt{-5}]$ the numbers $6$ and $2\alpha = 2 + 2\sqrt{-5}$ have the common divisors $2$ and $\alpha = 1 + \sqrt{-5}$. A greatest common divisor would be divisible by both, so its norm would be a multiple of $\operatorname{N}(2) = 4$ and of $\operatorname{N}(\alpha) = 6$. It would also divide $\operatorname{N}(6) = 36$ and $\operatorname{N}(2\alpha) = 24$. So the norm would be $12$, but $a^2 + 5b^2 = 12$ has no solution. The ideals have the greatest common divisor $(6, 2\alpha) = \mathfrak{p}_2(\alpha) = \mathfrak{p}_2^2\mathfrak{p}_3$, of norm $12$.
:::

## Two classes: the length survives

::: definition def:idfn-half-factorial (Half-factorial domain)
A **half-factorial domain** is a domain with two properties. Every nonzero element that is not a unit is a product of irreducible elements. Any two such factorizations of one element have the same number of factors.
:::

::: lean def:idfn-half-factorial
:::

Units are not counted as factors. Every unique factorization domain is half-factorial. The number of factors is the length of the factorization.

::: theorem thm:idfn-carlitz (At most two classes) {lean="none: the theorem of Carlitz needs a full count of the irreducible factors through the class group, which Mathlib does not have"}
If $\operatorname{Cl}(K)$ has at most two elements, then $\mathcal{O}_K$ is a half-factorial domain. If the class group has order $2$, and if the factorization @eq:idfn-element has $a$ principal and $b$ nonprincipal primes, counted with their exponents, then every factorization of $\alpha$ has length $a + b/2$.
:::

::: proof
If $\operatorname{Cl}(K)$ is trivial, then $\mathcal{O}_K$ is a unique factorization domain. Let $\operatorname{Cl}(K)$ have order $2$. Then every product of two nonprincipal primes is principal.

Let $\pi$ be irreducible and let $(\pi)$ be the product of the primes $\mathfrak{p}_1, \dots, \mathfrak{p}_r$. Here $r \geq 1$. If one of them is principal, say $\mathfrak{p}_i = (\gamma)$, then $\gamma$ divides $\pi$ and is not a unit. So $(\pi) = (\gamma)$ and $r = 1$. If none is principal, then $r \geq 2$, because $(\pi)$ is principal. The product $\mathfrak{p}_1\mathfrak{p}_2$ is principal, so $r = 2$. So $(\pi)$ is a principal prime or a product of two nonprincipal primes.

Now let $\alpha = \pi_1 \cdots \pi_k$ with irreducible $\pi_i$. Each principal prime in @eq:idfn-element uses one factor $\pi_i$, and the nonprincipal ones are used in pairs. So $k = a + b/2$, and this number depends only on $\alpha$.
:::

@fig:idfn-lengths draws the factorizations of $6$ and of $21$ in $\mathbb{Z}[\sqrt{-5}]$.

::: figure fig:idfn-lengths {fig=t2-idfn-lengths width=0.9}
Left: the four prime factors of $(6)$ in $\mathbb{Z}[\sqrt{-5}]$. Right: the four prime factors of $(21)$, where $\mathfrak{p}_7 = (7, 3 + \sqrt{-5})$. No prime here is principal, and each edge is an irreducible number, the generator of the product of its ends. A factorization is a pair of edges that together meet all four factors, drawn in one line style. All factorizations have length $2$.
:::

The right side shows the three factorizations
$$ 21 = 3 \cdot 7 = (1 + 2\sqrt{-5})(1 - 2\sqrt{-5}) = (4 + \sqrt{-5})(4 - \sqrt{-5}) . $$ {#eq:idfn-21}
In $\mathbb{Z}[\sqrt{-26}]$ the number $27$ has factorizations of the lengths $3$ and $2$. So the theorem shows again that $\mathbb{Q}(\sqrt{-26})$ has more than two classes.

The converse of the theorem is true too. Carlitz proved in 1960 that $\mathcal{O}_K$ is half-factorial exactly when $\operatorname{Cl}(K)$ has at most two elements [@carlitz1960]. @exr:idfn-carlitz-converse proves this from two facts: the group $\operatorname{Cl}(K)$ is finite, as Chapter 6 shows, and every class contains a prime of $K$. The second fact holds for every number field, but we do not prove it here.

## Modules survive up to one ideal

A finitely generated torsion-free abelian group is free. Over $\mathcal{O}_K$ this is true up to one ideal. Let $M \neq 0$ be a finitely generated torsion-free $\mathcal{O}_K$-module. It is projective by A7, @prop:dede-torsion-free. By the theorem of Steinitz, which A6, @thm:proj-steinitz, stated and A7, @thm:dede-steinitz, proved,
$$ M \cong \mathcal{O}_K^{r-1} \oplus \mathfrak{a} $$ {#eq:idfn-steinitz}
for some $r \geq 1$ and a nonzero ideal $\mathfrak{a}$. The number $r$ and the class $[\mathfrak{a}]$ are determined by $M$, and they determine $M$ up to isomorphism. So $M$ is free exactly when $[\mathfrak{a}] = 1$, and all such modules are free exactly when $\operatorname{Cl}(K)$ is trivial.

::: example ex:idfn-modules (Integers of a larger field)
Let $K \subseteq L$ be number fields and $r = [L : K]$. The ring $\mathcal{O}_L$ is a finitely generated torsion-free $\mathcal{O}_K$-module, so $\mathcal{O}_L \cong \mathcal{O}_K^{r-1} \oplus \mathfrak{a}$. If every ideal of $\mathcal{O}_K$ is principal, then $\mathcal{O}_L$ has a basis over $\mathcal{O}_K$, as it has over $\mathbb{Z}$. In general the class $[\mathfrak{a}]$ decides this.

A sum can be free when its parts are not. By the first part of the theorem of Steinitz, $\mathfrak{p}_2 \oplus \mathfrak{p}_2 \cong \mathcal{O}_K \oplus \mathfrak{p}_2^2 = \mathcal{O}_K \oplus (2) \cong \mathcal{O}_K^2$ in $\mathbb{Z}[\sqrt{-5}]$, although $\mathfrak{p}_2$ is not principal.
:::

::: check chk:idfn-elements
1. How long is every factorization of $30$ in $\mathbb{Z}[\sqrt{-5}]$ into irreducible elements?
2. Is $2$ a prime element of $\mathbb{Z}[\sqrt{-26}]$? Is it irreducible?
3. Which of the $\mathbb{Z}[\sqrt{-5}]$-modules $\mathfrak{p}_2 \oplus \mathfrak{p}_3$ and $\mathbb{Z}[\sqrt{-5}] \oplus \mathfrak{p}_2$ are free?
:::
