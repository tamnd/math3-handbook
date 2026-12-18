---
title: Solutions
---

## Check yourself

::: answer chk:fnt-functors
1. The group $\{\pm 1\}$ is abelian, so it is its own abelianization. The commutator subgroup of $S_3$ is $A_3$, so the functor gives the map $S_3/A_3 \to \{\pm 1\}$ that sends the coset of the transpositions to $-1$. It is an isomorphism.
2. The map $n \mapsto 3n$ is a homomorphism of $(\mathbb{Z}, +)$, so it sends the identity $0$ to $0$ and a composite $m + n$ to $3m + 3n$. It is a functor. The map $n \mapsto n + 1$ sends the identity $0$ to $1$, which is not the identity, so it is not a functor.
3. The circle and the figure eight are path connected, so $\pi_0$ sends each of them to a set with $1$ element. Two disjoint circles have $2$ path components. Sets with $1$ and $2$ elements are not isomorphic, so by @prop:fnt-preserves-iso the spaces are not homeomorphic.
:::

::: answer chk:fnt-contravariant
1. The matrix of $T$ is the matrix with rows $(0, -1)$ and $(1, 0)$. The matrix of $T'$ in the dual basis is its transpose, with rows $(0, 1)$ and $(-1, 0)$. So $T'$ is the rotation by a right angle in the other direction.
2. $f^{-1}(3\mathbb{Z}) = \{n : 2n \in 3\mathbb{Z}\} = 3\mathbb{Z}$, since $3$ divides $2n$ exactly when $3$ divides $n$. The direct image is $f(3\mathbb{Z}) = 6\mathbb{Z}$.
3. A map $h \colon \{0, 1\} \to Y$ is the pair $(h(0), h(1))$, so $\operatorname{Hom}(\{0, 1\}, Y)$ is in bijection with $Y \times Y$. The map $h \mapsto g \circ h$ becomes $(y_0, y_1) \mapsto (g(y_0), g(y_1))$.
:::

::: answer chk:fnt-full-faithful
1. It is faithful: two ring homomorphisms with the same underlying additive map are equal. It is not full: $n \mapsto 2n$ is a homomorphism $\mathbb{Z} \to \mathbb{Z}$ of abelian groups, and it is not a ring homomorphism, since it sends $1$ to $2$.
2. In the category of a preorder there is at most one morphism between two objects. A map from a set with at most one element is always injective.
3. No. The abelianization of $S_3$ is $S_3/A_3$. The identity of $S_3$ and the conjugation by $(1\,2)$ are different homomorphisms $S_3 \to S_3$, and both induce the identity map of $S_3/A_3$, since a conjugate of $g$ is congruent to $g$ modulo the commutator subgroup.
:::

::: answer chk:fnt-actions
1. Both functors send the one object to the set $G$. For left multiplication, the element $g$ goes to the map $x \mapsto gx$. For conjugation, it goes to the map $x \mapsto g x g^{-1}$.
2. A set $X$ with a map $s \colon X \to X$ such that $s \circ s = 1_X$, that is, a set with an involution.
3. The inclusion $\{0, 1, 2\} \to \{0, 1, 2, 3, 4, 5\}$.
:::

::: answer chk:fnt-natural
1. The upper path is $\mathcal{P}(f)(\eta_{\{1, 2\}}(1)) = f(\{1\}) = \{a\}$. The lower path is $\eta_{\{a\}}(f(1)) = \{a\}$. The two paths agree.
2. Yes for both. The identity maps give $f \circ 1_X = 1_Y \circ f$. For the maps $t_X \colon X \to \{\ast\}$, the constant functor sends $f$ to the identity of $\{\ast\}$, and $t_Y \circ f = t_X$, since both are maps to a set with one element.
3. The determinant of the matrix is $2 - 1 = 1$, and $f(1) = 1$. Reducing the entries first gives the same matrix over $\mathbb{Z}/5$, with determinant $2 \cdot 1 - 1 \cdot 1 = 1$. Both paths give $1 \in (\mathbb{Z}/5)^{\times}$.
:::

::: answer chk:fnt-functor-categories
1. An object is a set $X$ with an involution $s$, as in @chk:fnt-actions. A morphism from $(X, s)$ to $(Y, t)$ is a map $a \colon X \to Y$ with $a \circ s = t \circ a$.
2. Exactly when $a_0$ and $a_1$ are both bijections, by @thm:fnt-componentwise-iso.
3. $(H\alpha)_X = H(\alpha_X) \colon HF(X) \to HG(X)$. For $f \colon X \to Y$, apply $H$ to the square of $\alpha$: $HG(f) \circ H(\alpha_X) = H(G(f) \circ \alpha_X) = H(\alpha_Y \circ F(f)) = H(\alpha_Y) \circ HF(f)$.
:::

::: answer chk:fnt-cat
1. A functor $\mathsf{2} \to \mathsf{2}$ is a monotone map of $\{0 \le 1\}$, by @exr:fnt-monotone. There are $3$: the two constant maps and the identity. The map that exchanges $0$ and $1$ is not monotone. Only the identity is an isomorphism of $\mathsf{Cat}$.
2. $\operatorname{Hom}(f, g)(h) = 1_{\mathbb{N}} \circ h \circ f$, the map $\{0\} \to \mathbb{N}$ with $0 \mapsto h(1) = 6$.
3. Yes. A pair of maps $f \colon X \to X'$ and $g \colon Y \to Y'$ goes to $f \times g \colon X \times Y \to X' \times Y'$, $(x, y) \mapsto (f(x), g(y))$. The laws hold since the map acts on each coordinate.
:::

## Exercises

::: solution exr:fnt-forget-faithful
Two homomorphisms with the same underlying map are equal, so $U$ is faithful. It is not full: the map of $\mathbb{Z}/2$ that exchanges $0$ and $1$ is not a homomorphism, since it does not fix $0$. Two different groups can have the same underlying set: $\mathbb{Z}/4$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$ can both be put on the set $\{0, 1, 2, 3\}$. So $U$ is not injective on objects.
:::

::: solution exr:fnt-monotone
A functor $F \colon P \to Q$ is a map on elements, and for $x \le y$ it gives a morphism $F(x) \to F(y)$, that is, $F(x) \le F(y)$. So $F$ is monotone. Conversely, a monotone map sends each morphism $x \le y$ to the one morphism $F(x) \le F(y)$. The laws hold, since $Q$ has at most one morphism between two objects. The functor is full exactly when $F(x) \le F(y)$ implies $x \le y$.
:::

::: solution exr:fnt-mod-two
A homomorphism $f \colon A \to B$ sends $2a$ to $2f(a)$, so $f(2A) \subseteq 2B$, and $f$ induces $\bar f \colon A/2A \to B/2B$, $a + 2A \mapsto f(a) + 2B$. The identity induces the identity, and $\overline{g \circ f} = \bar g \circ \bar f$, since both send $a + 2A$ to $g(f(a)) + 2C$. The functor sends $\mathbb{Z}$ to $\mathbb{Z}/2$. In $\mathbb{Z}/6$, $2A = \{0, 2, 4\}$, so the quotient is $\mathbb{Z}/2$. In $\mathbb{Z}/2 \times \mathbb{Z}/4$, $2A = \{0\} \times \{0, 2\}$, so the quotient is $\mathbb{Z}/2 \times \mathbb{Z}/2$.
:::

::: solution exr:fnt-identity-constant
The identity functor sends $1_X$ to $1_X$ and $g \circ f$ to $g \circ f$. The constant functor sends every object to $D$ and every morphism to $1_D$. Then $1_X \mapsto 1_D$, and $g \circ f \mapsto 1_D = 1_D \circ 1_D$. It is faithful exactly when each $\operatorname{Hom}(X, Y)$ of $\mathcal{C}$ has at most one element, since all of $\operatorname{Hom}(X, Y)$ goes to $1_D$. So it is faithful exactly when $\mathcal{C}$ is a preorder.
:::

::: solution exr:fnt-split-mono
If $r \circ m = 1$, then $F(r) \circ F(m) = F(1) = 1$, so $F(m)$ is a split monomorphism. Now let $F$ be full and faithful, and let $F(f) \colon F(X) \to F(Y)$ have an inverse $h$. Since $F$ is full, $h = F(g)$ for some $g \colon Y \to X$. Then $F(g \circ f) = h \circ F(f) = 1 = F(1_X)$, and since $F$ is faithful, $g \circ f = 1_X$. In the same way $f \circ g = 1_Y$. So $f$ is an isomorphism.
:::

::: solution exr:fnt-pi0
Write $[x]$ for the path component of $x$. If $[x] = [x']$, there is a path $p$ from $x$ to $x'$, and $f \circ p$ is a path from $f(x)$ to $f(x')$. So $\pi_0(f)([x]) = [f(x)]$ is well defined. Then $\pi_0(1_X)[x] = [x]$ and $\pi_0(g \circ f)[x] = [g(f(x))] = \pi_0(g)(\pi_0(f)[x])$.

The plane is path connected, so $\pi_0(\mathbb{R}^2)$ has $1$ element. Let $L = \{\ell = 0\}$ for $\ell(x, y) = ax + by + c$ with $(a, b) \neq (0, 0)$. The two half planes $\{\ell > 0\}$ and $\{\ell < 0\}$ are convex, so path connected. A path from one to the other would give a continuous function $\ell \circ p$ that changes sign without a zero, against the intermediate value theorem. So $\pi_0(\mathbb{R}^2 \setminus L)$ has $2$ elements, and the spaces are not homeomorphic, by @prop:fnt-preserves-iso.
:::

::: solution exr:fnt-discrete
The only morphisms of $\mathcal{I}$ are the identities, and the square for $1_i$ is $\alpha_i \circ 1 = 1 \circ \alpha_i$. So every family is natural. In the example, there are $3^2 = 9$ maps $\{0, 1\} \to \{0, 1, 2\}$ and $2^1 = 2$ maps $\{0\} \to \{0, 1\}$, so $9 \cdot 2 = 18$ natural transformations.
:::

::: solution exr:fnt-singleton
For $f \colon X \to Y$ and $x \in X$, $\mathcal{P}(f)(\eta_X(x)) = f(\{x\}) = \{f(x)\} = \eta_Y(f(x))$. A natural transformation $\mathcal{P} \Rightarrow 1_{\mathsf{Set}}$ would have a component $\mathcal{P}(\varnothing) \to \varnothing$. But $\mathcal{P}(\varnothing) = \{\varnothing\}$ has one element, and there is no map from a set with one element to the empty set. So there is not even a family of maps, natural or not.
:::

::: solution exr:fnt-ab-full
A homomorphism between abelian groups is the same thing in $\mathsf{Ab}$ and in $\mathsf{Grp}$, so the inclusion is a bijection on each hom-set: it is full and faithful. For the same reason $\mathsf{CRing} \to \mathsf{Ring}$ is full and faithful. The forgetful functor $\mathsf{Ring} \to \mathsf{Ab}$ is faithful and not full, by @chk:fnt-full-faithful.
:::

::: solution exr:fnt-count-nats
1. Here $G(u)$ is the identity, so the condition is $a_0 = a_1 \circ u$. Each of the $4$ maps $a_1 \colon \{0, 1\} \to \{0, 1\}$ gives exactly one $a_0$. With the values listed in order: $a_1 = (0, 1)$ gives $a_0 = (0, 0, 1)$; $a_1 = (1, 0)$ gives $a_0 = (1, 1, 0)$; $a_1 = (0, 0)$ gives $a_0 = (0, 0, 0)$; $a_1 = (1, 1)$ gives $a_0 = (1, 1, 1)$. So there are $4$.
2. The condition is $u(a_0(x)) = a_1(u(x))$ for $x = 0, 1, 2$. So $a_0(x)$ must lie in $u^{-1}(a_1(u(x)))$, and $u^{-1}(0) = \{0, 1\}$ has $2$ elements and $u^{-1}(1) = \{2\}$ has $1$. For $a_1 = (0, 1)$: $2 \cdot 2 \cdot 1 = 4$ choices of $a_0$. For $a_1 = (0, 0)$: $2 \cdot 2 \cdot 2 = 8$. For $a_1 = (1, 1)$: $1$. For $a_1 = (1, 0)$: $1 \cdot 1 \cdot 2 = 2$. The total is $4 + 8 + 1 + 2 = 15$.
3. The test `TestSetNats` of the package builds both functors as values of type `SetFunctor` and checks that `SetNats(F, F)` is $15$ and `SetNats(F, G)` is $4$.
:::

::: solution exr:fnt-lean-iso
Rewrite the left side as the image of one composite, cancel the composite, and use the identity law of the functor:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C D : Type*} [Category C] [Category D] (F : C ⥤ D) {X Y : C} (f : X ⟶ Y) [IsIso f] :
    F.map f ≫ F.map (inv f) = 𝟙 (F.obj X) := by
  rw [← F.map_comp, IsIso.hom_inv_id, F.map_id]

example {C D : Type*} [Category C] [Category D] (F : C ⥤ D) {X Y : C} (f : X ⟶ Y) [IsIso f] :
    F.map (inv f) ≫ F.map f = 𝟙 (F.obj Y) := by
  rw [← F.map_comp, IsIso.inv_hom_id, F.map_id]
```

In the notation of the book, the first statement is $F(f^{-1}) \circ F(f) = 1_{F(X)}$. Together the two statements say that $F(f^{-1})$ is an inverse of $F(f)$, which is @prop:fnt-preserves-iso.
:::

::: solution exr:fnt-no-dual-fields
The polynomial $x^2 - 1$ has at most the $2$ roots $1$ and $-1$ in $K$. So at most $3$ elements of $K$ are $0$ or have square $1$, and a field with more than $3$ elements has an element $c$ with $c \neq 0$ and $c^2 \neq 1$. Take $V = W = K$ and $T(x) = cx$, an isomorphism. Then $T'(\psi) = c\psi$, and naturality gives $\theta_V(v) = T'(\theta_V(Tv)) = c^2 \theta_V(v)$. So $(c^2 - 1)\theta_V(v) = 0$, and $\theta_V = 0$, a contradiction. The size of $K$ is used to find $c$. In $\mathbb{F}_2$ and $\mathbb{F}_3$ every nonzero $c$ has $c^2 = 1$, and this argument fails.
:::

::: solution exr:fnt-mono-components
Let $\beta, \gamma \colon H \Rightarrow F$ with $\alpha \circ \beta = \alpha \circ \gamma$. Vertical composition is computed in components, so $\alpha_X \circ \beta_X = \alpha_X \circ \gamma_X$ for each $X$. Since $\alpha_X$ is a monomorphism, $\beta_X = \gamma_X$, so $\beta = \gamma$. Dually, if each $\alpha_X$ is an epimorphism, then $\beta \circ \alpha = \gamma \circ \alpha$ gives $\beta_X \circ \alpha_X = \gamma_X \circ \alpha_X$, so $\beta_X = \gamma_X$, and $\alpha$ is an epimorphism of $[\mathcal{C}, \mathcal{D}]$.
:::

::: solution exr:fnt-whiskering
1. $(K\alpha \circ \beta F)_X = K(\alpha_X) \circ \beta_{F(X)} = (\beta \ast \alpha)_X$. The naturality square of $\beta$ for the morphism $\alpha_X \colon F(X) \to G(X)$ of $\mathcal{D}$ says $K(\alpha_X) \circ \beta_{F(X)} = \beta_{G(X)} \circ H(\alpha_X)$, which is $(\beta G \circ H\alpha)_X$.
2. $K\alpha$ is natural by @chk:fnt-functor-categories. $\beta F$ is natural, since its square for $f$ is the square of $\beta$ for $F(f)$. A vertical composite of natural transformations is natural, so $\beta \ast \alpha$ is natural.
3. Use the notation of @thm:fnt-interchange. By part 1, and since $K(\beta_X \circ \alpha_X) = K(\beta_X) \circ K(\alpha_X)$, the left side is $K\beta \circ K\alpha \circ \delta F \circ \gamma F$. By part 1 again, the right side is $(K\beta \circ \delta G) \circ (J\alpha \circ \gamma F)$. Part 1 for $\delta$ and $\alpha$ gives $K\alpha \circ \delta F = \delta G \circ J\alpha$, since both are $\delta \ast \alpha$. So the two sides agree.
:::

::: solution exr:fnt-transpose-inverse
1. For $A$ with rows $(a, b)$ and $(c, d)$, $\det A = ad - bc$. A ring homomorphism $f$ gives $f(ad - bc) = f(a) f(d) - f(b) f(c) = \det f(A)$.
2. Write $\sigma_R(A) = (A^{\mathsf T})^{-1}$. Then $\sigma_R(AB) = (B^{\mathsf T} A^{\mathsf T})^{-1} = (A^{\mathsf T})^{-1} (B^{\mathsf T})^{-1} = \sigma_R(A) \sigma_R(B)$, so $\sigma_R$ is a homomorphism, and $\sigma_R \circ \sigma_R$ is the identity, so it is an isomorphism. A ring homomorphism $f$ applied to the entries commutes with the transpose, and $f(A) f(A^{-1}) = f(A A^{-1}) = 1$, so it commutes with the inverse. So $f(\sigma_R(A)) = \sigma_S(f(A))$, which is naturality.
3. Let $A$ have rows $(1, 1)$ and $(0, 1)$, and $B$ rows $(1, 0)$ and $(1, 1)$, completed by the identity matrix when $n > 2$. Then $AB$ has rows $(2, 1)$ and $(1, 1)$, and $BA$ has rows $(1, 1)$ and $(1, 2)$. Since $1 \neq 0$ in $R$, $AB \neq BA$, and also $A^{\mathsf T} B^{\mathsf T} = (BA)^{\mathsf T} \neq (AB)^{\mathsf T}$. So $A \mapsto A^{\mathsf T}$ does not respect products.
:::

::: solution exr:fnt-identity-nats
1. Each $a \mapsto na$ is a homomorphism of abelian groups, and $f(na) = n f(a)$ for every homomorphism $f$.
2. Let $n = \alpha_{\mathbb{Z}}(1)$. For $a \in A$, let $h_a \colon \mathbb{Z} \to A$ be the homomorphism with $h_a(1) = a$. Naturality for $h_a$ gives $\alpha_A(a) = \alpha_A(h_a(1)) = h_a(\alpha_{\mathbb{Z}}(1)) = h_a(n) = na$.
3. The same argument, with $h_g \colon \mathbb{Z} \to G$, $1 \mapsto g$, gives $\alpha_G(g) = g^n$. For $n \ge 2$, $(ab)^n = ab\,ab \cdots ab$ and $a^n b^n$ are different reduced words of the free group on $a$ and $b$. For $n \le -1$, the reduced word $(ab)^n = (b^{-1} a^{-1})^{-n}$ begins with $b^{-1}$ and $a^n b^n$ begins with $a^{-1}$. So only $n = 0$ and $n = 1$ give a homomorphism of every group, and both give natural transformations. In $S_3$ every element has order $1$, $2$ or $3$, so $g^n$ depends only on $n$ modulo $6$. The map is a homomorphism of $S_3$ exactly for $n \equiv 0$ and $n \equiv 1$ modulo $6$. For example, for $n = 2$ two transpositions $s$, $t$ with $st$ of order $3$ give $(st)^2 \neq 1 = s^2 t^2$.
:::

::: solution exr:fnt-character-dual
1. A homomorphism $\varphi \colon A \to B$ gives $\widehat{\varphi} \colon \widehat{B} \to \widehat{A}$, $\chi \mapsto \chi \circ \varphi$. This is a homomorphism for the pointwise sum, $\widehat{1_A}$ is the identity, and $\widehat{\psi \circ \varphi} = \widehat{\varphi} \circ \widehat{\psi}$, as for the dual space. The group $\widehat{A}$ is finite: a character is fixed by its values on a finite set of generators, and each value lies in the finite group $\frac{1}{|A|}\mathbb{Z}/\mathbb{Z}$.
2. Write $\kappa_A(a)(\chi) = \chi(a)$. Each $\kappa_A$ is a homomorphism. For $\varphi \colon A \to B$, the double hat sends $\Phi$ to $\Phi \circ \widehat{\varphi}$, and $\kappa_A(a) \circ \widehat{\varphi}$ sends $\chi$ to $\chi(\varphi(a)) = \kappa_B(\varphi(a))(\chi)$. This is naturality. For $A = \mathbb{Z}/n$, a character is fixed by $\chi(1)$, which can be any element of $\frac{1}{n}\mathbb{Z}/\mathbb{Z}$, so $\widehat{A} \cong \mathbb{Z}/n$. By A3, Chapter 8, a finite abelian group is a product of cyclic groups, and the hat of a finite product is the product of the hats. So $|\widehat{A}| = |A|$, and $|\widehat{\widehat{A}}| = |A|$. If $a \neq 0$, a character of a cyclic factor where $a$ has a nonzero coordinate gives $\chi$ with $\chi(a) \neq 0$. So $\kappa_A$ is injective, and so bijective.
3. Suppose $\theta_A \colon A \to \widehat{A}$ are isomorphisms with $\widehat{\varphi} \circ \theta_B \circ \varphi = \theta_A$ for every isomorphism $\varphi$. Take $A = B = \mathbb{Z}/5$ and $\varphi(x) = 2x$. Then $\widehat{\varphi}(\chi) = 2\chi$, and $\theta_A(x) = 2\,\theta_A(2x) = 4\,\theta_A(x)$. So $3\,\theta_A(x) = 0$. Every element of $\widehat{\mathbb{Z}/5}$ has order $1$ or $5$, so $\theta_A(x) = 0$, a contradiction.
:::

::: solution exr:fnt-center-category
1. The identity transformation is in the center, and a vertical composite of two elements is one, so the center is a monoid. Let $\alpha$ and $\beta$ be in the center, and write $1$ for the identity transformation of $1_{\mathcal{C}}$. The components of @def:fnt-horizontal give $\alpha \ast 1 = \alpha = 1 \ast \alpha$. Now take all functors in @thm:fnt-interchange equal to $1_{\mathcal{C}}$. Then $\alpha \circ \beta = (\alpha \circ 1) \ast (1 \circ \beta) = (\alpha \ast 1) \circ (1 \ast \beta) = \alpha \ast \beta$, and in the same way $\beta \circ \alpha = (1 \circ \alpha) \ast (\beta \circ 1) = (1 \ast \beta) \circ (\alpha \ast 1) = \alpha \ast \beta$. So $\alpha \circ \beta = \beta \circ \alpha$.
2. A natural transformation from the identity of $\mathsf{B}G$ to itself is one element $c$ with $g c = c g$ for all $g \in G$, by @ex:fnt-horizontal. These are the elements of the center of $G$, and the composite is the product.
3. For $r \in R$, multiplication by $r$ is $R$-linear on each module, since $R$ is commutative, and it commutes with every $R$-linear map. So it is in the center. Conversely, let $\alpha$ be in the center and $r = \alpha_R(1)$. For $m \in M$, the map $h_m \colon R \to M$, $s \mapsto sm$, is $R$-linear, and naturality gives $\alpha_M(m) = h_m(\alpha_R(1)) = rm$. Different $r$ give different maps on $R$. So the center is in bijection with $R$.
:::
