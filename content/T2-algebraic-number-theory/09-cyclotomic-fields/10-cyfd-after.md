---
title: After Kummer
---

Kummer's work left questions that later mathematicians answered with stronger tools. This last section describes four of the answers. Nothing here is proved, and nothing in the later chapters depends on it.

## Relations between ideal classes

Let $\mathfrak{p}$ be a prime of $\mathbb{Q}(\zeta_n)$ that does not contain $n$. For characters of order $n$ of the residue field one defines Jacobi sums in the same way. They have only conjugates of $\mathfrak{p}$ as prime factors. So each Jacobi sum gives a product of conjugates $\sigma_a(\mathfrak{p})$ that is principal. For $n = 3$ this is @prop:cyfd-jacobi-prime. Stickelberger found the general rule [@stickelberger1890]. We state it for a prime exponent.

::: theorem thm:cyfd-stickelberger (Stickelberger 1890) {lean="none: the theorem of Stickelberger needs the factorization of Gauss sums in the field of the p-th and q-th roots of unity, which Mathlib does not have"}
Let $p$ be an odd prime, and let $\mathfrak{a}$ be a nonzero ideal of $\mathbb{Z}[\zeta_p]$. For every integer $b$ with $p \nmid b$, $b \geq 2$, the ideal
$$ \prod_{a=1}^{p-1}\sigma_a^{-1}(\mathfrak{a})^{\left\lfloor \frac{ab}{p} \right\rfloor} $$ {#eq:cyfd-stickelberger}
is principal.
:::

The main statement of **Stickelberger's theorem** is the factorization of Gauss sums, and @eq:cyfd-stickelberger is a consequence. This theorem is a different one from @thm:nrmd-stickelberger on discriminants. Its value is that it holds for all ideals and all $p$, without knowledge of the class group.

::: example ex:cyfd-stickelberger (The relation for $b = 2$)
For $b = 2$ the exponent $\lfloor 2a/p \rfloor$ is $0$ for $a < p/2$ and $1$ for $a > p/2$. For $p = 23$ let $\mathfrak{P}$ be a prime over $2$. Its decomposition group is the group $H$ of squares modulo $23$. Among the numbers $12, \dots, 22$ there are $4$ squares, $12$, $13$, $16$ and $18$, and $7$ nonsquares. So the theorem says that $\mathfrak{P}^4\bar{\mathfrak{P}}^7$ is principal. Since $\mathfrak{P}\bar{\mathfrak{P}} = (2)$, this says that $\bar{\mathfrak{P}}^3$ is principal. This is the order $3$ of @prop:cyfd-twenty-three.
:::

## Which class groups are irregular

Kummer's criterion says that $p$ is irregular if some $B_k$ has a numerator divisible by $p$. The index $k$ contains more information. The Galois group $(\mathbb{Z}/p\mathbb{Z})^\times$ acts on the ideal classes of order $1$ or $p$. This group of classes is a vector space over $\mathbb{F}_p$, and it splits into parts $C_i$, on which $\sigma_a$ is multiplication by $a^i$. Here $i$ is taken modulo $p - 1$.

::: theorem thm:cyfd-herbrand-ribet (Herbrand 1932, Ribet 1976) {lean="none: the theorem of Herbrand and Ribet needs the Galois representations attached to modular forms, which Mathlib does not have"}
Let $k$ be even with $2 \leq k \leq p - 3$. Then $C_{p-k} \neq 0$ exactly when $p$ divides the numerator of $B_k$.
:::

Herbrand proved that $C_{p-k} \neq 0$ implies the divisibility [@herbrand1932]. Ribet proved the converse [@ribet1976]. He used modular forms to construct an unramified extension of $\mathbb{Q}(\zeta_p)$. For $p = 37$ we have $k = 32$, so there is a class of order $37$ on which $\sigma_a$ acts as multiplication by $a^5$. The theorem is stated without proof.

## Catalan's equation

The numbers $8 = 2^3$ and $9 = 3^2$ are powers that differ by $1$. Catalan conjectured that there is no other pair [@catalan1844].

::: theorem thm:cyfd-mihailescu (Mihailescu 2004) {lean="none: Mathlib does not have the theorem of Mihailescu, which proves the conjecture of Catalan"}
The only solution of $x^m - y^n = 1$ in integers $x, y > 0$ and $m, n > 1$ is $3^2 - 2^3 = 1$.
:::

The proof is a work with cyclotomic fields [@mihailescu2004]. As for Fermat's equation one factors. For an odd prime $p$ the equation $x^p - 1 = y^q$ gives factors $x - \zeta_p^i$. The new idea is to use relations such as @eq:cyfd-stickelberger. They give principal ideals without a hypothesis on the class group, so no condition of regularity is necessary. We state the theorem without proof.

## Fermat's last theorem

For irregular exponents, methods like Kummer's settled the theorem one exponent after the other, with more and more computation. No proof for all exponents came from this. The general proof is from Wiles, with a part by Taylor and Wiles [@wiles1995; @taylorwiles1995]. It does not use the factorization @eq:cyfd-factor. It shows that a solution for $p \geq 5$ would give an elliptic curve that cannot exist. T4 has an outline. The table shows which part of the theorem this handbook proves.

| Exponent | Statement | Status here |
|---|---|---|
| $4$ | no solution with $xyz \neq 0$ | proved in T1 |
| $3$ | no solution with $xyz \neq 0$ | @thm:cyfd-three, proved |
| $p$ regular | no solution with $p \nmid xyz$ | @thm:cyfd-first-case, proved |
| $p$ regular | no solution with $xyz \neq 0$ | @thm:cyfd-regular-flt, stated |
| every $n \geq 3$ | no solution with $xyz \neq 0$ | stated |

The theory of cyclotomic fields did not end with this proof. The class groups of the fields $\mathbb{Q}(\zeta_{p^k})$ for $k = 1, 2, 3, \dots$ follow common laws, and Washington's book is an introduction to them [@washington1997].

::: check chk:cyfd-after
1. Write the ideal of @thm:cyfd-stickelberger for $p = 5$ and $b = 2$.
2. For $p = 3$ and $b = 2$, which ideal does the theorem call principal?
3. Which class groups $C_i$ are not $0$ for $p = 157$, by @thm:cyfd-herbrand-ribet?
:::
