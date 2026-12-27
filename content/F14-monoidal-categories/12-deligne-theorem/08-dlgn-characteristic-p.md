---
title: Deligne's theorem in characteristic p
---

In characteristic $p$ the category $\mathsf{Ver}_p$ has no functor to super spaces if $p = 5$. Is it an exception, or is it the new target that replaces the super spaces? This section is a report. All statements are given without proof.

## Fusion categories

::: theorem thm:dlgn-ostrik (Ostrik)
Let $K$ be an algebraically closed field of characteristic $p > 0$ and $\mathcal{C}$ a symmetric fusion category over $K$. There is a $K$-linear symmetric strong monoidal functor $\mathcal{C} \to \mathsf{Ver}_p$.
:::

This is [@ostrik2020, Theorem 1.5]. For $p = 2$ the target is $\mathsf{Vect}_K$, and for $p = 3$ it is $\mathsf{sVect}_K$ (@prop:dlgn-verlinde-small). So the Verlinde category is the right target for all semisimple categories with finitely many simple objects.

## The Frobenius condition

For categories that are not semisimple moderate growth is not enough. For a vector space $V$ over $K$ the $p$-th power $v \mapsto v^p$ goes to the symmetric power $S^p V$. In a symmetric category the cyclic permutation of $X^{\otimes p}$ gives an action of $\mathbb{Z}/p$, and with the same idea as in @thm:dlgn-semisimplification one gets the *Frobenius functor* of $\mathcal{C}$. A category is *Frobenius exact* if this functor is exact. The definition is in [@coulembieretingofostrik2023]. Each semisimple category has this property, since there each short exact sequence splits.

::: theorem thm:dlgn-coulembier (Coulembier, Etingof and Ostrik)
Let $K$ be an algebraically closed field of characteristic $p > 0$. Let $\mathcal{C}$ be a tensor category over $K$ with a symmetry. There is an exact $K$-linear symmetric strong monoidal functor $\mathcal{C} \to \mathsf{Ver}_p$ if and only if $\mathcal{C}$ is Frobenius exact and all its objects have moderate growth. The functor is then unique up to isomorphism.
:::

This is [@coulembieretingofostrik2023, Theorem 1.1]. For semisimple categories only the growth is left as a condition. So for $p = 2$ and $p = 3$ @thm:dlgn-deligne is true for semisimple categories, with spaces and super spaces as the targets.

## The open question

The condition of Frobenius cannot be dropped. Benson, Etingof and Ostrik built symmetric tensor categories
$$ \mathsf{Ver}_p \subset \mathsf{Ver}_{p^2} \subset \mathsf{Ver}_{p^3} \subset \cdots $$
with finitely many simple objects, and $\mathsf{Ver}_{p^n}$ is Frobenius exact only for $n = 1$ [@bensonetingofostrik2023]. They conjecture that each symmetric tensor category of moderate growth in characteristic $p$ has a functor to the union of this chain [@bensonetingofostrik2023, Conjecture 1.4].

At the end of 2026 this conjecture is open in general. A manuscript of September 24, 2026 [@openai2026verlinde] claims a proof for the finite tensor categories, those with finitely many simple objects and enough projective objects. It is not yet reviewed, and this handbook does not use it.
