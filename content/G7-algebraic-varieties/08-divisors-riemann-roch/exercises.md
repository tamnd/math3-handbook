---
title: Exercises
---

::: exercise exr:cdiv-line-function {level=1}
Let $f = (t^2 - 1)/t^3$ on $\mathbb{P}^1$.

1. Find $\operatorname{div} f$ if $\operatorname{char} k \ne 2$, and if $\operatorname{char} k = 2$.
2. Which functions $g \in k(t)$ have the divisor $2\operatorname{div} f + [0] - [\infty]$?
:::

::: exercise exr:cdiv-line-spaces {level=1}
Let $D$ be a divisor on $\mathbb{P}^1$. Find a basis of $L(D)$, and show that $l(D) = \max(0, \deg D + 1)$. Do not use a theorem on the genus.
:::

::: exercise exr:cdiv-quintic {level=1}
Let $C$ be a smooth plane curve of degree $5$, and let $H$ be a line section. By @thm:cdiv-plane-genus the genus is $6$, and $2H$ is a canonical divisor.

1. Find $l(mH)$ for all $m \in \mathbb{Z}$, by counting forms and by the Riemann-Roch theorem.
2. For every $p \in C$ find a function on $C$ of degree $4$ from two lines through $p$.
:::

::: exercise exr:cdiv-line-differentials {level=1}
Let $t$ be the coordinate of $\mathbb{P}^1$, in any characteristic.

1. Find the divisor of $dt$. Show that every nonzero rational differential on $\mathbb{P}^1$ has a pole.
2. Find all rational differentials that have at most simple poles at $0$, $1$ and $\infty$ and no other pole.
:::

::: exercise exr:cdiv-inequivalent {level=2}
Let $C$ be a smooth projective curve of genus $g \ge 1$. By @cor:cdiv-one-pole two different points of $C$ are never linearly equivalent. But sums and multiples of points can be equivalent.

1. Let $p, q, r$ be three different points of $C$ with $p + q \sim 2r$. Show that $k(C)$ is an extension of degree $2$ of a field $k(f)$, and that $r$ is a ramification point of $f$.
2. Let $\operatorname{char} k = 0$, and let $p \ne q$ be points of $C$ with $np \sim nq$ for some $n \ge 1$. Choose $f$ with $\operatorname{div} f = np - nq$. Show that $n \ge 2$, and that the sum of $e_s - 1$ over all points $s \ne p, q$ is $2g$ for the morphism $f$.
:::

::: exercise exr:cdiv-two-projections {level=2}
Let $C$ be the projective curve $y^2 = x^3 - x$ with $\operatorname{char} k \ne 2$. The function $x$ is a morphism $C \to \mathbb{P}^1$ of degree $2$ with the four branch points $0, 1, -1, \infty$, as in @ex:cdiv-double-covering.

1. The function $y$ is a morphism $C \to \mathbb{P}^1$ too. Find its degree, its branch points and all ramification indices. The result depends on whether $\operatorname{char} k = 3$.
2. Check @eq:cdiv-hurwitz for $y$ in characteristic $0$. Does it hold for $y$ in characteristic $3$?
:::

::: exercise exr:cdiv-bound {level=2}
Prove @prop:cdiv-bound: if $\deg D \ge -1$, then $l(D) \le \deg D + 1$, and $l(D)$ is finite for every $D$. Then show: if $l(D) = \deg D + 1$ holds for one divisor $D$ with $\deg D \ge 1$, then $C \cong \mathbb{P}^1$.
:::

::: exercise exr:cdiv-third-point {level=2}
1. Let $C$ be the curve $y^2 = x^3 - x$, $\operatorname{char} k \ne 2$, and let $q = (a, b)$ be a point of $C$ with $a \ne 0$. Find the third point $r$ on the line through $p = (0, 0)$ and $q$. For which $q$ is $r = q$?
2. Let $C$ be any smooth plane cubic. Let $p, q \in C$, and let $r$ be the third point on their line, with the tangent line if $p = q$. Show that $|p + q|$ consists of the divisors $p' + q'$ for which $p' + q' + r$ is a line section.
:::

::: exercise exr:cdiv-genus-two {level=2}
Let $C$ be a curve of genus $2$.

1. Show that $C$ has a morphism of degree $2$ to $\mathbb{P}^1$.
2. Show that it is unique: if $f_1$ and $f_2$ are functions of degree $2$ on $C$, then $f_2 = (a + bf_1)/(c + df_1)$ with $a, b, c, d \in k$.
3. How many branch points does it have in characteristic $0$?
:::

::: exercise exr:cdiv-embedding {level=3}
Prove @prop:cdiv-embedding. *Hint:* use the functions in $L(D - p)$ that are not in $L(D - p - q)$, and @lem:cdiv-closed-embedding.
:::

::: exercise exr:cdiv-genus-one-cubic {level=3}
Let $C$ be a curve of genus $1$ and $O \in C$. Use only the numbers $l(nO)$ and results up to Section 8.7.

1. Show that there are functions $x$ and $y$ with poles only at $O$, of the orders $2$ and $3$, and with
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 , \qquad a_i \in k . $$ {#eq:cdiv-weierstrass}
2. Show that $[1 : x : y]$ is an isomorphism from $C$ to the plane cubic with this equation.
3. Let $\operatorname{char} k \ne 2$. Show that $C$ is isomorphic to the projective closure of a curve $y^2 = h(x)$, where $h$ has degree $3$ and only simple roots.
:::

::: exercise exr:cdiv-cubic-classes {level=3}
Let $C$ be a curve of genus $1$ and $O \in C$.

1. Show that $p \mapsto [p - O]$ is a bijection from $C$ to $\operatorname{Cl}^0(C)$. So $C$ gets the structure of an abelian group with the zero element $O$.
2. Let $C$ be a smooth plane cubic, and let $3O$ be a line section. Show that $p + q + r = 0$ in this group if and only if the divisor $p + q + r$ is a line section.
3. Let $C$ be $y^2 = x^3 - x$ with $\operatorname{char} k \ne 2$ and $O = [0 : 1 : 0]$. Find $-p$ for $p = (a, b)$, and all $p$ with $p + p = 0$.
:::

::: exercise exr:cdiv-lueroth {level=3}
Let $C$ and $C'$ be smooth projective curves of genus $g$ and $g'$.

1. Let $g \ge 1$. Show that no morphism $C \to \mathbb{P}^1$ has degree $1$, in every characteristic.
2. Let $\operatorname{char} k = 0$, and let $C \to C'$ be a nonconstant morphism. Show that $g \ge g'$. So there is no nonconstant morphism from $\mathbb{P}^1$ to a curve of positive genus.
3. Let $\operatorname{char} k = 0$, and let $M$ be a field with $k \subsetneq M \subseteq k(t)$. Show that $M = k(s)$ for some $s \in k(t)$.
:::

::: exercise exr:cdiv-gaps {level=3}
Let $C$ have genus $g$ and $p \in C$. A number $n \ge 1$ is a *gap* at $p$ if no function on $C$ has a pole of order $n$ at $p$ and no other pole.

1. Show that there are exactly $g$ gaps at $p$, and that all of them are at most $2g - 1$.
2. Let $C$ be a smooth plane quartic, and let the tangent line at $p$ meet $C$ at $p$ with the multiplicity $m \in \{ 2, 3, 4 \}$. Find the gaps at $p$ for each $m$.
:::

::: exercise exr:cdiv-clifford {level=4 source=hartshorne1977}
Let $K$ be a canonical divisor on a curve of genus $g$. Let $D$ be a divisor with $l(D) \ge 1$ and $l(K - D) \ge 1$. Prove Clifford's bound $l(D) \le \frac{1}{2}\deg D + 1$.

1. Show that $([f], [f']) \mapsto [ff']$ is a morphism from $\mathbb{P}^r \times \mathbb{P}^s$ to $\mathbb{P}^{g - 1}$, where $r = l(D) - 1$ and $s = l(K - D) - 1$. Show that its fibres are finite.
2. Deduce $l(D) + l(K - D) \le g + 1$, and prove the bound.
3. Let $\operatorname{char} k \ne 2$, and let $C$ be the smooth model of $y^2 = h(x)$, where $h$ has degree $2m + 1 \ge 3$ and only simple roots. Show that the bound is an equality for $D = 2jO$ with $0 \le j \le m - 1$.
:::

::: exercise exr:cdiv-tate {level=4 source=tate1968}
In this exercise you prove the residue theorem in every characteristic. Let $V$ be a vector space over $k(C)$ and $A \subseteq V$ a subspace over $k$. We call $A$ *stable* if $(fA + A)/A$ has finite dimension over $k$ for all $f \in k(C)$. Choose a $k$-linear projection $\pi : V \to A$ and put $T_f(a) = \pi(fa)$ for $a \in A$. A linear map $X : A \to A$ with an image of finite dimension has a trace: it is the trace of $X$ on any subspace of finite dimension that contains the image.

1. Show that $[T_f, T_g] = T_fT_g - T_gT_f$ has an image of finite dimension. Put $R_A(f, g) = \operatorname{Tr}[T_f, T_g]$, and show that it does not depend on $\pi$. Show that $R_A = R_{A'}$ for stable $A \subseteq A'$ with $\dim_k A'/A < \infty$.
2. Let $A$ and $B$ be stable. Show that $A \cap B$ and $A + B$ are stable, and that $R_A + R_B = R_{A \cap B} + R_{A + B}$.
3. Let $V = k(C)$, $A = \mathcal{O}_{C,p}$, and let $t$ be a uniformizer at $p$. Show that $R_A(f, g)$ is the coefficient of $t^{-1}$ in the Laurent series of $f \, dg/dt$. *Hint:* first treat $f = t^i$ and $g = t^j$.
4. Deduce that the residue in @def:cdiv-residue does not depend on $t$ in every characteristic.
5. Let $V = \mathcal{R}$, $A = \mathcal{R}(0)$ and $B = k(C)$. Prove $\sum_p\operatorname{Res}_p\omega = 0$ for every rational differential $\omega$.
:::

::: exercise exr:cdiv-count-points {level=2 compute=true}
Let $p > 3$ be a prime. For $a, b \in \mathbb{F}_p$ let $n(a, b)$ be the number of the points of $y^2 = x^3 + ax + b$ with coordinates in $\mathbb{F}_p$, together with the point $O$.

1. Write a program that finds $n(a, b)$ for all smooth cubics of this form over $\mathbb{F}_{13}$. How often does each number occur? How far are the numbers from $p + 1 = 14$?
2. Show that there are $p^2 - p$ pairs $(a, b)$ with a smooth cubic.
3. Let $c \in \mathbb{F}_p$ be no square. Show that $n(a, b) + n(c^2a, c^3b) = 2p + 2$. What does this say about the table and the mean value?
:::

::: exercise exr:cdiv-lean {level=2 lean=true}
Let $R$ be a discrete valuation ring with the field of fractions $M$, and let $t$ be a uniformizer. Prove that every nonzero $f \in M$ is a unit of $R$ times a power $t^n$ with $n \in \mathbb{Z}$. Then prove it in Lean. In Mathlib a uniformizer is an irreducible element, and `IsDiscreteValuationRing.eq_unit_mul_pow_irreducible` treats the elements of `R`.

```lean
import Mathlib.RingTheory.DiscreteValuationRing.Basic

example {R M : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    [Field M] [Algebra R M] [IsFractionRing R M] {t : R} (ht : Irreducible t)
    {f : M} (hf : f ≠ 0) :
    ∃ (n : ℤ) (u : Rˣ), f = algebraMap R M u * algebraMap R M t ^ n := by
  sorry
```
:::

## Talk about it

- Explain to a friend why a function on $y^2 = x^3 - x$ cannot have one simple pole and no other pole, although a function on the line can.
- Discuss with your group: the genus was defined here as a defect, as a count of the conditions on polar parts, and as a dimension of a space of differentials. Which of the three would you take to compute the genus of a given curve?
- Teach the main idea in your own words: why does a second space of functions, $L(K - D)$, appear in a formula for the dimension of $L(D)$?
- Project: take the curves $y^2 = x^5 + ax + b$ over $\mathbb{F}_p$ for some small primes and count their points as in @exr:cdiv-count-points, with the point $O$. How does the distance from $p + 1$ compare with the cubics?
