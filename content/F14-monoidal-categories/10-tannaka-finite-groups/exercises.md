---
title: Exercises
---

::: exercise exr:tnfg-cyclic-three {level=1}
Describe $\operatorname{End}(\omega)$ for $\mathbb{Z}/3$ over $\mathbb{C}$ by triples of numbers. Which element of $\mathbb{C}[\mathbb{Z}/3]$ belongs to $(1, 0, 0)$? Which triples are tensor automorphisms?
:::

::: exercise exr:tnfg-klein {level=1}
Find all tensor automorphisms for $\mathbb{Z}/2 \times \mathbb{Z}/2$ over $\mathbb{C}$ with the method of @sec:tnfg-opening.
:::

::: exercise exr:tnfg-trivial {level=1}
Let $f \colon H \to G$ be the trivial homomorphism. Describe $f^*$. For which $G$ is it full, and for which $H$ is each $W$ a quotient of some $f^* V$?
:::

::: exercise exr:tnfg-modular {level=2}
Let $K$ have the characteristic $p$, let $G = \mathbb{Z}/p$ with the generator $g$, and $x = g - 1$.

1. Show $K[G] = K[x]/(x^p)$ and $\Delta(x) = x \otimes 1 + 1 \otimes x + x \otimes x$.
2. For $p = 2$ solve $\Delta(a) = a \otimes a$, $\varepsilon(a) = 1$ for $a = \alpha + \beta x$.
:::

::: exercise exr:tnfg-not-natural {level=2}
Let $K = \mathbb{C}$ and $\theta_V(v) = \dim(V) \, v$. Show that this family satisfies @eq:tnfg-tensor and not @eq:tnfg-natural.
:::

::: exercise exr:tnfg-center {level=2}
Find the natural endomorphisms of the identity functor of $\operatorname{Rep}_K(G)$. Show that the monoidal ones are the elements of the center of $G$.
:::

::: exercise exr:tnfg-minus-one {level=2}
Which algebra is $\omega_{-1}(K^{\mathbb{Z}/2})$ for $K = \mathbb{Q}$ and for $K = \mathbb{C}$? In which case is $\omega_{-1} \cong \omega$?
:::

::: exercise exr:tnfg-abelianization {level=2}
Let $K = \mathbb{C}$. Show that the isomorphism classes of the lines in $\operatorname{Rep}_K(G)$ form a finite group under $\otimes$, and that this group determines $G/[G, G]$ up to isomorphism. What do you get for $S_3$?
:::

::: exercise exr:tnfg-count {level=2}
How many strong monoidal functors $F \colon \operatorname{Rep}_K(S_3) \to \operatorname{Rep}_K(\mathbb{Z}/2)$ satisfy $\omega_H \circ F = \omega_G$ as monoidal functors? How many are there up to monoidal isomorphism?
:::

::: exercise exr:tnfg-alpha-p {level=2}
Show that $1$ is the only group-like element of the Hopf algebra $K[y]/(y^p)$ in part 1 of @ex:tnfg-not-group.
:::

::: exercise exr:tnfg-infinite {level=2}
Let $K$ be algebraically closed. A representation $V$ of $\mathbb{Z}$ is a space with one invertible map $T$, and $V$ is the sum of the spaces $V_\lambda$ on which $T - \lambda$ is nilpotent. Let $\theta_V$ be $\lambda$ on $V_\lambda$. Show that $\theta$ is a tensor automorphism of the forgetful functor and not the action of an integer.
:::

::: exercise exr:tnfg-determines {level=2}
Let $K$ be algebraically closed, and let $F \colon \operatorname{Rep}_K(G) \to \operatorname{Rep}_K(H)$ be a $K$-linear braided equivalence for the flips. Show that $G \cong H$.
:::

::: exercise exr:tnfg-lean {level=2 lean=true}
Fill the gaps with `MonoidAlgebra.isGroupLikeElem_iff_mem_range_of` and the theorem of Tannaka in Mathlib, `TannakaDuality.FiniteGroup.equiv`.

```lean
import Mathlib.RepresentationTheory.Tannaka
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra

open CategoryTheory TannakaDuality
universe u

example {K G : Type*} [Field K] [Group G] (a : MonoidAlgebra K G)
    (h : IsGroupLikeElem K a) : ∃ g, MonoidAlgebra.of K G g = a := by
  sorry

noncomputable example {K G H : Type u} [Field K]
    [Group G] [Finite G] [Group H] [Finite H]
    (e : Aut (FiniteGroup.forget K G) ≃* Aut (FiniteGroup.forget K H)) :
    G ≃* H :=
  sorry
```
:::

::: exercise exr:tnfg-subcategories {level=3}
Let $N$ and $N'$ be normal subgroups of $G$. Which normal subgroups belong to $\mathcal{D}_N \cap \mathcal{D}_{N'}$ and to the smallest category as in @prop:tnfg-normal that contains $\mathcal{D}_N$ and $\mathcal{D}_{N'}$?
:::

::: exercise exr:tnfg-faithful {level=3}
Let $V$ be a representation of $G$ on which only $1$ acts as the identity. Show that each irreducible representation of $G$ is isomorphic to a subrepresentation of some $V^{\otimes n}$ with $n \geq 0$.
:::

::: exercise exr:tnfg-g-sets {level=3}
Let $K$ be algebraically closed. For a finite set $X$ with an action of $G$ the functions $K^X$ with $(gf)(x) = f(g^{-1} x)$ are a commutative algebra in $\operatorname{Rep}_K(G)$. Which commutative algebras $B$ in $\operatorname{Rep}_K(G)$ arise in this way? What are the homomorphisms of such algebras?
:::

::: exercise exr:tnfg-sweedler {level=3}
Let $K$ have a characteristic different from 2, and let $H$ be Sweedler's algebra (@ex:hpfm-sweedler). Find the indecomposable direct summands of the left module $H$. Then show that $\operatorname{Aut}^{\otimes}(\omega)$ for $\mathsf{mod}_H$ has two elements. Why is there no monoidal equivalence $\mathsf{mod}_H \to \operatorname{Rep}_K(G)$ that respects the forgetful functors?
:::

::: exercise exr:tnfg-all-fibre {level=3}
Let $K$ have a characteristic different from 2. Show that each fibre functor $\omega'$ on $\operatorname{Rep}_K(\mathbb{Z}/2)$ is isomorphic to some $\omega_d$. Start with a vector $l \neq 0$ in $\omega'(L)$.
:::

::: exercise exr:tnfg-quaternions {level=3}
Let $K$ have a characteristic different from 2, and $G = \mathbb{Z}/2 \times \mathbb{Z}/2$. Each $V$ is the sum of the parts $V_{ij}$ on which $(1, 0)$ acts by $(-1)^i$ and $(0, 1)$ by $(-1)^j$. Let $\omega'$ be the forgetful functor with $\varphi(v \otimes w) = (-1)^{jk} v \otimes w$ for $v \in V_{ij}$ and $w \in W_{kl}$. Show that $\omega'$ is a fibre functor, that $\omega'(K^G)$ is a matrix algebra, and that $\omega' \not\cong \omega$.
:::

::: exercise exr:tnfg-cyclic-fibre {level=4 source=delignemilne1982}
Let $K$ contain a primitive $n$-th root of unity. Show that the isomorphism classes of fibre functors on $\operatorname{Rep}_K(\mathbb{Z}/n)$ correspond to the elements of $K^\times / (K^\times)^n$. Which algebra is $\omega'(K^{\mathbb{Z}/n})$?
:::

## Talk about it

- Teach it: explain with @fig:tnfg-evaluate why one vector of one representation decides the whole family.
- A friend says: the character table of $G$ is all that one can know about $G$ from its representations. What do you answer?
- Project: use the package `tannaka` for $D_4$ and $Q_8$ over $\mathbb{F}_5$. How does the program see the difference?
