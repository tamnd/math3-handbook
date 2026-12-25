---
title: Exercises
---

::: exercise exr:mcc-set-sum {level=1}
Show that $(\mathsf{Set}, +, \varnothing)$ is a monoidal category, where $A + B = (\{0\} \times A) \cup (\{1\} \times B)$. Write the associator and the unitors on elements, and check the triangle on the elements of $(A + \varnothing) + B$.
:::

::: exercise exr:mcc-set-monoid {level=1}
On $M = \{0, 1, 2\}$, let $\mu(a, b) = \max(a, b)$ and $\eta(\ast) = 0$. Check the three equations of @def:mcc-monoid-object in $(\mathsf{Set}, \times, 1)$ on elements. Then show that $\mu(a, b) = \min(a, b)$ with $\eta(\ast) = 0$ fails one of them.
:::

::: exercise exr:mcc-set-hom {level=1}
In the cartesian closed category $\mathsf{Set}$, show that $B^1 \cong B$, $1^A \cong 1$ and $B^{\varnothing} \cong 1$. How many elements does $B^A$ have when $|A| = 2$ and $|B| = 3$? Find $\operatorname{ev}(g, 1)$ for the map $g$ with $g(0) = 2$ and $g(1) = 0$.
:::

::: exercise exr:mcc-discrete {level=1}
Let $(M, \cdot, e)$ be a monoid. Show that the discrete category on $M$ with $m \otimes n = m \cdot n$ and $I = e$ is a strict monoidal category. Show that a braiding on it exists exactly when $M$ is commutative, and that it is then unique.
:::

::: exercise exr:mcc-set-pentagon {level=2}
In $(\mathsf{Set}, \times, 1)$, let $\alpha$ be the map $((a, b), c) \mapsto (a, (b, c))$. Prove that $\alpha$ is natural, and that it is the only natural transformation from $(- \times -) \times -$ to $- \times (- \times -)$. Hint: find the component at three sets with one element, and use the maps from a set with one element. Deduce the pentagon in the same way.
:::

::: exercise exr:mcc-matrix-algebra {level=2}
Let $M_2(K)$ be the space of $2 \times 2$ matrices, with the basis of the matrix units $E_{ij}$. Find the linear map $\mu \colon M_2(K) \otimes M_2(K) \to M_2(K)$ of matrix multiplication on the basis $E_{ij} \otimes E_{kl}$, and the map $\eta \colon K \to M_2(K)$. Check the unit laws of @def:mcc-monoid-object on the basis.
:::

::: exercise exr:mcc-cat-ccc {level=2}
Show that $\mathsf{Cat}$ is cartesian closed, with $\mathcal{B}^{\mathcal{A}} = [\mathcal{A}, \mathcal{B}]$. Define $\operatorname{ev} \colon [\mathcal{A}, \mathcal{B}] \times \mathcal{A} \to \mathcal{B}$ on objects and on morphisms, and check that it is a functor by the interchange law (@thm:fnt-interchange). For a functor $F \colon \mathcal{X} \times \mathcal{A} \to \mathcal{B}$, define $\hat{F}$.
:::

::: exercise exr:mcc-sign-unique {level=2}
Let $c$ be a nonzero element of $K$. On graded vector spaces, let $\sigma_{V, W}(v \otimes w) = c^{|v| |w|} \, w \otimes v$ for homogeneous $v$ and $w$. Show that $\sigma$ is a natural isomorphism, and that the hexagons hold exactly when $c^2 = 1$. Hint: the degrees add modulo $2$.
:::

::: exercise exr:mcc-zero-initial {level=2}
Let $\mathcal{C}$ be a cartesian closed category with an initial object $0$. Prove directly from @eq:mcc-closed that $0 \times X$ is initial for each $X$. Deduce that each morphism $f \colon X \to 0$ is an isomorphism.
:::

::: exercise exr:mcc-prove-vect-closed {level=3}
Prove @thm:mcc-vect-closed for finite-dimensional spaces with bases. Let $\dim U = m$, $\dim V = n$ and $\dim W = p$. Show that the matrix of $h \colon U \otimes V \to W$ is a $p \times m n$ matrix, that the matrix of $\varphi(h) \colon U \to \operatorname{Hom}(V, W)$ is a $p n \times m$ matrix, and that $\varphi$ moves the entries of one to the other.
:::

::: exercise exr:mcc-prove-set-ccc {level=3}
Prove @thm:mcc-set-ccc from @def:mcc-cartesian-closed. For $f \colon X \times A \to B$, show that $\hat{f}(x)(a) = f(x, a)$ satisfies @eq:mcc-transpose, and that it is the only map that does.
:::

::: exercise exr:mcc-prove-presheaf {level=3}
Complete the proof of @thm:mcc-presheaf-ccc. Show that $G^F$ is a presheaf, that $\operatorname{ev}$ is natural, that $\hat{h}$ and $\check{g}$ are natural transformations, and that they are inverse to each other. Then find $G^F$ when $\mathcal{C}$ is the category $0 \to 1$ with one morphism that is not an identity.
:::

::: exercise exr:mcc-prove-monads {level=3}
Show that a morphism of monoid objects $\theta \colon (T, \mu, \eta) \to (T', \mu', \eta')$ in $([\mathcal{C}, \mathcal{C}], \circ, 1_{\mathcal{C}})$ is a natural transformation with $\theta_X \circ \mu_X = \mu'_X \circ T'(\theta_X) \circ \theta_{T(X)}$ and $\theta_X \circ \eta_X = \eta'_X$. For monoids $M$ and $N$, show that each homomorphism $M \to N$ gives such a morphism from $M \times -$ to $N \times -$.
:::

::: exercise exr:mcc-prove-distributive {level=3}
Prove @prop:mcc-distributive with the Yoneda lemma. Find bijections, natural in $X$,
$$ \mathcal{C}((A + B) \times C, X) \cong \mathcal{C}(A \times C, X) \times \mathcal{C}(B \times C, X) \cong \mathcal{C}((A \times C) + (B \times C), X) , $$
and check that their composite comes from the morphism of the statement.
:::

::: exercise exr:mcc-coherence {level=4 source=maclane1963natural}
Prove the first part of @thm:mcc-coherence for words without $I$. Show that two paths of steps by $\alpha$ from a word to the right bracketed word give the same morphism. Use induction on a measure of the word that each step lowers. Use the pentagon for overlapping steps.
:::

::: exercise exr:mcc-lambek-scott {level=4 source=lambek1986}
Let $\mathcal{T}$ be the category whose objects are the types of @sec:mcc-lambda and whose morphisms $A \to B$ are the terms $x : A \vdash t : B$ up to the equations. Show that $\mathcal{T}$ is cartesian closed, with $B^A = A \to B$. Then show that the interpretation $[-]$ in a cartesian closed category $\mathcal{C}$ is the only functor $\mathcal{T} \to \mathcal{C}$ that keeps the structure and takes the chosen values on the base types.
:::

::: exercise exr:mcc-compute {level=2 compute=true}
With the package `monoidal`, take random matrices $a$, $b$ and $c$ with small rational entries and sizes up to $3 \times 3$. Check the naturality $\alpha \circ ((a \otimes b) \otimes c) = (a \otimes (b \otimes c)) \circ \alpha$ with `Kron`, `Mul` and `Assoc`, the naturality of the swap with `Natural`, and the pentagon and the hexagons for random graded dimensions. Then check $|Z^{X \times Y}| = |(Z^Y)^X|$ for all sets with at most $3$ elements, with `Curry`.
:::

::: exercise exr:mcc-lean {level=2 lean=true}
In Mathlib a monoidal closed category has the internal hom `ihom A`, a right adjoint of `tensorLeft A`, the functor $A \otimes -$, and `ihom.adjunction A` is the adjunction. Prove the bijection of @eq:mcc-closed in this form.

```lean
import Mathlib.CategoryTheory.Monoidal.Closed.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [MonoidalClosed C] (A X Y : C) :
    (A ⊗ X ⟶ Y) ≃ (X ⟶ (ihom A).obj Y) := by
  sorry
```
:::

::: lean exr:mcc-lean
:::

## Talk about it

- The associator of $\mathsf{Set}$ is "obvious", yet the definition asks for it as data. Discuss what goes wrong if a book identifies $(A \times B) \times C$ with $A \times (B \times C)$ as sets.
- The phrase "a monad is a monoid in the category of endofunctors" is a known joke. Explain it to a friend who knows monoids and the list monad, and say what each word means.
- A small project: with the package `monoidal`, build the braid of three strands $s_1 s_2 s_1$ as a product of braidings on $V \otimes V \otimes V$ for the sign rule, and compare it with $s_2 s_1 s_2$.
