---
title: Exercises
---

::: exercise exr:kumm-cardano-example {level=1}
Solve $x^3 - 6x - 9$ by Cardano's formula (@prop:kumm-cardano). Check that the three values agree with the factorization $(x - 3)(x^2 + 3x + 3)$.
:::

::: exercise exr:kumm-pure-degree {level=1}
The field $K = \mathbb{Q}(\omega)$ contains the primitive sixth root of unity $-\omega^2$. Find the degree $d$ of @thm:kumm-pure and the Galois group over $K$ for $x^6 - 8$ and for $x^6 - 9$. In each case factor the polynomial over $\mathbb{Q}$ and check that $\alpha^d \in K$ for a root $\alpha$.
:::

::: exercise exr:kumm-ferrari-exercise {level=1}
Solve $x^4 - 4x^2 + 8x - 4$ by Ferrari's method (@alg:kumm-ferrari). Find the cubic $R$ of @thm:kumm-quartic and its roots, the two quadratic factors and the four roots.
:::

::: exercise exr:kumm-norm-examples {level=1}
1. In $\mathbb{Q}(\sqrt 2)/\mathbb{Q}$, show that $17 + 12\sqrt 2$ has norm 1, and find $\gamma$ with $17 + 12\sqrt 2 = \gamma/\sigma(\gamma)$.
2. In $\mathbb{Q}(i)/\mathbb{Q}$, do the same for $(-7 + 24i)/25$.
:::

::: exercise exr:kumm-cyclic-quartic {level=2}
Let $\beta = \sqrt{2 + \sqrt 2}$ and $L = \mathbb{Q}(\beta)$. Show that $L$ is a radical extension of $\mathbb{Q}$ of degree 4. Show that $\sqrt{2 - \sqrt 2} \in L$, and deduce that $L/\mathbb{Q}$ is Galois with cyclic group of order 4. Why does @thm:kumm-cyclic not write $L$ as $\mathbb{Q}(\sqrt[4]{a})$?
:::

::: exercise exr:kumm-x6-minus-2 {level=2}
Show that the splitting field of $x^6 - 2$ over $\mathbb{Q}$ has degree 12. Show that its Galois group is the whole group of maps $k \mapsto ak + b$ of $\mathbb{Z}/6$ with $a \in (\mathbb{Z}/6)^\times$. Give a chain of subgroups with abelian quotients.
:::

::: exercise exr:kumm-x7-minus-3 {level=2}
Find the order of the Galois group of $x^7 - 3$ over $\mathbb{Q}$, and its derived series. Which subgroup has the fixed field $\mathbb{Q}(\zeta_7)$, and which has the fixed field $\mathbb{Q}(\sqrt[7]{3})$?
:::

::: exercise exr:kumm-pythagorean-triples {level=2}
1. Find coprime $m, n$ that give the triples $(5, 12, 13)$, $(8, 15, 17)$ and $(20, 21, 29)$ by @prop:kumm-pythagorean, up to the order of the two legs.
2. Show that if $m, n$ are coprime and $m - n$ is odd, then $m^2 - n^2$, $2mn$ and $m^2 + n^2$ have no common factor.
:::

::: exercise exr:kumm-casus-x3-3x-1 {level=2}
Apply Cardano's formula to $x^3 - 3x + 1$. Show that $u^3 = \omega$, so that $u$ is a cube root of a root of unity. Choose $u = e^{2\pi i/9}$ and find the three roots. Compare with @ex:kumm-cyclic-cubic.
:::

::: exercise exr:kumm-norm-f9 {level=2}
Let $\mathbb{F}_9 = \mathbb{F}_3[i]$ with $i^2 = -1$, and let $\sigma$ be the Frobenius automorphism over $\mathbb{F}_3$. Show that $N(\beta) = \beta^4$, and list the elements of norm 1. For each of them find $\gamma$ with $\beta = \gamma/\sigma(\gamma)$, as @thm:kumm-hilbert90 promises.
:::

::: exercise exr:kumm-artin-schreier-fp {level=2}
Let $p$ be a prime and $a \in \mathbb{F}_p$ with $a \neq 0$. Show that $x^p - x - a$ is irreducible over $\mathbb{F}_p$, and that its splitting field is $\mathbb{F}_{p^p}$. Show that the generator $\beta \mapsto \beta + 1$ of @prop:kumm-artin-schreier is a power of the Frobenius automorphism, and find which power.
:::

::: exercise exr:kumm-compute-formulas {level=2 compute=true}
Use `Cubic` and `Ferrari` of the package `examples/A5/radicals` to solve the cubics $x^3 + x^2 - 2x + 5$ and $x^3 - 3x^2 + 7$ and the quartics $x^4 + x^3 + x^2 + x + 1$ and $x^4 + 5x^2 + 4$. Compare the results with `NewtonRoots`, as the test `TestAgainstNewton` does. For the first quartic, check that the four roots are the primitive fifth roots of unity.
:::

::: exercise exr:kumm-lean-x5-minus-2 {level=2 lean=true}
Mathlib proves that the Galois group of $x^n - a$ is solvable over any field, in the lemma `gal_X_pow_sub_C_isSolvable`. Use it to prove that the group of $x^5 - 2$ over $\mathbb{Q}$ is solvable, the group $F_{20}$ of @prop:kumm-x5-minus-2.

```lean
open Polynomial in
example : Group.IsSolvable ((X ^ 5 - C (2 : ℚ)).Gal) := by
  sorry
```
:::

::: lean exr:kumm-lean-x5-minus-2
:::

::: exercise exr:kumm-xp-minus-a {level=3}
Let $K$ be a field of characteristic 0, let $p$ be a prime and let $a \in K$. Show that $x^p - a$ is either irreducible over $K$ or has a root in $K$. (Let $\alpha$ be a root in a splitting field. If $g$ is a monic factor of degree $d$ with $0 < d < p$, its constant term is $\pm\eta\alpha^d$ for a $p$-th root of unity $\eta$. Use $ud + vp = 1$.)
:::

::: exercise exr:kumm-same-field {level=3}
Let $p$ be a prime, let $K$ have characteristic 0 and contain a primitive $p$-th root of unity, and let $a, b \in K$ be nonzero and not $p$-th powers in $K$. Let $\alpha^p = a$ and $\beta^p = b$ in some extension. Show that $K(\alpha) = K(\beta)$ exactly when $b = a^kc^p$ for some $c \in K$ and some $k$ with $1 \leq k < p$.
:::

::: exercise exr:kumm-casus {level=3}
Let $K \subseteq \mathbb{R}$ be a field, and let $f \in K[x]$ be an irreducible cubic with three real roots. Show that no root of $f$ lies in a radical extension $R/K$ with $R \subseteq \mathbb{R}$. So for an irreducible cubic, such as $x^3 - 3x + 1$ of @exr:kumm-casus-x3-3x-1, Cardano's detour through $\mathbb{C}$ cannot be avoided. For the reducible cubic of @ex:kumm-bombelli it can, since its roots lie in $\mathbb{Q}(\sqrt 3)$. (Adjoin $\delta$ first. Take a radical tower inside $\mathbb{R}$ with prime exponents, and the first field over which $f$ has a root. Use @exr:kumm-xp-minus-a.)
:::

::: exercise exr:kumm-prime-degree {level=3}
Let $p \geq 5$ be a prime, and let $f \in \mathbb{Q}[x]$ be irreducible of degree $p$ with exactly $p - 2$ real roots. Show that a $p$-cycle and a transposition generate $S_p$, as @exr:solv-generate-s5 does for $p = 5$. Deduce that the Galois group of $f$ is $S_p$, and that $f$ is not solvable by radicals. Apply this to $x^5 - 6x + 3$.
:::

::: exercise exr:kumm-ars-magna {level=4 source=cardano1545}
In the Ars Magna [@cardano1545], Cardano posed a problem that only Ferrari's method could solve. Divide 10 into three parts in continued proportion, so that the product of the first and the second is 6.

1. With the middle part $x$, show that the parts are $6/x$, $x$ and $x^3/6$, and that $x^4 + 6x^2 + 36 = 60x$.
2. Find the cubic in $m$ of Ferrari's method, its real root $m$ to four places, and the two real solutions $x$.
:::

::: exercise exr:kumm-lagrange-quartic {level=4 source=lagrange1771}
Lagrange [@lagrange1771] solved the quartic through the three values of $x_1x_2 + x_3x_4$ under the permutations of the roots. Let $f = x^4 + px^2 + qx + r$ have roots $x_1, \dots, x_4$, and put $\varphi_1 = x_1x_2 + x_3x_4$, $\varphi_2 = x_1x_3 + x_2x_4$ and $\varphi_3 = x_1x_4 + x_2x_3$.

1. Show that $\varphi_i = p - \theta_i$, with $\theta_i$ as in @thm:kumm-quartic.
2. Deduce that the $\varphi_i$ are the roots of $z^3 - pz^2 - 4rz + 4pr - q^2$.
3. Show that the stabilizer of $\varphi_1$ in $S_4$ is a dihedral group of order 8.
:::
