---
title: Exercises
---

::: exercise exr:tnag-product {level=1}
Write $\Delta$, $\varepsilon$ and $S$ on $\mathcal{O}(\mathbb{G}_a \times \mathbb{G}_m) = K[x, y, y^{-1}]$. Then do it for the group law $(r, t)(r', t') = (r + t r', t t')$ on the same points.
:::

::: exercise exr:tnag-gm-gm {level=1}
Show that each homomorphism $\mathbb{G}_m \to \mathbb{G}_m$ over a field is $t \mapsto t^n$ for exactly one integer $n$. Which ones are closed embeddings?
:::

::: exercise exr:tnag-mu-real {level=1}
Find the points of $\mu_n$ over $\mathbb{R}$, and over $\mathbb{R}[e]$ with $e^2 = 0$.
:::

::: exercise exr:tnag-ga-gm {level=1}
Show that $1$ is the only group-like element of $K[x] = \mathcal{O}(\mathbb{G}_a)$ for a field $K$. Which homomorphisms $\mathbb{G}_a \to \mathbb{G}_m$ are there?
:::

::: exercise exr:tnag-mu-reps {level=2}
Let $K$ be any field and $\rho$ a coaction of $\mathcal{O}(\mu_n)$ on $V$. Write $\rho(v) = \sum_{i \in \mathbb{Z}/n} E_i(v) \otimes x^i$. Show from the laws of a coaction that the $E_i$ are the projections of a $\mathbb{Z}/n$-grading. Why does this need no root of unity in $K$?
:::

::: exercise exr:tnag-ga-ga {level=2}
Find all homomorphisms $\mathbb{G}_a \to \mathbb{G}_a$ over a field $K$ of characteristic 0, and over one of characteristic $p$.
:::

::: exercise exr:tnag-alpha-reps {level=2}
Let $K$ have the characteristic $p > 0$. Show that a representation of $\alpha_p$ is a space with a linear map $N$ such that $N^p = 0$. What do you get for $\mathbb{G}_a$ in characteristic 0?
:::

::: exercise exr:tnag-filtered {level=2}
An object is a space $V$ of finite dimension with a subspace $F \subseteq V$. A morphism is a linear map $f$ with $f(F) \subseteq F'$. Show that this category is not abelian. Why is there no contradiction to @thm:tnag-deligne-milne?
:::

::: exercise exr:tnag-finite-order {level=2}
Let $K$ be algebraically closed of characteristic 0. Find the group of the category of the pairs $(V, f)$ with $V$ of finite dimension and $f$ an invertible linear map of finite order. Is it algebraic?
:::

::: exercise exr:tnag-gm-generators {level=2}
Let $V$ be a representation of $\mathbb{G}_m$ with the degrees $n_1, \dots, n_r$. When is it a tensor generator?
:::

::: exercise exr:tnag-lean {level=2 lean=true}
Show that the homomorphisms $K[x, x^{-1}] \to R$ are the units of $R$, as groups. In Mathlib `WithConv` marks the convolution product. Use `AddMonoidAlgebra.liftMulEquiv`.

```lean
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra
import Mathlib.Algebra.Polynomial.Laurent

open LaurentPolynomial

noncomputable example {K R : Type*} [Field K] [CommRing R] [Algebra K R] :
    WithConv (K[T;T⁻¹] →ₐ[K] R) ≃* Rˣ :=
  sorry
```
:::

::: exercise exr:tnag-dimension-two {level=3}
Let $K$ be a field of characteristic 2. Show that there are exactly three commutative Hopf algebras of dimension 2 over $K$ up to isomorphism. Which groups are they?
:::

::: exercise exr:tnag-integers-real {level=3}
Let $G$ be the group of the category of the finite-dimensional representations of $\mathbb{Z}$ over $\mathbb{R}$. Show that $G(\mathbb{R})$ is the group of the pairs $(r, \chi)$ of a real number $r$ and a homomorphism $\chi \colon \mathbb{C}^\times \to \mathbb{C}^\times$ with $\chi(\bar{\lambda}) = \overline{\chi(\lambda)}$.
:::

::: exercise exr:tnag-base-change {level=3}
Let $\mathcal{T}_{\mathbb{C}}$ be the category of the objects $V$ of $\mathcal{T}$ (@sec:tnag-tannakian) with an endomorphism $\iota$ in $\mathcal{T}$ such that $\iota^2 = -1$. Show that it is equivalent to the category of $\mathbb{Z}$-graded complex spaces of finite dimension. Which object do you get from $X \oplus X$ with $\iota(x, y) = (-y, x)$, and what are its endomorphisms?
:::

::: exercise exr:tnag-unipotent {level=4 source=milne2017}
Let $G$ be an affine group scheme over a field and $A = \mathcal{O}(G)$. Show that these are equivalent.

1. Each representation $V \neq 0$ of finite dimension has a vector $v \neq 0$ with $\rho(v) = v \otimes 1$.
2. $A$ is the union of subspaces $K = C_0 \subseteq C_1 \subseteq \dots$ with $\Delta(C_r) \subseteq \sum_{i = 0}^r C_i \otimes C_{r - i}$.

Such a $G$ is called *unipotent*. Find the $C_r$ for $\mathbb{G}_a$ in characteristic 0.
:::

## Talk about it

- Teach it: explain with $\mu_3$ why a group scheme is more than its points over fields.
- A friend says: a group with one point over each field is trivial. What do you answer?
- Project: use the package `groupschemes` to count the points of $\mu_n$ over $\mathbb{F}_p$ for many $n$ and $p$. Guess a formula and prove it.
