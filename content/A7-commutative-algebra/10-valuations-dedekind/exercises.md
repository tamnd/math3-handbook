---
title: Exercises
---

Here $k$ is a field, $P$, $Q$ and $Q'$ are the ideals of @sec:dede-opening, and $v_{\mathfrak{p}}$ is the valuation of a nonzero prime $\mathfrak{p}$ of a Dedekind domain.

::: exercise exr:dede-p-squared {level=1}
Let $A = \mathbb{Z}[\sqrt{-5}]$. Compute $P^2$ from the generators $2$ and $1 + \sqrt{-5}$, and show that $P^2 = (2)$. Deduce that $P^{-1} = A + \tfrac12(1 + \sqrt{-5})A$.
:::

::: exercise exr:dede-z-p {level=1}
Let $p$ be a prime number. Show from the definitions that $v_p$ is a discrete valuation on $\mathbb{Q}$, that its ring is $\mathbb{Z}_{(p)}$, and that $p$ is a uniformizer. List the ideals of $\mathbb{Z}_{(p)}$.
:::

::: exercise exr:dede-power-series {level=1}
Show that a series in $k[[x]]$ with nonzero constant term is a unit. Deduce that the nonzero elements of the field of fractions of $k[[x]]$ are $x^nu$ with $n \in \mathbb{Z}$ and $u$ a unit, and that $k[[x]]$ is a DVR.
:::

::: exercise exr:dede-which {level=1}
For each of the domains $\mathbb{Q}$, $\mathbb{Z}_{(5)}$, $\mathbb{Z}[1/5]$, $\mathbb{Z}[\sqrt{-3}]$, $k[x, y]$ and the ring of @ex:dede-lex, decide whether it is a valuation ring, a DVR and a Dedekind domain.
:::

::: exercise exr:dede-intersection {level=2}
Let $A$ be a subring of a field $K$, and let $\alpha \in K$ be not integral over $A$.

1. Show that $\alpha^{-1}$ is not a unit of $A[\alpha^{-1}]$.
2. Use @thm:dede-existence to find a valuation ring $V$ of $K$ with $A \subseteq V$ and $\alpha \notin V$. This completes the proof of @cor:dede-intersection.
:::

::: exercise exr:dede-lex {level=2}
Let $V \subset k(x, y)$ be the valuation ring of @ex:dede-lex.

1. Show that $v(k(x, y)^\times) = \mathbb{Z}^2$, and that $V/(y) \cong k$.
2. Let $W = k(y)[x]_{(x)}$, and write $h(0, y) \in k(y)$ for the image of $h \in W$ under $x \mapsto 0$. Show that $V = \{h \in W : h(0, y) \in k[y]_{(y)}\}$.
3. Show that $W = V_{\mathfrak{p}}$ for the prime $\mathfrak{p} = xW$ of $V$.
:::

::: exercise exr:dede-three-splits {level=2}
Let $A = \mathbb{Z}[\sqrt{-5}]$.

1. Show that $QQ' = (3)$, $PQ = (1 + \sqrt{-5})$ and $PQ' = (1 - \sqrt{-5})$ by norms and containment.
2. Factor $(21)$, and find all factorizations of $21$ into irreducible numbers, up to order and units.
:::

::: exercise exr:dede-two-generators {level=2}
Let $A$ be a Dedekind domain and $I$ a nonzero ideal.

1. For a nonzero prime $\mathfrak{p}$ and $n \ge 1$, show that every ideal of $A/\mathfrak{p}^n$ is principal.
2. Show that every ideal of $A/I$ is principal.
3. Deduce @prop:dede-two-generators for ideals of $A$ from part 2.
:::

::: exercise exr:dede-semilocal {level=2}
Show that a Dedekind domain with only finitely many prime ideals is a principal ideal domain. Does your proof cover fields?
:::

::: exercise exr:dede-hyperelliptic {level=2}
Let $k$ have characteristic different from $2$, let $f \in k[x]$ be squarefree of degree at least $1$, and $B = k[x, y]/(y^2 - f)$.

1. Show that $B$ is the integral closure of $k[x]$ in $k(x)(\sqrt f)$. Deduce that $B$ is a Dedekind domain.
2. Show that $k[x, y]/(y^2 - x^2(x + 1))$ is a domain and not a Dedekind domain.
:::

::: exercise exr:dede-dvr {level=3}
Let $A$ be a Noetherian local domain of dimension $1$ with maximal ideal $\mathfrak{m}$.

1. Prove that the conditions of @thm:dede-dvr are equivalent to each of these: (5) $\dim_{A/\mathfrak{m}} \mathfrak{m}/\mathfrak{m}^2 = 1$; (6) $A$ is a valuation ring.
2. Prove the step from 2 to 3 of the theorem in the language of @eq:dede-inverse. Show that $\mathfrak{m}^{-1} \ne A$, and that $\mathfrak{m}\mathfrak{m}^{-1} = A$ if $A$ is integrally closed. Then show that an invertible ideal of a local domain is principal.
:::

::: exercise exr:dede-factorization {level=3}
Prove part 1 of @thm:dede-factorization without inverse ideals. Let $I$ be a nonzero ideal of a Dedekind domain $A$.

1. Show that only finitely many primes contain $I$.
2. For a nonzero prime $\mathfrak{p}$ let $n_{\mathfrak{p}}$ be the exponent with $IA_{\mathfrak{p}} = \mathfrak{p}^{n_{\mathfrak{p}}}A_{\mathfrak{p}}$. Show that $I$ and $\prod_{\mathfrak{p}} \mathfrak{p}^{n_{\mathfrak{p}}}$ have the same localization at every maximal ideal, and conclude that they are equal.
3. Show that the exponents are determined by $I$.
:::

::: exercise exr:dede-class-group {level=3}
Prove @prop:dede-class-z-sqrt-5 without lattices. Let $A = \mathbb{Z}[\sqrt{-5}]$ and $K = \mathbb{Q}(\sqrt{-5})$, with $N(a + b\sqrt{-5}) = a^2 + 5b^2$ for $a, b \in \mathbb{Q}$.

1. Show that for each $\alpha \in K$ there are $t \in \{1, 2\}$ and $\gamma \in A$ with $N(t\alpha - \gamma) < 1$.
2. Let $I$ be a nonzero ideal and $\beta \in I$ a nonzero element of smallest norm. Show that $2I \subseteq \beta A$.
3. Deduce that every class contains an ideal that divides $(2)$, and finish the proof.
:::

::: exercise exr:dede-sum {level=3}
Let $R$ be a Dedekind domain.

1. Let $I$ and $J$ be nonzero ideals with $a + b = 1$ for some $a \in I$, $b \in J$. Show that $(x, y) \mapsto (x + y, bx - ay)$ is an isomorphism $I \oplus J \to R \oplus IJ$. Write it out for $P \oplus Q$.
2. Deduce @prop:dede-sum and part 2 of @thm:dede-steinitz.
3. Let $M$, $M'$ and $N$ be finitely generated projective $R$-modules with $M \oplus N \cong M' \oplus N$. Show that $M \cong M'$.
:::

::: exercise exr:dede-kummer {level=4 source=kummer1847}
Kummer found that the integers built from a 23rd root of unity do not factor uniquely. Let $\zeta = e^{2\pi i/23}$ and $A = \mathbb{Z}[\zeta]$.

1. Show that $\zeta \mapsto 2$ defines a ring map from $A$ onto $\mathbb{F}_{47}$. Let $\mathfrak{q}$ be its kernel. Then $\mathfrak{q}$ has index $47$.
2. The field $\mathbb{Q}(\zeta)$ contains $\mathbb{Q}(\sqrt{-23})$ (A5, @prop:cycl-quadratic-subfield). Show that the norm from $\mathbb{Q}(\zeta)$ to $\mathbb{Q}$ of an element of $A$ has the form $(a^2 + 23b^2)/4$ with $a, b \in \mathbb{Z}$.
3. Show that $\mathfrak{q}$ is not principal. In Kummer's language, $47$ has an ideal prime factor that no element of $A$ represents.
:::

::: exercise exr:dede-pruefer {level=4 source=prufer1932}
A domain $A$ is a *Prüfer domain* when every nonzero finitely generated ideal of $A$ is invertible.

1. Prove that $A$ is a Prüfer domain if and only if $A_{\mathfrak{p}}$ is a valuation ring for every prime $\mathfrak{p}$.
2. Show that a Noetherian domain is a Prüfer domain exactly when it is a Dedekind domain. Give a Prüfer domain that is not Noetherian.
:::

::: exercise exr:dede-compute {level=2 compute=true}
For each prime number $p < 30$, list the prime ideals of $\mathbb{Z}[\sqrt{-5}]$ of norm $p$. Decide which are principal, and give a generator. Compare the result with $p$ modulo $20$.
:::

::: exercise exr:dede-lean {level=2 lean=true}
A principal ideal domain is a Dedekind domain. Prove it in Lean, and find the three facts about rings that the proof in Mathlib uses.

```lean
import Mathlib

example (A : Type*) [CommRing A] [IsDomain A] [IsPrincipalIdealRing A] :
    IsDedekindDomain A := by
  sorry
```
:::

::: lean exr:dede-lean
:::
