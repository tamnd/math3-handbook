---
title: Exercises
---

::: exercise exr:ftgt-x2-minus-3 {level=1}
Find the Galois group of $x^2 - 3$ over $\mathbb{Q}$, over $\mathbb{Q}(\sqrt 3)$ and over $\mathbb{Q}(\sqrt 2)$. In each case say how the group acts on the roots.
:::

::: exercise exr:ftgt-galois-or-not {level=1}
Which of these extensions are Galois? Give a reason for each: $\mathbb{Q}(\sqrt 2 + \sqrt 3)/\mathbb{Q}$, $\mathbb{Q}(\sqrt[3]{5})/\mathbb{Q}$, $\mathbb{Q}(i, \sqrt[3]{2})/\mathbb{Q}$, $\mathbb{Q}(e^{2\pi i/5})/\mathbb{Q}$ and $\mathbb{F}_9/\mathbb{F}_3$.
:::

::: exercise exr:ftgt-fourth-root-2 {level=1}
Let $\delta = \sqrt[4]{2}$ be real. Find $\operatorname{Aut}(\mathbb{Q}(\delta)/\mathbb{Q})$ and its fixed field. Which of the four conditions of @thm:ftgt-galois-equiv fail for $\mathbb{Q}(\delta)/\mathbb{Q}$?
:::

::: exercise exr:ftgt-orbit-v4 {level=1}
In $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, find the orbit of $\sqrt 2 + \sqrt 6$ under $V_4$ and its minimal polynomial over $\mathbb{Q}$. Does $\sqrt 2 + \sqrt 6$ generate $L$? Which elements of $V_4$ fix $\sqrt 2\sqrt 3$?
:::

::: exercise exr:ftgt-zeta7-real {level=1}
Let $\zeta = e^{2\pi i/7}$ and $c = \zeta + \zeta^6 = 2\cos(2\pi/7)$. Show that complex conjugation is $\sigma_6$, and that its fixed field is $\mathbb{Q}(c)$, of degree 3. Find the minimal polynomial of $c$ as the product over its orbit $\{\zeta + \zeta^6, \zeta^2 + \zeta^5, \zeta^3 + \zeta^4\}$.
:::

::: exercise exr:ftgt-three-quadratics {level=2 compute=true}
Let $L$ be the splitting field of $(x^2 - 2)(x^2 - 3)(x^2 - 5)$ over $\mathbb{Q}$. Show that $\operatorname{Gal}(L/\mathbb{Q}) \cong (\mathbb{Z}/2)^3$. Show that the group has 7 subgroups of index 2, and list the 7 quadratic fields inside $L$. Then run `Correspondence` of the package `examples/A5/galois` on the six roots, and check the number of subgroups and the quadratic fields it finds.
:::

::: exercise exr:ftgt-zeta8 {level=2}
Let $\zeta = e^{2\pi i/8}$. Show that $\operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q}) \cong (\mathbb{Z}/8)^\times$ is a Klein four-group. Find its three subgroups of order 2 and their fixed fields, each with a generator that is an orbit sum of a power of $\zeta$.
:::

::: exercise exr:ftgt-x4-minus-5-over-i {level=2}
Find the Galois group of $x^4 - 5$ over $\mathbb{Q}(i)$, and all the fields between $\mathbb{Q}(i)$ and the splitting field.
:::

::: exercise exr:ftgt-cyclic-four {level=2}
Let $L/K$ be Galois with a cyclic group of order 4. Show that there is exactly one field strictly between $K$ and $L$, and that it is Galois over $K$. Find it for $L = \mathbb{Q}(\zeta)$ with $\zeta = e^{2\pi i/5}$.
:::

::: exercise exr:ftgt-a4-fields {level=2}
Let $L/K$ be Galois with group $A_4$. How many intermediate fields are there of each degree over $K$? Which of them are Galois over $K$? Show that there is no field of degree 2 over $K$ inside $L$.
:::

::: exercise exr:ftgt-sylow-subfield {level=2}
Let $L/K$ be Galois of degree $2^km$ with $m$ odd. Show that there is an intermediate field $E$ with $[E : K] = m$. If the group is $S_4$, what is the degree of such an $E$, and is it Galois over $K$?
:::

::: exercise exr:ftgt-lean-card-aut {level=2 lean=true}
Prove in Lean that a Galois extension of degree 6 has exactly 6 automorphisms, the count of condition (c) in @thm:ftgt-galois-equiv. Rewrite with `IsGalois.card_aut_eq_finrank`.

```lean
example (K L : Type*) [Field K] [Field L] [Algebra K L] [FiniteDimensional K L]
    [IsGalois K L] (h : Module.finrank K L = 6) :
    Nat.card (L ≃ₐ[K] L) = 6 := by
  sorry
```
:::

::: lean exr:ftgt-lean-card-aut
:::

::: exercise exr:ftgt-dedekind-embeddings {level=3}
Let $L/K$ be a finite extension, $M$ a field, and $\sigma_1, \dots, \sigma_n \colon L \to M$ distinct field homomorphisms that agree on $K$.

1. Show that $\sigma_1, \dots, \sigma_n$ are linearly independent over $M$.
2. Deduce that $n \leq [L : K]$, by the argument of the first half of the proof of @thm:ftgt-artin.
:::

::: exercise exr:ftgt-rational-functions {level=3}
Let $k$ be a field and $L = k(t)$ the field of rational functions. Substituting $t \mapsto r(t)$ for each of
$$ t, \quad 1 - t, \quad \frac{1}{t}, \quad \frac{1}{1 - t}, \quad \frac{t - 1}{t}, \quad \frac{t}{t - 1} $$
gives six automorphisms of $L$ over $k$, which form a group $H \cong S_3$. Show that
$$ j = \frac{(t^2 - t + 1)^3}{t^2(t - 1)^2} $$
is fixed by $H$, and that $L^H = k(j)$. (Use @thm:ftgt-artin, and find a polynomial of degree 6 over $k(j)$ with the root $t$.)
:::

::: exercise exr:ftgt-normal-closure-core {level=3}
Let $L/K$ be finite and separable, $M$ a normal closure of $L/K$, $G = \operatorname{Gal}(M/K)$ and $H = \operatorname{Gal}(M/L)$.

1. Show that $M$ is the compositum of the fields $\sigma(L)$ for $\sigma \in G$.
2. Show that the intersection of the conjugates $\sigma H\sigma^{-1}$, $\sigma \in G$, is trivial.
3. Check both statements for $L = \mathbb{Q}(\sqrt[3]{2})$ over $\mathbb{Q}$.
:::

::: exercise exr:ftgt-finitely-many-fields {level=3}
1. Show that a finite separable extension $L/K$ has only finitely many intermediate fields.
2. Show that a vector space over an infinite field is not a union of finitely many proper subspaces.
3. Deduce that if $K$ is infinite, then $L = K(\alpha)$ for some $\alpha \in L$.
:::

::: exercise exr:ftgt-galois1846 {level=4 source=galois1846}
Galois defined the group of an equation by the relations among its roots. Let $f \in K[x]$ be separable with roots $\alpha_1, \dots, \alpha_n$ in a splitting field $L$. Call a permutation $\pi$ of $\{1, \dots, n\}$ admissible when every polynomial $P \in K[x_1, \dots, x_n]$ with $P(\alpha_1, \dots, \alpha_n) = 0$ also has $P(\alpha_{\pi(1)}, \dots, \alpha_{\pi(n)}) = 0$.

1. Show that the admissible permutations are exactly the permutations $\pi_\sigma$ of the roots given by $\sigma \in \operatorname{Gal}(f)$.
2. Galois's Proposition I adds that a rational expression in the roots whose value is unchanged by every admissible permutation lies in $K$. Prove this.
:::

::: exercise exr:ftgt-artin1944 {level=4 source=artin1944}
Artin listed the intermediate fields of a Galois extension by polynomials. Let $L/K$ be Galois, $L = K(\gamma)$, and $H$ a subgroup of $\operatorname{Gal}(L/K)$. Let
$$ g_H = \prod_{h \in H}\,(x - h(\gamma)) . $$
Show that the coefficients of $g_H$ generate $L^H$ over $K$. Deduce that $L/K$ has at most $2^{[L : K]}$ intermediate fields, since each is generated by the coefficients of a monic factor of $m_\gamma$ in $L[x]$.
:::
