---
title: Exercises
---

::: exercise exr:kpit-heights-xyz {level=1}
Let $k$ be a field. Find the heights of the ideals $(x)$ and $(x, y)$ of $k[x, y, z]$, and the dimensions of the quotients. Check @eq:kpit-height-dim.
:::

::: exercise exr:kpit-heights-z {level=1}
Find the height of $(6)$ in $\mathbb{Z}$ and of $(2, x)$ in $\mathbb{Z}[x]$.
:::

::: exercise exr:kpit-principal-prime {level=1}
Prove @prop:kpit-principal-prime from @thm:kpit-principal.
:::

::: exercise exr:kpit-avoidance {level=2}
Prove the following stronger form of @prop:kpit-avoidance. Let $I_1, \dots, I_n$ be ideals of $A$, all prime except possibly $I_1$ and $I_2$. If an ideal $I$ lies in $I_1 \cup \dots \cup I_n$, then it lies in some $I_j$.
:::

::: exercise exr:kpit-avoidance-fails {level=2}
Let $A = \mathbb{F}_2[x, y]/(x, y)^2$ and $\mathfrak{m} = (x, y)$. Show that $\mathfrak{m}$ is the union of the three ideals $(x)$, $(y)$ and $(x + y)$, and that it lies in none of them. Which hypothesis of @prop:kpit-avoidance fails?
:::

::: exercise exr:kpit-local-finite {level=2}
Prove @cor:kpit-local-finite.
:::

::: exercise exr:kpit-height-dim {level=2}
1. Let $A$ be $k[x, y, z]/(xy, xz)$ localized at $(x, y, z)$, and $I = (y, z)$. Find $\operatorname{ht}(I)$, $\dim A/I$ and $\dim A$, and show that @eq:kpit-height-dim is strict.
2. Let $A$ be a Noetherian local domain of dimension $1$. Show that equality holds in @eq:kpit-height-dim for every proper ideal $I$.
:::

::: exercise exr:kpit-xy-zw {level=2}
Show that $xy - zw$ is irreducible in $k[x, y, z, w]$, and that $(xy - zw)$ is a prime of height $1$.
:::

::: exercise exr:kpit-nonzerodivisor {level=3}
Let $A$ be a Noetherian ring and $x \in A$ neither $0$ nor a unit nor a zero divisor.

1. Let $\mathfrak{p}$ be a minimal prime of $A$. Show that every nonzero element of $\mathfrak{p}$ is a zero divisor. Use that $\mathfrak{p}A_{\mathfrak{p}}$ is the only prime of $A_{\mathfrak{p}}$.
2. Deduce that every prime minimal over $(x)$ has height exactly $1$, so that $\operatorname{ht}((x)) = 1$.
:::

::: exercise exr:kpit-height-quotient {level=3}
Let $A$ be a Noetherian ring, $\mathfrak{p}$ a prime and $x_1, \dots, x_n \in \mathfrak{p}$. Put $I = (x_1, \dots, x_n)$.

1. For $n = 1$, show $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{p}/I) + 1$. Apply @thm:kpit-converse to $\mathfrak{p}/I$ in $A/I$, then @thm:kpit-height in $A$.
2. Show $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{p}/I) + n$ by induction on $n$.
:::

::: exercise exr:kpit-converse-ideals {level=3}
Let $A$ be a Noetherian ring and $I$ a proper ideal with $\operatorname{ht}(I) = n$. Show that there are $x_1, \dots, x_n \in I$ with $\operatorname{ht}((x_1, \dots, x_i)) = i$ for each $i \le n$. Follow the proof of @thm:kpit-converse.
:::

::: exercise exr:kpit-ufd {level=3}
Prove @prop:kpit-ufd. For the direction from height $1$ primes to unique factorization, first show that every nonzero nonunit of a Noetherian domain is a product of irreducible elements.
:::

::: exercise exr:kpit-polynomial-bound {level=3}
Let $A \neq 0$ be a ring, not necessarily Noetherian.

1. Show that a chain of primes of $A[x]$ contains at most two primes with the same contraction to $A$. Use @thm:lclz-fibre.
2. Deduce $\dim A + 1 \le \dim A[x] \le 2 \dim A + 1$.
3. Where does the proof of @thm:kpit-polynomial use that $A$ is Noetherian?
:::

::: exercise exr:kpit-nagata {level=4 source=nagata1962}
Prove the claims about Nagata's ring $B = S^{-1}A$ of @sec:kpit-examples in steps.

1. Let $J$ be an ideal of $A$ that lies in $\bigcup_i \mathfrak{p}_i$. Show that $J$ lies in some $\mathfrak{p}_i$. Take $f \neq 0$ in $J$, and work in the polynomial ring in the finitely many variables that occur in $f$ and in a few other elements of $J$.
2. Deduce that the maximal ideals of $B$ are the $\mathfrak{p}_i B$, and that a nonzero element of $B$ lies in finitely many of them.
3. Show that $B_{\mathfrak{p}_i B} \cong A_{\mathfrak{p}_i}$ is a localization of a polynomial ring in $i$ variables over a field. So it is Noetherian of dimension $i$.
4. Let $R$ be a ring in which every local ring $R_{\mathfrak{m}}$ at a maximal ideal is Noetherian, and every nonzero element lies in finitely many maximal ideals. Show that $R$ is Noetherian. Conclude that $B$ is Noetherian with $\dim B = \infty$.
:::

::: exercise exr:kpit-not-noetherian {level=3}
Let $k$ be a field, $K = k(t)$, $D = k[t]_{(t)}$, and $A = \{ f \in K[s] : f(0) \in D \}$.

1. Show that $\mathfrak{q} = sK[s]$ and $\mathfrak{m} = \{ f \in A : f(0) \in tD \}$ are primes of $A$, and that $\mathfrak{m}$ is maximal.
2. Show that $\mathfrak{m} = tA$. So $\mathfrak{m}$ is minimal over a principal ideal, while $(0) \subsetneq \mathfrak{q} \subsetneq \mathfrak{m}$ gives $\operatorname{ht}(\mathfrak{m}) \ge 2$.
3. Which hypothesis of @thm:kpit-principal fails? Find an ascending chain of ideals of $A$ that does not stop.
:::

::: exercise exr:kpit-krull-argument {level=4 source=beachyweakley1984}
The symbolic power argument of @thm:kpit-principal needs less than the Noetherian hypothesis. Let $(A, \mathfrak{m})$ be a local ring, not necessarily Noetherian, and $x \in \mathfrak{m}$ such that $A/(x)$ has finite length as an $A$-module. Let $\mathfrak{q} \subsetneq \mathfrak{m}$ be a prime such that $\mathfrak{q}^{(n)}$ is finitely generated for infinitely many $n$.

1. Show that $x \notin \mathfrak{q}$, and that there is $N$ with $\mathfrak{q}^{(n)} + (x) = \mathfrak{q}^{(n + 1)} + (x)$ for all $n \ge N$.
2. Show that $\mathfrak{q}^{(n)} = \mathfrak{q}^{(n + 1)}$ for every $n \ge N$ with $\mathfrak{q}^{(n)}$ finitely generated.
3. Deduce $\operatorname{ht}(\mathfrak{q}) = 0$.
4. Deduce @thm:kpit-principal. For the ring $A$ of @exr:kpit-not-noetherian localized at $\mathfrak{m}$, deduce that only finitely many symbolic powers of $\mathfrak{q}A_{\mathfrak{m}}$ are finitely generated.
:::

::: exercise exr:kpit-compute {level=2 compute=true}
Run @alg:kpit-monomial-height on $(xy, xz)$ and on $(xy, yz, xz)$ in $k[x, y, z]$. List the minimal primes and the heights, and describe the zero sets. Then run @alg:kpit-minors on the matrix with rows $(x, y, z, w)$ and $(y, z, w, v)$, and count the minors.
:::

::: exercise exr:kpit-lean {level=2 lean=true}
In Mathlib the height of an ideal is `Ideal.height`, and the minimal primes over $I$ are `I.minimalPrimes`. Prove the principal ideal theorem.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsNoetherianRing R] (x : R) (p : Ideal R)
    (hp : p ∈ (Ideal.span {x}).minimalPrimes) : p.height ≤ 1 := by
  sorry
```
:::

::: lean exr:kpit-lean
:::
