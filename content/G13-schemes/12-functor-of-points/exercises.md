---
title: Exercises
---

::: exercise exr:fop-integer-circle {level=1}
Find all points of the circle $x^2 + y^2 = 1$ over $\mathbb{Z}$. Which group do they form?
:::

::: exercise exr:fop-gl2-six {level=1}
How many elements does $\operatorname{GL}_2(\mathbb{Z}/6)$ have? Use the points over $\mathbb{Z}/2$ and $\mathbb{Z}/3$.
:::

::: exercise exr:fop-mu4 {level=1}
Describe the points and the degrees of the points of the scheme $\mu_4$ over $\mathbb{F}_5$, $\mathbb{F}_7$ and $\mathbb{F}_2$. Find the group $\mu_4(k)$ in each case.
:::

::: exercise exr:fop-cross {level=1}
Find the tangent space of $xy = 0$ at the origin with dual numbers. Do the same at the point $(1, 0)$.
:::

::: exercise exr:fop-idempotents {level=2}
Show that the functor $F(A) = \{ e \in A : e^2 = e \}$ is represented by an affine scheme. What does $F(T)$ mean for a scheme $T$?
:::

::: exercise exr:fop-squares {level=2}
Let $F(A) = \{ a^2 : a \in A \}$. Show that no scheme represents $F$. Compare the elements of $F(\mathbb{Q})$ and $F(\mathbb{Q}(\sqrt{2}))$.
:::

::: exercise exr:fop-circle-gm {level=2}
Let $R$ be a ring that contains $1/2$ and an element $i$ with $i^2 = -1$. Show that the circle over $R$ and $\mathbb{G}_m$ are isomorphic group schemes over $R$. Check the number of points for $R = \mathbb{F}_{13}$.
:::

::: exercise exr:fop-characters {level=2}
Let $k$ be a field. Find all homomorphisms of group schemes $\mathbb{G}_m \to \mathbb{G}_m$ over $k$.
:::

::: exercise exr:fop-count-subspaces {level=2}
Let $q$ be the number of elements of a finite field. Show that $\mathbb{F}_q^n$ has $\prod_{i = 0}^{r - 1}(q^n - q^i)/(q^r - q^i)$ subspaces of dimension $r$. Check this for $r = 2$, $n = 4$ and $q = 2, 3$.
:::

::: exercise exr:fop-sequences {level=3}
Let $k = \mathbb{F}_2$, and let $F(A)$ be the set of all sequences $(a_1, a_2, \dots)$ in a $k$-algebra $A$ with finitely many nonzero terms.

1. Show that $F$ is a Zariski sheaf on $k$-algebras, and find $T_0F$.
2. Show that no $k$-scheme represents $F$. Compare the dimension of $T_0F$ with the dimension of the dual of $\mathfrak{m}/\mathfrak{m}^2$.
:::

::: exercise exr:fop-separated {level=3}
Let $G$ be a group scheme over a field $k$.

1. Show that a morphism $\operatorname{Spec} k \to X$ of $k$-schemes is a closed immersion.
2. Show that $G$ is separated over $k$. Describe the diagonal as an inverse image of the neutral element.
:::

::: exercise exr:fop-orthogonal {level=3}
Let $k$ be a field and $\operatorname{O}_n$ the group scheme with $\operatorname{O}_n(A) = \{ M : M^{\mathsf{T}}M = 1 \}$. Find its tangent space at $1$ and the dimension of this space. Treat the case $\operatorname{char} k = 2$ too. Is $\operatorname{O}_1$ smooth?
:::

::: exercise exr:fop-alpha-mu {level=3}
1. Show that $\alpha_p$ and $\mu_p$ are isomorphic as schemes over $\mathbb{F}_p$.
2. Show that each homomorphism $\alpha_p \to \mathbb{G}_m$ of group schemes over $\mathbb{F}_p$ is trivial. So $\alpha_p$ and $\mu_p$ are not isomorphic as group schemes.
:::

::: exercise exr:fop-distinct-points {level=3}
Let $\Delta \in \mathbb{Z}[c_1, \dots, c_n]$ be the discriminant of the polynomial in @eq:fop-monic, and let $T$ be a locally Noetherian scheme. Show that $Z \in F_n(T)$ is étale over $T$ exactly when the morphism $T \to \mathbb{A}^n$ of $Z$ has its image in the open set where $\Delta \neq 0$.
:::

::: exercise exr:fop-frobenius {level=3}
Let $k$ be a field of characteristic $p$, and let $G$ be $\mathbb{G}_a$ or $\mathbb{G}_m$ over $k$, with the homomorphism $\varphi : G \to G$, $a \mapsto a^p$.

1. Find the kernel $K$ of $\varphi$, and show that $\varphi$ is a bijection on the points of the space $G$.
2. Show that $K$ is not trivial, and that $\varphi$ is onto as a map $G(A) \to G(A)$ if $A$ is an algebraically closed field, but not for every $k$-algebra $A$.
:::

::: exercise exr:fop-hilbert-tangent {level=4 source=grothendieck1961b}
Let $k$ be a field, $B$ a $k$-algebra and $I \subseteq B$ an ideal. A *deformation* of $I$ is an ideal $J \subseteq B[\varepsilon] = B \otimes_k k[\varepsilon]$ with the image $I$ in $B$ such that $B[\varepsilon]/J$ is flat over $k[\varepsilon]$.

1. Show that a module $M$ over $k[\varepsilon]$ is flat if and only if each $m \in M$ with $\varepsilon m = 0$ lies in $\varepsilon M$.
2. Construct a bijection from $\operatorname{Hom}_B(I, B/I)$ to the set of the deformations of $I$.
3. Find the dimension of the tangent space of the Hilbert scheme at the ideal $I = (x, y)^2$ of $k[x, y]$.
:::

::: exercise exr:fop-count-mod-m {level=2 compute=true}
1. Count the direct summands of rank $r$ of $(\mathbb{Z}/m)^n$ by machine, for small $r$, $n$ and $m$. Use matrices whose minors generate the unit ideal.
2. Find a product formula, and compare. For which $m$ do the numbers of $\operatorname{Gr}(1, 2)(\mathbb{Z}/m)$ and $m + 1$ agree?
:::

::: exercise exr:fop-lean {level=2 lean=true}
Prove in Lean that the Laurent polynomials represent the functor of units: each unit $u$ of a ring $A$ is the image of $T$ under exactly one homomorphism $\mathbb{Z}[T, T^{-1}] \to A$.

```lean
import Mathlib

open LaurentPolynomial

example (A : Type*) [CommRing A] (u : Aˣ) :
    ∃! f : ℤ[T;T⁻¹] →+* A, f (T 1) = u := by
  sorry
```
:::

::: lean exr:fop-lean
:::

## Talk about it

1. "A scheme is what it does to rings." What do you gain with this sentence, and what do you see better in the space with its sheaf?
2. A point of a moduli space is an object. Explain to a friend why an object with a symmetry makes a problem for the space of all such objects.
3. The Yoneda lemma says that an object is known by the maps to it. Find examples outside mathematics where we know a thing by its relations, and say where the comparison fails.

Project: choose four lines in space in general position. Which lines meet all four? Describe the lines that meet a given line by one equation in the Plücker coordinates, and count the solutions over some finite fields with the program of @sec:fop-computing. How often are there $0$, $1$ or $2$ of them over $\mathbb{F}_p$?
