---
title: Exercises
---

::: exercise exr:cgal-x3-9x-9 {level=1}
Show that $x^3 - 9x + 9$ is irreducible over $\mathbb{Q}$, compute its discriminant, and find its Galois group. How many real roots does it have?
:::

::: exercise exr:cgal-x3-3x-3 {level=1}
Compute the discriminant of $x^3 - 3x + 3$. Find its Galois group over $\mathbb{Q}$ and over $\mathbb{Q}(\sqrt{-15})$.
:::

::: exercise exr:cgal-x3-2-patterns {level=1}
Factor $x^3 - 2$ modulo 17, 19 and 43. Name the cycle type of the Frobenius permutation in each case, and check that it lies in $S_3$.
:::

::: exercise exr:cgal-x4-plus-3 {level=1}
Find the resolvent cubic and the discriminant of $x^4 + 3$. Use @alg:cgal-quartic to find its Galois group.
:::

::: exercise exr:cgal-x4-5x-5 {level=2}
Show that $x^4 + 5x + 5$ is irreducible over $\mathbb{Q}$ and that its Galois group is $C_4$. (Its discriminant is $5^3 \cdot 11^2$.)
:::

::: exercise exr:cgal-cyclic-cubic-7 {level=2}
Let $c_k = 2\cos(2\pi k/7)$. Show that $c_1, c_2, c_3$ are the roots of $x^3 + x^2 - 2x - 1$, and that $c_1^2 - 2 = c_2$. Deduce that the group of this cubic is $A_3$ without the discriminant, and compare with $\Delta = 49$ from @ex:cgal-cubic-discriminants.
:::

::: exercise exr:cgal-c3-c3 {level=2}
Let $f_1 = x^3 + x^2 - 2x - 1$ and $f_2 = x^3 - 3x + 1$, with splitting fields $L_1$ and $L_2$. Their resultant is $-1$. Use the factorizations modulo 13, $f_1 \equiv (x + 3)(x + 5)(x + 6)$ with $f_2$ irreducible, to show that $L_1 \neq L_2$. Deduce that $f_1f_2$ has group $C_3 \times C_3$.
:::

::: exercise exr:cgal-a4-patterns {level=2}
Explain why $x^4 + 8x + 12$ is reducible modulo every prime $p \geq 5$. Which patterns occur, and with which densities?
:::

::: exercise exr:cgal-guess-from-shares {level=2 compute=true}
Use `Shares` of the package `examples/A5/galoisgroup` to count the patterns of the five quartics of @ex:cgal-quartic-groups over the first 2000 primes. For each, guess the group whose shares of cycle types lie nearest, and compare the guess with `Group`. The test `TestGuessFromShares` does this.
:::

::: exercise exr:cgal-lean-cubic-disc {level=2 lean=true}
Mathlib defines a cubic $ax^3 + bx^2 + cx + d$ as a structure `Cubic` with four fields, and its discriminant `Cubic.discr` by the formula of @prop:cgal-cubic-formula. Prove that the discriminant of $x^3 - 3x + 1$ is 81.

```lean
example : (⟨1, 0, -3, 1⟩ : Cubic ℚ).discr = 81 := by
  sorry
```
:::

::: lean exr:cgal-lean-cubic-disc
:::

::: exercise exr:cgal-biquadratic {level=3}
Let $f = x^4 + bx^2 + d \in \mathbb{Q}[x]$ be irreducible. Show that $R = (x - b)(x^2 - 4d)$ and $\Delta(f) = 16d(b^2 - 4d)^2$. Deduce that the group of $f$ is $V_4$ when $d$ is a square, $C_4$ when $d(b^2 - 4d)$ is a square, and $D_4$ otherwise.
:::

::: exercise exr:cgal-trinomial {level=3}
Show that
$$ \Delta(x^n + ax + b) = (-1)^{n(n-1)/2}\big(n^nb^{n-1} + (-1)^{n-1}(n - 1)^{n-1}a^n\big) . $$
(For a root $\alpha$, show that $\alpha f'(\alpha) = -(n - 1)a\alpha - nb$, and take the product over the roots.) Check the cases $n = 2, 3$.
:::

::: exercise exr:cgal-sn-every-n {level=3}
Let $n \geq 4$. Show that there is a monic $f \in \mathbb{Z}[x]$ of degree $n$ with group $S_n$, as follows. Choose monic $f_2, f_3, f_5$ of degree $n$ with these factorizations. Modulo 2, $f_2$ is irreducible. Modulo 3, $f_3$ is a linear factor times an irreducible factor of degree $n - 1$. Modulo 5, $f_5$ is an irreducible quadratic times distinct irreducible factors of odd degrees. Put $f = -15f_2 + 10f_3 + 6f_5$.

1. Show that $f$ is monic and $f \equiv f_p \pmod p$ for $p = 2, 3, 5$.
2. Show that $G$ is transitive and contains an $(n - 1)$-cycle and a transposition.
3. Show that a transitive subgroup of $S_n$ with these two elements is $S_n$.
:::

::: exercise exr:cgal-q8 {level=3}
Let $u = (2 + \sqrt 2)(3 + \sqrt 3)$, $K = \mathbb{Q}(\sqrt 2, \sqrt 3)$ and $a = \sqrt u$.

1. Show that $u$ is not a square in $K$, so $L = K(a)$ has degree 8.
2. Show that the conjugates of $u$ over $\mathbb{Q}$ are squares in $L$, so $L/\mathbb{Q}$ is Galois. (Compute $u\,s(u)$, where $s$ changes the sign of $\sqrt 2$.)
3. Show that every element of $\operatorname{Gal}(L/\mathbb{Q})$ that moves $\sqrt 2$ or $\sqrt 3$ has order 4, with square $a \mapsto -a$. Deduce that the group is $Q_8$.
:::

::: exercise exr:cgal-stickelberger {level=3}
Let $f \in \mathbb{Z}[x]$ be monic of degree $n$, let $p$ be an odd prime with $p \nmid \Delta(f)$, and let $r$ be the number of irreducible factors of $f$ modulo $p$. Show that $\Delta(f)$ is a square modulo $p$ exactly when $n - r$ is even. (The proof of @thm:cgal-discriminant-square still works over $\mathbb{F}_p$, since $\bar f$ is separable and $2 \neq 0$ in $\mathbb{F}_p$. Apply it to $\bar f$.) Check it for $x^3 - 2$ and $p = 5, 7$.
:::

::: exercise exr:cgal-frobenius-divisions {level=4 source=frobenius1896}
Frobenius [@frobenius1896] did not sort the elements of $G$ into conjugacy classes but into divisions. Two elements $\sigma, \tau$ lie in the same division when $\langle\sigma\rangle$ and $\langle\tau\rangle$ are conjugate subgroups. His theorem gives the density of the primes whose Frobenius class lies in a given division.

1. Show that a division is a union of conjugacy classes, and that the elements of one division have the same cycle type.
2. Show that in $S_n$ each division is one conjugacy class.
3. For the cyclic quintic of @ex:cgal-sextic-four, with group $C_5$, find the divisions and the conjugacy classes. What does Chebotarev's theorem say that Frobenius's theorem does not?
:::

::: exercise exr:cgal-hilbert-x5-x-t {level=4 source=hilbert1892}
Hilbert [@hilbert1892] proved that an irreducible polynomial in $x$ and $t$ stays irreducible for many rational values of $t$. Take $f_t = x^5 - x - t$.

1. Show that $f_1 = x^5 - x - 1$ has group $S_5$, from its factorizations modulo 2 and 3. Its discriminant is $2869 = 19 \cdot 151$.
2. Show that $f_0$ and $f_{30}$ are reducible over $\mathbb{Q}$. So some values of $t$ lose the group.
:::
