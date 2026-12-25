---
title: Exercises
---

::: exercise exr:nfld-golden {level=1}
Show that $(1 + \sqrt 5)/2$ is an algebraic integer and that $(1 + \sqrt 3)/2$ is not. Give the minimal polynomial of each.
:::

::: exercise exr:nfld-inverse {level=1}
Find the inverse of $1 + \sqrt[3]{2}$ in the basis $1, \sqrt[3]{2}, \sqrt[3]{4}$ of $\mathbb{Q}(\sqrt[3]{2})$.
:::

::: exercise exr:nfld-signature-fourth {level=1}
Write down the four embeddings of $\mathbb{Q}(\sqrt[4]{2})$ and find its signature.
:::

::: exercise exr:nfld-norm-six {level=1}
List all integers of $\mathbb{Q}(\sqrt{-2})$ of norm at most $6$. Draw them in the plane.
:::

::: exercise exr:nfld-minpoly {level=2}
Prove @prop:nfld-minimal-polynomial with Gauss's lemma. Let $\alpha$ be a root of a monic $g \in \mathbb{Z}[x]$, and let $g = m_\alpha h$ in $\mathbb{Q}[x]$.

1. Show that there are positive integers $c$ and $e$ such that $cm_\alpha$ and $eh$ are primitive polynomials in $\mathbb{Z}[x]$.
2. Use A4, @thm:pring-gauss-lemma, to show that $ce = 1$.
:::

::: exercise exr:nfld-square-root {level=2}
Let $a$ be an integer of a number field $K$, and let $u$ be a root of $x^2 - a$ in an extension of $K$.

1. Show that $u$ is an algebraic integer.
2. Find the minimal polynomial of $u$ for $a = 1 + \sqrt 2$, and the signature of $\mathbb{Q}(u)$.
3. Let $u \in K$ with $u^2 \in \mathcal{O}_K$. Show that $u \in \mathcal{O}_K$. Is the same true for $2u$ in place of $u^2$?
:::

::: exercise exr:nfld-roots-sqrt2-i {level=2}
Find all roots of unity in $\mathbb{Q}(\sqrt 2, i)$.
:::

::: exercise exr:nfld-infinitely-many-primes {level=2}
Let $K$ be a number field.

1. Show that every nonzero prime ideal of $\mathcal{O}_K$ contains exactly one prime number.
2. Show that $\mathcal{O}_K$ has infinitely many nonzero prime ideals. Use A7, @thm:intx-lying-over.
3. Show that every nonzero prime ideal of $\mathcal{O}_K$ is maximal. Use @cor:nfld-ideal-rank.
:::

::: exercise exr:nfld-subring {level=2}
Let $S$ be a subring of a number field $K$ that is finitely generated as an abelian group.

1. Show that $S \subseteq \mathcal{O}_K$. So $\mathcal{O}_K$ is the largest subring of $K$ that is finitely generated as a group.
2. Show that $\mathbb{Z}[\tfrac12]$ is not finitely generated as a group, without part 1.
:::

::: exercise exr:nfld-denominator {level=2}
Let $\alpha$ be an element of degree $d$ of a number field, and let $cx^d + c_1x^{d-1} + \dots + c_d$ be the primitive polynomial in $\mathbb{Z}[x]$ with the root $\alpha$ and $c > 0$.

1. Show that $c\alpha$ is an algebraic integer.
2. Let $m$ be the least positive integer such that $m\alpha$ is an algebraic integer. Show that $m \mid c$ and $c \mid m^d$.
3. Find $c$ and $m$ for $\alpha = 1/\sqrt 8$.
:::

::: exercise exr:nfld-roots-of-unity {level=3}
Prove the finiteness in @prop:nfld-roots-of-unity without @thm:nfld-bounded.

1. Show that $\varphi(m) \geq \sqrt{m/2}$ for all $m \geq 1$. Treat prime powers first.
2. Let $K$ have degree $n$. Show that every root of unity in $K$ has an order at most $2n^2$, and that $w_K \leq 2n^2$.
3. Which values can $w_K$ have in degree $4$? Give a field for each value.
:::

::: exercise exr:nfld-two-cos {level=3}
Let $\alpha$ be an algebraic integer whose conjugates are all real and lie in $[-2, 2]$. Show that every conjugate of $\alpha$ is $2\cos(r\pi)$ with a rational number $r$. Hint: look at a root $\beta$ of $x^2 - \alpha x + 1$. Show the converse too.
:::

::: exercise exr:nfld-plastic {level=3}
Let $f(x) = x^3 - x - 1$.

1. Show that $f$ is irreducible over $\mathbb{Q}$ and has exactly one real root $\rho$, and that $\rho > 1$.
2. Show that the two other roots lie inside the unit circle.
3. Show that the distance from $\rho^k$ to the nearest rational integer tends to $0$ as $k \to \infty$.
:::

::: exercise exr:nfld-resultant-sum {level=3}
Let $\alpha$ and $\beta$ be algebraic integers with the minimal polynomials $f$ and $g$. Use the resultant of A5, @prop:splf-resultant-sum.

1. Show that $\alpha + \beta$ is a root of a monic polynomial in $\mathbb{Z}[y]$ of degree $\deg f \cdot \deg g$. This proves again that the sum of two integers is an integer.
2. Find this polynomial for $\sqrt 2 + \sqrt[3]{2}$.
3. Give such a polynomial for $\alpha\beta$, as a product over the roots, and prove that its coefficients are in $\mathbb{Z}$.
:::

::: exercise exr:nfld-smallest-house {level=4 source=schinzelzassenhaus1965}
Let $M_n$ be the smallest house greater than $1$ of an algebraic integer of degree $n$.

1. Show that $M_n$ exists and that $M_n \leq 2^{1/n}$.
2. Show that $M_1 = 2$ and $M_2 = \sqrt 2$.
3. Schinzel and Zassenhaus conjectured that $M_n \geq 1 + c/n$ with a constant $c > 0$. Dimitrov proved $M_n \geq 2^{1/(4n)}$ for $n > 1$ [@dimitrov2019]. Deduce that $n(M_n - 1)$ lies between two positive constants for $n > 1$.
4. Compute $M_3$, and compare it with $2^{1/3}$.
:::

::: exercise exr:nfld-four-squares {level=4 source=siegel1921}
An element $\alpha$ of a number field $K$ is totally positive if $\sigma(\alpha) > 0$ for every real embedding $\sigma$. Siegel proved that every totally positive element of $K$ is a sum of four squares of elements of $K$.

1. Show that a nonzero sum of squares in $K$ is totally positive.
2. Show that $2 + \sqrt 2$ is totally positive, that it is not a sum of squares in $\mathbb{Z}[\sqrt 2]$, and that it is a sum of two squares in $\mathbb{Q}(\sqrt 2)$.
3. Prove Siegel's theorem for $K = \mathbb{Q}$ with T1, @thm:sqs-four-squares.
4. Read the theorem for $K = \mathbb{Q}(i)$. Show there that every element is a sum of two squares.
:::

::: exercise exr:nfld-compute {level=2 compute=true}
Write a program for @alg:nfld-bounded. Find all algebraic integers of degree at most $3$ with house at most $3/2$. How many are there in each degree, and which house greater than $1$ is the smallest?
:::

::: exercise exr:nfld-lean {level=2 lean=true}
The ring of integers of `K` is `NumberField.RingOfIntegers K`, written `𝓞 K`. Prove that an integer of $\mathbb{Q}$ is an element of $\mathbb{Z}$. The library knows that $\mathbb{Z}$ is integrally closed, as `IsIntegrallyClosed.isIntegral_iff`.

```lean
import Mathlib.NumberTheory.NumberField.Basic

open NumberField in
example (x : 𝓞 ℚ) : ∃ n : ℤ, (x : ℚ) = n := by
  sorry
```
:::
