---
title: Exercises
---

::: exercise exr:pdec-integers {level=1}
Find a minimal primary decomposition of $(12)$ in $\mathbb{Z}$ and of $(x^3 - x^2)$ in $k[x]$. In each case list the radicals, and say which ones are embedded.
:::

::: exercise exr:pdec-ass-z12 {level=1}
Find the annihilator of each of the twelve classes of $\mathbb{Z}/12$, and check that $\operatorname{Ass} \mathbb{Z}/12 = \{(2), (3)\}$. Then show that $\operatorname{Ass} \mathbb{Z}/n$ is the set of the $(p)$ with $p$ a prime factor of $n$, for every $n \ge 2$.
:::

::: exercise exr:pdec-not-power {level=1}
Show that $(x^2, y)$ is primary in $k[x, y]$, and that it is not a power of a prime ideal.
:::

::: exercise exr:pdec-maximal-radical {level=2}
Prove @prop:pdec-maximal-radical in detail.

1. Show that a ring with exactly one prime ideal has every element a unit or nilpotent.
2. Deduce the proposition, and show that $(p^n, x)$ is $(p, x)$-primary in $\mathbb{Z}[x]$ for a prime $p$ and $n \ge 1$.
3. Show that $(x^2)$ is primary in $k[x, y]$, with a radical that is not maximal. So the converse of the proposition fails.
:::

::: exercise exr:pdec-power-not-primary {level=2}
Fill in the steps of the proof of @prop:pdec-power-not-primary, with $A = k[x, y, z]/(xy - z^2)$.

1. Show that the classes of the monomials $x^a y^b$ and $x^a y^b z$ form a basis of $A$ over $k$. Deduce that $A$ is graded, and that $x \notin \mathfrak{p}^2$.
2. Show that $A/\mathfrak{p} \cong k[y]$ and $A/(x) \cong k[y, z]/(z^2)$.
3. Show that every zero divisor of $k[y, z]/(z^2)$ lies in $(z)$, and that $(x)$ is $\mathfrak{p}$-primary.
:::

::: exercise exr:pdec-staircase {level=2}
Let $I = (x^2, xy, y^3)$ in $A = k[x, y]$.

1. Show that $I = (x^2, y) \cap (x, y^3)$, and that $(x^2, y)$ and $(x, y^3)$ are irreducible ideals.
2. Show that $I = (x^2, y) \cap (x + y^2, y^3)$, and that $(x + y^2, y^3)$ is irreducible.
3. What is unique in the decompositions of $I$, primary and irreducible?
:::

::: exercise exr:pdec-ass-axes {level=2}
Find $\operatorname{Ass}$ of $k[x, y]/(xy)$ and of $k[x, y]/(x^2, xy)$ as modules over $k[x, y]$. For each prime, give a class with that annihilator. Describe the zero divisors of each ring.
:::

::: exercise exr:pdec-symbolic-square {level=2}
Let $A = k[x, y, z]/(xy - z^2)$ and $\mathfrak{p} = (x, z)$. Show that $x \in \mathfrak{p}^{(2)}$ and $x \notin \mathfrak{p}^2$. Deduce that $\mathfrak{p}^{(2)} = (x)$. Show also that $z \notin \mathfrak{p}^{(2)}$.
:::

::: exercise exr:pdec-variables {level=2}
Let $A = k[x_1, \dots, x_n]$ and $\mathfrak{p} = (x_1, \dots, x_r)$ with $1 \le r \le n$. Show that $\mathfrak{p}^m$ is $\mathfrak{p}$-primary for every $m \ge 1$, and deduce that $\mathfrak{p}^{(m)} = \mathfrak{p}^m$. Follow the proof of part 1 of @lem:pdec-monomial-pieces.
:::

::: exercise exr:pdec-first-uniqueness {level=3}
Write out the proof of @thm:pdec-first-uniqueness.

1. Show that $(I : x) = \bigcap_i (\mathfrak{q}_i : x)$, and that the radical of a finite intersection of ideals is the intersection of the radicals.
2. Show that a prime that contains a finite intersection of ideals contains one of them.
3. Show that $(x) = (x) \cap (x, y)$ in $k[x, y]$, and that $(x, y)$ is not the radical of any $((x) : a)$. Which condition of @def:pdec-minimal-decomposition fails?
:::

::: exercise exr:pdec-zero-divisors {level=3}
1. Prove @thm:pdec-zero-divisors, and show that $\operatorname{Ass} M$ is not empty for $M \neq 0$ when $A$ is Noetherian.
2. Let $A = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$. Show that $A$ has exactly one prime, $\mathfrak{m} = (x_1, x_2, \dots)$, and that no element of $A$ has the annihilator $\mathfrak{m}$.
3. Deduce that $\operatorname{Ass}_A A$ is empty, and that both conclusions of part 1 fail for $M = A$.
:::

::: exercise exr:pdec-second-uniqueness {level=3}
Let $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ be a minimal primary decomposition with radicals $\mathfrak{p}_i$. Call a set $\Sigma$ of these radicals isolated if $\mathfrak{p}_j \subseteq \mathfrak{p}_i$ and $\mathfrak{p}_i \in \Sigma$ imply $\mathfrak{p}_j \in \Sigma$.

1. Prime avoidance: show that an ideal inside a finite union of primes lies in one of them.
2. Let $S = A \setminus \bigcup_{\mathfrak{p}_i \in \Sigma} \mathfrak{p}_i$. Show that $S$ is multiplicative, and that $\mathfrak{p}_j \cap S = \emptyset$ exactly when $\mathfrak{p}_j \in \Sigma$.
3. Show that $\bigcap_{\mathfrak{p}_i \in \Sigma} \mathfrak{q}_i = \{a \in A : sa \in I \text{ for some } s \in S\}$. Deduce @thm:pdec-second-uniqueness, and find the isolated sets for $(x^2, xy)$.
:::

::: exercise exr:pdec-monomial {level=3}
1. Prove @prop:pdec-monomial, and show by an example that it fails when $u$ and $v$ share a variable.
2. Decompose $(xy, xz, yz)$ in $k[x, y, z]$ by hand, and check @eq:pdec-three-lines by intersecting the three primes.
3. Show that the decomposition is minimal, and that every prime of it is isolated.
:::

::: exercise exr:pdec-monomial-witness {level=3}
Let $I$ be a monomial ideal of $A = k[x_1, \dots, x_n]$ and $L$ the least common multiple of its minimal generators.

1. Show that every associated prime of $A/I$ has the form $(I : m)$ for a monomial $m$. Use @eq:pdec-split, @lem:pdec-monomial-pieces and the proof of @prop:pdec-ass-decomposition.
2. Show that $m$ can be chosen to divide $L$. Compare $(I : m)$ with $(I : m')$, where $m'$ caps each exponent of $m$ at the one of $L$.
3. Deduce that $\operatorname{Ass}(A/I)$ is the set of the primes among the $(I : m)$ for the finitely many monomials $m$ that divide $L$.
:::

::: exercise exr:pdec-lasker {level=4 source=lasker1905}
Lasker proved that every ideal of a polynomial ring with complex or integer coefficients is a finite intersection of primary ideals. The same holds over every field.

1. Derive this from the Hilbert basis theorem of A4, Chapter 11, and A4, @thm:noeth-lasker-noether.
2. An older definition calls an ideal $\mathfrak{q} \neq A$ primary if $JK \subseteq \mathfrak{q}$ and $J \not\subseteq \mathfrak{q}$ imply $K \subseteq \operatorname{rad}(\mathfrak{q})$, for all ideals $J$ and $K$. Show that it agrees with A4, @def:noeth-primary.
3. In $\mathbb{Z}[x]$, show that $(4, 2x) = (2) \cap (4, x)$ is a minimal primary decomposition, and find its embedded prime.
:::

::: exercise exr:pdec-macaulay {level=4 source=macaulay1916}
Macaulay called an ideal unmixed when its primary components all have the same dimension. In particular an unmixed ideal has no embedded primes.

1. Show that $(x^2, xy)$ in $k[x, y]$ has an embedded prime, so it is not unmixed.
2. Let $f \in k[x_1, \dots, x_n]$ be neither $0$ nor a unit, with the factorization $f = c f_1^{e_1} \cdots f_r^{e_r}$ into distinct irreducible factors. Show that $(f) = (f_1^{e_1}) \cap \dots \cap (f_r^{e_r})$ is a minimal primary decomposition without embedded primes.
3. Show that $(xy, xz) = (x) \cap (y, z)$ in $k[x, y, z]$. It has no embedded primes. Why is it not unmixed in the sense of Macaulay?
:::

::: exercise exr:pdec-compute {level=2 compute=true}
Run @alg:pdec-monomial and @alg:pdec-associated on $I = (x^3, x^2 y, x y^2 z, z^2)$ in $k[x, y, z]$. Check that $I = (x, z)^2 \cap (x^3, x^2 y, y^2, z^2)$ and that $\operatorname{Ass}(A/I) = \{(x, z), (x, y, z)\}$, with $(x, y, z)$ embedded. Find a monomial $m$ with $(I : m) = (x, y, z)$.
:::

::: exercise exr:pdec-lean {level=2 lean=true}
In Mathlib a primary ideal is `Ideal.IsPrimary`. Prove that its radical is prime.

```lean
import Mathlib

example (R : Type*) [CommRing R] {I : Ideal R} (hI : I.IsPrimary) :
    I.radical.IsPrime := by
  sorry
```
:::

::: lean exr:pdec-lean
:::
