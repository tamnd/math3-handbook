---
title: Exercises
---

::: exercise exr:rquo-tables-z2x {level=1}
Let $R = \mathbb{Z}[x]/(2, x^2)$, and write $\alpha$ for the class of $x$.

1. Show that $R$ has exactly four elements, $0$, $1$, $\alpha$ and $1 + \alpha$.
2. Write the tables of the sum and the product.
3. Find the units, the zero divisors and the nilpotent elements of $R$.
4. Is $R$ isomorphic to $\mathbb{Z}/4$, or to the field $\mathbb{F}_4$ of @ex:rquo-f4?
:::

::: exercise exr:rquo-x2-plus-1 {level=1}
Decide whether $(x^2 + 1)$ is a maximal ideal of $\mathbb{R}[x]$, of $\mathbb{C}[x]$, of $\mathbb{F}_2[x]$, of $\mathbb{F}_3[x]$ and of $\mathbb{F}_5[x]$. In each case where it is not maximal, give a zero divisor of the quotient.
:::

::: exercise exr:rquo-order-zi-3 {level=1}
Let $n \geq 1$ be an integer. Show that each class of $\mathbb{Z}[i]$ modulo $(n)$ has exactly one representative $a + bi$ with $0 \leq a, b \leq n - 1$. Deduce that $\mathbb{Z}[i]/(n)$ has $n^2$ elements, and check the case $n = 3$ against @fig:rquo-gaussian-classes.
:::

::: exercise exr:rquo-zx-mod-x {level=2}
1. Show that $\mathbb{Z}[x]/(x - a) \cong \mathbb{Z}$ for each integer $a$.
2. Show that $\mathbb{Z}[x]/(x^2)$ is not a domain, and find its nilpotent elements.
3. Is $\mathbb{Z}[x]/(x^2 - x)$ a domain?
:::

::: exercise exr:rquo-primes-zn {level=2}
Let $n \geq 2$. Use @thm:rquo-correspondence and @prop:rquo-third-isomorphism to show that the prime ideals of $\mathbb{Z}/n$ are the ideals $(\bar p)$ for the primes $p$ that divide $n$, and that each of them is maximal. List them for $n = 60$.
:::

::: exercise exr:rquo-zi-mod-1-plus-i {level=2}
Show that $\varphi(a + bi) = \overline{a + b}$ is a ring homomorphism from $\mathbb{Z}[i]$ onto $\mathbb{F}_2$ with kernel $(1 + i)$. Deduce that $\mathbb{Z}[i]/(1 + i) \cong \mathbb{F}_2$, and that $(1 + i)$ is a maximal ideal of $\mathbb{Z}[i]$.
:::

::: exercise exr:rquo-build-f8 {level=2}
Let $K = \mathbb{F}_2[x]/(x^3 + x^2 + 1)$, and write $\beta$ for the class of $x$.

1. Show that $K$ is a field with eight elements.
2. List the powers $\beta^0, \dots, \beta^6$ in the form $a + b\beta + c\beta^2$, and check that $\beta$ has order 7.
3. Let $\alpha$ be the class of $x$ in the field $\mathbb{F}_2[x]/(x^3 + x + 1)$ of @ex:rquo-f8. Show that $\gamma = \alpha^2 + 1$ is a root of $x^3 + x^2 + 1$, and deduce that $a + b\beta + c\beta^2 \mapsto a + b\gamma + c\gamma^2$ is an isomorphism from $K$ onto that field.
:::

::: exercise exr:rquo-third-proof {level=2}
Prove @prop:rquo-third-isomorphism. Show first that $J/I$ is an ideal of $R/I$. Then apply @prop:rquo-universal to the quotient map $R \to R/J$, and use @thm:rquo-first-isomorphism.
:::

::: exercise exr:rquo-preimage-prime {level=2}
Let $\varphi : R \to S$ be a homomorphism of commutative rings.

1. Show that the preimage of a prime ideal of $S$ is a prime ideal of $R$.
2. Show that if $\varphi$ is onto, the preimage of a maximal ideal of $S$ is a maximal ideal of $R$.
3. Use part 1 to show that $\{f \in \mathbb{Z}[x] : f(i) \in (2 + i)\}$ is a prime ideal of $\mathbb{Z}[x]$.
:::

::: exercise exr:rquo-prime-maximal-proof {level=3}
Prove part 2 of @thm:rquo-prime-maximal without the correspondence theorem.

1. Let $M$ be maximal and $a \notin M$. Show that $M + (a) = R$, so $1 = m + ra$ for some $m \in M$ and $r \in R$. Deduce that $\bar a$ has an inverse in $R/M$.
2. Let $R/M$ be a field and let $J$ be an ideal with $M \subsetneq J$. Pick $a \in J$ with $a \notin M$, and show that $1 \in J$.
:::

::: exercise exr:rquo-finite-prime-maximal {level=3}
1. Use @exr:rng-finite-domain to show that in a finite commutative ring every prime ideal is maximal.
2. Give a prime ideal of $\mathbb{Z} \times \mathbb{Z}$ that is not maximal.
:::

::: exercise exr:rquo-sum-quotient {level=3}
Let $I$ and $J$ be ideals of a commutative ring $R$.

1. Show that the image of $J$ in $R/I$ is the ideal $(I + J)/I$, and that $R/(I + J) \cong (R/I)/((I + J)/I)$.
2. Deduce that $\mathbb{Z}/(m) \big/ (\bar n) \cong \mathbb{Z}/(\gcd(m, n))$.
3. Identify $\mathbb{Z}[x]/(x^2 + 1, x - 2)$ in two ways: kill $x^2 + 1$ first, and kill $x - 2$ first. Compare with @ex:rquo-gaussian-z5.
:::

::: exercise exr:rquo-2x-not-principal {level=3}
Show that the ideal $(2, x)$ of $\mathbb{Z}[x]$ is not principal. Hint: if $(2, x) = (g)$, then $g$ divides $2$ and $x$. Find the possible $g$, and use @ex:rquo-zx-chain to rule each one out.
:::

::: exercise exr:rquo-kronecker {level=4 source=kronecker1887}
Kronecker built roots of polynomials by computing with polynomials modulo a prime and modulo a polynomial at the same time, with no field of roots given in advance. Let $p$ be a prime and $f \in \mathbb{Z}[x]$ a monic polynomial whose reduction $\bar f$ modulo $p$ is irreducible over $\mathbb{F}_p$, of degree $n$.

1. Show that $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar f)$. Deduce that $(p, f)$ is a maximal ideal of $\mathbb{Z}[x]$, and that the quotient is a field with $p^n$ elements.
2. Show that $\mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1)$.
3. Show that $x^2 + 1$ is irreducible over $\mathbb{F}_p$ exactly when $p \equiv 3 \pmod 4$. Hint: for $p \equiv 1 \pmod 4$, use Wilson's theorem $(p - 1)! \equiv -1 \pmod p$ to show that $\bigl(\tfrac{p - 1}{2}\bigr)!$ is a square root of $-1$. For $p \equiv 3 \pmod 4$, a root of $x^2 + 1$ would have order 4 in the group $\mathbb{F}_p^{\times}$ of order $p - 1$.
4. Deduce that $(p)$ is a maximal ideal of $\mathbb{Z}[i]$ exactly when $p \equiv 3 \pmod 4$.
:::

::: exercise exr:rquo-primes-zx {level=4 source=dummitfoote2004}
This exercise finds the prime ideals of $\mathbb{Z}[x]$. Let $P$ be one of them.

1. Show that $P \cap \mathbb{Z}$ is a prime ideal of $\mathbb{Z}$, so it is $(0)$ or $(p)$ for a prime $p$.
2. Show that every ideal of $\mathbb{F}_p[x]$ is $(g)$ for some $g$. Hint: take a nonzero element of least degree and divide by it.
3. Suppose that $P \cap \mathbb{Z} = (p)$. Use part 2, @thm:rquo-correspondence and @prop:rquo-irreducible-maximal to show that $P = (p)$, or $P = (p, f)$ with $f$ monic and irreducible modulo $p$. Which of these ideals are maximal?
4. Suppose that $P \cap \mathbb{Z} = (0)$ and $P \neq (0)$. Accept the fact, from Gauss's lemma in Chapter 5, that $P = (f)$ for a polynomial $f$ that is irreducible in $\mathbb{Z}[x]$ and has degree at least 1. Show that $P$ is not maximal. Hint: find a prime $p$ for which $(p, f)$ is a proper ideal.
:::

::: exercise exr:rquo-compute-tables {level=2 compute=true}
Write a program that takes a prime $p$ and a monic $f$ over $\mathbb{F}_p$, prints the tables of the sum and the product of $\mathbb{F}_p[x]/(f)$, and tests whether every nonzero element has an inverse. You may use the package `examples/A4/fpoly`.

1. Run it for $x^2 + 1$ with $p = 2, 3, 5, 7, 11, 13$. For which $p$ is the quotient a field? Compare with @exr:rquo-kronecker.
2. Run it for the eight monic polynomials of degree 3 over $\mathbb{F}_2$. Which ones give fields?
:::
