---
title: Exercises
---

::: exercise exr:hpfm-counit {level=1}
Let $\varepsilon$ and $\varepsilon'$ be counits for the same coproduct $\Delta$ on $C$. Show that $\varepsilon = \varepsilon'$.
:::

::: exercise exr:hpfm-ordinal-count {level=1}
1. Show that $\mathsf{Ord}$ has 15 morphisms $4 \to 3$.
2. Find the number of morphisms $m \to n$ for $n \ge 1$.
:::

::: exercise exr:hpfm-two-variables {level=1}
Compute $\Delta(x^2 y)$ in $K[x, y]$, where $x$ and $y$ are primitive.
:::

::: exercise exr:hpfm-cocommutative {level=1}
Let $G$ be a finite group. Show that $K[G]$ is cocommutative, and that $K^G$ is cocommutative exactly if $G$ is abelian.
:::

::: exercise exr:hpfm-matrix-dual {level=2}
Let $C$ be the coalgebra of $n \times n$ matrices in @ex:hpfm-coalgebras. Show that $C^*$ with convolution is isomorphic to the algebra $M_n(K)$.
:::

::: exercise exr:hpfm-maps {level=2}
1. Show that a morphism of coalgebras $f \colon C \to D$ sends $G(C)$ to $G(D)$.
2. Let $G$ and $H$ be groups. Show that the maps of bialgebras $K[G] \to K[H]$ correspond to the homomorphisms $G \to H$.
:::

::: exercise exr:hpfm-functions {level=2}
Let $M$ be a finite monoid.

1. Show that $K^M$ with $\Delta(f)(m, n) = f(mn)$ and $\varepsilon(f) = f(1)$ is a bialgebra.
2. Find its group-like elements. Deduce that $M$ has at most $|M|$ homomorphisms to $K$ with its multiplication.
:::

::: exercise exr:hpfm-matrices {level=2}
Let $n \ge 2$. Show that $M_n(K)$ has no bialgebra structure.
:::

::: exercise exr:hpfm-matrix-functions {level=2}
Let $A = K[x_{ij}]$ be the polynomial algebra in $n^2$ variables.

1. Show that $\Delta(x_{ij}) = \sum_k x_{ik} \otimes x_{kj}$ and $\varepsilon(x_{ij}) = \delta_{ij}$ make $A$ a bialgebra.
2. Show that $\det(x_{ij})$ is group-like. Deduce that $A$ is not a Hopf algebra.
:::

::: exercise exr:hpfm-sl2 {level=2}
Let $A = K[a, b, c, d] / (ad - bc - 1)$, with the coproduct of @exr:hpfm-matrix-functions for the matrix with the rows $(a, b)$ and $(c, d)$. Show that $A$ is a bialgebra, find $S$ on the generators, and check @eq:hpfm-antipode.
:::

::: exercise exr:hpfm-dimension-two {level=2}
Let $H$ be a Hopf algebra of dimension 2 over $\mathbb{C}$. Show that $H \cong \mathbb{C}[\mathbb{Z}/2]$. (The kernel of $\varepsilon$ is an ideal of dimension 1. Take $x$ in it, and write $\Delta(x)$ with one unknown number.)
:::

::: exercise exr:hpfm-lean {level=2 lean=true}
In the proof of @thm:hpfm-antipode the maps $L$ and $R$ are inverses of $\mu$ under convolution. Take this as given and prove $S(xy) = S(y) S(x)$ in Lean. In Mathlib `toConv f` is the linear map $f$ as an element of the convolution algebra.

```lean
import Mathlib.RingTheory.HopfAlgebra.Convolution

open HopfAlgebra LinearMap TensorProduct WithConv

example {K H : Type*} [Field K] [Ring H] [HopfAlgebra K H]
    (hL : toConv (antipode K ∘ₗ mul' K H) * toConv (mul' K H) = 1)
    (hR : toConv (mul' K H) * toConv (mul' K H ∘ₗ
      map (antipode K) (antipode K) ∘ₗ (TensorProduct.comm K H H).toLinearMap) = 1)
    (x y : H) : antipode K (x * y) = antipode K y * antipode K x := by
  sorry
```
:::

::: exercise exr:hpfm-grouplike-taft {level=3}
Show that the group-like elements of $H_{n, q}$ are $1, g, \dots, g^{n - 1}$.
:::

::: exercise exr:hpfm-frobenius-unique {level=3}
Let $A$ be a Frobenius algebra with the form $\tau$. Show that there is only one coproduct as in part 3 of @thm:hpfm-frobenius.
:::

::: exercise exr:hpfm-sub-bialgebra {level=3}
Let $H$ be a Hopf algebra, and let $B \subseteq H$ be a finite-dimensional subalgebra with $\Delta(B) \subseteq B \otimes B$. Show that $S(B) \subseteq B$, so $B$ is a Hopf algebra. Which statement about groups is this for $H = K[G]$?
:::

::: exercise exr:hpfm-commutative-pictures {level=4 source=kassel1995}
Let $H$ be a Hopf monoid in a symmetric monoidal category with $\mu \circ \sigma = \mu$. Prove $S \circ S = 1_H$ by a chain of pictures, without elements. State the dual result, and explain why it needs no new proof.
:::

## Talk about it

- Teach it: explain to a friend why a set can be copied in one way only, and why a vector space has many coproducts. Use the two sides of a coin, first as a set and then as basis vectors.
- A group can be given by a product and a unit, and the inverse is then a property. Which parts of a Hopf algebra are data, and which are properties?
- Project: extend the Go package so that it finds the antipode of a bialgebra from the shear map. Test it on the monoid algebras of all monoids with 3 elements.
