---
title: Solutions
---

## Check yourself

::: answer chk:cody-opening
1. Four. Now $(x g, y) \sim (x, y)$, so a class is an orbit of $X$ with an element of $Y$, and there are $2 \cdot 2$ of these.
2. We have $(x, h) \sim (x h, 1)$, so each class contains such a pair. The map $(x, h) \mapsto x h$ is constant on classes, so $(x, 1) \sim (x', 1)$ gives $x = x'$.
3. None. The result is the disjoint union of the sets $W(c) \times F(c)$.
:::

::: answer chk:cody-ends
1. The product and the coproduct of the objects $T(c, c)$. There is no condition.
2. The functor $T$ is a set $S$ with a left and a right action of $G$ that commute. The two maps $S \to \prod_{g \in G} S$ are $s \mapsto (g s)_g$ and $s \mapsto (s g)_g$. The end is the set of all $s$ with $g s = s g$ for all $g$.
3. For the sentence that a morphism into $S(b, b')$ is determined by its composites with the $w_a^{b, b'}$. This is how we see that $u$ is a wedge.
:::

::: answer chk:cody-co-yoneda
1. There is no morphism $1 \to 0$, so the pairs are $(1, p)$, $(1, q)$ and $(1, r)$, and nothing is identified. The coend is $F(0)$.
2. The pair $(1_a, h s)$.
3. By rule 1 the set is $\int_x \mathsf{Set}(\mathcal{C}(x, a), S)$. By rule 4 for the constant functor on $\mathcal{C}^{\mathrm{op}}$ with the value $S$ this is $S$. So maps from the coend to $S$ are the same as maps from a point to $S$, and by rule 6 the coend is a point.
:::

::: answer chk:cody-tensor
1. For $w \in W(1)$ and $x \in F(0)$, identify $(w f, x)$ in the first set with $(w, f x)$ in the second one.
2. $\operatorname{tr}(g f) = 3 + 8 = 11$. The matrix $f g$ has the rows $(3, 4)$ and $(6, 8)$, and its trace is $3 + 8 = 11$.
3. Where it goes from the matrix units to all $h$, and in $v_K(\delta_{ij}) = \delta_{ij} z$.
:::

::: answer chk:cody-profunctors
1. A presheaf $P$ on $\mathcal{C}$, and a functor $Q \colon \mathcal{C} \to \mathsf{Set}$. The composite is the set $P \otimes_{\mathcal{C}} Q$, up to the order of the factors.
2. A set with a left action of $G$ and a right action of $H$ that commute.
3. One. Let $g \colon u \to v$, $q \in Q(x, u)$ and $p \in P(v, 1)$. Then $g q \otimes p = q \otimes p g$, so the way through $u$ and the way through $v$ are the same element.
:::

::: answer chk:cody-karoubi
1. The condition is $d \circ 1_A \circ d = 1_A$, and the left side is $d$.
2. We have $r e = r s r = r$ and $e s = s$, so $r \colon (A, e) \to (B, 1)$ and $s \colon (B, 1) \to (A, e)$ are morphisms. Their composites are $s r = e$ and $r s = 1$, the identities of the two objects.
3. It is $\mathsf{B}G$, up to isomorphism, because $e^2 = e$ gives $e = 1$ in a group.
:::

::: answer chk:cody-day
1. $(0, 3, 1, 6, 2)$.
2. $J$ has one element, in degree $0$, and $\mathsf{y}(n)$ has one element, in degree $n$. Part 4 says that $\mathsf{y}(m) * \mathsf{y}(n) \cong \mathsf{y}(m + n)$. For power series it is $t^m t^n = t^{m + n}$.
3. $2^n$. An element is a subset $S$ of $U$.
:::

::: answer chk:cody-universal
1. $3^4 = 81$, the words of length $4$.
2. For the statement that the maps $j_x \otimes j_y$ are the structure maps of a coend. This gives $\widehat\varphi$ and the test on generators in the axioms. It is used again for $L(V) \otimes L(W)$.
3. The two sides $L(V) \otimes L(W)$ and $L(V * W)$ keep colimits in $V$ and in $W$, and each presheaf is a colimit of representable ones. For representable presheaves the structure map is an isomorphism by assumption, so it is one for all. The unit is $\mathsf{y}(I)$.
:::

## Exercises

::: solution exr:cody-constant
For $f \colon c \to c'$ the map $T(f, c)$ is an identity and $T(c', f) = D(f)$. So the cowedge condition is $v_c = v_{c'} \circ D(f)$, and a cowedge is a cocone under $D$. The wedge condition is $D(f) \circ w_c = w_{c'}$, and a wedge is a cone over $D$. The universal ones are the colimit and the limit.
:::

::: solution exr:cody-end-hom
By @prop:kan-end-nat the end is the set of natural transformations $F \to G$. These are the pairs of maps $u \colon \{p, q, r\} \to \{1, 2, 3\}$ and $v \colon \{s, t\} \to \{m, n\}$ with $f u(x) = v(f x)$. Choose $v(s)$ first. There are $2^2$ choices of $u(p), u(q)$ over $v(s) = m$, and one over $v(s) = n$. For $u(r)$ there are $2$ choices over $v(t) = m$ and one over $n$. In all there are $(4 + 1)(2 + 1) = 15$ elements.
:::

::: solution exr:cody-cauchy-product
1. $(1, 3, 3, 4, 6, 3)$. A check: the sum is $20 = 4 \cdot 5$.
2. The pair $(0, 3)$ gives $1 \cdot 3$ elements, $(1, 2)$ gives none, and $(2, 1)$ gives $1 \cdot 1$. In all there are $4$.
:::

::: solution exr:cody-idempotents
Of the four maps, the exchange is not idempotent. The identity and the two constant maps $k_1$ and $k_2$ are. So the envelope has the objects $(\ast, 1)$, $(\ast, k_1)$ and $(\ast, k_2)$. From $k_i k_j = k_i$ we see that $k_2 \colon (\ast, k_1) \to (\ast, k_2)$ and $k_1$ in the other direction are inverse to each other. The envelope is equivalent to the category of the sets $\{1, 2\}$ and $\{1\}$ with all maps, because $k_1$ splits through a point.
:::

::: solution exr:cody-ring-tensor
A cowedge from $T$ to an abelian group $Z$ is a homomorphism $v \colon M \otimes_{\mathbb{Z}} N \to Z$ with $v(m r \otimes n) = v(m \otimes r n)$ for all $r$. This is the same as a balanced map $M \times N \to Z$ (@def:tnsm-balanced-map). By @thm:tnsm-universal it is the same as a homomorphism $M \otimes_R N \to Z$. So $M \otimes_R N$ with the quotient map has the universal property of the coend.
:::

::: solution exr:cody-loops-group
1. Here $T(x', x) = F(x) \times \mathcal{C}(x', x)$. For $f \in G$ and $(s, l) \in X \times G$ the coend identifies $T(f, x)(s, l) = (s, l f)$ with $T(x', f)(s, l) = (f s, f l)$. Put $k = l f$. Then $(s, k) \sim (f s, f k f^{-1})$, and these are all identifications.
2. It is the set of the conjugacy classes of $G$. For $S_3$ there are $3$.
3. The group is commutative, so $G$ acts on the first factor only. There are $2$ orbits on $X$, and so $2 \cdot 2 = 4$ elements.
:::

::: solution exr:cody-matrices
A profunctor from $A$ to $B$ is a family of sets $P(b, a)$ without conditions, a matrix with rows $B$ and columns $A$. The composite has the entries $\coprod_b Q(c, b) \times P(b, a)$, the matrix product with coproducts and products of sets.

Let $P$ have a right adjoint. Compose $P$ with the profunctor $\mathsf{1} \to A$ of an element $a$, which has a right adjoint by @prop:cody-representable. Left adjoints compose, as for functors, so the column $P(-, a)$ is a profunctor from $\mathsf{1}$ to $B$ with a right adjoint. The only idempotents of $B$ are identities, so by @prop:cody-cauchy the column is $B(-, b)$ for some $b$. So each column has exactly one entry with one element, and all other entries are empty: $P \cong F_*$ for a map $F$. Conversely, each $F_*$ has a right adjoint.
:::

::: solution exr:cody-projective
The module $R^n$ is the direct sum of $e(R^n)$ and $(1 - e)(R^n)$. So $e(R^n)$ is projective and finitely generated.

A morphism $f \colon (R^m, d) \to (R^n, e)$ has $f = e f$, so it restricts to a map $d(R^m) \to e(R^n)$. This is a functor. It is faithful, because $f = f d$ is determined by its values on $d(R^m)$. It is full: for $h \colon d(R^m) \to e(R^n)$ the map $f(x) = h(d x)$ satisfies $e f d = f$ and restricts to $h$. By @thm:proj-equivalent a finitely generated projective module is a direct summand of some $R^n$, so it is the image of an idempotent. Now use @thm:eqv-criterion.
:::

::: solution exr:cody-double-dual
By @prop:kan-end-nat and the bijection for $U = V^*$, the natural transformations are
$$ \int_V \operatorname{Hom}_K(V, \operatorname{Hom}_K(V^*, K)) \cong \int_V \operatorname{Hom}_K(V^*, V^*) . $$
The category of spaces is large, but the proof of @prop:kan-end-nat still works, since the natural transformations form a set, as we now show. The right side consists of the natural transformations with linear components from the functor $\operatorname{Hom}_K(-, K)$ to itself. By the Yoneda lemma each natural transformation of this functor is $g \mapsto t \circ g$ for a linear map $t \colon K \to K$, a scalar $t$, and these components are linear. So the set is $K$. For $t = 1$ we have the identity of $V^*$. It corresponds to $v \mapsto (g \mapsto g(v))$, the map of @thm:fnt-double-dual. All others are its multiples.
:::

::: solution exr:cody-unit
$$ \begin{aligned} (J * F)(c) &= \int^{a, b} \mathcal{A}(a \otimes b, c) \times \mathcal{A}(I, a) \times F(b) \cong \int^b \Bigl( \int^a \mathcal{A}(a \otimes b, c) \times \mathcal{A}(I, a) \Bigr) \times F(b) \\ &\cong \int^b \mathcal{A}(I \otimes b, c) \times F(b) \cong \int^b \mathcal{A}(b, c) \times F(b) \cong F(c) . \end{aligned} $$
The steps are rule 2 with rule 3, rule 4 in the form @eq:cody-co-yoneda-presheaf for the presheaf $a \mapsto \mathcal{A}(a \otimes b, c)$, rule 5 for the isomorphism $\lambda_b$, and rule 4. For $c = I \otimes b$, the element $1_I * x$ is the class of $(1_{I \otimes b}, 1_I, x)$. It goes to $(1_{I \otimes b}, x)$, then to $(\lambda_b^{-1}, x)$, and then to $\lambda_b^{-1} x$.
:::

::: solution exr:cody-compute
The function `Coend` of the package `species` does this with a list that stores one parent for each pair. The first example has $3$ classes and the example with one arrow has $2$. The rule becomes $(g^{-1} x, y) \sim (x, g y)$, so $(x, y) \sim (g x, g y)$, and the classes are the orbits of $S_4$ on pairs of subsets. There are $3$, one for each size $2$, $1$, $0$ of the intersection.
:::

::: solution exr:cody-lean
```lean
import Mathlib.CategoryTheory.Types.Basic
open CategoryTheory

example {C : Type*} [Category C] (F : C ⥤ Type*) (a : C) {Z : Type*}
    (v : ∀ x, (x ⟶ a) → F.obj x → Z)
    (hv : ∀ x y (g : x ⟶ y) (h : y ⟶ a) (s : F.obj x),
      v x (g ≫ h) s = v y h (F.map g s)) :
    ∃! u : F.obj a → Z, ∀ x (h : x ⟶ a) (s : F.obj x),
      u (F.map h s) = v x h s := by
  refine ⟨v a (𝟙 a), fun x h s => ?_, fun u hu => funext fun s => ?_⟩
  · simpa using (hv x a h (𝟙 a) s).symm
  · simpa using hu a (𝟙 a) s
```

The first part of the anonymous constructor is $u = v_{a, 1}$. The second part and the third part are the existence and the uniqueness in the proof of @thm:cody-co-yoneda.
:::

::: solution exr:cody-rooted-trees
1. Let $r$ be the root of a rooted tree on $U$. Remove $r$ and its edges. The rest splits into connected parts, and in each part the vertex that was joined to $r$ is a root. This is a forest on $U \setminus \{r\}$. Conversely, join a new point $r$ to all roots of a forest. The two steps are inverse to each other and respect a change of labels. By @eq:cody-species, a pair of $\{r\}$ and a forest on $U \setminus \{r\}$ is an element of $(X * E(T))(U)$.
2. Part 1 gives $t_n = n f_{n - 1}$. For $n \ge 1$, look at the block of a forest that contains the point $n$. If it has $k$ points, there are $\binom{n - 1}{k - 1}$ choices for it. So
$$ f_n = \sum_{k = 1}^{n} \binom{n - 1}{k - 1} \, t_k \, f_{n - k} , \qquad f_0 = 1 . $$
This gives $t_1 = 1$ and $f_1 = 1$. Then $t_2 = 2$ and $f_2 = 1 + 2 = 3$. Next $t_3 = 9$ and $f_3 = 3 + 2 \cdot 2 \cdot 1 + 9 = 16$. Last, $t_4 = 4 \cdot 16 = 64$.
:::

::: solution exr:cody-morita
Put $P = \Phi(R)$. For $r \in R$ the left multiplication $l_r \colon R \to R$ is a map of right modules, and $r p = \Phi(l_r)(p)$ makes $P$ a bimodule. For $m \in M$ let $h_m \colon R \to M$, $r \mapsto m r$. The map
$$ \theta_M \colon M \otimes_R P \to \Phi(M) , \qquad m \otimes p \mapsto \Phi(h_m)(p) , $$
is well defined, because $h_{m r} = h_m \circ l_r$, and it is natural in $M$. This is the additive form of the extension from @prop:cody-tensor-hom. It is an isomorphism for $M = R$. Both sides keep direct sums and cokernels, $\Phi$ because it is an equivalence. Each $M$ is the cokernel of a map between free modules, so $\theta_M$ is an isomorphism for each $M$. In the same way $\Psi \cong - \otimes_S Q$ with $Q = \Psi(S)$.

Now $M \cong \Psi(\Phi(M)) \cong M \otimes_R (P \otimes_S Q)$, naturally in $M$. For $M = R$ this is an isomorphism $R \cong P \otimes_S Q$ of right modules. It is natural for the maps $l_r$, so it is one of bimodules. The other isomorphism is found from $\Phi \circ \Psi$.
:::

::: solution exr:cody-graded-hom
1. A map $V * W \to Z$ is a family of maps $V_a \otimes W_b \to Z_{a b}$, for all $a$ and $b$. So
$$ \operatorname{Hom}(V * W, Z) = \prod_{a, b} \operatorname{Hom}(V_a \otimes W_b, Z_{a b}) \cong \prod_a \operatorname{Hom} \Bigl( V_a, \prod_b \operatorname{Hom}(W_b, Z_{a b}) \Bigr) . $$
Hence $[W, Z]_a = \prod_b \operatorname{Hom}(W_b, Z_{a b})$. For the other side fix $V$. The right adjoint of $V * -$ has the part $\prod_a \operatorname{Hom}(V_a, Z_{a b})$ in degree $b$.
2. For a finite group the product is a direct sum. For finite dimension $\operatorname{Hom}(W_b, Z_{a b}) \cong Z_{a b} \otimes W_b^*$ (@thm:hadj-dual-tensor). Put $c = a b$ and $d = b^{-1}$. Then $c d = a$ and $W_b^* = (W^{\vee})_d$, so the sum over $b$ is $(Z * W^{\vee})_a$.
:::

::: hint exr:cody-monoidal-adjunction
The adjunction is @prop:cody-tensor-hom, and $\widehat{F}$ is strong monoidal. By @thm:mnct-adjoint the right adjoint of a strong monoidal functor is lax monoidal, and the unit and the counit are monoidal. To find the structure map, follow $u * v$ with $u \colon F(a) \to Z$ and $v \colon F(b) \to Z'$ through the definition there. The result is
$$ N(Z) * N(Z') \to N(Z \otimes Z') , \qquad u * v \mapsto (u \otimes v) \circ \varphi_{a, b}^{-1} , $$
and the unit $J \to N(I)$ sends $1_I$ to $\varphi_0^{-1}$. You can also check the axioms for these formulas on generators, as in @thm:cody-day.
:::
