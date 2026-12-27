---
title: Exercises
---

::: exercise exr:nart-zn-length {level=1}
Show that $\mathbb{Z}/n$ is Artinian for $n \ge 1$, and that its length as a module over itself is the number of prime factors of $n$, counted with repetition. Find $\ell(\mathbb{Z}/360)$.
:::

::: exercise exr:nart-cubic {level=1}
Show that $\mathbb{Q}[x]/(x^3 - x) \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}$, and find the idempotent of each factor as a polynomial of degree at most $2$.
:::

::: exercise exr:nart-chain {level=1}
Show that the ideals of $k[x]/(x^n)$ are the $(x^i)$ for $0 \le i \le n$, and that they form a chain. Deduce that its length is $n$.
:::

::: exercise exr:nart-radical-power {level=2}
Prove @prop:nart-radical-power. If $a_1, \dots, a_m$ generate $\operatorname{rad}(I)$ and $a_i^{n_i} \in I$, show that $N = n_1 + \dots + n_m - m + 1$ works.
:::

::: exercise exr:nart-primes-maximal {level=2}
Give a direct proof of @prop:nart-primes-maximal. For $x \neq 0$ in the Artinian domain $A/\mathfrak{p}$, use the chain $(x) \supseteq (x^2) \supseteq \cdots$ to find $y$ with $x^n = x^{n + 1} y$, and show that $xy = 1$.
:::

::: exercise exr:nart-finite-algebra {level=2}
Prove the formula @eq:nart-finite-algebra. Show first that a simple module over a local ring $(B, \mathfrak{n})$ is isomorphic to $B/\mathfrak{n}$.
:::

::: exercise exr:nart-idempotents {level=2}
Show that an Artinian ring with $r$ maximal ideals has exactly $2^r$ idempotents. Recover the count of A4, @prop:rcrt-idempotents-zn, for $\mathbb{Z}/n$. Match the idempotents of $\mathbb{Z}/n$ with the sets of primes that divide $n$.
:::

::: exercise exr:nart-embedded {level=2}
Let $A = k[x, y]/(x^2, xy)$. Show that $A$ is Noetherian of dimension $1$, and find a falling chain of ideals that does not stop.
:::

::: exercise exr:nart-square-zero {level=2}
Let $A = k[x, y]/(x, y)^2$. Show that the ideals of $A$ are $A$ and the $k$-subspaces of $\mathfrak{m} = (x, y)$. List the ideals for $k = \mathbb{F}_2$, and find a composition series of $A$.
:::

::: exercise exr:nart-product-primes {level=2}
Let $A$ be Noetherian. Prove by Noetherian induction that every proper ideal $I$ contains a product $\mathfrak{p}_1 \cdots \mathfrak{p}_n$ of primes that contain $I$. Deduce, without the topology of Chapter 1, that $I$ has finitely many minimal primes.
:::

::: exercise exr:nart-cohen {level=3}
Complete the proof of @thm:nart-cohen. Show that a union of a chain of ideals that are not finitely generated is not finitely generated, and prove @eq:nart-cohen.
:::

::: exercise exr:nart-structure-unique {level=3}
Prove the uniqueness in @thm:nart-structure. If $A \cong B_1 \times \dots \times B_s$ with local rings $B_j$, find the maximal ideals of $A$, and show that localizing at the $j$-th one gives $B_j$.
:::

::: exercise exr:nart-powers {level=3}
Let $A$ be Noetherian and $\mathfrak{m}$ a maximal ideal. Show that $A/\mathfrak{m}^n$ is an Artinian local ring for every $n \ge 1$. For $A = k[x_1, \dots, x_d]$ and $\mathfrak{m} = (x_1, \dots, x_d)$, show that $\ell(A/\mathfrak{m}^n) = \binom{n + d - 1}{d}$.
:::

::: exercise exr:nart-finite-residue {level=3}
Show that an Artinian ring whose residue fields are all finite is a finite ring.
:::

::: exercise exr:nart-akizuki {level=4 source=akizuki1935}
Akizuki proved that a commutative ring with $1$ whose falling chains of ideals stop is Noetherian.

1. Let $A$ be an Artinian ring and $K$ a minimal nonzero ideal. Show that $K = (a)$ for every $a \neq 0$ in $K$, and that $K \cong A/\mathfrak{m}$ for a maximal ideal $\mathfrak{m}$.
2. Let $A$ be an Artinian ring with $1$ and $J$ its Jacobson radical. Take $N$ with $J^N = J^{N + 1}$ and put $I = J^N$. If $I \neq 0$, choose an ideal $K$ minimal with $IK \neq 0$. Show that $K = (a)$ is principal, that $Ia = (a)$, and reach a contradiction with $a = ya$, $y \in J$.
3. A6, @exr:jrad-hopkins1939, shows that a ring without $1$ can be Artinian and not Noetherian. Where does part 2 use the $1$?
:::

::: exercise exr:nart-hopkins {level=4 source=hopkins1939}
Hopkins and Levitzki proved that a left Artinian ring, not necessarily commutative, is left Noetherian [@levitzki1940].

1. Let $k$ be a field and $T$ the ring of upper triangular $2 \times 2$ matrices over $k$. Find a composition series of $T$ as a left module over itself, and its length.
2. Show that the strictly upper triangular matrices form the Jacobson radical of $T$, and that its square is $0$.
3. Let $R$ be left Artinian with Jacobson radical $J$, such that $J^n = 0$ and $R/J$ is semisimple. Explain how the proof of @lem:nart-chain-length shows that $R$ has finite length.
:::

::: exercise exr:nart-compute {level=2 compute=true}
Use @alg:nart-split-zn and @alg:nart-split-poly. Split $\mathbb{Z}/360$ into local factors with their idempotents. Then check that the idempotents of $\mathbb{Q}[x]/(x^4 - 1)$ are $e_1 = \tfrac14 (x + 1)(x^2 + 1)$, $e_{-1} = -\tfrac14 (x - 1)(x^2 + 1)$ and $e_i = \tfrac12 (1 - x^2)$, with their sums. Reduce them modulo $5$ and compare with the output for $p = 5$. What happens modulo $2$?
:::

::: exercise exr:nart-lean {level=2 lean=true}
In Mathlib a ring of dimension $0$ is one with `Ring.KrullDimLE 0 R`. State @thm:nart-akizuki and prove it from the library.

```lean
import Mathlib

example (R : Type*) [CommRing R] :
    IsArtinianRing R ↔ IsNoetherianRing R ∧ Ring.KrullDimLE 0 R := by
  sorry
```
:::

::: lean exr:nart-lean
:::
