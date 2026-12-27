---
title: Solutions
---

## Check yourself

::: answer chk:rgpv-opening
1. The dual basis is $e'^1 = \frac{1}{2} e^1$, $e'^2 = e^2$. So $2 e_1 \otimes \frac{1}{2} e^1 + e_2 \otimes e^2 = u$.
2. The element $u$ becomes the identity matrix. The tensor $e_1 \otimes e^2$ is $v \mapsto e^2(v) \, e_1$. Its matrix has a $1$ in row 1 and column 2, and it sends $e_2$ to $e_1$.
3. It is $n \cdot 1$ for $n = \dim V$. This is the trace of the identity.
:::

::: answer chk:rgpv-duals
1. It is $(f^{-1})^*$, since $f^* (f^{-1})^* = (f^{-1} f)^* = 1$, and the same for the other order.
2. The functors $X \otimes -$ and $- \otimes X^*$, by @thm:rgpv-dual-adjunction. Their left adjoints are $X^* \otimes -$ and $- \otimes X$.
3. Each one is a pair of nested arcs, and the dual is $X^* \otimes X^*$.
:::

::: answer chk:rgpv-dualizable
1. The free ones, $\mathbb{Z}^r$, since a finitely generated projective module over $\mathbb{Z}$ is free.
2. The relation $S^*$ sends $y$ to all $x$ with $S(x) = y$. This is a map exactly if $S$ is a bijection.
3. In @eq:rgpv-functor-dual: $\operatorname{ev}^F$ needs $\varphi_0^{-1}$ and $\operatorname{coev}^F$ needs $\varphi_{X, X^*}^{-1}$. The same holds for $G$.
:::

::: answer chk:rgpv-closed
1. The right exactness. By part 1 of @prop:rgpv-exact the left dual gives that $V \otimes -$ is left exact, and by part 2 the right dual gives the other half.
2. The object $\mathbb{Z}/2$ has no dual, and $\operatorname{End}(\mathbb{Z}) = \mathbb{Z}$ is not a field. The unit $\mathbb{Z}$ is not simple, since it contains $2 \mathbb{Z}$.
3. For all $n \geq 1$. The functor $\operatorname{Hom}(K^n, W) \cong W^n$ is exact and faithful.
:::

::: answer chk:rgpv-compact
1. The definition of $\Omega$. The sum over an infinite basis is not an element of $H \otimes H$.
2. No, only the finite-dimensional ones. The dual of an odd line is an odd line.
3. Finite numbers of circles. The monoid of scalars is $(\mathbb{N}, +)$.
:::

::: answer chk:rgpv-trace
1. $\dim_r V = 1 + \zeta + \zeta^2 = 0$ and $\dim_l V = 1 + \zeta^2 + \zeta^4 = 0$.
2. $d(0) = 1$ and $d(1) = -1$.
3. Let $u \colon X \to Y$ be an isomorphism. Then $\dim_r X = \operatorname{tr}_r(u^{-1} u) = \operatorname{tr}_r(u u^{-1}) = \dim_r Y$.
:::

::: answer chk:rgpv-temperley-lieb
1. It is $\delta \, e_2 e_1 e_3 e_2$. The word $e_2 e_1 e_3 e_2$ is normal with the blocks $e_2 e_1$ and $e_3 e_2$.
2. There are $6$ points on the edge, so there are $C_3 = 5$ matchings.
3. It is $\delta$. The two closing strands join the upper arc and the lower arc to one circle.
:::

## Exercises

::: solution exr:rgpv-matrices
Order the basis of $V^* \otimes V \otimes V^*$ as $e^i \otimes e_j \otimes e^k$, with the last index fastest. Then
$$ \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 0 & 1 \end{pmatrix}^{\mathsf T} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$
The first factor is $\operatorname{ev} \otimes 1_{V^*}$ and the second one $1_{V^*} \otimes \operatorname{coev}$.
:::

::: solution exr:rgpv-super-dimension
By @eq:rgpv-super $\dim V = 2 - 3 = -1$, so $\dim(V \otimes V) = 1$ by @prop:rgpv-trace-rules. There are $4 + 9 = 13$ even and $6 + 6 = 12$ odd basis tensors, and $13 - 12 = 1$. The trace of the map is $2 - (-3) = 5$.
:::

::: solution exr:rgpv-circle
With the relations, $e_1 e_3 e_2 e_1 e_3 = e_3 (e_1 e_2 e_1) e_3 = e_3 e_1 e_3 = \delta \, e_1 e_3$. In the picture one circle appears, which goes through both lower arcs of the upper factor. For the square, $e_1^2 e_3^2 = \delta^2 e_1 e_3$, with two circles.
:::

::: solution exr:rgpv-one-zigzag
*Part 1.* Let $\operatorname{coev}(1) = 1 \otimes d$ and $\operatorname{ev}(x \otimes 1) = \lambda(x)$ with $d \in K^2$ and a functional $\lambda$ on $K^2$ with $\lambda(d) = 1$. The first composite is multiplication by $\lambda(d) = 1$. The second one is $x \mapsto \lambda(x) \, d$. It has rank 1, so it is not the identity of $K^2$.

*Part 2.* The picture of $e e$ is one strand with four turns. In the order from left to right it uses $D \otimes X \otimes D \otimes X \otimes D$. By the interchange law we can do both coevaluations first and then the evaluation of the factors 3 and 4. The factors 2 to 4 then contain the first zigzag for the strand 4. We replace it by $1_X$, and one coevaluation and one evaluation are left. They give $e$.
:::

::: solution exr:rgpv-invertible
The morphism $\varphi \colon X \to X$ is a composite of isomorphisms. By the interchange law
$$ (1_X \otimes \operatorname{ev}) \circ (c \otimes 1_X) = (1_X \otimes p) \circ (c \otimes 1_X) \circ \varphi^{-1} = 1_X . $$
So the first equation of @eq:rgpv-zigzag holds. By @exr:rgpv-one-zigzag the second composite $e = (\operatorname{ev} \otimes 1_Y) \circ (1_Y \otimes c)$ is an idempotent. It is also an isomorphism, since $\operatorname{ev}$ and $c$ are isomorphisms. From $e e = e$ we get $e = 1_Y$. The hypothesis is symmetric in $X$ and $Y$, with $p^{-1}$ and $c^{-1}$ as the two isomorphisms. So $X$ is a left dual of $Y$, which says that $Y$ is a right dual of $X$.
:::

::: solution exr:rgpv-relation
*Part 1.* Start with $y$, guess $x$, and keep the case $x < y$. So $2$ is related to $1$, and $3$ to $1$ and $2$. This is the relation "$>$".

*Part 2.* The trace starts with $\ast$, goes to a pair $(x, x)$, then to $(x', x)$ with $(x, x') \in R$, and the evaluation needs $x' = x$. So $\operatorname{tr} R$ is not empty exactly if $(x, x) \in R$ for some $x$. For $R = 1_X$ this says that $\dim X$ is the identity of $\{\ast\}$ for $X \neq \emptyset$, and $\dim \emptyset$ is the empty relation.
:::

::: solution exr:rgpv-retract
Let $p = i r \colon X \to X$. Then $p p = p$, so $p^* p^* = p^*$. Let $p^* = i' r'$ with $r' \colon X^* \to D$, $i' \colon D \to X^*$ and $r' i' = 1_D$. We put
$$ \operatorname{ev}_Y = \operatorname{ev}_X \circ (i' \otimes i) \colon D \otimes Y \to I , \qquad \operatorname{coev}_Y = (r \otimes r') \circ \operatorname{coev}_X \colon I \to Y \otimes D . $$
In the first zigzag $i' r' = p^*$ appears between the two turns. By @eq:rgpv-slide $\operatorname{ev}_X \circ (p^* \otimes 1) = \operatorname{ev}_X \circ (1 \otimes p)$. So the zigzag is $r \circ p \circ i = r i r i = 1_Y$. In the second one $i r = p$ appears between the turns, and by @eq:rgpv-mate the zigzag is $r' \circ p^* \circ i' = r' i' r' i' = 1_D$.
:::

::: solution exr:rgpv-representation
The zigzag equations hold for the spaces. We must show that $\operatorname{ev}$ and $\operatorname{coev}$ are maps of representations. First, $\operatorname{ev}(\rho^*(g) \alpha \otimes \rho(g) v) = \alpha(\rho(g^{-1}) \rho(g) v) = \alpha(v)$. For a basis $e_i$ the vectors $\rho(g) e_i$ are a basis, and its dual basis is $\rho^*(g) e^i$, since $(\rho^*(g) e^i)(\rho(g) e_j) = e^i(e_j)$. The element $u$ does not depend on the basis, so $\sum_i \rho(g) e_i \otimes \rho^*(g) e^i = \operatorname{coev}(1)$. By definition $\rho^*(g) \alpha = \alpha \circ \rho(g^{-1})$, so $\rho^*(g)$ is the mate of $\rho(g^{-1})$ in $\mathsf{Vect}_K$.
:::

::: solution exr:rgpv-rank
With the idempotents $(1, 0)$ and $(0, 1)$ each $R$-module is $M = V_1 \times V_2$ with a vector space $V_i$ over $K_i$. It is finitely generated exactly if both dimensions $r_1$ and $r_2$ are finite. Then it is a direct summand of $R^n$ for $n = \max(r_1, r_2)$, so it is projective. A basis of $V_1$ and one of $V_2$ give a dual basis of $M$, and $\dim M = \sum_i \varphi_i(x_i) = (r_1 \cdot 1, r_2 \cdot 1)$. If both fields have the characteristic $0$, this pair determines $r_1$ and $r_2$ and so $M$. If one of them has the characteristic $\ell > 0$, then $r$ and $r + \ell$ give the same element, and $\dim M$ does not determine $M$.
:::

::: solution exr:rgpv-swap-trace
The turns of $X \otimes X$ are nested. In $\operatorname{tr}_r(h)$ the inner loop is the one of the second factor, and inside the outer loop it gives $P(h)$. So $\operatorname{tr}(h) = \operatorname{tr}(P(h))$. By @eq:rgpv-symmetric-turns, a hexagon and the naturality of $\sigma$,
$$ \begin{aligned} P(\sigma_{X, X}) &= (1_X \otimes \operatorname{ev}_X) \circ (1_X \otimes \sigma_{X, X^*}) \circ (\sigma_{X, X} \otimes 1_{X^*}) \circ (1_X \otimes \operatorname{coev}_X) \\ &= (1_X \otimes \operatorname{ev}_X) \circ \sigma_{X, X \otimes X^*} \circ (1_X \otimes \operatorname{coev}_X) = (1_X \otimes \operatorname{ev}_X) \circ (\operatorname{coev}_X \otimes 1_X) = 1_X . \end{aligned} $$
So $\operatorname{tr}(\sigma_{X, X}) = \operatorname{tr}(1_X) = \dim X$. For a super vector space only the tensors $e_i \otimes e_i$ contribute. They are even, and $\sigma$ multiplies them by $(-1)^{\lvert e_i \rvert}$. The sum is $p - q$.
:::

::: solution exr:rgpv-cyclic-trace
*Part 1.* Let $P$ close the last strand as in @exr:rgpv-swap-trace, with the other strands on its left. The factor $c_{n-1} \otimes 1_X$ does not touch the last strand. So $P(c_n) = c_{n-1} \circ (1 \otimes P(\sigma_{X, X})) = c_{n-1}$, and $\operatorname{tr}(c_n) = \operatorname{tr}(c_{n-1}) = \dots = \operatorname{tr}(c_1) = \dim X$.

*Part 2.* The permutation permutes the basis tensors $e_{i_1} \otimes \dots \otimes e_{i_n}$, and the trace is the number of fixed ones as an element of $K$. A tensor is fixed exactly if $i$ is constant on each cycle. So the trace is $(\dim X)^k$.
:::

::: solution exr:rgpv-ev-epi
If $\operatorname{ev}_X$ or $\operatorname{coev}_X$ were $0$, then the first zigzag would give $1_X = 0$, so $X = 0$. The image of $\operatorname{ev}_X$ is a subobject of $I$ and not $0$, so it is $I$, and $\operatorname{ev}_X$ is an epimorphism. The kernel of $\operatorname{coev}_X$ is a subobject of $I$ and not $I$, so it is $0$, and $\operatorname{coev}_X$ is a monomorphism. Now let $X \otimes Y = 0$ and $X \neq 0$. By @prop:rgpv-exact $\operatorname{ev}_X \otimes 1_Y \colon X^* \otimes X \otimes Y \to Y$ is an epimorphism. Its source is $0$, so $Y = 0$.
:::

::: solution exr:rgpv-normal-form
*Part 1.* The last letter is the highest one, so the upper points $q$ and $q + 1$ are joined. We use induction on the number of blocks. Let $w = v \, (e_i \cdots e_q)$, where $v$ is empty or has the last letter $e_{q'}$ with $q' < q$. The block sends each upper point $k$ with $q + 2 \leq k \leq i + 1$ to the place $k - 2$, and each $k > i + 1$ straight down. The word $v$ has only letters $e_l$ with $l < i$, so all strands at places greater than $i + 1$ stay straight. If $w$ joins $k$ and $k + 1$ with $k > q$, then $q + 2 \leq k \leq i$, and $v$ joins the upper points $k - 2$ and $k - 1$. So $v$ is not empty, and by induction $k - 2 \leq q' < q$. This is a contradiction.

*Part 2.* The strands $t + 1, \dots, n$ go straight down, so we look at the first $t$ places. As in the proof of @thm:rgpv-temperley-lieb we remove the arc of $j$ and $j + 1$ and bend the strand at the lower point $t$ up on the right. This gives a matching $d_0$ from $t - 1$ to $t - 1$ with $d = (d_0 \otimes 1) \, e_{t-1} \cdots e_j$. We claim that the normal word of $d_0$ is empty or has a last letter $e_q$ with $q < j$. Then the product is a normal word, and it is the one of $d$, since the normal words are a basis. Suppose $q \geq j$. By part 1 $d_0$ joins the upper points $q$ and $q + 1$. If $q + 1 \leq t - 2$, then $d$ joins the upper points $q + 2$ and $q + 3$, against the choice of $j$. If $q + 1 = t - 1$, then $d$ joins the upper point $t$ to the lower point $t$, against the choice of $t$. This proves the claim. For the other blocks we do the same with $d_0$, until all strands are straight.

*Part 3.* Here $t = 5$ and $j = 2$, so the last block is $e_4 e_3 e_2$. In $d_0$ the upper points $1, 2$ and the lower points $2, 3$ are joined, the upper point $3$ goes to the lower point $1$, and the upper point $4$ goes straight down. So $t = 3$ and $j = 1$, with the block $e_2 e_1$. After it all strands are straight. The word is $(e_2 e_1)(e_4 e_3 e_2)$.
:::

::: solution exr:rgpv-form
*The functor.* Let $d$ be a matching from $m$ to $n$. The entry of $F(d)$ at the indices $i_1, \dots, i_m$ of the source and $j_1, \dots, j_n$ of the target is a product over the strands. A strand from above to below gives $1$ if its two indices are equal and $0$ if not. An upper arc of the places $k < l$ gives $B_{i_k i_l}$, and a lower arc of $k < l$ gives $C_{j_k j_l}$. This is well defined, and $F(d \otimes d') = F(d) \otimes F(d')$.

*Layers.* Take the arcs of joined neighbours away one after the other. So each matching is a composite of layers $1 \otimes \operatorname{ev} \otimes 1$ and then of layers $1 \otimes \operatorname{coev} \otimes 1$, without circles. So it is enough to show $F(l \circ d) = F(l) \circ F(d)$ for one layer $l$. If $l$ contains $\operatorname{coev}$, then $l \circ d$ has one more lower arc, and the formula gives the claim.

Let $l$ contain $\operatorname{ev}$ at the lower places $k$ and $k + 1$ of $d$. If these two are joined, then a circle appears, and the factor is $\sum_{x, y} C_{xy} B_{xy} = \delta$. If not, two strands become one. We sum over their indices $x$ at $k$ and $y$ at $k + 1$. Since strands do not cross, these cases are left, with $B C = C B = 1$:

- Two lower arcs from $k$ to $r < k$ and from $k + 1$ to $s > k + 1$: $\sum C_{r x} B_{xy} C_{y s} = C_{rs}$.
- Two lower arcs to $r' < r < k$, where $k$ is joined to $r$: $\sum C_{r x} B_{xy} C_{r' y} = C_{r' r}$.
- Two lower arcs to $s > s' > k + 1$, where $k$ is joined to $s$: $\sum C_{x s} B_{xy} C_{y s'} = C_{s' s}$.
- One strand from above at the index $u$ and one lower arc: $\sum B_{uy} C_{ys}$ or $\sum C_{rx} B_{xu}$, which is $1$ for equal indices and $0$ if not.
- Two strands from above: $B_{u u'}$, an upper arc.

In each case the result is the factor of the new strand. Here $r$, $s$ and the other letters stand for the places and for the indices there. So $F$ is a strict monoidal functor.

*The value of the circle.* For $B = \begin{pmatrix} 0 & 1 \\ -q^{-1} & 0 \end{pmatrix}$ we have $C = \begin{pmatrix} 0 & -q \\ 1 & 0 \end{pmatrix}$ and $\delta = -q - q^{-1}$.
:::

::: solution exr:rgpv-idempotent
Let $a$ be the coefficient of $1$ in $p$. Each matching $w \neq 1$ is a product of the $e_i$ with some last letter $e_i$, so $w p = 0$. Thus $p p = a p$. From $p p = p \neq 0$ we get $a = 1$.

For $n = 2$ let $p = 1 + x e_1$. Then $e_1 p = (1 + x \delta) \, e_1$. So $p = 1 - \delta^{-1} e_1$, and $p$ exists exactly if $\delta \neq 0$.

For $n = 3$ let $p = 1 + x_1 e_1 + x_2 e_2 + y_1 e_1 e_2 + y_2 e_2 e_1$. Then
$$ e_1 p = (1 + \delta x_1 + y_2) \, e_1 + (x_2 + \delta y_1) \, e_1 e_2 , \qquad e_2 p = (1 + \delta x_2 + y_1) \, e_2 + (x_1 + \delta y_2) \, e_2 e_1 . $$
All four coefficients are $0$ exactly if $y_1 = y_2 = y$ and $x_1 = x_2 = - \delta y$ with $(\delta^2 - 1) \, y = 1$. So $p$ exists exactly if $\delta^2 \neq 1$, and
$$ p = 1 - \frac{\delta}{\delta^2 - 1} (e_1 + e_2) + \frac{1}{\delta^2 - 1} (e_1 e_2 + e_2 e_1) . $$
Conversely $e_i p = 0$ gives $p p = p$. The traces of $1$, $e_i$ and $e_1 e_2$ are $\delta^3$, $\delta^2$ and $\delta$. So $\operatorname{tr} p = \delta^3 - \frac{2 \delta^3 - 2 \delta}{\delta^2 - 1} = \delta^3 - 2 \delta$.
:::

::: solution exr:rgpv-braid-check
The test `TestBraidRelation` of the package does this with exact fractions. For $\delta = -A^2 - A^{-2}$ the difference is $0$ each time, and for $\delta = 2$ it is never $0$. By @eq:rgpv-braid-defect the relation holds with $\delta = 2$ exactly if $A^2 + A^{-2} + 2 = (A + A^{-1})^2 = 0$. This means $A^2 = -1$, so $A = \pm i$.
:::

::: solution exr:rgpv-lean
The inverse is @eq:rgpv-inverse, written with whiskers. The sign `⊗≫` composes two morphisms and puts the associators and unitors that are needed between them, and the tactic `monoidal` proves equations between such expressions. In each half `whisker_exchange` moves $f$ past a turn, then one hypothesis removes both boxes, and the last step is a zigzag equation.

```lean
import Mathlib.CategoryTheory.Monoidal.Rigid.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] {A A' B B' : C}
    [ExactPairing A A'] [ExactPairing B B'] (f : A ⟶ B) (f' : A' ⟶ B')
    (hη : η_ A A' ≫ (f ⊗ₘ f') = η_ B B') (hε : (f' ⊗ₘ f) ≫ ε_ B B' = ε_ A A') :
    IsIso f := by
  refine ⟨(λ_ B).inv ≫ η_ A A' ▷ B ⊗≫ A ◁ (f' ▷ B ≫ ε_ B B') ≫ (ρ_ A).hom, ?_, ?_⟩
  · calc
      _ = 𝟙 A ⊗≫ (𝟙_ C ◁ f ≫ η_ A A' ▷ B) ⊗≫ A ◁ (f' ▷ B ≫ ε_ B B') ⊗≫ 𝟙 A := by
        monoidal
      _ = 𝟙 A ⊗≫ η_ A A' ▷ A ⊗≫ A ◁ ((f' ⊗ₘ f) ≫ ε_ B B') ⊗≫ 𝟙 A := by
        rw [whisker_exchange, tensorHom_def']; monoidal
      _ = 𝟙 A := by
        rw [hε]
        calc
          _ = 𝟙 A ⊗≫ (η_ A A' ▷ A ⊗≫ A ◁ ε_ A A') ⊗≫ 𝟙 A := by monoidal
          _ = 𝟙 A := by rw [ExactPairing.evaluation_coevaluation'']; monoidal
  · calc
      _ = 𝟙 B ⊗≫ (η_ A A' ≫ A ◁ f') ▷ B ⊗≫ (A ◁ ε_ B B' ≫ f ▷ 𝟙_ C) ⊗≫ 𝟙 B := by
        monoidal
      _ = 𝟙 B ⊗≫ (η_ A A' ≫ (f ⊗ₘ f')) ▷ B ⊗≫ B ◁ ε_ B B' ⊗≫ 𝟙 B := by
        rw [whisker_exchange, tensorHom_def']; monoidal
      _ = 𝟙 B := by
        rw [hη]
        calc
          _ = 𝟙 B ⊗≫ (η_ B B' ▷ B ⊗≫ B ◁ ε_ B B') ⊗≫ 𝟙 B := by monoidal
          _ = 𝟙 B := by rw [ExactPairing.evaluation_coevaluation'']; monoidal
```
:::
