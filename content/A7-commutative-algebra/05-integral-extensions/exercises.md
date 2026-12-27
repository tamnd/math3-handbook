---
title: Exercises
---

::: exercise exr:intx-sqrt2-sqrt3 {level=1}
Show that $\sqrt 2 + \sqrt 3$ is a root of $x^4 - 10x^2 + 1$, and that this polynomial is irreducible over $\mathbb{Q}$. So it is the minimal polynomial, and $\sqrt 2 + \sqrt 3$ is integral over $\mathbb{Z}$.
:::

::: exercise exr:intx-half {level=1}
Show directly from @def:intx-integral that $\tfrac12$ is not integral over $\mathbb{Z}$. Multiply an equation by $2^n$, and look at it modulo $2$.
:::

::: exercise exr:intx-sqrt5 {level=1}
Show that $(1 + \sqrt 5)/2$ is a root of $x^2 - x - 1$ and does not lie in $\mathbb{Z}[\sqrt 5]$. Deduce that $\mathbb{Z}[\sqrt 5]$ is not integrally closed.
:::

::: exercise exr:intx-tower {level=2}
Fill in the steps of the proof of @prop:intx-tower.

1. Let $A \subseteq A' \subseteq A''$, with $A'$ generated as an $A$-module by $x_1, \dots, x_r$ and $A''$ generated as an $A'$-module by $y_1, \dots, y_s$. Show that the $x_i y_j$ generate $A''$ as an $A$-module.
2. Show that an element integral over $A$ is integral over every ring between $A$ and $B$.
3. Use parts 1 and 2 to prove parts 2 and 4 of the proposition, and find the generators of $\mathbb{Z}[\sqrt 2, \sqrt 3]$ as a $\mathbb{Z}$-module.
:::

::: exercise exr:intx-ufd-normal {level=2}
Prove @prop:intx-ufd-normal in steps.

1. In a unique factorization domain, show that every fraction can be written $a/b$ with no prime element dividing both $a$ and $b$.
2. Prove the proposition, and deduce that $k[x, y]$ is integrally closed.
3. Show that $\mathbb{Z}[\sqrt{-3}]$ is not a unique factorization domain, by @eq:intx-four or by the proposition.
:::

::: exercise exr:intx-quadratic {level=2}
Prove @prop:intx-quadratic for $d = -3$ and $d = -5$ without the general argument.

1. Let $x = r + s\sqrt{-3}$ with $t = 2r$ and $n = r^2 + 3s^2$ integers. Show that $2r$ and $2s$ are integers of the same parity, and deduce that $x \in \mathbb{Z}[\omega]$.
2. Do the same for $d = -5$, and show that $2r$ and $2s$ are even.
3. Find all elements of norm $1$ and $3$ in $\mathbb{Z}[\omega]$.
:::

::: exercise exr:intx-field {level=2}
Prove @prop:intx-field in steps.

1. In a domain, show that an equation of integral dependence of least degree has a nonzero constant term.
2. Prove part 1 of the proposition, and show by $k \subseteq k[x]/(x^2)$ that it fails when $B$ is not a domain.
3. Prove part 2, and show that $(2) = \mathfrak{q} \cap \mathbb{Z}$ for the maximal ideal $\mathfrak{q} = (1 + i)$ of $\mathbb{Z}[i]$.
:::

::: exercise exr:intx-cusp {level=2}
Let $A = k[x^2, x^3] \subseteq k[x]$, the polynomials with no term in $x$.

1. Show that $A$ and $k[x]$ have the same field of fractions $k(x)$.
2. Show that $k[x]$ is integral over $A$, and that it is integrally closed.
3. Deduce that the integral closure of $A$ in $k(x)$ is $k[x]$, and that $A$ is not integrally closed.
:::

::: exercise exr:intx-discriminant {level=2}
1. Find the dual basis of $1, \sqrt{-5}$ under the trace form of $\mathbb{Q}(\sqrt{-5})$, and check that $\mathbb{Z}[\sqrt{-5}]$ has index $20$ in the lattice spanned by the dual basis.
2. Show that the basis $1, \sqrt 2, \sqrt 3, \sqrt 6$ of $\mathbb{Q}(\sqrt 2, \sqrt 3)$ has the discriminant $9216 = 2^{10} \cdot 3^2$.
3. Show that $(\sqrt 2 + \sqrt 6)/2$ is integral over $\mathbb{Z}$. So $\mathbb{Z}[\sqrt 2, \sqrt 3]$ is not integrally closed, though @exr:intx-sqrt2-sqrt3 found an integral element that generates the field.
:::

::: exercise exr:intx-integral-criteria {level=3}
Prove @thm:intx-integral-criteria with all details.

1. Prove @lem:intx-determinant-trick for $n = 2$ by hand, writing out the adjugate.
2. Use part 3 to show that $\sqrt[3]{2} + \sqrt 2$ is integral over $\mathbb{Z}$ without finding its equation. Name a subring $C$ of $\mathbb{R}$ that is a finite $\mathbb{Z}$-module.
3. Show that part 4 needs the module to be faithful. Find an $A[b]$-module $M \neq 0$, finite over $A$, with $b$ not integral over $A$.
:::

::: exercise exr:intx-lying-over {level=3}
Prove @thm:intx-lying-over from @prop:intx-field and localization, in steps.

1. Show that $S^{-1}B$ is integral over $S^{-1}A$ for every multiplicative set $S \subseteq A$.
2. Show that a nonzero ring has a maximal ideal, and that $B_{\mathfrak{p}} \ne 0$.
3. Finish the proof. For $k[x] \subseteq k[x, y]/(y^2 - x)$ with $k$ of characteristic not $2$, find all primes over $(x - 4)$ and over $(x)$.
:::

::: exercise exr:intx-normal-local {level=3}
Prove @prop:intx-normal-local in steps.

1. Show that $c/s$ is integral over $S^{-1}A$ when $c \in B$ is integral over $A$.
2. Prove the converse of the first part of the proof, with care about the element $u$.
3. Let $A = k[x^2, x^3]$. Show that $A_{x^2} = k[x, 1/x]$, and that every maximal ideal of $A$ other than $(x^2, x^3)$ misses $x^2$. Deduce that $A_{\mathfrak{m}}$ is integrally closed for every such $\mathfrak{m}$.
:::

::: exercise exr:intx-going-down {level=3}
Fill in the steps of the proof of @thm:intx-going-down.

1. Show that $U$ is a multiplicative set of $B$, and that $0 \notin U$.
2. Let $y = as$ with $a \in K$ nonzero. Show that $a^{-r} m_y(ax)$ is the minimal polynomial of $s = y/a$ over $K$.
3. Show that a prime of $B$ that misses $U$ and contains $\mathfrak{p}'B$ lies inside $\mathfrak{q}$ and over $\mathfrak{p}'$. Find such a prime for $\mathfrak{q} = (x, 2 + i)$ and $\mathfrak{p}' = (5)$ in $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$.
:::

::: exercise exr:intx-cusp-curve {level=3}
Let $R = k[x, y]/(y^2 - x^3)$, the ring of the cusp.

1. Show that $\varphi : k[x, y] \to k[t]$ with $x \mapsto t^2$ and $y \mapsto t^3$ has kernel $(y^2 - x^3)$. Write $f = f_0(x) + y f_1(x)$ modulo $y^2 - x^3$, and split $\varphi(f)$ into even and odd degrees.
2. Deduce that $R \cong k[t^2, t^3]$ is a domain, and that its field of fractions is $k(t)$, with $t = y/x$.
3. Show that the integral closure of $R$ in $k(t)$ is $k[t]$.
:::

::: exercise exr:intx-going-down-fails {level=4 source=eisenbud1995}
Let $B = k[x, y]$ and let $A$ be the ring of the $f \in B$ with $f(0, y) = f(1, y)$, as in @fig:intx-counterexample.

1. Show that $B = A[x]$ is integral over $A$. Let $\mathfrak{q} = (x, y)$ and $\mathfrak{p} = \mathfrak{q} \cap A$. Let $\mathfrak{p}' = (x + y - 1)B \cap A$. Show that $\mathfrak{p}' \subsetneq \mathfrak{p}$, using $x^2 - x$.
2. Suppose that $\mathfrak{q}' \subseteq \mathfrak{q}$ is a prime of $B$ over $\mathfrak{p}'$. Show that $(x + y - 1)(y - x) \in A$, and deduce that $y - x \in \mathfrak{q}'$.
3. Show that $f = x(x - 1)(y - x) \in A$ lies in $\mathfrak{q}'$ but not in $(x + y - 1)B$. Deduce that going down fails for $A \subseteq B$.

Books on commutative algebra, such as [@eisenbud1995], give examples of this kind, built by gluing points or lines.
:::

::: exercise exr:intx-cohen-seidenberg {level=4 source=cohenseidenberg1946}
Cohen and Seidenberg proved lying over, going up and going down in 1946. This exercise proves the forms for chains, and the fact on extended ideals behind lying over.

1. Show that going up for single steps gives a lift of every finite chain $\mathfrak{p}_0 \subseteq \dots \subseteq \mathfrak{p}_n$, starting from any $\mathfrak{q}_0$ over $\mathfrak{p}_0$. State and prove the same for going down.
2. Let $A \subseteq B$ be integral and $\mathfrak{p}$ a prime of $A$. Show that $\mathfrak{p}B \cap A = \mathfrak{p}$, using @lem:intx-ideal-integral.
3. Let $\mathfrak{q}$ be maximal among the ideals of $B$ that contain $\mathfrak{p}B$ and miss $A \setminus \mathfrak{p}$. Show that $\mathfrak{q}$ exists, that it is prime, and that it lies over $\mathfrak{p}$. This proves lying over without localization.
:::

::: exercise exr:intx-compute {level=2 compute=true}
Run @alg:intx-fibre on the primes below $30$. Sort them into ramified, split and inert, and check that the split primes are those $\equiv 1 \pmod 4$. For each split prime $p$, find $a + bi$ with $(p, i - r) = (a + bi)$ for the smaller root $r$.
:::

::: exercise exr:intx-lean {level=2 lean=true}
In Mathlib an integrally closed domain is `IsIntegrallyClosed`. Prove that a unique factorization domain is integrally closed.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsDomain R] [UniqueFactorizationMonoid R] :
    IsIntegrallyClosed R := by
  sorry
```
:::

::: lean exr:intx-lean
:::
