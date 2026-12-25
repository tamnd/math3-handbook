---
title: Solutions
---

## Check yourself

::: answer chk:mnct-opening
1. The five products are $((ab)c)d$, $(a(bc))d$, $(ab)(cd)$, $a((bc)d)$ and $a(b(cd))$. In one step you reach $(a(bc))d$ and $(ab)(cd)$.
2. $p_6 = 1 \cdot 14 + 1 \cdot 5 + 2 \cdot 2 + 5 \cdot 1 + 14 \cdot 1 = 42$.
3. The short route has the factor $c^2$ and the long route $c^3$. They agree for $c = 0$ and $c = 1$. For $c = 0$ the map $c \alpha$ is not an isomorphism, so only $\alpha$ itself is left.
:::

::: answer chk:mnct-examples
1. There are two subsets of $I \times I$: the empty relation $\varnothing$ and the identity $\{(\ast, \ast)\}$. A composite is the identity only if both relations are, and otherwise it is $\varnothing$.
2. The part of degree $0$ is $V_0 \otimes V_0 \oplus V_1 \otimes V_1$ with the dimension $4 + 1 = 5$. The part of degree $1$ is $V_0 \otimes V_1 \oplus V_1 \otimes V_0$ with the dimension $2 + 2 = 4$.
3. The homomorphism $g \mapsto \chi(g) \psi(g)$, since $g(v \otimes w) = \chi(g) v \otimes \psi(g) w$.
:::

::: answer chk:mnct-unit
1. When we cancel $\alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B)$ on the right of both sides.
2. The only map, $\ast \mapsto 0$.
3. Both sides of the triangle send $(v \otimes c) \otimes w$ to $2c \, v \otimes w$. The condition $\lambda'(u(c) \otimes v) = cv$ says $2 u(c) = c$, so $u(c) = c/2$.
:::

::: answer chk:mnct-scalars
1. For the right unit law $s \star 1_I = s$. The naturality of $\rho$ gives this law with $\rho_I$, and the product $\star$ is defined with $\lambda_I$.
2. Let $a \cdot b = ab$, and let $a \star b = 1$ if $a = b$ and $0$ otherwise. Both have the unit $1$. We have $(0 \star 0) \cdot (0 \star 1) = 1 \cdot 0 = 0$, but $(0 \cdot 0) \star (0 \cdot 1) = 0 \star 0 = 1$.
3. The center of the matrix ring is the set of the scalar matrices, so $\operatorname{End}(I) \cong K$ by @prop:mnct-center.
:::

::: answer chk:mnct-functors
1. It is not strong, since $4mn \neq 2mn$ for $m, n \ge 1$. It is lax with $\varphi((v, v') \otimes (w, w')) = (v \otimes w, v' \otimes w')$ and $\varphi_0(c) = (c, c)$. In each of the two components, @eq:mnct-lax-assoc and @eq:mnct-lax-unit are the equations of the identity functor.
2. A morphism $K \to V$ keeps degrees, and $K$ has degree $1$. So a point is a vector of $V_1$, where $1$ is the neutral element of $G$.
3. A pair of the elements $u = \sum_x u_x e_x$ of $K^{(X)}$ and $v = \sum_y v_y e_y$ of $K^{(Y)}$ goes to $u \otimes v$ and then to $\sum_{x, y} u_x v_y \, e_{(x, y)}$.
:::

::: answer chk:mnct-equivalence
1. No. The free vector space functor is strong, and its right adjoint, the forgetful functor to sets, is only lax: $U(V) \times U(W) \to U(V \otimes W)$ is not a bijection for $V = W = K$ if $K$ has more than one element, since $(0, 0)$ and $(0, 1)$ have the same image.
2. By @thm:adj-adjoint-equivalence we can choose $\eta$ and $\varepsilon$ such that $G$ is an adjoint quasi-inverse. By @thm:mnct-equivalence it has a strong monoidal structure, and as a quasi-inverse it is an equivalence of categories.
3. Here $(f \boxtimes 1)(2i + k) = 2 f(i) + k$, so $0, 1, 2, 3$ go to $2, 3, 0, 1$.
:::

::: answer chk:mnct-cocycle
1. The equation is $\omega(1, 1, 1) \, \omega(0, 0, 1) \, \omega(0, 1, 1) = \omega(0, 1, 0) \, \omega(1, 1, 1)$, that is $(-1) \cdot 1 \cdot 1 = 1 \cdot (-1)$.
2. Then $-1 = 1$, so $\omega$ is the constant $1$. This is $\partial \beta$ for $\beta = 1$.
3. The equation says $(-1)^3 = (-1)^2$. So it is a cocycle only if $K$ has characteristic $2$. This is the map $-\alpha$ of @sec:mnct-opening.
4. We have $2 + 1 \ge 3$, so $\kappa(2, 1) = 1$ and the value is $\zeta^2 = e^{4 \pi i/3}$.
:::

## Exercises

::: solution exr:mnct-pentagon-sets
The short route is $(((x, y), z), t) \mapsto ((x, y), (z, t)) \mapsto (x, (y, (z, t)))$. The long route is $(((x, y), z), t) \mapsto ((x, (y, z)), t) \mapsto (x, ((y, z), t)) \mapsto (x, (y, (z, t)))$. For the triangle, $\alpha$ and then $1 \times \lambda$ give $((x, \ast), y) \mapsto (x, (\ast, y)) \mapsto (x, y)$, and $\rho \times 1$ gives $(x, y)$ at once.
:::

::: solution exr:mnct-rho-unit
The naturality of $\rho$ for the morphism $\rho_A \colon A \otimes I \to A$ says $\rho_A \circ \rho_{A \otimes I} = \rho_A \circ (\rho_A \otimes 1_I)$. Since $\rho_A$ is an isomorphism, we can cancel it. The second equation is the same with $\lambda_A$. We need only that $\rho$ and $\lambda$ are natural isomorphisms, and neither the pentagon nor the triangle.
:::

::: solution exr:mnct-end-unit
For the product of sets there is one map $\{\ast\} \to \{\ast\}$, and for the disjoint union there is one map $\varnothing \to \varnothing$. For $K$-spaces each linear map $K \to K$ is multiplication by an element of $K$. For graded spaces the unit is $K$ in degree $1$, and all these maps keep the degree. So the numbers are $1$, $1$, $q$ and $q$.
:::

::: solution exr:mnct-power-set
1. Both sides of @eq:mnct-lax-assoc send $((S, T), U)$ to $S \times (T \times U)$, since the image of $(S \times T) \times U$ under $\alpha$ is this set. For the unit, $(\ast, S) \mapsto \{\ast\} \times S$, and its image under $\lambda$ is $S$. The equation for $\rho$ is similar.
2. In a strong functor $\varphi_0$ is a bijection from $\{\ast\}$ to $P(\{\ast\})$. But this set has the two elements $\varnothing$ and $\{\ast\}$.
3. If $S$ and $T$ are not empty, the projections of $S \times T$ are $S$ and $T$, so the result is $(S, T)$. If one of them is empty, then $S \times T = \varnothing$ and the result is $(\varnothing, \varnothing)$.
:::

::: solution exr:mnct-topological-group
1. If $H$ is a homotopy of loops from $f$ to $f'$ and $H'$ is one from $g$ to $g'$, then $(t, s) \mapsto H(t, s) H'(t, s)$ is a homotopy of loops from $f \cdot g$ to $f' \cdot g'$, since the product of $G$ is continuous and $ee = e$. The constant loop $c_e$ satisfies $f(t) e = f(t) = e f(t)$, so $[c_e]$ is a unit for $\star$. For the product of loops it is the unit of the group $\pi_1(G, e)$.
2. The loops $t \mapsto f(t) g(t)$ and $t \mapsto f'(t) g'(t)$, one after the other, are the loop
$$ t \mapsto \begin{cases} f(2t) \, g(2t) & \text{if } t \le 1/2 , \\ f'(2t - 1) \, g'(2t - 1) & \text{if } t \ge 1/2 . \end{cases} $$
This is also the pointwise product of $f * f'$ and $g * g'$. So @eq:mnct-two-products holds, and the theorem says that the two products are equal and commutative.
3. Only that the product is continuous and that $e$ is a two-sided unit. The associative law and the inverses are not needed.
:::

::: solution exr:mnct-invariants
A morphism $f \colon V \to W$ sends $V^G$ to $W^G$, since $g f(v) = f(gv) = f(v)$. So we have a functor. For $v \in V^G$ and $w \in W^G$ we have $g(v \otimes w) = v \otimes w$, so the inclusion $V^G \otimes W^G \to V \otimes W$ has its image in $(V \otimes W)^G$. This is $\varphi_{V, W}$. It is injective, since a basis of $V^G$ and a basis of $W^G$ extend to bases of $V$ and $W$. The map $\varphi_0 \colon K \to K^G = K$ is the identity. All maps are restrictions of the maps of vector spaces, so @eq:mnct-lax-assoc and @eq:mnct-lax-unit hold.

For dimension $1$ the space $V^G$ is $V$ if $\chi = 1$, and $0$ otherwise. So $V^G \otimes W^G$ has dimension $1$ exactly if $\chi = \psi = 1$, and $(V \otimes W)^G$ has dimension $1$ exactly if $\chi \psi = 1$. The map $\varphi_{V, W}$ is an isomorphism except in the case $\chi \psi = 1$ with $\chi \neq 1$.
:::

::: solution exr:mnct-graded-characters
Let $\theta$ be a natural transformation of the identity functor. On $K_a$ it is a scalar $\chi(a) \in K$. For a vector $v \in V_a$ take the morphism $K_a \to V$, $1 \mapsto v$. By naturality $\theta_V(v) = \chi(a) v$. Conversely, for each map $\chi \colon G \to K$ this formula defines a natural transformation. The first equation of @eq:mnct-transformation says $\theta_{V \otimes W} = \theta_V \otimes \theta_W$. On $K_a \otimes K_b$ this is $\chi(ab) = \chi(a) \chi(b)$, and this is enough for all $V$ and $W$. The second equation says $\chi(1) = 1$. So $\chi(a) \chi(a^{-1}) = 1$, and $\chi$ is a homomorphism to $K^\times$.

For $\mathbb{Z}/2$ we need $\chi(1)^2 = 1$, so $\chi(1) = \pm 1$. These are two transformations, and one if $K$ has characteristic $2$.
:::

::: solution exr:mnct-one-object
1. If there is a monoidal structure, then the unit object is $\ast$ and $\operatorname{End}(\ast) = M$ is commutative by @cor:mnct-scalars. Conversely, let $M$ be commutative, and let $m \otimes n = mn$. The interchange law says $(m' m)(n' n) = (m' n')(m n)$, which holds. With $\alpha = \lambda = \rho = 1$ all axioms hold.
2. Let $a$ be the element $\alpha$. Then $1 \otimes a = a = a \otimes 1$, so the pentagon says $a^3 = a^2$. Since $a$ is invertible, $a = 1$. The triangle says $\lambda = \rho$. For an invertible element $u$ the maps $\lambda = \rho = u$ are natural, since $M$ is commutative, and the triangle holds.
:::

::: solution exr:mnct-equivalence-compose
Let $F$ and $F'$ be monoidal equivalences with quasi-inverses $G$ and $G'$. By @prop:mnct-compose, $F' \circ F$ is strong monoidal. It is an equivalence with the quasi-inverse $G \circ G'$, since $G G' F' F \cong G F \cong 1$ and $F' F G G' \cong F' G' \cong 1$. The identity functor is a monoidal equivalence, so the relation is reflexive. It is symmetric by @thm:mnct-equivalence and transitive by the first part.
:::

::: solution exr:mnct-identity-endomorphisms
1. By @prop:mnct-center they are the elements of the center. This is $\mathbb{Z}$ for $\mathbb{Z}$, and it is the set of the scalar matrices, a copy of $K$, for $M_n(K)$. An element $\sum_g x_g g$ of $K[S_3]$ is central exactly if $x_g$ is constant on conjugacy classes. The group $S_3$ has $3$ classes, so the center has dimension $3$.
2. Let $\theta$ be natural. An endomorphism of $\mathbb{Z}/n$ is multiplication by some $c_n \in \mathbb{Z}/n$. The naturality for the quotient map $\mathbb{Z}/n \to \mathbb{Z}/m$ gives the condition on $c_n$ and $c_m$. If $x \in A$ has order $n$, the homomorphism $\mathbb{Z}/n \to A$, $1 \mapsto x$, gives $\theta_A(x) = c_n x$. So $\theta$ is determined by the family. Conversely, let a family be given, and put $\theta_A(x) = c_n x$ for any $n$ with $nx = 0$. By the condition this does not depend on $n$. For $x, y \in A$ and $n = \lvert A \rvert$ we get $\theta_A(x + y) = \theta_A(x) + \theta_A(y)$, and $\theta$ commutes with homomorphisms.

For $n = 2^k m$ with $m$ odd let $c_n$ be the class with $c_n \equiv 0 \pmod{2^k}$ and $c_n \equiv 1 \pmod m$. These classes satisfy the condition. If an integer $c$ gave this family, it would be divisible by all powers of $2$, so $c = 0$. But $c \equiv 1 \pmod 3$. The transformation is the projection of a finite abelian group to its part of odd order.
:::

::: solution exr:mnct-normalize
1. We insert @eq:mnct-coboundary in the left-hand side $\partial \beta(b, c, d) \, \partial \beta(a, bc, d) \, \partial \beta(a, b, c)$ of @eq:mnct-cocycle. The factors $\beta(bc, d)$, $\beta(b, c)$ and $\beta(a, bc)$ cancel, and the result is
$$ \frac{\beta(c, d) \, \beta(b, cd) \, \beta(a, bcd)}{\beta(abc, d) \, \beta(ab, c) \, \beta(a, b)} . $$
In the right-hand side $\partial \beta(a, b, cd) \, \partial \beta(ab, c, d)$ the factor $\beta(ab, cd)$ cancels, and the result is the same.
2. For $a = b = c = d = 1$ the equation @eq:mnct-cocycle says $\omega(1, 1, 1)^3 = \omega(1, 1, 1)^2$.
3. We have $\partial \beta(a, 1, b) = \beta(1, b)/\beta(a, 1)$. Let $\beta(a, 1) = \omega(a, 1, 1)$ and $\beta(1, b) = \omega(1, 1, b)^{-1}$, and $\beta(a, b) = 1$ if $a \neq 1$ and $b \neq 1$. For $a = b = 1$ the two rules agree by part 2. The equation for $(a, 1, 1, b)$ gives $\omega(a, 1, b) = \omega(a, 1, 1) \, \omega(1, 1, b)$. So $\omega(a, 1, b) \, \partial \beta(a, 1, b) = 1$. By part 1, $\omega \cdot \partial \beta$ is a cocycle, and it is normalized.
:::

::: solution exr:mnct-z3
1. We need $a \neq 0$ and $b + c \ge 3$. The pairs $(b, c)$ are $(1, 2)$, $(2, 1)$ and $(2, 2)$. So there are $2 \cdot 3 = 6$ triples.
2. By @prop:mnct-coboundary the functor exists exactly if $\omega_l/\omega_k$ is a coboundary. This quotient is $\omega_\xi$ of @eq:mnct-cyclic with $\xi = \zeta^{l - k}$. By @prop:mnct-cyclic it is a coboundary only for $\xi = 1$, that is for $k = l$.
:::

::: solution exr:mnct-no-fibre-functor
Let $(F, \varphi, \varphi_0)$ be such a functor and $L = F(K_1)$. We have $K_1 \otimes K_1 \cong K_0 = I$ by the map $m \colon c \otimes d \mapsto cd$. So $L \otimes L \cong F(K_1 \otimes K_1) \cong F(I) \cong K$, and $L$ has dimension $1$. Let $\mu = \varphi_0^{-1} \circ F(m) \circ \varphi \colon L \otimes L \to K$ be this isomorphism.

In $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ there are two morphisms $(K_1 \otimes K_1) \otimes K_1 \to K_1$. One is $\lambda \circ (m \otimes 1)$, and it sends $(1 \otimes 1) \otimes 1$ to $1$. The other is $\rho \circ (1 \otimes m) \circ \alpha^\omega$, and it sends this vector to $\omega(1, 1, 1) = -1$. So the first is $-1$ times the second. Now apply $F$, which is $K$-linear, and compose with $\varphi_{K_1 \otimes K_1, K_1} \circ (\varphi_{K_1, K_1} \otimes 1)$. By the naturality of $\varphi$, @eq:mnct-lax-assoc and @eq:mnct-lax-unit this gives
$$ \lambda_L \circ (\mu \otimes 1) = - \rho_L \circ (1 \otimes \mu) \circ \alpha . $$
Take a vector $l \neq 0$ in $L$, and let $\mu(l \otimes l) = s \neq 0$. On $(l \otimes l) \otimes l$ the left-hand side is $sl$, and the right-hand side is $-sl$. So $2s = 0$, which is false in $K$.
:::

::: solution exr:mnct-cyclic-classes
The equation @eq:mnct-cocycle for $(a, b, j, 1)$ is $\omega(b, j, 1) \, \omega(a, b + j, 1) \, \omega(a, b, j) = \omega(a, b, j + 1) \, \omega(a + b, j, 1)$. We multiply over all $j \in \mathbb{Z}/n$. The products of $\omega(a, b, j)$ and of $\omega(a, b, j + 1)$ cancel, and we get $F(b) F(a) = F(a + b)$. So $F$ is a homomorphism, and $N(\omega) = F(1)$ satisfies $N(\omega)^n = 1$. The map $N$ is multiplicative, and it is $1$ on coboundaries by @prop:mnct-cyclic. So it is defined on classes. By the same proposition it takes all $n$ roots of unity as values.

It remains to show that $\omega$ is a coboundary if $N(\omega) = 1$. By @exr:mnct-normalize we may take $\omega$ normalized. Coboundaries do not change $N$. Since $F(1) = 1$, we have $F(a) = 1$ for all $a$. For $0 \le b < n$ let $\beta(a, b) = \prod_{j = 0}^{b - 1} \omega(a, j, 1)$. Then $\beta(a, b + 1) = \omega(a, b, 1) \, \beta(a, b)$ for all $b \in \mathbb{Z}/n$; for $b = n - 1$ this uses $F(a) = 1$. Also $\beta(a, 1) = \omega(a, 0, 1) = 1$. So $\partial \beta(a, b, 1) = \beta(a, b + 1)/\beta(a, b) = \omega(a, b, 1)$. The cocycle $\omega' = \omega/\partial \beta$ has $\omega'(a, b, 1) = 1$ for all $a$ and $b$. The equation for $(a, b, c, 1)$ now says $\omega'(a, b, c) = \omega'(a, b, c + 1)$. So $\omega'(a, b, c) = \omega'(a, b, 1) = 1$, and $\omega = \partial \beta$.
:::

::: solution exr:mnct-compute-z4
1. `Pentagon(Cyclic(4), Carry(4, k), 4)` returns true for each $k$, and `Invariant(4, Carry(4, k), 4)` is $k$. By @prop:mnct-cyclic the four cocycles are in four different classes.
2. Exactly $11$ equations fail. Each of the five factors of @eq:mnct-cocycle is $\omega(1, 1, 1)$ for $4$ quadruples, which gives $20$ cases. For $(0, 1, 1, 1)$, $(1, 0, 1, 1)$, $(1, 1, 0, 1)$ and $(1, 1, 1, 0)$ the changed value is on both sides and cancels. This takes away $8$ cases. For $(1, 1, 1, 1)$ it is twice on the left-hand side, and the side changes by $i^2 = -1$. The other $10$ quadruples have it once.
:::

::: solution exr:mnct-lean-units
The proof follows the last part of the proof of @thm:mnct-kelly. The step `h1` is $\lambda_{I \otimes I} = 1_I \otimes \lambda_I$, and `h2` is $\lambda_I \otimes 1_I = \rho_I \otimes 1_I$. The lemma `leftUnitor_tensor_hom` is @eq:mnct-kelly-left, and `whiskerRight_iff` is the cancellation of the unit.

```lean
import Mathlib.CategoryTheory.Monoidal.Category
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] :
    (λ_ (𝟙_ C)).hom = (ρ_ (𝟙_ C)).hom := by
  have h1 : (λ_ (𝟙_ C ⊗ 𝟙_ C)).hom = 𝟙_ C ◁ (λ_ (𝟙_ C)).hom :=
    ((cancel_mono _).1 (leftUnitor_naturality (λ_ (𝟙_ C)).hom)).symm
  have h2 : (λ_ (𝟙_ C)).hom ▷ 𝟙_ C = (ρ_ (𝟙_ C)).hom ▷ 𝟙_ C := by
    rw [← MonoidalCategory.triangle, ← h1, leftUnitor_tensor_hom, Iso.hom_inv_id_assoc]
  exact (whiskerRight_iff _ _).1 h2
```
:::
