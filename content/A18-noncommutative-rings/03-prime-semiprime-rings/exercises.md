---
title: Exercises
---

::: exercise exr:prsr-reduced-prime {level=1}
A domain is a prime ring by @prop:prsr-first-examples. Prove a converse: a prime ring with no nonzero nilpotent element is a domain. Hint: if $ab = 0$, compute $(ba)^2$ and $(arb)^2$.
:::

::: exercise exr:prsr-matrices-z3 {level=1}
List the primes of $M_3(\mathbb{Z})$ that contain $M_3(12\mathbb{Z})$. Use them to find $\operatorname{Nil}_*(M_3(\mathbb{Z}/12))$.
:::

::: exercise exr:prsr-nilpotent-2x2 {level=1}
Let $k$ be a field. Show that $A \in M_2(k)$ is nilpotent exactly when $\operatorname{tr} A = \det A = 0$. Count the nilpotent matrices in $M_2(\mathbb{Z}/p)$ for a prime $p$, and compare with @ex:prsr-nilpotent-elements for $p = 2$.
:::

::: exercise exr:prsr-z12 {level=1}
Find the primes, the minimal primes and the prime radical of $\mathbb{Z}/12$. Find the least $m$ with $\operatorname{Nil}_*(\mathbb{Z}/12)^m = 0$.
:::

::: exercise exr:prsr-semiprime-meet {level=2}
Show that a semiprime ideal $I$ is the intersection of the primes that contain it.
:::

::: exercise exr:prsr-centre {level=2}
Show that the center of a prime ring is a commutative domain.
:::

::: exercise exr:prsr-minimal-left {level=2}
Let $R$ be a prime ring, and let $L$ and $L'$ be minimal left ideals of $R$. Show that $L \cong L'$ as left $R$-modules. Hint: find $r$ and $b$ such that $x \mapsto x r b$ is a nonzero map from $L$ to $L'$.
:::

::: exercise exr:prsr-nilpotent-ra {level=2}
Let $a \in R$. Show that the left ideal $Ra$ is nilpotent exactly when the right ideal $aR$ is nilpotent. Compare with @lem:prsr-utumi, part 1.
:::

::: exercise exr:prsr-commutative-minimal {level=2}
Prove part 1 of @thm:prsr-minimal-primes for a commutative Noetherian ring in a second way, with the primary decomposition of A4, @thm:noeth-lasker-noether.
:::

::: exercise exr:prsr-corner {level=2}
Let $R$ be a prime ring and $e \neq 0$ an element with $e^2 = e$. Show that $eRe$ is a prime ring with unit element $e$.
:::

::: exercise exr:prsr-product {level=2}
Let $R$ and $S$ be rings. Find the primes of $R \times S$, and show that $\operatorname{Nil}_*(R \times S) = \operatorname{Nil}_*(R) \times \operatorname{Nil}_*(S)$.
:::

::: exercise exr:prsr-nilpotent-sum {level=2}
Let $I$ and $K$ be ideals with $I^m = 0$ and $K^n = 0$. Show that $(I + K)^{m+n-1} = 0$.
:::

::: exercise exr:prsr-compute {level=2 compute=true}
Use `Triangular`, `Ideals` and `Primes` of `examples/A18/primes`, or your own program. List the ideals and the primes of the triangular ring over $\mathbb{Z}/n$ for $n = 2, 3, 5$ and $n = 4$. Explain the numbers of ideals, $5$ for $n$ prime and $14$ for $n = 4$, with the corner pieces of an ideal.
:::

::: exercise exr:prsr-subdirect {level=3}
Let $R$ be a semiprime ring with only finitely many minimal primes $P_1, \dots, P_n$. Show that $R$ is isomorphic to a subring of the product $R/P_1 \times \dots \times R/P_n$ of prime rings.
:::

::: exercise exr:prsr-reduced-minimal {level=3}
Let $R$ be a ring with no nonzero nilpotent element, and let $P$ be a minimal prime of $R$. Show that $R/P$ is a domain. Hint: show that the products of elements of $R \setminus P$ form a multiplicative set $T$ with $0 \notin T$, and apply @lem:prsr-avoid to $T$.
:::

::: exercise exr:prsr-lean {level=2 lean=true}
In Lean 4 with Mathlib, fill in the proof. It is the step from part 2 to part 1 of @prop:prsr-elements, for an ideal given as a `TwoSidedIdeal`. The product $IJ$ is replaced by the products $xy$ with $x \in I$ and $y \in J$.

```lean
example {R : Type*} [Ring R] (P : TwoSidedIdeal R)
    (hP : ∀ a b : R, (∀ r : R, a * r * b ∈ P) → a ∈ P ∨ b ∈ P)
    (I J : TwoSidedIdeal R) (hIJ : ∀ x ∈ I, ∀ y ∈ J, x * y ∈ P) :
    (∀ x ∈ I, x ∈ P) ∨ (∀ y ∈ J, y ∈ P) := by
  sorry
```
:::

## Talk about it

- Why does a prime of a noncommutative ring use products of ideals and not products of elements?
- The zero ring is semiprime but not prime. Which results of this chapter would fail if the zero ring were prime?
- Where does the proof of @lem:prsr-utumi use that $R$ is semiprime, and where does it use the chain condition?
- *Teach it.* Explain to a friend why the four matrix units of $M_2(k)$ form an m-system, although $E_{11} E_{22} = 0$.
- Project: extend `examples/A18/primes` to the group algebras of the groups of order at most $6$ over $\mathbb{Z}/3$, and compare the prime radical with the Jacobson radical.
