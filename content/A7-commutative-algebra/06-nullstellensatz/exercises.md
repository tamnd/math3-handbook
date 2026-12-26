---
title: Exercises
---

::: exercise exr:nlst-real-curve {level=1}
Show that $(x^2 + y^2 + 1)$ is a proper ideal of $\mathbb{R}[x, y]$ with no real zero. Show that it is even a prime ideal, by looking at $x^2 + y^2 + 1$ as a polynomial in $y$ over $\mathbb{R}[x]$.
:::

::: exercise exr:nlst-real-line {level=1}
Find all maximal ideals of $\mathbb{R}[x]$ that are not of the form $(x - a)$ with $a \in \mathbb{R}$. Which pair of complex numbers belongs to each of them?
:::

::: exercise exr:nlst-parabola {level=1}
Let $k$ be an infinite field and $X \subseteq k^2$ the parabola $y = x^2$. Show that $I(X) = (y - x^2)$ and that $k[X] \cong k[x]$. Which step fails for $k = \mathbb{F}_2$?
:::

::: exercise exr:nlst-residue-fields {level=2}
Prove @prop:nlst-residue-fields in steps.

1. Let $B$ be affine over $k$ and $\mathfrak{n}$ maximal. Show that $B/\mathfrak{n}$ is an affine algebra, and deduce that it is a finite extension of $k$.
2. Let $\varphi : A \to B$ be a homomorphism of $k$-algebras. Show that $A/\varphi^{-1}(\mathfrak{n})$ is a domain that is a finite-dimensional vector space over $k$. Show directly that such a domain is a field, by multiplication with a nonzero element.
3. Find $\varphi^{-1}(\mathfrak{n})$ for the inclusion $\mathbb{R}[x] \to \mathbb{R}[x, y]$ and $\mathfrak{n} = (x^2 + 1, y)$, and compare the residue fields.
:::

::: exercise exr:nlst-varieties {level=2}
Prove @prop:nlst-varieties in steps, for an algebraically closed field $k$.

1. Show that $V(J) = V(\operatorname{rad}(J))$ for every ideal $J$, and that $I(X)$ is a radical ideal for every $X \subseteq k^n$.
2. Prove that $V$ and $I$ are inverse to each other on radical ideals and varieties.
3. For varieties $X$ and $Y$ show that $I(X \cup Y) = I(X) \cap I(Y)$ and $I(X \cap Y) = \operatorname{rad}(I(X) + I(Y))$. Show by the parabola $y = x^2$ and the line $y = 0$ that the radical is needed.
4. Show that the maps reverse inclusions, that $X$ is irreducible exactly when $I(X)$ is prime, and that points correspond to maximal ideals.
:::

::: exercise exr:nlst-radical {level=2}
Let $k$ be a field and $J = (x^2, y)$ in $k[x, y]$. Show that $\operatorname{rad}(J) = (x, y)$, and that $V(J)$ is the origin. Show that $k[x, y]/J$ has dimension $2$ over $k$, although $V(J)$ is one point.
:::

::: exercise exr:nlst-hyperbola {level=2}
Let $k$ be a field and $A = k[x, y]/(xy - 1)$.

1. Put $u = x + y$. Show that $A$ is a finite algebra over $k[u]$, and that $u$ is transcendental over $k$.
2. Show that $A$ is not finite over $k[x]$.
3. Let $k = \mathbb{R}$. For which real $u$ does no real point of the hyperbola lie over $u$? Why does this not contradict @prop:nlst-projection?
:::

::: exercise exr:nlst-rationals {level=2}
Show that $\mathbb{Q}$ is not generated as a ring by finitely many elements. Give one proof by the denominators of the generators, and one by @prop:nlst-z-residue.
:::

::: exercise exr:nlst-plane-line {level=2}
Let $A = k[x, y, z]/(xy, xz)$, the ring of the plane $x = 0$ and the line $y = z = 0$.

1. Show that every maximal chain of primes of $A$ starts with the class of $(x)$ or of $(y, z)$.
2. Show that the chains that start with $(x)$ have length $2$, and those that start with $(y, z)$ have length $1$.
3. Find the height of the maximal ideals $(x, y - 1, z)$, $(x - 1, y, z)$ and $(x, y, z)$ of $A$.
:::

::: exercise exr:nlst-zariski {level=3}
This is a second proof of @thm:nlst-zariski, by induction on the number $n$ of generators of $K = k[a_1, \dots, a_n]$.

1. Prove the case $n = 1$.
2. Let $n \geq 2$. Show that $K$ is a finite extension of $k(a_1)$. So the theorem follows if $a_1$ is algebraic over $k$.
3. Suppose that $a_1$ is transcendental over $k$. Show that there is a nonzero $f \in k[a_1]$ such that for every $z \in K$ some $f^N z$ is integral over $k[a_1]$.
4. Apply part 3 to $z = 1/g$ with an irreducible $g \in k[a_1]$ that does not divide $f$. Use that $k[a_1]$ is integrally closed to find a contradiction.
:::

::: exercise exr:nlst-strong {level=3}
Prove @thm:nlst-strong from @thm:nlst-weak without looking at the text.

1. Let $J = (f_1, \dots, f_m)$, and let $f \neq 0$ vanish on $V(J)$. Show that $f_1, \dots, f_m, 1 - tf$ have no common zero in $k^{n+1}$.
2. Derive $f^N \in J$ from a certificate, and explain why the substitution $t = 1/f$ is allowed.
3. Carry this out for $J = (x^2 + y^2, xy)$ and $f = x + y$ in $\mathbb{C}[x, y]$.
:::

::: exercise exr:nlst-normalization {level=3}
Prove @thm:nlst-noether-normalization over an infinite field, and use it.

1. Let $g \in k[x_1, \dots, x_n]$ be nonzero with $k$ infinite. Show by induction on $n$ that $g(c) \neq 0$ for some $c \in k^n$. Give a nonzero polynomial over $\mathbb{F}_q$ that vanishes at every point of $\mathbb{F}_q$.
2. Write out the induction step of the theorem for $A = k[a_1, a_2]$ with one relation $f(a_1, a_2) = 0$.
3. Find a normalization of $A = \mathbb{Q}[x, y, z]/(xyz - 1)$, and a basis of $A$ as a module over the polynomial ring.
:::

::: exercise exr:nlst-z-residue {level=3}
Prove @prop:nlst-z-residue from Zariski's lemma, without Jacobson rings. Let $L = \mathbb{Z}[a_1, \dots, a_n]$ be a field.

1. Suppose that $L$ has characteristic $p > 0$. Show that $L$ is finite.
2. Suppose that $L$ has characteristic $0$. Show that $L$ is a finite extension of $\mathbb{Q}$, and that there is an integer $c \neq 0$ such that $L$ is integral over $\mathbb{Z}[1/c]$.
3. Deduce a contradiction from @prop:intx-field.
:::

::: exercise exr:nlst-degree-three {level=3}
Let $d \geq 2$, and let $f_1 = x^d$, $f_2 = x z^{d-1} - y^d$, $f_3 = 1 - y z^{d-1}$ in $k[x, y, z]$.

1. Show that $f_1, f_2, f_3$ have no common zero, over any field.
2. Find a curve $(t^a, t^b, 1/t)$ on which $f_2$ and $f_3$ vanish.
3. Show that $\deg g_1 \geq d^3 - d$ for every certificate $1 = g_1 f_1 + g_2 f_2 + g_3 f_3$. Compare $\deg(g_1 f_1)$ with @eq:nlst-kollar.
:::

::: exercise exr:nlst-hilbert {level=4 source=hilbert1893}
Hilbert proved his theorem by eliminating one variable after another, with resultants. This exercise proves part 2 of @thm:nlst-weak in that way. It uses neither Zariski's lemma nor integral extensions. Let $k$ be algebraically closed, $P = k[x_1, \dots, x_n]$ and $P' = k[x_1, \dots, x_{n-1}]$. Let $J \neq (0)$ be a proper ideal of $P$, and assume the statement for $P'$.

1. Show that we may assume that $J$ contains a polynomial $g$ that is monic in $x_n$, of degree $e \geq 1$ in $x_n$. Show that $J' = J \cap P'$ has a zero $a' \in k^{n-1}$.
2. Let $f \in J$, written as $f = f_0 + f_1 x_n + \dots + f_s x_n^s$ with $f_i \in P'$ and $s \geq 1$, where $f_s = 0$ is allowed. Let $R \in P'$ be the determinant of the Sylvester matrix of $f$ and $g$ as polynomials in $x_n$ of degrees $s$ and $e$ (A5, @sec:splf-symmetric). Show that $R \in J'$, by adding multiples of the other columns to the last one.
3. Suppose that $f(a', x_n) = 1$ as a polynomial in $x_n$. Show that $R(a') = \pm 1$, a contradiction.
4. Deduce that the polynomials $f(a', x_n)$ with $f \in J$ form a proper ideal of $k[x_n]$, and that $J$ has a zero.
:::

::: exercise exr:nlst-uncountable {level=4 source=goelpatilverma2018}
There is a short proof of the Nullstellensatz over an uncountable field such as $\mathbb{C}$, by counting dimensions. Let $k$ be an uncountable algebraically closed field, and let $K = k[x_1, \dots, x_n]/\mathfrak{m}$ for a maximal ideal $\mathfrak{m}$.

1. Show that $K$ is a vector space over $k$ that is spanned by a countable set.
2. Suppose that $t \in K$ does not lie in $k$. Show that the elements $1/(t - c)$ for $c \in k$ are linearly independent over $k$.
3. Deduce that $K = k$, and prove part 1 of @thm:nlst-weak.
4. Where does the argument fail for the algebraic closure of $\mathbb{Q}$?
:::

::: exercise exr:nlst-compute {level=2 compute=true}
Let $f = x^2 + y^2 - 1$ and $g = x - 1$ in $\mathbb{Q}[x, y]$. Use @alg:nlst-certificate to show that $y^2$ lies in $(f, g)$, and print the coefficients. Search for $y = uf + vg$ with $N = 0, 1, \dots, 4$. Then prove that $y \notin (f, g)$, so that no certificate exists for any $N$, and find $V(f, g)$ and $\operatorname{rad}(f, g)$.
:::

::: exercise exr:nlst-lean {level=2 lean=true}
In Mathlib the zero set of an ideal of polynomials is `MvPolynomial.zeroLocus`. Prove the strong Nullstellensatz in the form with a power of $f$, from `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`.

```lean
import Mathlib

open MvPolynomial

example {k : Type*} [Field k] [IsAlgClosed k] {n : ℕ}
    (J : Ideal (MvPolynomial (Fin n) k)) (f : MvPolynomial (Fin n) k)
    (hf : ∀ a ∈ zeroLocus k J, aeval a f = 0) : ∃ m : ℕ, f ^ m ∈ J := by
  sorry
```
:::

::: lean exr:nlst-lean
:::
