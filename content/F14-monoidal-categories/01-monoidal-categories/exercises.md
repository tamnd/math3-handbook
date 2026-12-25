---
title: Exercises
---

::: exercise exr:mnct-pentagon-sets {level=1}
Let $X$, $Y$, $Z$ and $T$ be sets. Follow the element $(((x, y), z), t)$ along both routes of the pentagon for the product of sets. Then follow $((x, \ast), y)$ along both sides of the triangle.
:::

::: exercise exr:mnct-rho-unit {level=1}
Show that $\rho_{A \otimes I} = \rho_A \otimes 1_I$ and $\lambda_{I \otimes A} = 1_I \otimes \lambda_A$ for each object $A$ of a monoidal category. Which axiom do you need?
:::

::: exercise exr:mnct-end-unit {level=1}
Find $\operatorname{End}(I)$ for sets with the product $X \times Y$, for sets with the disjoint union, for $K$-spaces, and for $G$-graded spaces. How many elements does it have in each case if $K$ has $q$ elements?
:::

::: exercise exr:mnct-power-set {level=1}
Let $P(X)$ be the set of the subsets of $X$, with $\varphi(S, T) = S \times T$ and $\varphi_0(\ast) = \{\ast\}$ as in @ex:mnct-functors.

1. Check @eq:mnct-lax-assoc and @eq:mnct-lax-unit on elements.
2. Show that no choice of $\varphi$ and $\varphi_0$ makes $P$ a strong monoidal functor.
3. For $M \subseteq X \times Y$ let $\psi(M) = (p(M), q(M))$, where $p$ and $q$ are the projections to $X$ and $Y$. Compute $\psi(\varphi(S, T))$. Take care of the empty set.
:::

::: exercise exr:mnct-topological-group {level=2}
For a reader of G1. Let $G$ be a topological group with neutral element $e$. The fundamental group $\pi_1(G, e)$ has the product $[f] \cdot [g] = [f * g]$, first the loop $f$ and then the loop $g$. Let $[f] \star [g]$ be the class of the loop $t \mapsto f(t) g(t)$.

1. Show that the product $\star$ is well defined, and that both products have the class of the constant loop as unit.
2. Deduce from @thm:mnct-eckmann-hilton that $\pi_1(G, e)$ is commutative and that $f * g$ is homotopic to $t \mapsto f(t) g(t)$.
3. Which properties of a group did you use for the product of $G$?
:::

::: exercise exr:mnct-invariants {level=2}
For a representation $V$ of $G$ let $V^G$ be the space of the vectors $v$ with $gv = v$ for all $g \in G$. Show that $V \mapsto V^G$ is a lax monoidal functor from $\operatorname{Rep}_K(G)$ to $\mathsf{Vect}_K$, and that each map $\varphi_{V, W} \colon V^G \otimes W^G \to (V \otimes W)^G$ is injective. Let $V$ and $W$ have dimension $1$ with the homomorphisms $\chi, \psi \colon G \to K^\times$. When is $\varphi_{V, W}$ an isomorphism?
:::

::: exercise exr:mnct-graded-characters {level=2}
Take the identity functor of $\mathsf{Vect}_K(G)$ with identity maps as monoidal structure. Show that its monoidal natural transformations to itself correspond to the homomorphisms $\chi \colon G \to K^\times$. How many are there for $G = \mathbb{Z}/2$?
:::

::: exercise exr:mnct-one-object {level=2}
A monoid $M$ gives a category with one object $\ast$, the elements of $M$ as morphisms and the product of $M$ as composition.

1. Show that this category has a monoidal structure exactly if $M$ is commutative.
2. Let $M$ be commutative, and let $\otimes$ be the product of $M$ on morphisms. Show that $\alpha = 1$ and $\lambda = \rho$, and that each invertible element of $M$ can be this $\lambda$.
:::

::: exercise exr:mnct-equivalence-compose {level=2}
Show that the composite of two monoidal equivalences is a monoidal equivalence. Deduce that "monoidally equivalent" is an equivalence relation on monoidal categories.
:::

::: exercise exr:mnct-identity-endomorphisms {level=2}
1. Find the natural transformations of the identity functor of $\mathsf{Mod}_R$ to itself for $R = \mathbb{Z}$, for the ring $M_n(K)$ and for the group algebra $K[S_3]$.
2. Show that for the category of finite abelian groups they correspond to the families $(c_n)_{n \ge 1}$ with $c_n \in \mathbb{Z}/n$ such that $c_n$ is sent to $c_m$ by $\mathbb{Z}/n \to \mathbb{Z}/m$ for each divisor $m$ of $n$. Find one that is not the multiplication by an integer.
:::

::: exercise exr:mnct-normalize {level=3}
Let $\omega \colon G^3 \to K^\times$ be a 3-cocycle.

1. Show that each coboundary is a 3-cocycle.
2. Show that $\omega(1, 1, 1) = 1$.
3. Find a map $\beta \colon G^2 \to K^\times$ such that $\omega \cdot \partial \beta$ is normalized. Hint: $\omega(a, 1, b) = \omega(a, 1, 1) \, \omega(1, 1, b)$.
:::

::: exercise exr:mnct-z3 {level=3}
For $0 \le b, c < n$ let $\kappa(b, c) = 1$ if $b + c \ge n$, and $0$ otherwise. This is the carry when we add $b$ and $c$ modulo $n$. For $\zeta \in K$ with $\zeta^n = 1$ let
$$ \omega_\zeta(a, b, c) = \zeta^{a \kappa(b, c)} \qquad (0 \le a, b, c < n) . $$ {#eq:mnct-cyclic}

1. Show that $\omega_\zeta$ is a normalized 3-cocycle of $\mathbb{Z}/n$. Hint: $\kappa(b, c) = (b + c - [b + c])/n$, where $[x]$ is the remainder of $x$ modulo $n$.
2. For a 3-cocycle $\omega$ of $\mathbb{Z}/n$ let $N(\omega) = \prod_{j = 0}^{n - 1} \omega(1, j, 1)$. Show that $N(\partial \beta) = 1$ for each $\beta$ and that $N(\omega_\zeta) = \zeta$.
3. Let $n = 3$, $K = \mathbb{C}$ and $\zeta, \xi \in \{1, e^{2 \pi i/3}, e^{4 \pi i/3}\}$. Show that the identity functor extends to a strong monoidal functor $\mathsf{Vect}_{\mathbb{C}}(\mathbb{Z}/3, \omega_\zeta) \to \mathsf{Vect}_{\mathbb{C}}(\mathbb{Z}/3, \omega_\xi)$ only for $\zeta = \xi$.
:::

::: exercise exr:mnct-cyclic-classes {level=4 source=etingof2015}
Two 3-cocycles are in the same class if their quotient is a coboundary. Show that the cyclic group $\mathbb{Z}/n$ has exactly $n$ classes of 3-cocycles with values in $\mathbb{C}^\times$. Hint: for a cocycle $\omega$ let $F(a) = \prod_{j} \omega(a, j, 1)$, and multiply the equations @eq:mnct-cocycle for $(a, b, j, 1)$ over all $j$.
:::

::: exercise exr:mnct-compute-z4 {level=2 compute=true}
Use the package `cocycle` for $G = \mathbb{Z}/4$. The function `Carry(4, k)` is the cocycle @eq:mnct-cyclic for $\zeta = i^k$, and `Invariant` computes the exponent of $N(\omega)$.

1. Check the pentagon for $k = 0, 1, 2, 3$, and compute `Invariant`. Each check has $256$ equations.
2. Change the value of `Carry(4, 1)` at $(1, 1, 1)$ by the factor $i$. How many of the $256$ equations fail now?
:::

::: exercise exr:mnct-lean-units {level=2 lean=true}
In Mathlib, `λ_ X` and `ρ_ X` are the unit maps of the object `X`, `𝟙_ C` is the unit object, and `f ▷ X` and `X ◁ f` are $f \otimes 1_X$ and $1_X \otimes f$. Prove @eq:mnct-kelly-unit in Lean without the lemma `unitors_equal`.

```lean
import Mathlib.CategoryTheory.Monoidal.Category
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] :
    (λ_ (𝟙_ C)).hom = (ρ_ (𝟙_ C)).hom := by
  sorry
```
:::

::: lean exr:mnct-lean-units
:::

## Talk about it

- *Teach it.* Explain to a friend why the pentagon needs four factors and not three. Use the map $-\alpha$ on vector spaces, and let your friend count the signs.
- A book writes $(A \times B) \times C = A \times (B \times C)$ for sets, "up to the usual identification". Which statements of this chapter are lost if you read all isomorphisms as equalities?
- Project: choose a group of order $4$ or $6$ and write a program that lists its normalized 3-cocycles with values $\pm 1$. Find out which of them differ by a coboundary.
