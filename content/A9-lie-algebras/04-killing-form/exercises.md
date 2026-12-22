---
title: Exercises
---

::: exercise exr:kill-b2 {level=1}
Write the matrices of $\operatorname{ad} E_{11}$, $\operatorname{ad} E_{22}$ and $\operatorname{ad} E_{12}$ on $\mathfrak{b}_2$ in the basis $E_{11}$, $E_{22}$, $E_{12}$. Compute $\kappa$ from them, and compare with @ex:kill-b2. Is $\operatorname{rad} \kappa = \operatorname{Rad} \mathfrak{b}_2$?
:::

::: exercise exr:kill-heisenberg {level=1}
1. Show that $\kappa = 0$ on every nilpotent Lie algebra, such as $\mathfrak{n}_3$.
2. Let $L$ have the basis $t, u, v$ over $\mathbb{C}$ with $[t, u] = u$, $[t, v] = iv$ and $[u, v] = 0$. Show that $\kappa = 0$, but $L$ is not nilpotent.
:::

::: exercise exr:kill-so3 {level=1}
Let $L = k^3$ with the cross product as bracket. This is $\mathfrak{so}_3$ when the characteristic of $k$ is not $2$. Use $u \times (v \times w) = v(u \cdot w) - w(u \cdot v)$ to show that $\kappa(u, v) = -2\, u \cdot v$. Find the determinant in the basis $e_1, e_2, e_3$.
:::

::: exercise exr:kill-invariant {level=2}
Let $k$ have characteristic $0$, and let $(\ ,\ )$ be any invariant bilinear form on $\mathfrak{sl}_2$. Show that it is $c\kappa$ with $c = \tfrac14(e, f)$. So it is symmetric. Find $c$ for the trace form of $k^2$.
:::

::: exercise exr:kill-perp {level=2}
Let $(\ ,\ )$ be a nondegenerate symmetric invariant bilinear form on $L$.

1. Show that $[L, L]^{\perp} = Z(L)$. Check this for $\operatorname{tr}(xy)$ on $\mathfrak{gl}_n$ in characteristic $0$.
2. Let $U$ be the span of $h$ and $e$ in $\mathfrak{sl}_2$ over $\mathbb{C}$. Find $U^{\perp}$ for $\kappa$. Is it an ideal?
:::

::: exercise exr:kill-sl-n {level=2}
This is a second proof of part 2 of @prop:kill-sl-n, over $\mathbb{C}$.

1. For a diagonal $x \in \mathfrak{sl}_n$, find the eigenvalues of $\operatorname{ad} x$, and show that $\kappa(x, x) = 2n\operatorname{tr}(x^2)$.
2. Show this for every $x \in \mathfrak{sl}_n$ with $n$ distinct eigenvalues, and then for every $x$. Deduce the proposition.
:::

::: exercise exr:kill-gl-n {level=2}
Find the radical of $\kappa$ on $\mathfrak{gl}_n$ over a field of characteristic $0$, of odd characteristic $p$, and of characteristic $2$. When is $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus kI$?
:::

::: exercise exr:kill-real-forms {level=2}
1. Show that $\kappa$ on $\mathfrak{sl}_n(\mathbb{R})$, $n \ge 2$, has the signature $(\tfrac12n(n + 1) - 1, \tfrac12n(n - 1))$.
2. Give a second proof that $\mathfrak{sl}_2(\mathbb{R}) \not\cong \mathfrak{so}_3$: only one of them has a subalgebra of dimension $2$.
:::

::: exercise exr:kill-affine {level=2}
Let $k \subseteq \mathbb{C}$. Let $L$ be the algebra of the $3 \times 3$ matrices with a block $a \in \mathfrak{sl}_2$ in the top left corner, a column $v \in k^2$ in the places $(1, 3)$ and $(2, 3)$, and zeros elsewhere. Show that $\kappa(x, y) = 5\operatorname{tr}(ab)$ when $x$ and $y$ have the blocks $a$ and $b$. Show that $\operatorname{rad} \kappa = \operatorname{Rad} L$ has dimension $2$, and that $[L, L] = L$.
:::

::: exercise exr:kill-compute-sl3 {level=2 compute=true}
Use the Go functions `StructureConstants` and `Gram` to find the matrix of $\kappa$ on $\mathfrak{sl}_3$ in the basis of @ex:kill-sl3. Check that it is $6\operatorname{tr}(xy)$, with determinant $-5038848$. What is its rank modulo $2$, $3$ and $5$?
:::

::: exercise exr:kill-lean {level=2 lean=true}
In Mathlib, `killingForm K L` is $\kappa$, and `LieAlgebra.derivedSeries K L 1` is $[L, L]$. Prove @cor:kill-solvable-killing with `LieAlgebra.isSolvable_of_killingForm_apply_lie_eq_zero`.

```lean
import Mathlib

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L]
    (h : ∀ x : L, ∀ y ∈ LieAlgebra.derivedSeries K L 1, killingForm K L x y = 0) :
    LieAlgebra.IsSolvable L := by
  sorry
```
:::

::: exercise exr:kill-char-two {level=3}
Let $K$ be a field of characteristic $2$. Then $\kappa = 0$ on $\mathfrak{sl}_3$. Show that $\mathfrak{sl}_3$ is semisimple. Hint: let $x \neq 0$ lie in an abelian ideal. Show that $[x^2, y] = 0$ for all $y$, then that $x^2 = 0$, and move $x$ to $E_{12}$ by a conjugation.
:::

::: exercise exr:kill-trace-lemma {level=3}
1. Prove @lem:kill-trace-lemma with $y = \operatorname{diag}(\overline{a_1}, \dots, \overline{a_m})$ in the place of $\operatorname{diag}(f(a_1), \dots, f(a_m))$.
2. Show that the lemma also holds for a vector space $V$ over a subfield $k$ of $\mathbb{C}$.
:::

::: exercise exr:kill-simple-ideals {level=3}
Let $L$ be semisimple over $k \subseteq \mathbb{C}$, and let $S$ be the sum of all simple ideals of $L$. Give a second proof of @thm:kill-simple-ideals: show that $S^{\perp} = 0$, and that the sum of the simple ideals is direct.
:::

::: exercise exr:kill-classical {level=3}
This is a second way to the constants of @prop:kill-classical, over $\mathbb{C}$.

1. In $\mathfrak{so}_n$, $n \ge 3$, let $M_{ab} = E_{ba} - E_{ab}$. Show that $\kappa(M_{12}, M_{12}) = -2(n - 2)$. Show that $\kappa(M_{ab}, M_{cd}) = 0$ for $\{a, b\} \neq \{c, d\}$, by conjugation with a diagonal matrix of signs. Deduce part 1.
2. In $\mathfrak{sp}_{2n}$ let $x = \operatorname{diag}(t_1, \dots, t_n, -t_1, \dots, -t_n)$. Find $\kappa(x, x)$ from the eigenvalues of $\operatorname{ad} x$.
:::

::: exercise exr:kill-derivations-inner {level=3}
Let $L$ be semisimple over $k \subseteq \mathbb{C}$.

1. Let $D \in \operatorname{Der} L$. Show that some $d \in L$ has $\kappa(d, x) = \operatorname{tr}(D \operatorname{ad} x)$ for all $x$. Put $E = D - \operatorname{ad} d$, and show that $\kappa(Ex, y) = 0$ for all $x$ and $y$. So $D = \operatorname{ad} d$.
2. Let $L$ be an ideal of a Lie algebra $M$, and let $C$ be the set of the $m \in M$ with $[m, L] = 0$. Show that $M = L \oplus C$.
:::

::: exercise exr:kill-char-poly {level=4 source=killing1888}
Let $L$ have dimension $d$ over $\mathbb{C}$, and write $\det(T - \operatorname{ad} x) = \sum_i c_i(x)T^{d - i}$. A polynomial $P$ on $L$ is invariant when $\frac{d}{ds}P(x + s[y, x])$ is $0$ at $s = 0$ for all $x, y \in L$.

1. Show that every $c_i$ is invariant, and that $c_2(x) = -\tfrac12\kappa(x, x)$ when $L = [L, L]$.
2. On $\mathfrak{sl}_3$ let $\det(T - x) = T^3 + pT - q$. Show that $c_2 = 6p$, $c_4 = 9p^2$ and $c_6 = 4p^3 + 27q^2$. Show that $c_2$ and $c_6$ are algebraically independent.
:::

::: exercise exr:kill-cartan-thesis {level=4 source=cartan1894}
Let $L \neq 0$ be a Lie algebra over any field, with $\kappa$ nondegenerate.

1. Show that $I \cap I^{\perp}$ is an abelian ideal for every ideal $I$ of $L$, and so it is $0$.
2. Prove Cartan's theorem that $L$ is a direct sum of simple ideals.
3. Compare with Section 4.6. Which step there needs characteristic $0$?
:::
