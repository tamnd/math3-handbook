---
title: Exercises
---

::: exercise exr:skpl-square-swap {level=1}
In the quantum plane $k_q[x, y]$, write $y^2 x^2$ and $(y x)^3$ as multiples of $x^2 y^2$ and $x^3 y^3$.
:::

::: exercise exr:skpl-delta-one {level=1}
Let $\delta$ be a $\sigma$-derivation of a ring $R$. Show that $\delta(1) = 0$. If $r \in R$ is a unit, show that $\delta(r^{-1}) = -\sigma(r)^{-1} \delta(r) \, r^{-1}$.
:::

::: exercise exr:skpl-shift-domain {level=1}
In the shift algebra $k[y][x; \sigma]$ with $\sigma(y) = y + 1$, show that $x^n f(y) = f(y + n) x^n$, and show that the ring is a domain. Find all $n \geq 1$ for which $x^n$ is central when $k$ has characteristic $p > 0$.
:::

::: exercise exr:skpl-minus-one-square {level=1}
Let $q = -1$ in a field of characteristic $\neq 2$. Expand $(x + y)^2$ and $(x + y)^4$ in $k_q[x, y]$, once with @prop:skpl-binomial and once with the rule $y x = -x y$.
:::

::: exercise exr:skpl-inner-change {level=2}
Let $R$ be a ring, $\sigma$ an endomorphism and $a \in R$.

1. Show that $\delta(r) = a r - \sigma(r) a$ is a $\sigma$-derivation.
2. In $S = R[x; \sigma, \delta]$, let $x' = x - a$. Show that $x' r = \sigma(r) x'$ for $r \in R$, and that $1, x', x'^2, \dots$ is a basis of $S$ over $R$. Conclude that $S$ is a skew polynomial ring $R[x'; \sigma]$.
:::

::: exercise exr:skpl-conj-centre {level=2}
Let $S = \mathbb{C}[x; \sigma]$ with complex conjugation $\sigma$.

1. Show that the center of $S$ is $\mathbb{R}[x^2]$.
2. Show that $S / S (x^2 + 1)$ is isomorphic to the quaternions $\mathbb{H}$. Use @ex:divr-hamilton.
3. Conclude that $x^2 + 1$ is not a product of two elements of degree $1$.
:::

::: exercise exr:skpl-torus-units {level=2}
Let $T$ be the quantum torus for some $q \neq 0$. Order the pairs $(a, b) \in \mathbb{Z}^2$ lexicographically. Show that the largest term of a product $f g$ is the product of the largest terms of $f$ and $g$, and the same for the smallest terms. Conclude that $T$ is a domain and that its units are the $c x^a y^b$ with $c \neq 0$.
:::

::: exercise exr:skpl-automorphisms {level=2}
Let $q \neq 0$ and $\alpha, \beta \in k^\times$.

1. Show that there is an automorphism of $k_q[x, y]$ with $x \mapsto \alpha x$ and $y \mapsto \beta y$.
2. Show that there is an automorphism with $x \mapsto y$ and $y \mapsto x$ exactly when $q^2 = 1$.
:::

::: exercise exr:skpl-minus-one-free {level=2}
Let $q = -1$, and let $C = k[x^2, y^2] \subseteq k_q[x, y]$.

1. Show that $C$ is central, and that $k_q[x, y]$ is a free $C$-module with basis $1, x, y, x y$.
2. In characteristic $\neq 2$, show that $C$ is the center.
3. What changes in characteristic $2$?
:::

::: exercise exr:skpl-right-chain {level=2}
Let $S$ be a domain with nonzero elements $a, b$ such that $a S \cap b S = 0$.

1. Show that the sum $\sum_{n \geq 0} b^n a S$ is direct.
2. Conclude that $S$ is not right Noetherian.
3. Apply this to $K[t; \sigma]$ with $K = k(s)$ and $\sigma(s) = s^2$, using @prop:oreq-one-sided.
:::

::: exercise exr:skpl-primes-xy {level=2}
Let $q \neq 0$ and $S = k_q[x, y]$. We use prime ideals in the sense of @def:prsr-prime.

1. Show that $S x$ and $S y$ are two-sided ideals with $S / S x \cong k[y]$ and $S / S y \cong k[x]$.
2. Show that the prime ideals of $S$ that contain $x$ are $S x$ and the ideals $S x + S g(y)$ with $g \in k[y]$ monic and irreducible.
3. Give the prime ideals that contain $y$, and find the primes that contain both.
:::

::: exercise exr:skpl-binomial-compute {level=2 compute=true}
Write a program that multiplies in the free algebra $k\langle x, y \rangle$ modulo $y x - q x y$, by moving every $y$ to the right of every $x$. Check @prop:skpl-binomial for $n \leq 8$ and several values of $q$, among them $q = 1$, $q = -1$ and a root of unity of order $3$. You can also use the package `examples/A18/skew`.
:::

::: exercise exr:skpl-matrix-units {level=2}
Let $q = 0$, so that $S = A_1^0(k)$ has $y x = 1$. Let $z = 1 - x y$ and $e_{ij} = x^i z y^j$ for $i, j \geq 0$.

1. Show that $z x = 0$, $y z = 0$ and $z^2 = z$.
2. Show that $e_{ij} e_{lm} = e_{im}$ if $j = l$, and $e_{ij} e_{lm} = 0$ if $j \neq l$.
3. Show that the $e_{ij}$ are linearly independent. Conclude that for every $n \geq 1$ the span of the $e_{ij}$ with $i, j < n$ is, under the operations of $S$, a ring isomorphic to $M_n(k)$. Show that its identity is $1 - x^n y^n$.
:::

::: exercise exr:skpl-primes-generic {level=3}
Let $q \neq 0$ be not a root of unity. Show that every nonzero ideal of $k_q[x, y]$ contains a monomial $x^i y^j$, and that every nonzero prime ideal contains $x$ or $y$. With @exr:skpl-primes-xy, list all prime ideals.
:::

::: exercise exr:skpl-char-p {level=3}
Let $k$ be a field of characteristic $p > 0$, let $R = k[y] / (y^p)$, and let $\delta$ be induced by $d/dy$.

1. Show that $d/dy$ maps the ideal $(y^p)$ of $k[y]$ into itself, so that $\delta$ is a well defined derivation of $R$.
2. Show that $R$ is $\delta$-simple and that $\delta$ is not inner.
3. Show that $x^p$ is central in $R[x; \delta]$, and conclude that $R[x; \delta]$ is not simple.
4. Why does the ring $k[y]$ with $\delta = d/dy$ not give such an example?
:::

::: exercise exr:skpl-lean {level=2 lean=true}
In Lean 4 with Mathlib, `SkewPolynomial R` is the ring $R[x; \varphi]$ for the endomorphism `φ` given by an action of `Multiplicative ℕ` on `R`. Prove the rule $x a = \varphi(a) x$ with the lemmas `C_mul_X_eq_monomial`, `monomial_zero_left` and `X_mul_monomial`.

```lean
import Mathlib.Algebra.SkewPolynomial.Basic
open SkewPolynomial

example {R : Type*} [Semiring R] [MulSemiringAction (Multiplicative ℕ) R] (a : R) :
    (X : SkewPolynomial R) * C a = C (φ a) * X := by
  sorry
```
:::

## Talk about it

- The coefficients stand on the left in this chapter. Which statements of @sec:skpl-division and @sec:skpl-hilbert change if they stand on the right, and why does an automorphism $\sigma$ make the choice harmless?
- *Teach it.* Explain to a friend why $(x + y)^3 = x^3 + y^3$ when $y x = q x y$ and $q^3 = 1 \neq q$, with the words of @eq:skpl-gauss-words.
