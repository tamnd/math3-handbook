---
title: Exercises
---

::: exercise exr:gold-domain-ideals {level=1}
Let $R$ be a commutative domain. Show that every nonzero ideal of $R$ is an essential submodule of $R$.
:::

::: exercise exr:gold-udim-zn {level=1}
Show that $\operatorname{u.dim} \mathbb{Z}^n = n$ for the $\mathbb{Z}$-module $\mathbb{Z}^n$.
:::

::: exercise exr:gold-small-groups {level=1}
List the subgroups of $\mathbb{Z}/8$ and of $\mathbb{Z}/6$, and say which of them are essential. Which of the two groups is uniform?
:::

::: exercise exr:gold-commutative-domain {level=1}
Show that a commutative domain is a Goldie ring, with uniform dimension $1$. Then show that the polynomial ring $\mathbb{Z}[x_1, x_2, x_3, \ldots]$ in infinitely many variables is a Goldie ring that is not Noetherian.
:::

::: exercise exr:gold-udim-additive {level=2}
Let $M$ and $N$ be modules of finite uniform dimension. Show that $\operatorname{u.dim}(M \oplus N) = \operatorname{u.dim} M + \operatorname{u.dim} N$.
:::

::: exercise exr:gold-semisimple-length {level=2}
Let $M$ be a semisimple module. Show that $\operatorname{u.dim} M$ is the length of $M$ when $M$ has finite length, and that $\operatorname{u.dim} M = \infty$ otherwise.
:::

::: exercise exr:gold-domain-ore {level=2}
Let $R$ be a domain. Show that $R$ is left Goldie exactly when $R$ is a left Ore domain (@def:oreq-ore-domain). For the hard direction, show that $Ra \cap Rb = 0$ makes the sum of the left ideals $R b a^i$, $i \geq 0$, direct.
:::

::: exercise exr:gold-free-algebra {level=2}
Let $k$ be a field. Show that the free algebra $k\langle a, b \rangle$ has infinite uniform dimension as a left module over itself. So it is a domain that is not left Goldie.
:::

::: exercise exr:gold-commutative-primes {level=2}
Let $R$ be a commutative semiprime Goldie ring. Show that $R$ has only finitely many minimal primes. Show that their number is the number of fields in the product $Q(R)$.
:::

::: exercise exr:gold-matrices {level=2}
Let $R$ be a semiprime left Goldie ring and $n \geq 1$. Show that $M_n(R)$ is a semiprime left Goldie ring. Use $M_n(R) \subseteq M_n(Q(R))$ and a common denominator for the entries.
:::

::: exercise exr:gold-c3 {level=2}
Let $C_3 = \{1, g, g^2\}$ be the cyclic group of order $3$, and let $\omega$ be a primitive cube root of $1$. Show that the ring of fractions of $\mathbb{Z}[C_3]$ is $\mathbb{Q} \times \mathbb{Q}(\omega)$. Use the map $a + bg + cg^2 \mapsto (a + b + c, a + b\omega + c\omega^2)$.
:::

::: exercise exr:gold-compute {level=2}
(Compute) Let $W \subseteq \mathbb{Z}^2$ be a subgroup of index $d$, and let $L_W$ be the left ideal of @eq:gold-lw. Show that every regular element of $L_W$ has a determinant that is a nonzero multiple of $d$, and that some regular element has determinant $\pm d$. Then use `examples/A18/goldie` to find such an element for $200$ random subgroups $W$.
:::

::: exercise exr:gold-nonsingular {level=3}
Let $R$ be a semiprime ring with $\operatorname{u.dim} R < \infty$ and $\operatorname{Sing}(R) = 0$. Show that $R$ is left Goldie. First show that a left annihilator $\ell(X)$ is not essential in a strictly larger left annihilator $\ell(Y)$.
:::

::: exercise exr:gold-ideal-regular {level=3}
Let $R$ be a prime left Goldie ring and $I \neq 0$ an ideal of $R$. Show that $I$ contains a regular element.
:::

::: exercise exr:gold-triangular {level=3}
Let $T$ be the ring of the real matrices with rows $(a, b)$ and $(0, c)$, where $a \in \mathbb{Q}$ and $b, c \in \mathbb{R}$. Show that $T$ is right Noetherian and that $T$ is not left Goldie.
:::

::: exercise exr:gold-injective {level=4 source=lesieurcroisot1959}
Let $R$ be a prime left Goldie ring with ring of fractions $Q$. Recall that an injective hull of a module $M$ is an injective module $E$ with $M \subseteq_e E$ (A6, @exr:injf-eckmannschopf1953). Show that $R \subseteq_e Q$ as left $R$-modules, and that $Q$ is an injective left $R$-module. So $Q$ is an injective hull of $R$.
:::

::: exercise exr:gold-lean {level=2 lean=true}
In Lean 4 with Mathlib, fill in the proof. It is part 1 of @prop:gold-essential-rules for $N \subseteq E \subseteq M$. The hypothesis `hNE` says that $N$ is essential in $E$, and `hE` says that $E$ is essential in $M$.

```lean
example {R M : Type*} [Ring R] [AddCommGroup M] [Module R M]
    (N E : Submodule R M)
    (hNE : ∀ L : Submodule R M, L ≤ E → L ≠ ⊥ → N ⊓ L ≠ ⊥)
    (hE : ∀ L : Submodule R M, L ≠ ⊥ → E ⊓ L ≠ ⊥) :
    ∀ L : Submodule R M, L ≠ ⊥ → N ⊓ L ≠ ⊥ := by
  sorry
```
:::

## Talk about it

- Why does Goldie's theorem ask for the chain condition on left annihilators, and not on all left ideals?
- The ring $\mathbb{Z}/4$ is left Noetherian, and it has no semisimple ring of fractions. Which step of the proof of @thm:gold-goldie breaks for it?
- Compare the proof that a left Noetherian domain is left Ore in Chapter 2 with the proof in @sec:gold-applications. What does each proof use?
- *Teach it.* Explain to a friend why $M_2(\mathbb{Z})$ has uniform dimension $2$, with the two columns as the uniform pieces.
- Project: extend `examples/A18/goldie` to left ideals of finite index in $M_3(\mathbb{Z})$, and find a regular element of least determinant in each.
