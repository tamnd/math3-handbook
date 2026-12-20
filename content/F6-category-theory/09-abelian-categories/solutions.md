---
title: Solutions
---

## Check yourself

::: answer chk:abc-zero
1. The constant map with value $d$: it sends $a$ and $b$ to the base point $d$.
2. No. A homomorphism of fields keeps the characteristic, so no field has a homomorphism to both $\mathbb{F}_2$ and $\mathbb{Q}$. So there is no initial object, and no zero object.
3. The set $\operatorname{Hom}(0, 0)$ has one element, which is both $1_0$ and $0_{0, 0}$. If $1_X = 0_{X, X}$, then each $f \colon X \to Y$ satisfies $f = f \circ 1_X = f \circ 0 = 0$, so $\operatorname{Hom}(X, Y)$ has one element and $X$ is initial. Dually $X$ is terminal, so it is a zero object.
:::

::: answer chk:abc-additive
1. $i_1(x) = (x, 0)$, $i_2(y) = (0, y)$, $p_1(x, y) = x$ and $p_2(x, y) = y$. Then $p_1 i_1 = 1$, $p_2 i_2 = 1$, $p_2 i_1 = 0$, $p_1 i_2 = 0$, and $(i_1 p_1 + i_2 p_2)(x, y) = (x, 0) + (0, y) = (x, y)$.
2. The matrix $\left(\begin{smallmatrix} 1 & -h \\ 0 & 1 \end{smallmatrix}\right)$. By @prop:abc-matrices the products in both orders have the entries $1$, $h - h = 0$, $0$ and $1$.
3. No. Its only object $\ast$ has $1 \ne 0$, so it is not a zero object. A biproduct $\ast \oplus \ast = \ast$ would need integers with $p_1 i_1 = 1$, so $i_1 = \pm 1$, and $p_2 i_1 = 0$, so $p_2 = 0$. That contradicts $p_2 i_2 = 1$.
:::

::: answer chk:abc-kernels
1. The kernel is $\{0, 3, 6, 9\} \cong \mathbb{Z}/4$. The image is $\{0, 4, 8\}$, so the cokernel is $(\mathbb{Z}/12)/\{0, 4, 8\} \cong \mathbb{Z}/4$.
2. The subgroup $A_3$ is normal, so the cokernel is the sign map $S_3 \to S_3 / A_3 \cong \mathbb{Z}/2$.
3. The kernel is spanned by $(-2, 1)$, since $2 \cdot (-2) + 4 \cdot 1 = 0$ and the entries have gcd $1$. The image is $2 \mathbb{Z}$, so the cokernel is $\mathbb{Z}/2$.
:::

::: answer chk:abc-abelian
1. The kernel is $\{0, 4, 8\}$, and $\bar f(x + \{0, 4, 8\}) = 2x$. It sends the cosets of $0$, $1$, $2$ and $3$ to $0$, $2$, $4$ and $6$.
2. No: its cokernel $\mathbb{Q}/\mathbb{Z}$ is not $0$. The kernel is $0$, so the coimage is $\mathbb{Z}$. The image is the kernel of $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$, which is $\mathbb{Z}$, and $\bar f = 1$.
3. The image is $\{(2a, 4a)\}$, and the set $S$ of the proof of @prop:abc-free-not-abelian is $\mathbb{Z} (1, 2)$. So the cokernel is $\mathbb{Z}^2 \to \mathbb{Z}$, $(x, y) \mapsto y - 2x$. In $\mathsf{Ab}$ the cokernel is $\mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: answer chk:abc-exact
1. Yes. The map $x \mapsto 4x$ is well defined since $4 \cdot 3 = 12$, and it is injective with image $\{0, 4, 8\}$. That is the kernel of the reduction mod $4$, which is onto.
2. $\operatorname{Hom}(\mathbb{Z}/3, A)$ is the set of elements $a$ with $3a = 0$. This gives $0 \to \mathbb{Z}/3 \to \{0, 4, 8\} \to 0 \to 0$, and the first map $x \mapsto 4x$ is an isomorphism. So the result is exact, also on the right. The sequence splits, since $\mathbb{Z}/12 \cong \mathbb{Z}/3 \oplus \mathbb{Z}/4$.
3. Yes. Kernels and images of $f \oplus f$ are the sums of those of $f$, so a sequence is exact exactly when its double is exact.
:::

::: answer chk:abc-chase
1. Part 1 does not use $a_5$.
2. The six groups are $\ker a = \ker b = \mathbb{Z}$, $\ker c = \mathbb{Z}/2$, $\operatorname{coker} a = \operatorname{coker} b = \mathbb{Z}$ and $\operatorname{coker} c = \mathbb{Z}/2$. To compute $\delta(1)$, lift $1$ to $y = 1$. Then $b(y) = 0 = i'(0)$, so $\delta = 0$. The sequence $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2$ is exact.
3. Here $A = B = \mathbb{Z}$, $C = 0$, $a = b = 3$ and $c = 0$. All kernels are $0$, $\operatorname{coker} a = \operatorname{coker} b = \mathbb{Z}/3$ and $\operatorname{coker} c = 0$. The sequence is $0 \to 0 \to 0 \to \mathbb{Z}/3 \xrightarrow{1} \mathbb{Z}/3 \to 0$.
:::

::: answer chk:abc-embedding
1. If $F(X) = 0$, then $F(1_X) = 1_{F(X)} = 0 = F(0_{X, X})$. Since $F$ is faithful, $1_X = 0$, and $X$ is a zero object.
2. No. A map $\mathbb{Z} \oplus \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$ is a $2 \times 2$ matrix of integers, and the image of the functor consists of the matrices $\left(\begin{smallmatrix} n & 0 \\ 0 & n \end{smallmatrix}\right)$. The swap $\left(\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\right)$ is not in the image.
3. The chase gives $\delta$ as a homomorphism $F(\ker c) \to F(\operatorname{coker} a)$ of modules. Fullness gives a morphism of $\mathcal{A}_0$ that $F$ sends to it.
:::

## Exercises

::: solution exr:abc-module-zero
The zero module has exactly one homomorphism to each module and from each module, so it is a zero object. The zero morphism $M \to 0 \to N$ sends $m$ to $0$ and then to $0$, so it is the zero of $\operatorname{Hom}(M, N)$. In the category of commutative rings with unit, $\mathbb{Z}$ is initial and the zero ring is terminal. A zero object would be isomorphic to both. But there is no homomorphism from the zero ring to $\mathbb{Z}$, since it would send $1 = 0$ to $1 \ne 0$. So there is no zero object.
:::

::: solution exr:abc-kernel-equalizer
An equalizer of $f$ and $0$ is a morphism $e$ with $f e = 0 e = 0$, such that each $g$ with $f g = 0 g = 0$ factors through $e$ in exactly one way. This is the definition of a kernel. Here $(f - g)(x, y) = -2x + 2y$, with the kernel $\{(t, t)\}$. So the equalizer is $\mathbb{Z} \to \mathbb{Z}^2$, $t \mapsto (t, t)$, and indeed $f(t, t) = 2t = g(t, t)$.
:::

::: solution exr:abc-biproduct-z2
By @thm:abc-biproduct, $B$ is a coproduct with the injections $i_1$ and $i_2$. The equations $p_1 i_1 = 1$ and $p_1 i_2 = 0$ fix $p_1$ by the uniqueness in the universal property of the coproduct, and $p_2$ in the same way. Here $p_1(x, 0) = x$ and $p_1(x, x) = 0$ give $p_1(0, 1) = 0 - 1 = 1$, so $p_1(a, b) = a + b$. And $p_2(x, 0) = 0$ and $p_2(x, x) = x$ give $p_2(a, b) = b$. Check: $(i_1 p_1 + i_2 p_2)(a, b) = (a + b, 0) + (b, b) = (a + 2b, b) = (a, b)$.
:::

::: solution exr:abc-three-groups
1. Exact at each place. The map $x \mapsto 3x$ is injective with image $\{0, 3\}$, which is the kernel of the reduction mod $3$, and the reduction is onto.
2. Exact at $\mathbb{Z}/2$ and at the first $\mathbb{Z}/4$: the image of the first map is $\{0, 2\}$, which is the kernel of the second. It is not exact at the last $\mathbb{Z}/4$, since the image $\{0, 2\}$ of the second map is not all of $\mathbb{Z}/4$.
3. Exact at the two inner places, since the image and the kernel of $x \mapsto 2x$ on $\mathbb{Z}/4$ are both $\{0, 2\}$.
:::

::: solution exr:abc-mono-cancel
If $f$ is epi and $h f = 0 = 0 f$, then $h = 0$. Conversely, if $h f = h' f$, then $(h - h') f = 0$, so $h = h'$. A morphism $h$ factors through $Y \to 0$ exactly when $h = 0$, so $Y \to 0$ is a cokernel of $f$ exactly when each $h$ with $h f = 0$ is $0$. In $S_3$ the conjugates of $(1\,2)$ are the three transpositions, and they generate $S_3$. So the normal closure of $\{e, (1\,2)\}$ is $S_3$, and the cokernel is $S_3 \to 0$. The inclusion is not onto, so by @thm:cat-epi-grp it is not an epimorphism.
:::

::: solution exr:abc-finite-abelian
Subgroups, quotients and finite direct sums of finite abelian groups are finite. So the full subcategory contains $0$, the biproducts, and the kernels and cokernels of $\mathsf{Ab}$. A kernel in $\mathsf{Ab}$ that lies in the subcategory is a kernel there, and the same holds for cokernels. So the coimages, the images and the maps $\bar f$ are those of $\mathsf{Ab}$, and the maps $\bar f$ are isomorphisms. By @thm:abc-coimage-image the subcategory is abelian, and the inclusion keeps kernels and cokernels, so it is exact. The groups of order a power of $p$ are closed in the same way, so they also form an abelian category. The finite cyclic groups do not. A biproduct of $\mathbb{Z}/2$ and $\mathbb{Z}/2$ in the subcategory satisfies the five equations in $\mathsf{Ab}$, so it is isomorphic to $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, which is not cyclic. So the subcategory is not additive.
:::

::: solution exr:abc-grp-not-additive
Suppose that $\mathsf{Grp}$ had a preadditive structure. The product $\mathbb{Z}/2 \times \mathbb{Z}/2$ exists, so by @thm:abc-biproduct it would also be a coproduct of $\mathbb{Z}/2$ and $\mathbb{Z}/2$. Coproducts are unique up to isomorphism, and the coproduct in $\mathsf{Grp}$ is the free product $\mathbb{Z}/2 \ast \mathbb{Z}/2$. It is infinite, since the words $abab \cdots ab$ are reduced and distinct. A group of order $4$ is not isomorphic to it. For the second part, the pointwise product of the identity with itself is $x \mapsto x^2$. Then $(1\,2)^2 (2\,3)^2 = e$, but $((1\,2)(2\,3))^2$ is the square of a $3$-cycle, which is not $e$. So $x \mapsto x^2$ is not a homomorphism of $S_3$.
:::

::: solution exr:abc-hom-not-right-exact
A map $\mathbb{Z}/2 \to A$ is an element $a$ with $2a = 0$. So $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$ and $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$, and the result is $0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0$. It is exact at the first three places, but not at $\mathbb{Z}/2$, since $0 \to \mathbb{Z}/2$ is not onto. The functor $\operatorname{Hom}(-, \mathbb{Z})$ gives $0 \to \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \to 0$, that is $0 \to 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0$, since $h \mapsto h \circ 2$ doubles. Multiplication by $2$ is not onto, so the sequence is not exact at the right end.
:::

::: solution exr:abc-split-additive
The functor $F$ keeps sums, composites, zeros and identities. So $F(i_1)$, $F(i_2)$, $F(p_1)$ and $F(p_2)$ satisfy the five equations, and $F(A \oplus C)$ is a biproduct of $F(A)$ and $F(C)$. In any biproduct the sequence $0 \to A \xrightarrow{i_1} A \oplus C \xrightarrow{p_2} C \to 0$ is exact. Indeed $i_1$ is mono since $p_1 i_1 = 1$, $p_2$ is epi since $p_2 i_2 = 1$, and $p_2 i_1 = 0$. If $p_2 h = 0$, then $h = (i_1 p_1 + i_2 p_2) h = i_1 (p_1 h)$, so $i_1$ is a kernel of $p_2$. A split exact sequence is isomorphic to such a sequence, and $F$ keeps isomorphisms of sequences. For the last part, $- \otimes \mathbb{Z}/2$ sends $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ to $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$, and the first map is not injective. This sequence does not split.
:::

::: solution exr:abc-prove-biproduct
Let $g_1 \colon A \to Y$ and $g_2 \colon B \to Y$, and put $u = g_1 p_1 + g_2 p_2$. Then $u i_1 = g_1 p_1 i_1 + g_2 p_2 i_1 = g_1$, and $u i_2 = g_2$ in the same way. If $v i_1 = g_1$ and $v i_2 = g_2$, then $v = v (i_1 p_1 + i_2 p_2) = g_1 p_1 + g_2 p_2 = u$. So $A \oplus B$ is a coproduct. For $n$ objects, given $f_j \colon X \to A_j$ put $u = \sum_j i_j f_j$. Then $p_k u = f_k$, and each $v$ with $p_k v = f_k$ for all $k$ satisfies $v = \sum_j i_j p_j v = u$. The coproduct is the same argument with $u = \sum_j g_j p_j$.
:::

::: solution exr:abc-prove-five
Let $u \in B_3$. Since $a_4$ is epi, $g_3(u) = a_4(x_4)$ for some $x_4 \in A_4$. Then $a_5(f_4(x_4)) = g_4(a_4(x_4)) = g_4(g_3(u)) = 0$, so $f_4(x_4) = 0$ as $a_5$ is mono. By exactness at $A_4$, $x_4 = f_3(x_3)$ for some $x_3 \in A_3$. Then $g_3(a_3(x_3)) = a_4(f_3(x_3)) = g_3(u)$, so $g_3(u - a_3(x_3)) = 0$. By exactness at $B_3$, $u - a_3(x_3) = g_2(w)$ for some $w \in B_2$. Since $a_2$ is epi, $w = a_2(x_2)$ for some $x_2 \in A_2$. Then $a_3(f_2(x_2)) = g_2(a_2(x_2)) = u - a_3(x_3)$, so $u = a_3(x_3 + f_2(x_2))$. So $a_3$ is epi.
:::

::: solution exr:abc-prove-snake
At $\ker b$: the composite $\ker a \to \ker b \to \ker c$ is $p i = 0$. Let $y \in \ker b$ with $p(y) = 0$. Then $y = i(x)$ for some $x \in A$, and $i'(a(x)) = b(i(x)) = 0$, so $a(x) = 0$ as $i'$ is mono. So $y$ comes from $\ker a$.

At $\operatorname{coker} b$: the composite is induced by $p' i' = 0$. Let $v \in B'$ with $p'(v) \in \operatorname{im} c$, say $p'(v) = c(z)$. Since $p$ is epi, $z = p(y)$ for some $y \in B$, and $p'(v) = c(p(y)) = p'(b(y))$. So $v - b(y) = i'(x)$ for some $x \in A'$, and the class of $v$ in $\operatorname{coker} b$ is the image of $x + \operatorname{im} a$.

If $i$ is mono, then its restriction $\ker a \to \ker b$ is mono. If $p'$ is epi, each $w \in C'$ is $p'(v)$ for some $v$, so the class of $w$ in $\operatorname{coker} c$ is the image of the class of $v$.
:::

::: solution exr:abc-prove-adjoint
A left adjoint keeps all colimits, by the dual of @thm:adj-preserves-limits. A cokernel of $f$ is a coequalizer of $f$ and $0$, and $F(0) = 0$ since $F$ is additive. So $F$ sends a cokernel of $f$ to a cokernel of $F(f)$. If $A \to B \to C \to 0$ is exact, then $B \to C$ is a cokernel of $A \to B$. So $F(B) \to F(C)$ is a cokernel of $F(A) \to F(B)$, and $F(A) \to F(B) \to F(C) \to 0$ is exact.
:::

::: solution exr:abc-prove-coimage
The kernel of $f$ is the inclusion $k \colon \ker f \to M$. By the first instance after @def:abc-kernel, its cokernel is the quotient map $q \colon M \to M / \ker f$. So $\operatorname{coim} f = M / \ker f$. The cokernel of $f$ is $N \to N / f(M)$, and its kernel is the inclusion $i$ of $f(M)$. So $\operatorname{im} f = f(M)$. The map $\bar f$ is the unique map with $i \bar f q = f$, so $\bar f(m + \ker f) = f(m)$. This is the isomorphism of @thm:modh-isomorphism-theorems. The category $\mathsf{Mod}_R$ is additive and has kernels and cokernels, and each $\bar f$ is an isomorphism, so it is abelian by @thm:abc-coimage-image.
:::

::: solution exr:abc-grothendieck
1. The direct sum $\bigoplus_i A_i$ is a coproduct, so AB3 holds. A colimit over a directed set $I$ is the set of pairs $(i, x)$ with $x \in A_i$, where two pairs are equal if their images agree in some $A_k$ with $k$ above both indices. Colimits commute with cokernels, so the colimit of the sequences is exact at the middle and the right end. For the left end, let $x \in A_i$ map to $0$ in the colimit of the $B_j$. Then its image in some $B_k$ is $0$, so its image in $A_k$ is $0$, since $A_k \to B_k$ is injective. So $x$ is $0$ in the colimit. This is AB5. A direct sum is the directed colimit of its finite partial sums, and a finite sum of monomorphisms is mono, so AB4 holds.
2. A product of exact sequences of abelian groups is exact, since kernels and images of products are computed coordinate by coordinate. This is AB4\*. For AB5\*, take the limit over $n$ with the inclusions $p^{n + 1} \mathbb{Z} \to p^n \mathbb{Z}$, the identity of $\mathbb{Z}$ and the reductions $\mathbb{Z}/p^{n + 1} \to \mathbb{Z}/p^n$. The limits are $\bigcap_n p^n \mathbb{Z} = 0$, then $\mathbb{Z}$, and the group $\mathbb{Z}_p$ of $p$-adic integers. The group $\mathbb{Z}_p$ is uncountable and $\mathbb{Z}$ is countable, so $\mathbb{Z} \to \mathbb{Z}_p$ is not onto. The limit sequence $0 \to 0 \to \mathbb{Z} \to \mathbb{Z}_p \to 0$ is not exact.
3. Suppose a finite group $C$ were a coproduct of countably many copies of $\mathbb{Z}/2$. Then $\operatorname{Hom}(C, \mathbb{Z}/2)$ would be in bijection with the infinite set of sequences of elements of $\mathbb{Z}/2$. But $C$ is finite, so $\operatorname{Hom}(C, \mathbb{Z}/2)$ is finite.
:::

::: solution exr:abc-mitchell
Let $\mathcal{B}_0$ be the full subcategory on $S$ and a zero object. Given $\mathcal{B}_n$, choose a kernel and a cokernel of each morphism of $\mathcal{B}_n$ and a biproduct of each pair of its objects. Let $\mathcal{B}_{n + 1}$ be the full subcategory on these objects and those of $\mathcal{B}_n$. Each step adds a set of objects, since the hom-sets of $\mathcal{A}$ are sets. Let $\mathcal{A}_0$ be the full subcategory on the union of the objects of all $\mathcal{B}_n$. It is small. Each morphism or pair of objects of $\mathcal{A}_0$ lies in some $\mathcal{B}_n$, so its chosen kernel, cokernel and biproduct lie in $\mathcal{B}_{n + 1}$. These keep their universal properties in the full subcategory $\mathcal{A}_0$. So $\mathcal{A}_0$ is additive with kernels and cokernels, and its coimages, images and maps $\bar f$ are those of $\mathcal{A}$. The inverse of each $\bar f$ lies in $\mathcal{A}_0$, since $\mathcal{A}_0$ is full. By @thm:abc-coimage-image, $\mathcal{A}_0$ is abelian, and the inclusion is exact.

For the five lemma, let $S$ be the ten objects of the diagram, and let $F \colon \mathcal{A}_0 \to \mathsf{Mod}_R$ be as in @thm:abc-freyd-mitchell. An exact functor keeps exact rows, monomorphisms, epimorphisms and isomorphisms, so the image of the diagram meets the hypotheses of @thm:abc-five in $\mathsf{Mod}_R$. So $F(a_3)$ is an isomorphism. A faithful exact functor reflects monomorphisms and epimorphisms, so $a_3$ is mono and epi in $\mathcal{A}_0$, and so it is an isomorphism there and in $\mathcal{A}$.
:::

::: solution exr:abc-compute
For $k = 1, 2, 4, 5, 7, 8$, the number $k$ is a unit mod $9$ and mod $3$. So the three vertical maps are isomorphisms, and `Sequence` returns the orders $1, 1, 1, 1, 1, 1$. For $k = 3$ and $k = 6$, the maps $a$ and $c$ are $0$, since $3 \mid k$. The map $b$ has the kernel and the image $\{0, 3, 6\}$. So `Sequence` returns the orders $3, 3, 3, 3, 3, 3$. For $k = 3$, lift $z \in \{0, 1, 2\}$ to $y = z$ in $\mathbb{Z}/9$. Then $b(y) = 3z = i'(z)$, so $\delta(z) = z$, and `Delta` returns the index of $z$ in $\operatorname{coker} a = \mathbb{Z}/3$. So $\delta$ is the identity of $\mathbb{Z}/3$. For $k = 6$ the same steps give $\delta(z) = 2z$. In the sequence for $k = 3$ the map $\ker a \to \ker b$ is the isomorphism $x \mapsto 3x$, the map $\ker b \to \ker c$ is $0$, $\delta$ is an isomorphism, $\operatorname{coker} a \to \operatorname{coker} b$ is $0$, and $\operatorname{coker} b \to \operatorname{coker} c$ is an isomorphism. This agrees with exactness.
:::

::: solution exr:abc-lean
Two morphisms $a$ and $b$ with `a ≫ f = b ≫ f` give `(a - b) ≫ f = 0` by `Preadditive.sub_comp`. The hypothesis gives `a - b = 0`, and `sub_eq_zero` turns this into `a = b`:

```lean
import Mathlib.CategoryTheory.Preadditive.Basic
open CategoryTheory

example {C : Type*} [Category C] [Preadditive C] {X Y : C} (f : X ⟶ Y)
    (h : ∀ {Z : C} (g : Z ⟶ X), g ≫ f = 0 → g = 0) : Mono f := by
  constructor
  intro Z a b w
  have hz : (a - b) ≫ f = 0 := by rw [Preadditive.sub_comp, w, sub_self]
  exact sub_eq_zero.mp (h _ hz)
```

Mathlib has this result as `Preadditive.mono_of_cancel_zero`, and the equivalence as `Preadditive.mono_iff_cancel_zero`.
:::
