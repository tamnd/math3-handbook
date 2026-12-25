---
title: Exercises
---

::: exercise exr:ffld-f8-inverse {level=1}
In $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$ of @ex:ffld-f8, compute $(\alpha^2 + \alpha + 1)^{-1}$ and $\alpha^{100}$. Find the element $b$ with $b^2 = \alpha$.
:::

::: exercise exr:ffld-f13-generator {level=1}
Show that 2 generates $\mathbb{F}_{13}^\times$ and that 3 does not. List all the generators of $\mathbb{F}_{13}^\times$.
:::

::: exercise exr:ffld-f64-subfields {level=1}
Draw the lattice of subfields of $\mathbb{F}_{64}$ and of $\mathbb{F}_{4096}$. Which subfields of $\mathbb{F}_{64}$ contain an element of order 7? An element of order 9?
:::

::: exercise exr:ffld-frobenius-f27 {level=1}
Show that $x^3 - x - 1$ is irreducible over $\mathbb{F}_3$. In $\mathbb{F}_{27} = \mathbb{F}_3[x]/(x^3 - x - 1)$, let $\beta$ be the class of $x$. Compute $\operatorname{Fr}(\beta)$ and $\operatorname{Fr}^2(\beta)$, and check that their sum with $\beta$ is 0.
:::

::: exercise exr:ffld-f32-generators {level=2}
Show that every element of $\mathbb{F}_{32}$ other than 0 and 1 generates $\mathbb{F}_{32}^\times$. Deduce that there are six monic irreducible quintics over $\mathbb{F}_2$, and that each of them is primitive.
:::

::: exercise exr:ffld-discrete-log {level=2}
Use the table of @ex:ffld-f16 to compute $(\alpha^3 + \alpha + 1)(\alpha^3 + \alpha^2 + \alpha)/(\alpha^2 + 1)$ and to find $b$ with $b^2 = \alpha^3 + \alpha$. Then find $\operatorname{ind}_{\alpha^7}(\alpha^3 + \alpha)$.
:::

::: exercise exr:ffld-count-degree-six {level=2}
Count the monic irreducible polynomials of degree 6 over $\mathbb{F}_3$ and of degree 12 over $\mathbb{F}_2$.
:::

::: exercise exr:ffld-sum-two-squares {level=2}
Show that every element of a finite field is a sum of two squares. (For $q$ odd, count the squares, and compare the sets $\{a^2\}$ and $\{c - b^2\}$.)
:::

::: exercise exr:ffld-x4-plus-1 {level=2}
The polynomial $x^4 + 1$ is irreducible over $\mathbb{Q}$. Show that it is reducible over $\mathbb{F}_p$ for every prime $p$. (For odd $p$, show that a root lies in $\mathbb{F}_{p^2}$.)
:::

::: exercise exr:ffld-lfsr-cycles {level=2}
Run the register with feedback polynomial $x^4 + x^3 + x^2 + x + 1$ from the state $1000$, and list the states until it returns. Into how many cycles do the fifteen nonzero states fall? Give the cycle of $1100$.
:::

::: exercise exr:ffld-primitive-table {level=2 compute=true}
A monic irreducible $f$ of degree $n$ over $\mathbb{F}_2$ is primitive when the class of $x$ generates $(\mathbb{F}_2[x]/(f))^\times$. This is not the sense of A4, where a primitive polynomial has coefficients with gcd 1. Use `Irreducibles` and `IsGenerator` of the package `examples/A5/gf` to count the primitive polynomials of each degree $n \leq 8$. Compare the counts with $\varphi(2^n - 1)/n$.
:::

::: exercise exr:ffld-lean-generator {level=1 lean=true}
Prove in Lean that 3 generates $\mathbb{F}_7^\times$, in the form of @prop:ffld-generators: $3^6 = 1$, while $3^{6/2} \neq 1$ and $3^{6/3} \neq 1$. In `ZMod 7` the tactic `decide` can check each power.

```lean
example : (3 : ZMod 7) ^ 6 = 1 ∧ (3 : ZMod 7) ^ 2 ≠ 1 ∧ (3 : ZMod 7) ^ 3 ≠ 1 := by
  sorry
```
:::

::: lean exr:ffld-lean-generator
:::

::: exercise exr:ffld-wilson {level=3}
Show that the product of all nonzero elements of $\mathbb{F}_q$ is $-1$. For $q = p$ this is Wilson's theorem. Show also that $\sum_{a \in \mathbb{F}_q} a^k = 0$ for $0 < k < q - 1$.
:::

::: exercise exr:ffld-euler-criterion {level=3}
Let $q$ be odd and $a \in \mathbb{F}_q^\times$. Show that $a$ is a square exactly when $a^{(q-1)/2} = 1$, and that half the elements of $\mathbb{F}_q^\times$ are squares. Deduce that $-1$ is a square in $\mathbb{F}_q$ exactly when $q \equiv 1 \pmod 4$.
:::

::: exercise exr:ffld-intersection {level=3}
Let $m$ and $n$ divide $N$, and view $\mathbb{F}_{p^m}$ and $\mathbb{F}_{p^n}$ as subfields of $\mathbb{F}_{p^N}$. Show that their intersection is $\mathbb{F}_{p^d}$ with $d = \gcd(m, n)$, and that the smallest subfield containing both is $\mathbb{F}_{p^e}$ with $e = \operatorname{lcm}(m, n)$.
:::

::: exercise exr:ffld-trace {level=3}
Let $q$ be a prime power, $n \geq 1$, and $\operatorname{Tr}(a) = a + a^q + a^{q^2} + \dots + a^{q^{n-1}}$ for $a \in \mathbb{F}_{q^n}$. Show that $\operatorname{Tr}$ is $\mathbb{F}_q$-linear, that it takes values in $\mathbb{F}_q$, and that it maps $\mathbb{F}_{q^n}$ onto $\mathbb{F}_q$.
:::

::: exercise exr:ffld-closure {level=3}
Show that an algebraically closed field is infinite. (For a finite field $K$, look at $1 + \prod_{a \in K}(x - a)$.) Then let $\Omega$ be the union of the chain $\mathbb{F}_{p^{1!}} \subset \mathbb{F}_{p^{2!}} \subset \mathbb{F}_{p^{3!}} \subset \cdots$, each field placed inside the next by @thm:ffld-subfields. Show that every nonconstant polynomial over $\Omega$ has a root in $\Omega$.
:::

::: exercise exr:ffld-galois-imaginaries {level=4 source=galois1830}
Galois [@galois1830] took an irreducible $F$ of degree $\nu$ modulo $p$ and a symbol $i$ with $F(i) = 0$. Show that the $p^\nu$ expressions $a_0 + a_1i + \dots + a_{\nu-1}i^{\nu-1}$ form a field, and that each nonzero one satisfies $x^{p^\nu - 1} = 1$. Galois then claimed that one of them has order exactly $p^\nu - 1$. Prove this without @prop:fab-field-cyclic, by counting the elements of each order $d$ dividing $p^\nu - 1$.
:::

::: exercise exr:ffld-moore {level=4 source=moore1893}
Moore [@moore1893] proved that every finite field is one of Galois's fields. Give a proof that avoids splitting fields. Let $K$ have $p^n$ elements, let $g$ generate $K^\times$, and let $m$ be its minimal polynomial over $\mathbb{F}_p$. Show that $K \cong \mathbb{F}_p[x]/(m)$. If $K'$ is another field with $p^n$ elements, show that $m$ has a root in $K'$, and deduce $K \cong K'$.
:::
