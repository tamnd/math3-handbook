---
title: Exercises
---

The conventions of Section 12.1 hold, and $K$ is any field.

::: exercise exr:chgr-monomial {level=1}
Find the cycles of the subschemes $x^2y^3 = 0$ and $x^2y^3 = x^3y^2 = 0$ of $\mathbb{A}^2$.
:::

::: exercise exr:chgr-quadratic-quotient {level=1}
Find the divisor of $(x^2 - y^2)/z^2$ on $\mathbb{P}^2$, also in characteristic $2$. What is the degree of the positive part?
:::

::: exercise exr:chgr-punctured {level=1}
Compute $A_k(\mathbb{A}^n \setminus \{0\})$ for all $k$ and all $n \geq 1$.
:::

::: exercise exr:chgr-plane-complement {level=2}
Let $C \subset \mathbb{P}^2$ be a subvariety of dimension $1$ and degree $d$. Show that $A_1(\mathbb{P}^2 \setminus C) \cong \mathbb{Z}/d$. What is the group for a union of curves of degrees $d_1, \dots, d_m$?
:::

::: exercise exr:chgr-genus-one {level=2}
Let $E$ be a smooth geometrically connected projective curve of genus $1$ and $P \neq Q$ rational points. Show that $[P] \not\sim [Q]$. Let $O$ be a rational point. Find a rational point $R$ with $[P] + [Q] \sim [R] + [O]$.
:::

::: exercise exr:chgr-not-proper {level=2}
Let $f : \mathbb{A}^1 \to \operatorname{Spec}K$. Define $f_\ast$ on $0$-cycles by degrees. Show that it does not respect rational equivalence. Show the same for the inclusion $\mathbb{A}^1 \to \mathbb{P}^1$.
:::

::: exercise exr:chgr-blow-up {level=2}
Let $b : X \to \mathbb{P}^2$ be the blow-up of a rational point $p$, $E$ the exceptional divisor, and $H$ the preimage of a line that does not contain $p$. Show that $A_2(X) = \mathbb{Z}$, $A_1(X) = \mathbb{Z}[E] \oplus \mathbb{Z}[H]$ and $A_0(X) = \mathbb{Z}$. Find the class of the strict transform of a line through $p$.
:::

::: exercise exr:chgr-nodal {level=2}
Let $\operatorname{char}K \neq 2$.

1. Show that $A_0(C) = \mathbb{Z}$ for the nodal cubic $C : y^2z = x^2z + x^3$.
2. Let $K = \mathbb{Q}$ and $C' : y^2z = 2x^2z + x^3$. Show that $A_0(C') \cong \mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: exercise exr:chgr-normal-order {level=3 compute=true}
Let $\operatorname{char}K \neq 2$, $m \geq 1$, and let $o$ be the origin on the curve $y^2 = x^{2m}(1 + x)$.

1. Let $m = 2$. Find the points over $o$ in the normalization and the orders of $x$, $y$, $y - x^2$ and $y + x^2$ at $o$.
2. Find a function of order $1$ at $o$ that is not regular there. Find a function of order $0$ such that neither it nor its inverse is regular on the normalization over $o$.
3. Compute the orders of $y$ and $y - x^m$ for $m \leq 5$ with the package `examples/G14/chow`, or by hand. Find the rule for all $m$ and prove it.
:::

::: exercise exr:chgr-affine-genus-one {level=3}
Let $E$ be a smooth connected projective curve of genus $1$ over $\mathbb{C}$, $O \in E$ and $U = E \setminus \{O\}$. Show that $U$ is affine and $A_0(U) \cong E(\mathbb{C}) \neq 0$.
:::

::: exercise exr:chgr-tame {level=4 source=stacksproject2026}
Let $A$ be a Noetherian local domain of dimension $2$ that is factorial, for example a regular one (@thm:rrsf-factorial), with the fraction field $L$. For a prime $\mathfrak{p}$ of height $1$ with the valuation $v$, and $a, b \in L^\times$, let $\partial_{\mathfrak{p}}(a, b)$ be the class of $(-1)^{v(a)v(b)}a^{v(b)}b^{-v(a)}$ in $\kappa(\mathfrak{p})^\times$.

1. Show that $\partial_{\mathfrak{p}}$ is multiplicative in $a$ and in $b$, and that $\partial_{\mathfrak{p}}(a, -a) = 1$.
2. Show that $\sum_{\mathfrak{p}}\operatorname{ord}_{A/\mathfrak{p}}(\partial_{\mathfrak{p}}(a, b)) = 0$. Reduce to units and prime elements.
3. Let $W$ be a variety of dimension $k + 1$ with factorial local rings $\mathcal{O}_{W,V}$, $D$ a Cartier divisor on $W$ and $r \in K(W)^\times$. Show without a blow-up that $c_1(\mathcal{O}_W(D)) \cap \operatorname{div}_W(r) = 0$. For $T \subset W$ of codimension $1$ and a local equation $f$ of $D$, look at $\partial_T(r, f)$ as a rational section of a power of $\mathcal{O}_W(D)|_T$.
:::

::: exercise exr:chgr-lean {level=2 lean=true}
Let $p$ be a prime element of a domain. Show in Lean that the exact exponents of $p$ in $a$ and in $b$ add up in $ab$. In a discrete valuation ring this is part 1 of @prop:chgr-order.

```lean
import Mathlib.Algebra.Prime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

theorem order_mul {R : Type*} [CommRing R] [IsDomain R] {p a b : R} (hp : Prime p) {m n : ℕ}
    (ha : p ^ m ∣ a ∧ ¬ p ^ (m + 1) ∣ a) (hb : p ^ n ∣ b ∧ ¬ p ^ (n + 1) ∣ b) :
    p ^ (m + n) ∣ a * b ∧ ¬ p ^ (m + n + 1) ∣ a * b := by
  sorry
```
:::

## Talk about it

1. The order of a function forgets how branches are glued. Where is this an advantage, and where a loss?
2. Why can points on an affine curve be equivalent to $0$?
3. Explain to a friend why "a conic meets itself in four points" makes sense.

Project: extend the Go package to $\mathbb{P}^1 \times \mathbb{P}^1 \times \mathbb{P}^1$. Which triples of divisors give the number $1$?
