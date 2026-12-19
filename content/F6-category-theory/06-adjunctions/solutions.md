---
title: Solutions
---

## Check yourself

::: answer chk:adj-free
1. A homomorphism from the free group on $3$ letters to $\mathbb{Z}/2$ is a map from the $3$ letters to $\mathbb{Z}/2$, so there are $2^3 = 8$. A homomorphism $\mathbb{Z}^3 \to \mathbb{Z}/2$ is fixed by the images of the $3$ basis vectors, so there are $8$ as well.
2. $\bar\varphi(a b a^{-1}) = (1\,2)(1\,2\,3)(1\,2)$. From right to left, $1 \mapsto 2 \mapsto 3 \mapsto 3$, $2 \mapsto 1 \mapsto 2 \mapsto 1$ and $3 \mapsto 3 \mapsto 1 \mapsto 2$. So the value is $(1\,3\,2)$.
3. $F(u)$ sends the generator $c$ to the letter $b$, and so it sends $c^n$ to $b^n$. The map $\varphi(\bar\varphi \circ F(u))$ is the restriction of $\bar\varphi \circ F(u)$ to the letter $c$, so it sends $c$ to $\bar\varphi(b) = (1\,2\,3)$.
:::

::: answer chk:adj-definition
1. $\varepsilon_A$ is the homomorphism that sends $\sum_a n_a e_a$ to the sum $\sum_a n_a a$ in $A$. For $A = \mathbb{Z}/7$, $\varepsilon_A(3 e_1 - 2 e_5) = 3 \cdot 1 - 2 \cdot 5 = -7 \equiv 0$.
2. $F(\eta_S)(s)$ is the one-letter word whose letter is the one-letter word $s$ of $F(S)$. The counit $\varepsilon_{F(S)}$ multiplies the letters of a word in $F(S)$, so it sends this word to $s$. Hence $\varepsilon_{F(S)} \circ F(\eta_S)$ fixes each generator, and it is the identity.
3. $F(f)$ sends each letter $s$ to the letter $f(s)$ of $F(U(G))$, and $\varepsilon_G$ sends this letter to the element $f(s)$ of $G$. So $\varepsilon_G \circ F(f)$ is a homomorphism that agrees with $f$ on the letters. By @thm:pres-universal it is $\bar f$.
:::

::: answer chk:adj-gallery
1. The commutator subgroup of $Q_8$ is $\{\pm 1\}$, so $Q_8^{\mathrm{ab}} = Q_8/\{\pm 1\} \cong (\mathbb{Z}/2)^2$. A homomorphism $(\mathbb{Z}/2)^2 \to \mathbb{Z}/4$ sends the two generators to elements of order at most $2$, which are $0$ and $2$. So there are $2 \cdot 2 = 4$ homomorphisms.
2. $f_\ast(\{1\}) = \{a\}$, $f^\ast(\{a\}) = \{1, 2\}$, $\forall_f(\{1, 3\}) = \{b\}$, since the fibre $\{1, 2\}$ of $a$ is not in $\{1, 3\}$, and $\forall_f(\{1, 2\}) = \{a\}$.
3. The unit sends $\ast$ to the map $y \mapsto (\ast, y)$ from $Y$ to $X \times Y$. There are $3^{2 \cdot 2} = 81$ maps $X \times Y \to Z$, and $(3^2)^2 = 81$ maps $X \to Z^Y$.
:::

::: answer chk:adj-reflective
1. The torsion subgroup is $\mathbb{Z}/4 \oplus \mathbb{Q}/\mathbb{Z}$, since every element of $\mathbb{Q}/\mathbb{Z}$ has finite order. So the reflection is $\mathbb{Z}^2$.
2. Each nonempty open set of $X$ contains $1$, so two nonempty open sets always meet. If a continuous map $f$ from $X$ to a Hausdorff space took two values, disjoint open sets about them would pull back to disjoint nonempty open sets. So $f$ is constant. So the Hausdorff reflection is a point, and there are $3$ continuous maps to a discrete space with $3$ points.
3. The unit $S \to U(D(S))$ is the identity, an isomorphism, so $D$ is fully faithful by @thm:adj-reflective. The counit $D(U(X)) \to X$ is an isomorphism only when $X$ is discrete, so $U$ is not fully faithful. Indeed the identity map from a $2$-point indiscrete space to a $2$-point discrete space is not continuous.
:::

::: answer chk:adj-preserves
1. $S \sqcup T$ is a coproduct of $S$ and $T$ in $\mathsf{Set}$. The left adjoint $\mathbb{Z}[-]$ preserves coproducts, so $\mathbb{Z}[S \sqcup T]$ is a coproduct of $\mathbb{Z}[S]$ and $\mathbb{Z}[T]$ in $\mathsf{CRing}$. Coproducts are unique up to isomorphism, so $\mathbb{Z}[S \sqcup T] \cong \mathbb{Z}[S] \otimes \mathbb{Z}[T]$.
2. No. A left adjoint preserves coproducts. The coproduct of $\mathbb{Z}$ and $\mathbb{Z}$ in $\mathsf{Ab}$ is $\mathbb{Z} \oplus \mathbb{Z}$, which is abelian, but their coproduct in $\mathsf{Grp}$ is the free group $\mathbb{Z} \ast \mathbb{Z}$, which is not abelian. So $I$ does not preserve this coproduct, and it is not a left adjoint.
3. $U$ has a left adjoint $D$, so it preserves all limits. It has a right adjoint $I$, so it preserves all colimits.
:::

::: answer chk:adj-galois
1. $3n \le k$ exactly when $n \le k/3$, that is, $n \le \lfloor k/3 \rfloor$. So the upper adjoint is $k \mapsto \lfloor k/3 \rfloor$. In the same way $k \le 3n$ exactly when $\lceil k/3 \rceil \le n$, so $m$ has the lower adjoint $k \mapsto \lceil k/3 \rceil$.
2. The chain is a complete lattice. By the dual of @prop:adj-galois-meets, a monotone map has an upper adjoint exactly when it preserves all least upper bounds. A monotone map on a chain preserves the binary ones, and the empty one is $0$, so the condition is $f(0) = 0$. The maps are $f(0) = 0 \le f(1) \le f(2)$, and there are $6$ of them.
3. The closed subsets of $\{1, 2, 3\}$ are $\varnothing$, $\{1, 2\}$, $\{3\}$ and $\{1, 2, 3\}$. The closed subsets of $\{a, b, c\}$ are $\varnothing$, $\{a\}$, $\{b\}$ and $\{a, b\}$. Then $f_\ast(\{1\} \cap \{2\}) = \varnothing$, but $f_\ast(\{1\}) \cap f_\ast(\{2\}) = \{a\}$.
:::

::: answer chk:adj-equivalence
1. $\mathcal{C}_1$ holds the unions of fibres $\varnothing$, $\{1, 2\}$, $\{3\}$ and $\{1, 2, 3\}$. $\mathcal{D}_1$ holds the subsets of the image $\varnothing$, $\{a\}$, $\{b\}$ and $\{a, b\}$.
2. The unit is the identity of $S$, so $\mathcal{C}_1$ is all of $\mathsf{Set}$. The counit $D(U(X)) \to X$ is an isomorphism exactly when $X$ is discrete. So $\mathcal{D}_1$ is the category of the discrete spaces, and $\mathsf{Set}$ is equivalent to it.
3. If $X = \{1, 2\}$, then $X$ is in $\mathsf{FinOrd}$ and $\beta_X = 1$ is forced. Otherwise there are $2! = 2$ bijections $X \to \{1, 2\}$, and each choice gives an adjoint equivalence. Indeed, $R(\beta_X) = \beta_{R(X)} \circ \beta_X \circ \beta_X^{-1} = 1$, since $R(X)$ is in $\mathsf{FinOrd}$, and $\beta_{I(A)} = 1$ for $A$ in $\mathsf{FinOrd}$. With the identity as counit, these are the two triangle identities.
:::

## Exercises

::: solution exr:adj-free-abelian-counit
The unit sends $a$ to $e_a$ and $b$ to $e_b$. The counit sends $\sum_x n_x e_x$ to $\sum_x n_x x$ in $\mathbb{Z}/3$, where $x$ runs over $0, 1, 2$. So $\varepsilon_A(2 e_1 + e_2) = 2 + 2 = 4 \equiv 1$. It is onto, since $\varepsilon_A(e_x) = x$. It is not one to one, since $\varepsilon_A(e_0) = 0$ while $e_0 \ne 0$.
:::

::: solution exr:adj-coproduct-count
There are $3^3 = 27$ maps $X \sqcup Y \to Z$, and $3^2 \cdot 3^1 = 27$ pairs. There are $(2 \cdot 1)^3 = 8$ maps $Z \to X \times Y$, and $2^3 \cdot 1^3 = 8$ pairs. The first equality is the adjunction $\sqcup \dashv \Delta$, and the second is $\Delta \dashv \times$.
:::

::: solution exr:adj-floor
For an integer $k$, $k \le \lfloor r + n \rfloor$ holds exactly when $k \le r + n$, that is, $k - n \le r$, that is, $k - n \le \lfloor r \rfloor$, that is, $k \le \lfloor r \rfloor + n$. Two integers with the same integers below them are equal. For the second identity, $k \le \lfloor \lfloor r \rfloor / m \rfloor$ holds exactly when $k \le \lfloor r \rfloor / m$, that is, $km \le \lfloor r \rfloor$. Since $km$ is an integer, this holds exactly when $km \le r$, that is, $k \le r/m$, that is, $k \le \lfloor r/m \rfloor$.
:::

::: solution exr:adj-dihedral
The commutator $r s r^{-1} s^{-1} = r^2$ lies in the commutator subgroup, so this subgroup contains $\{1, r^2\}$. The quotient $D_4/\{1, r^2\}$ has order $4$, and every element of it has order at most $2$, so it is abelian and isomorphic to $(\mathbb{Z}/2)^2$. So the commutator subgroup is $\{1, r^2\}$, and $D_4^{\mathrm{ab}} \cong (\mathbb{Z}/2)^2$. By @prop:adj-abelianization the homomorphisms $D_4 \to \mathbb{C}^{\times}$ are the homomorphisms $(\mathbb{Z}/2)^2 \to \mathbb{C}^{\times}$. Each generator goes to $1$ or $-1$, so there are $4$.
:::

::: solution exr:adj-group-ring
A ring homomorphism $h$ sends the unit $e_g$, with the inverse $e_{g^{-1}}$, to a unit, and $h(e_g e_{g'}) = h(e_{g g'})$, so $g \mapsto h(e_g)$ is a group homomorphism $G \to R^{\times}$. Conversely, let $k \colon G \to R^{\times}$ be a homomorphism. The additive map $h(\sum_g a_g e_g) = \sum_g a_g k(g)$ is well defined since $\mathbb{Z}[G]$ is free abelian on the $e_g$. It is multiplicative on the basis, since $h(e_g e_{g'}) = k(g g') = k(g) k(g')$, so by bilinearity it is a ring homomorphism, with $h(e_1) = 1$. It is the only ring homomorphism with $h(e_g) = k(g)$, since the $e_g$ span $\mathbb{Z}[G]$. For a group homomorphism $u \colon G' \to G$ and a ring homomorphism $v \colon R \to R'$, both sides of @eq:adj-natural send $g'$ to $v(h(e_{u(g')}))$, so the bijection is natural. The unit $G \to \mathbb{Z}[G]^{\times}$ is $g \mapsto e_g$. The counit $\mathbb{Z}[R^{\times}] \to R$ sends $\sum a_u e_u$ to $\sum a_u u$.
:::

::: solution exr:adj-pi0
1. Let $x \in X$, and let $U$ be a path-connected open neighbourhood of $x$. Each point of $U$ is joined to $x$ by a path, so $U$ lies in the path component of $x$. Hence path components are open. A continuous map $f$ to a discrete space is constant on each path component, since the image of a path is connected, and a connected subset of a discrete space is a point. Conversely, if $f$ is constant on each path component, then $f^{-1}(V)$ is a union of path components, which is open.
2. By part 1, the continuous maps $X \to D(S)$ are the maps $\pi_0(X) \to S$, composed with the map $q \colon X \to \pi_0(X)$ that sends a point to its path component. A continuous map $u \colon X' \to X$ sends path components into path components, so $\pi_0$ is a functor. Both sides of @eq:adj-natural compose with $q$ and with maps of sets in the same order, so the bijection is natural.
3. A path in $\mathbb{Q}$ is a connected subset, and the connected subsets of $\mathbb{Q}$ are points. So each path component is a point, and $\pi_0(\mathbb{Q}) = \mathbb{Q}$. The map that is $1$ at $0$ and $0$ elsewhere is constant on each path component, but it is not continuous, since $\{0\}$ is not open in $\mathbb{Q}$.
:::

::: solution exr:adj-fractions
All homomorphisms between fields are one to one, so $\mathsf{Field}$ is a full subcategory of $\mathsf{Dom}_1$. Let $R$ be a domain and $K$ a field. By @thm:idom-universal, each one to one $\varphi \colon R \to K$ is $\Phi \circ \iota$ for exactly one field homomorphism $\Phi \colon \operatorname{Frac} R \to K$, where $\iota(a) = a/1$. So $(\operatorname{Frac} R, \iota)$ is a universal arrow from $R$ to the inclusion, and @thm:adj-universal-arrows gives the left adjoint $\operatorname{Frac}$ with the unit $\iota$. So $\mathsf{Field}$ is reflective in $\mathsf{Dom}_1$. The inclusion $\mathbb{Z} \to \mathbb{Z}[i]$ goes to the inclusion $\mathbb{Q} \to \mathbb{Q}(i)$, $a/b \mapsto a/b$.
:::

::: solution exr:adj-ring-forgetful
A left adjoint sends an initial object to an initial object. The initial ring is $\mathbb{Z}$, whose set is infinite, and the initial abelian group is $\{0\}$, whose set has one point. The initial set is empty, so neither forgetful functor is a left adjoint. The inclusion $\mathsf{Ab} \to \mathsf{Grp}$ has the left adjoint $(-)^{\mathrm{ab}}$ by @prop:adj-abelianization, so it preserves limits by @thm:adj-preserves-limits. Directly: a product of abelian groups is abelian, and it is the product in $\mathsf{Grp}$. The equalizer of two homomorphisms is the subgroup $\{x : f(x) = g(x)\}$ in both categories.
:::

::: solution exr:adj-mono
Let $m \colon Y \to Y'$ be a monomorphism, and let $a, b \colon X \to G(Y)$ with $G(m) \circ a = G(m) \circ b$. By @eq:adj-natural-inverse with $u = 1$, $\varphi^{-1}(G(m) \circ a) = m \circ \varphi^{-1}(a)$, and the same for $b$. So $m \circ \varphi^{-1}(a) = m \circ \varphi^{-1}(b)$, hence $\varphi^{-1}(a) = \varphi^{-1}(b)$ and $a = b$. The forgetful functor $\mathsf{Grp} \to \mathsf{Set}$ is a right adjoint, so it sends each monomorphism of $\mathsf{Grp}$ to a monomorphism of $\mathsf{Set}$, that is, to a one to one map. Abelianization is a left adjoint, and it sends the one to one inclusion $A_3 \to S_3$ to the zero map $\mathbb{Z}/3 \to \mathbb{Z}/2$, which is not a monomorphism.
:::

::: solution exr:adj-two-origins
In the line with two origins the sequence of the points $1/n$ converges to both origins $0_1$ and $0_2$. Limits in a Hausdorff space are unique, so each continuous map to a Hausdorff space sends $0_1$ and $0_2$ to the same point. The quotient that identifies $0_1$ and $0_2$ is $\mathbb{R}$, which is a Hausdorff space. So the reflection is $\mathbb{R}$, with the map that sends both origins to $0$. In the cofinite topology on $\mathbb{R}$, two nonempty open sets always meet. If a continuous $f$ into a Hausdorff space took two values, disjoint open sets about them would pull back to disjoint nonempty open sets. So $f$ is constant, and the reflection is a point.
:::

::: solution exr:adj-representable
If $F \dashv G$, then $\mathcal{C}(X, G(-)) \cong \mathcal{D}(F(X), -)$ by the adjunction, so the functor is represented by $F(X)$. Conversely, let $\mathcal{C}(X, G(-))$ be represented by $A$, with a natural isomorphism $\alpha \colon \mathcal{D}(A, -) \Rightarrow \mathcal{C}(X, G(-))$. By @cor:yon-covariant, $\alpha$ is given by the element $\eta = \alpha_A(1_A) \colon X \to G(A)$, with $\alpha_Y(h) = G(h) \circ \eta$. Since $\alpha_Y$ is a bijection, each $f \colon X \to G(Y)$ is $G(h) \circ \eta$ for exactly one $h$. So $(A, \eta)$ is a universal arrow, and this is the statement that $\eta$ is a universal element of the functor. If each $X$ has one, @thm:adj-universal-arrows gives the left adjoint.
:::

::: solution exr:adj-polarity
1. Both conditions say that $(a, b) \in R$ for all $a \in A$ and $b \in B$.
2. The two maps reverse the inclusions, so they form a Galois connection between $\mathcal{P}(X)$ and $\mathcal{P}(Y)^{\mathrm{op}}$. By @prop:adj-galois-closure, $A \mapsto A''$ is a closure operator, the closed sets are the sets $B'$, and the two maps are inverse bijections between the closed sets of $X$ and of $Y$ that reverse the order. An intersection of sets $B_i'$ is $(\bigcup B_i)'$, so the closed sets are closed under intersections. Hence they form a complete lattice, with the intersection as the greatest lower bound and the closure of the union as the least upper bound.
3. For $A = \{2, 3\}$, $A' = \{6, 12\}$, the common multiples, and $A'' = \{1, 2, 3, 6\}$, the common divisors of $6$ and $12$. For $A = \{4\}$, $A' = \{4, 12\}$ and $A'' = \{1, 2, 4\}$. In general $B'$ is the set of the divisors of the greatest common divisor of $B$, or all of $X$ for $B = \varnothing$. So the closed sets are the six sets of the divisors of $d$, for $d$ in $\{1, 2, 3, 4, 6, 12\}$.
:::

::: solution exr:adj-faithful
By the proof of @thm:adj-reflective, $G(b) = \varphi(b \circ \varepsilon_Y)$ for $b \colon Y \to Y'$. Since $\varphi$ is a bijection, $G(b) = G(b')$ exactly when $b \circ \varepsilon_Y = b' \circ \varepsilon_Y$. So $G$ is faithful exactly when $b \circ \varepsilon_Y = b' \circ \varepsilon_Y$ implies $b = b'$ for all $Y'$, that is, when each $\varepsilon_Y$ is an epimorphism. Dually, $F$ is faithful exactly when each $\eta_X$ is a monomorphism. For $D \dashv U$, the counit $D(U(X)) \to X$ is the identity map of the points, which is onto, so it is an epimorphism in $\mathsf{Top}$. And $U$ is faithful, as the statement predicts.
:::

::: solution exr:adj-reflective-limits
1. Let $p_i \colon L \to D(i)$ be the limit cone. Each $D(i)$ is in $\mathcal{A}$, so $p_i$ factors as $q_i \circ \eta_L$ with $q_i \colon R(L) \to D(i)$. By uniqueness, the $q_i$ form a cone, so there is $s \colon R(L) \to L$ with $p_i \circ s = q_i$. Then $p_i \circ s \circ \eta_L = p_i$, so $s \circ \eta_L = 1_L$. Also $\eta_L \circ s \circ \eta_L = \eta_L$, and both $\eta_L \circ s$ and $1_{R(L)}$ factor $\eta_L$ through $\eta_L$, so they are equal by uniqueness. Hence $\eta_L$ is an isomorphism, and $R(L)$ with the cone $q_i$ is a limit of $D$ in $\mathcal{A}$, since $\mathcal{A}$ is full.
2. Let $s_i \colon D(i) \to S$ be the colimit cocone. The maps $\eta_S \circ s_i \colon D(i) \to R(S)$ form a cocone in $\mathcal{A}$, since $\mathcal{A}$ is full. For an object $A$ of $\mathcal{A}$, the cocones from $D$ to $A$ are the cocones from $I \circ D$ to $I(A)$. They correspond to the morphisms $S \to I(A)$, and by the universal property of $\eta_S$ to the morphisms $R(S) \to A$. So each cocone to $A$ factors through the maps $\eta_S \circ s_i$ in exactly one way, and $R(S)$ is a colimit of $D$.
3. $\mathsf{Top}$ is complete and cocomplete (@thm:lim-top), and $\mathsf{CHaus}$ is reflective by @prop:adj-stone-cech, so parts 1 and 2 show that $\mathsf{CHaus}$ is complete and cocomplete. The coproduct of two compact Hausdorff spaces is their disjoint union, which is compact Hausdorff, so the reflection does not change it. The coproduct of countably many points is $\beta \mathbb{N}$, the reflection of the discrete space $\mathbb{N}$.
:::

::: solution exr:adj-kan
1. A homomorphism $A \otimes B \to C$ is a bilinear map $A \times B \to C$, and a bilinear map $\beta$ is a homomorphism $a \mapsto \beta(a, -)$ from $A$ to $\operatorname{Hom}(B, C)$. Composing with $u \colon A' \to A$ and $k \colon C \to C'$ acts in the same way on both sides, so the bijection is natural.
2. By @thm:adj-preserves-limits, the left adjoint $- \otimes B$ preserves colimits, such as direct sums and cokernels, which are coequalizers. The right adjoint $\operatorname{Hom}(B, -)$ preserves limits, such as products and kernels.
3. $\mathbb{Z}/m$ is the cokernel of $m \colon \mathbb{Z} \to \mathbb{Z}$. Tensoring with $\mathbb{Z}/n$ and using $\mathbb{Z} \otimes \mathbb{Z}/n \cong \mathbb{Z}/n$, we get that $\mathbb{Z}/m \otimes \mathbb{Z}/n$ is the cokernel of multiplication by $m$ on $\mathbb{Z}/n$. Its image is the subgroup generated by $\gcd(m, n)$, so the cokernel is $\mathbb{Z}/\gcd(m, n)$.
:::

::: solution exr:adj-lawvere
1. $\exists_p(A) \subseteq B$ says that $(x, y) \in A$ implies $y \in B$, which is $A \subseteq p^{-1}(B)$. And $p^{-1}(B) \subseteq A$ says that $y \in B$ implies $(x, y) \in A$ for all $x$, which is $B \subseteq \forall_p(A)$. These are $f_\ast$ and $\forall_f$ of @sec:adj-gallery for $f = p$.
2. A left adjoint preserves least upper bounds and a right adjoint preserves greatest lower bounds (@thm:adj-preserves-limits). With $A = \{0\} \times Y$ and $B = \{1\} \times Y$, $\forall_p(A) = \forall_p(B) = \varnothing$ but $\forall_p(A \cup B) = Y$.
3. Both sides are the set of the $y' \in Y'$ such that $(x, g(y')) \in A$ for some $x \in X$.
:::

::: solution exr:adj-galois-compute
1. The fibres of $f$ are $\{0, 1\}$, $\{2\}$ and $\{3\}$. So $f_\ast(\{0, 3\}) = \{0, 2\}$, the mask $5$, and $\forall_f(\{0, 1, 2\}) = \{0, 1\}$, the mask $3$, since the fibre $\{3\}$ of $2$ is not in $\{0, 1, 2\}$. The program finds the same values.
2. The closed subsets of $\{0, 1, 2, 3\}$ are the $8$ unions of fibres. Since $f$ is onto, all $8$ subsets of $\{0, 1, 2\}$ are closed. Both lists have length $8$.
3. The constant map to the top preserves all greatest lower bounds, so it has a lower adjoint: $x \le G(y)$ holds for all $y$, and the least $y$ is $\varnothing$. So `LeftAdjoint` returns the constant map $\varnothing$.
:::

::: solution exr:adj-lean-triangle
The first statement is the field `right_triangle_components`, and the second follows from `homEquiv_unit`, which rewrites the transpose as `adj.unit.app _ ≫ G.map _`:

```lean
import Mathlib.CategoryTheory.Adjunction.Basic
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.unit.app (G.obj Y) ≫ G.map (adj.counit.app Y) = 𝟙 (G.obj Y) :=
  adj.right_triangle_components Y

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.homEquiv (G.obj Y) Y (adj.counit.app Y) = 𝟙 (G.obj Y) := by
  rw [Adjunction.homEquiv_unit, adj.right_triangle_components]
```

The second proof is the computation $\varphi(\varepsilon_Y) = G(\varepsilon_Y) \circ \eta_{G(Y)} = 1_{G(Y)}$ of @thm:adj-unit-counit.
:::
