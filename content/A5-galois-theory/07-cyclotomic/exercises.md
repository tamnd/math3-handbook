---
title: Exercises
---

::: exercise exr:cycl-small-phi {level=1}
Compute $\Phi_6$, $\Phi_8$ and $\Phi_{12}$ from the product formula of @prop:cycl-product. Then show that $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$ for a prime $p$ and $k \geq 1$, and that $\Phi_{2m}(x) = \Phi_m(-x)$ for odd $m > 1$. (Compare the roots of the two sides.)
:::

::: exercise exr:cycl-degree-15 {level=1}
Find $[\mathbb{Q}(\zeta_{15}) : \mathbb{Q}]$ and write $(\mathbb{Z}/15\mathbb{Z})^\times$ as a product of cyclic groups. How many quadratic subfields does $\mathbb{Q}(\zeta_{15})$ have? Name them, using $\mathbb{Q}(\zeta_3)$ and $\mathbb{Q}(\zeta_5)$.
:::

::: exercise exr:cycl-sqrt5 {level=1}
Let $\zeta = \zeta_5$. Show that $(1 + 2\zeta + 2\zeta^4)^2 = 5$. Deduce that $\mathbb{Q}(\sqrt 5)$ is the quadratic subfield of $\mathbb{Q}(\zeta_5)$, and find the subgroup of $(\mathbb{Z}/5\mathbb{Z})^\times$ that fixes it.
:::

::: exercise exr:cycl-roots-fq {level=1}
Show that $\mathbb{F}_q$ contains exactly $\gcd(n, q - 1)$ of the $n$-th roots of unity. How many sixth roots of unity lie in $\mathbb{F}_7$, $\mathbb{F}_{11}$ and $\mathbb{F}_{25}$?
:::

::: exercise exr:cycl-value-at-one {level=2}
Let $n \geq 2$. Show that $\Phi_n(1) = p$ when $n$ is a power of a prime $p$, and $\Phi_n(1) = 1$ otherwise. (Divide the product formula by $x - 1$ and put $x = 1$.)
:::

::: exercise exr:cycl-subfields-13 {level=2}
Draw the lattice of subfields of $\mathbb{Q}(\zeta_{13})$, with the degrees. For each subfield, name a Gauss period that generates it. Show that the quadratic subfield is $\mathbb{Q}(\sqrt{13})$.
:::

::: exercise exr:cycl-roots-in-field {level=2}
Show that the roots of unity in $\mathbb{Q}(\zeta_n)$ are the $2n$-th roots of unity when $n$ is odd, and the $n$-th roots of unity when $n$ is even. (If $\zeta_m \in \mathbb{Q}(\zeta_n)$, compare $\varphi(n)$ with $\varphi(\operatorname{lcm}(m, n))$.)
:::

::: exercise exr:cycl-cubic-7 {level=2}
Show that $\mathbb{Q}(\cos(2\pi/7))$ is the only cubic subfield of $\mathbb{Q}(\zeta_7)$, and that it is Galois over $\mathbb{Q}$ with a cyclic group of order 3. With $\lambda = 2\cos(2\pi/7)$, write the other two roots of $x^3 + x^2 - 2x - 1$ as polynomials in $\lambda$.
:::

::: exercise exr:cycl-phi8-mod-q {level=2}
Use @thm:cycl-mod-q to show that $x^4 + 1$ splits into four linear factors modulo a prime $q \equiv 1 \pmod 8$, and into two quadratics modulo every other odd prime. Compare with @exr:ffld-x4-plus-1.
:::

::: exercise exr:cycl-periods-17-compute {level=2 compute=true}
Use `Periods` and `PeriodPolynomial` of the package `examples/A5/cyclotomic` to compute the Gauss periods of lengths 8, 4 and 2 for $p = 17$, and the polynomials they satisfy. Check the four quadratics of @prop:cycl-periods-17 numerically, and evaluate the nested radical of @ex:cycl-gauss-formula. Do the same for $p = 257$ and lengths 128 and 64.
:::

::: exercise exr:cycl-lean-phi12 {level=2 lean=true}
Prove in Lean that $\Phi_{12}$ has degree $\varphi(12) = 4$. The lemma `Polynomial.natDegree_cyclotomic` gives the degree as `Nat.totient 12`, and `decide` or `rfl` computes it.

```lean
example : (Polynomial.cyclotomic 12 ℚ).natDegree = 4 := by
  sorry
```
:::

::: lean exr:cycl-lean-phi12
:::

::: exercise exr:cycl-integer-galois {level=3}
Give a second proof of @thm:cycl-integer-coeffs. Show first that each automorphism of $\mathbb{Q}(\zeta_n)$ permutes the primitive $n$-th roots, without using @thm:cycl-irreducible. Deduce that the coefficients of $\Phi_n$ are rational. Then use @prop:pring-irreducible-over-fraction-field to show that they are integers.
:::

::: exercise exr:cycl-phi12-direct {level=3}
Prove that $\Phi_{12} = x^4 - x^2 + 1$ is irreducible over $\mathbb{Q}$ without @thm:cycl-irreducible: show that it has no rational root, and no factorization into two monic quadratics in $\mathbb{Z}[x]$. Then take $n = 12$ and $p = 2$ in step 2 of the proof of @thm:cycl-irreducible, and find two places where the argument breaks.
:::

::: exercise exr:cycl-wantzel-tower {level=3}
Prove the "if" part of @thm:cycl-gauss-wantzel without @thm:ftgt-constructible-2group. Suppose $\varphi(n) = 2^k$. Take a chain of subgroups of $(\mathbb{Z}/n\mathbb{Z})^\times$, each of index 2 in the one before (@prop:jh-p-group-series). Show that their fixed fields form a tower of quadratic steps from $\mathbb{Q}$ to $\mathbb{Q}(\zeta_n)$, and apply @thm:rcc-tower.
:::

::: exercise exr:cycl-fermat-factors {level=3}
Let $F_m = 2^{2^m} + 1$. Show that $F_m = \Phi_{2^{m+1}}(2)$. Deduce from @prop:cycl-primes-1-mod-n that every prime factor of $F_m$ is $\equiv 1 \pmod{2^{m+1}}$. Check this for Euler's factor $641$ of $F_5$, and deduce that there are infinitely many primes $\equiv 1 \pmod{2^k}$ for each $k$.
:::

::: exercise exr:cycl-real-subfield {level=3}
Let $n \geq 3$. Show that $\mathbb{Q}(\zeta_n) \cap \mathbb{R} = \mathbb{Q}(\cos(2\pi/n))$, that it has degree $\varphi(n)/2$ over $\mathbb{Q}$, and that its Galois group is $(\mathbb{Z}/n\mathbb{Z})^\times/\{\pm 1\}$. Find all $n$ for which $\cos(2\pi/n)$ has degree 3.
:::

::: exercise exr:cycl-gauss-17 {level=4 source=gauss1801}
Read Section VII of Gauss's Disquisitiones Arithmeticae [@gauss1801], where he divides the circle and treats the 17-gon. Gauss writes the periods with the notation $(f, \lambda)$, the period of $f$ terms through $\zeta^\lambda$. Translate his steps into @prop:cycl-periods-17. Then carry out his method for $p = 257$ as far as the periods of length 64. Find the quadratic satisfied by the two periods of length 128. Then find the quadratics over it for the four periods of length 64.
:::

::: exercise exr:cycl-kummer {level=4 source=kummer1847}
Kummer [@kummer1847] studied the ring $\mathbb{Z}[\zeta_p]$ of cyclotomic integers. Show that $\prod_{a=1}^{p-1}(1 - \zeta_p^a) = p$, and that $(1 - \zeta_p^a)/(1 - \zeta_p)$ is a unit of $\mathbb{Z}[\zeta_p]$ for $p \nmid a$. Deduce that $p = u(1 - \zeta_p)^{p-1}$ with $u$ a unit. Then read Kummer's account of ideal numbers, and explain what goes wrong with unique factorization in $\mathbb{Z}[\zeta_{23}]$.
:::
