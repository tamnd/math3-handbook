---
title: Solutions
---

## Check yourself

::: answer chk:tnag-opening
1. $\Delta(b) = a \otimes b + b \otimes d$, so the sum is $S(a) b + S(b) d = db - bd = 0 = \varepsilon(b)$.
2. There are six: a matrix over $\mathbb{F}_2$ with determinant 1 is an invertible one, and there are $3 \cdot 2$ of these. The determinant of $1 + eN$ is $1 + e \operatorname{tr}(N)$, since $e^2 = 0$. So the condition is $\operatorname{tr}(N) = 0$.
3. $t = 1$ and $t = -1$. The family of $t = -1$ is $(-1)^n$ on $V_n$. It is the identity exactly on the $V$ with only even degrees.
:::

::: answer chk:tnag-group-schemes
1. It is $t \mapsto t^2$. The image of the map of algebras is $K[x^2, x^{-2}]$, which does not contain $x$. So it is no closed embedding.
2. Let $\varphi \colon \mathcal{O}(G') \to \mathcal{O}(G)$ be the map of $f$. A point $g$ lies in the kernel exactly if $g \circ \varphi = \eta \circ \varepsilon'$, that is, if $g$ is $0$ on $\varphi(\ker \varepsilon')$. So the kernel is represented by the quotient of $\mathcal{O}(G)$ by the ideal of this set. A subgroup functor that is represented by a quotient of $\mathcal{O}(G)$ is a closed subgroup.
3. Exactly if $K$ contains $n$ different $n$-th roots of 1. Then $x^n - 1$ is a product of different linear factors, $\mathcal{O}(\mu_n) \cong K^n$, and the $n$ points over $K$ form a cyclic group. Conversely the constant group has $n$ points over $K$.
:::

::: answer chk:tnag-representations
1. Yes. The coefficients $x^2$ and $x^{-3}$ and their inverses generate $x = (x^2)^2 x^{-3}$. Without $e_2$ we get only $K[x^2, x^{-2}]$, and the representation is not faithful.
2. In $\mathcal{O}(G)$. It is the point $1_A$, which is the identity map of $\mathcal{O}(G)$.
:::

::: answer chk:tnag-coalgebra
1. For $P \subseteq K^2$ the identity of $K^2$ lies in $\omega(P) = P \otimes K^2$ only if $P = K^2$. So $P_K = K^2$, and $A_K = M_2(K)$. Since $\langle K \rangle$ is the whole category, $B$ is the coalgebra of dimension 4 that is dual to $M_2(K)$, with $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$.
2. Faithful: for the finite dimension of the spaces $\operatorname{Hom}(X, Y)$, for the finite length, for the step from $\omega(P) = \omega(Z)$ to $P = Z$, and at the end, where the functor to comodules is faithful. Exact: for the kernels and intersections in @lem:tnag-generator, and there again for $P_X$ projective.
3. The group algebra $K[\mathbb{Z}]$ as a coalgebra, with a group-like basis element for each degree.
:::

::: answer chk:tnag-main-theorem
1. From $d_i d_j = \binom{i + j}{i} d_{i + j}$ we get $d_1^p = p! \, d_p = 0$. But $d_1 \neq 0$, and $\mathcal{O}(\mathbb{G}_a) = K[x]$ has no nilpotent element except 0.
2. Without the symmetry $\omega(\sigma_{X, Y})$ is not the flip, and the commutative law in step 2 fails. Then step 3 for commutative $R$ does not see all of $B$. Without duals step 4 fails: a monoidal family need not be invertible.
:::

::: answer chk:tnag-dictionary
1. The map $\varphi$ is $\varepsilon \colon \mathcal{O}(G) \to K$. It is surjective, so $f$ is a closed embedding, and by part 2 each vector space is a subquotient of the space of a representation. It is injective only if $\mathcal{O}(G) = K$, that is, $G = 1$. For all other $G$ there is by part 3 a representation with a subspace that is not a subrepresentation.
2. No. All objects of $\langle K \rangle$ are trivial representations, since $C(W) \subseteq K \cdot 1$ for them.
3. For $n$ prime to 6. The coefficient is $x^n$, and $x^n$ and $x^{-n}$ generate $K[\mathbb{Z}/6]$ exactly if $n$ generates $\mathbb{Z}/6$.
:::

::: answer chk:tnag-examples
1. $T_s = 3$, $T_u = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ and $\log T_u = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
2. In $M_i = M^i / i!$ and in the series for $\exp$ and $\log$, where one divides by all integers. In characteristic $p$ we have $T^{p^k} = 1 + (T - 1)^{p^k}$, and this is $1$ if $p^k \geq \dim V$.
3. The group $D(\mathbb{Z}/2) = \mu_2$. It has one point over each field of characteristic 2, and its algebra has dimension 2.
:::

::: answer chk:tnag-tannakian
1. On $V^n$ the maps $i$ and $J$ satisfy $i^2 = J^2 = -1$ and $iJ = -Ji$. So $V^n$ is a vector space over $\mathbb{H}$, its real dimension is a multiple of 4, and its complex dimension is even.
2. It is $0$, since the fibre functor over $\mathbb{C}$ gives $\Lambda^3 \mathbb{C}^2 = 0$, and this functor is faithful.
3. $\dim L = -1$, because the symmetry on $L \otimes L^*$ is $-1$. A fibre functor sends $\dim L$ to the dimension of a space, which is not $-1$ in characteristic 0.
:::

## Exercises

::: solution exr:tnag-product
For the product group $x$ is primitive and $y$ is group-like: $\Delta(x) = x \otimes 1 + 1 \otimes x$, $\Delta(y) = y \otimes y$, $\varepsilon(x) = 0$, $\varepsilon(y) = 1$, $S(x) = -x$, $S(y) = y^{-1}$. For the second law $x(gh) = x(g) + y(g) x(h)$. So $\Delta(x) = x \otimes 1 + y \otimes x$, and $\Delta(y)$ and $\varepsilon$ are as before. The inverse of $(r, t)$ is $(-t^{-1} r, t^{-1})$, so $S(x) = -y^{-1} x$ and $S(y) = y^{-1}$.
:::

::: solution exr:tnag-gm-gm
By @thm:tnag-hopf a homomorphism is a homomorphism of Hopf algebras $\varphi \colon K[x, x^{-1}] \to K[x, x^{-1}]$. It is determined by $\varphi(x)$, which is group-like. By @prop:hpfm-grouplike the group-like elements of the group algebra $K[\mathbb{Z}]$ are the $x^n$. Each of them is a unit and gives a homomorphism of Hopf algebras. So the homomorphisms are $t \mapsto t^n$, and different $n$ give different maps. The image of $\varphi$ is $K[x^n, x^{-n}]$. It is the whole algebra exactly for $n = 1$ and $n = -1$.
:::

::: solution exr:tnag-mu-real
Over $\mathbb{R}$ the points are the real $r$ with $r^n = 1$: only $1$ for odd $n$, and $1$ and $-1$ for even $n$. Over $\mathbb{R}[e]$ we have $(a + be)^n = a^n + n a^{n - 1} b e$. This is $1$ exactly if $a^n = 1$ and $n a^{n - 1} b = 0$. Since $a \neq 0$, this gives $b = 0$. So there are no new points, in contrast to $\mu_3$ over $\mathbb{F}_3[e]$.
:::

::: solution exr:tnag-ga-gm
A group-like element $f$ satisfies $S(f) f = \varepsilon(f) = 1$, so it is a unit of $K[x]$. The units of $K[x]$ are the constants, and $\varepsilon(f) = 1$ gives $f = 1$. A homomorphism $\mathbb{G}_a \to \mathbb{G}_m$ is given by the image of $x \in K[x, x^{-1}]$, which is group-like. So only the trivial homomorphism exists.
:::

::: solution exr:tnag-mu-reps
We have $\rho(v) = \sum_i E_i(v) \otimes x^i$ and $\Delta(x^i) = x^i \otimes x^i$. The law $(\rho \otimes 1) \rho = (1 \otimes \Delta) \rho$ says $\sum_{i, j} E_j E_i (v) \otimes x^j \otimes x^i = \sum_i E_i(v) \otimes x^i \otimes x^i$. So $E_i E_i = E_i$ and $E_j E_i = 0$ for $j \neq i$. The law $(1 \otimes \varepsilon) \rho = 1$ says $\sum_i E_i = 1$. So $V$ is the direct sum of the spaces $E_i(V)$. The basis $x^i$ of $\mathcal{O}(\mu_n)$ exists over each field, and we compare coefficients in it. A root of unity is needed only if one wants to get the $E_i$ from the action of points over $K$.
:::

::: solution exr:tnag-ga-ga
A homomorphism is given by a primitive element $f \in K[x]$, the image of $x$. So we look for the $f = \sum_n a_n x^n$ with $f(x + y) = f(x) + f(y)$. The coefficient of $x^i y^{n - i}$ for $0 < i < n$ gives $\binom{n}{i} a_n = 0$, and $x = y = 0$ gives $a_0 = 0$.

In characteristic 0 we get $a_n = 0$ for all $n \geq 2$. So the homomorphisms are $r \mapsto cr$ with $c \in K$. In characteristic $p$ let $n = p^k m$ with $m$ prime to $p$. If $m > 1$, then $(x + y)^n = (x^{p^k} + y^{p^k})^m$ has the term $m \, x^{p^k} y^{n - p^k}$, whose coefficient is not $0$. So $a_n = 0$. For $n = p^k$ the element $x^n$ is primitive. So the homomorphisms are $r \mapsto \sum_k c_k r^{p^k}$ with finitely many $c_k \in K$.
:::

::: solution exr:tnag-alpha-reps
Write $\rho(v) = \sum_{i = 0}^{p - 1} M_i(v) \otimes x^i$. As for @eq:tnag-additive-comodule we get $M_0 = 1$, and we compare the coefficients of $x^i \otimes x^j$ for $i, j < p$, where $x^p = 0$. So $M_i M_j = \binom{i + j}{i} M_{i + j}$ for $i + j < p$ and $M_i M_j = 0$ for $i + j \geq p$. The numbers $i!$ with $i < p$ are invertible, so $M_i = N^i / i!$ for $N = M_1$. Then $N^p = (p - 1)! \, M_1 M_{p - 1} = 0$. Conversely let $N^p = 0$ and $M_i = N^i / i!$. The first equations hold as identities of binomial coefficients, and for $i + j \geq p$ the product contains $N^p$. In characteristic 0 the group $\mathbb{G}_a$ gives the nilpotent maps, by step 1 of the proof of @thm:tnag-integers.
:::

::: solution exr:tnag-filtered
Let $V = (K, 0)$ and $W = (K, K)$, and let $f \colon V \to W$ be the identity of $K$. This is a morphism. If $f h = 0$, then $h = 0$ as a linear map, so $f$ is a monomorphism, and in the same way it is an epimorphism. But $f$ is no isomorphism, since the identity of $K$ does not send $K$ to $0$. In an abelian category each morphism that is a monomorphism and an epimorphism is an isomorphism. So the category is not abelian. The theorem asks for an abelian category, so it says nothing here.
:::

::: solution exr:tnag-finite-order
Let $f^m = 1$. The polynomial $x^m - 1$ has $m$ different roots in $K$, so $V$ is the direct sum of the spaces on which $f$ is a root of unity $\zeta$. Let $\Gamma \subset K^\times$ be the group of all roots of unity. So $V$ is a $\Gamma$-graded space. Conversely, a $\Gamma$-graded space of finite dimension gives an $f$ of finite order. Morphisms and tensor products agree, because $f \otimes f'$ is $\zeta \zeta'$ on $V_\zeta \otimes W_{\zeta'}$. By @prop:tnag-graded the group is $D(\Gamma)$. It is not algebraic, because $\Gamma$ is not finitely generated: finitely many roots of unity generate a finite group, and $\Gamma$ is infinite.
:::

::: solution exr:tnag-gm-generators
By @prop:tnag-algebraic this holds exactly if the coefficients $x^{n_i}$ and their inverses generate $K[x, x^{-1}]$. They generate the group algebra of the subgroup of $\mathbb{Z}$ that is generated by the $n_i$. So the condition is that this subgroup is $\mathbb{Z}$, that is, that the greatest common divisor of the $n_i$ is 1.
:::

::: solution exr:tnag-lean
The equivalence `liftMulEquiv` goes to the homomorphisms of monoids $\mathbb{Z} \to R$, with $\mathbb{Z}$ written with multiplication. Such a homomorphism has values in the units and is given by one unit.

```lean
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra
import Mathlib.Algebra.Polynomial.Laurent

open LaurentPolynomial

noncomputable example {K R : Type*} [Field K] [CommRing R] [Algebra K R] :
    WithConv (K[T;T⁻¹] →ₐ[K] R) ≃* Rˣ :=
  (AddMonoidAlgebra.liftMulEquiv K R ℤ).symm.trans
    { toFun := fun f => (zpowersHom Rˣ).symm f.toHomUnits
      invFun := fun u => (Units.coeHom R).comp (zpowersHom Rˣ u)
      left_inv := fun f => by ext; simp
      right_inv := fun u => by ext; simp
      map_mul' := fun f g => by ext; simp }
```
:::

::: solution exr:tnag-dimension-two
Let $H$ be such an algebra and let $x$ span $\ker \varepsilon$, so that $1, x$ is a basis. Since $\ker \varepsilon$ is an ideal, $x^2 = ax$ with $a \in K$. The counit laws give $\Delta(x) = x \otimes 1 + 1 \otimes x + b \, x \otimes x$ with $b \in K$. This is coassociative: both sides are $b^{-1} \bigl( (1 + bx) \otimes (1 + bx) \otimes (1 + bx) - 1 \bigr)$ if $b \neq 0$, and $x$ is primitive if $b = 0$.

*The condition on $a$ and $b$.* In characteristic 2 squares of sums are sums of squares. So $\Delta(x)^2 = a (x \otimes 1 + 1 \otimes x) + a^2 b^2 \, x \otimes x$, and $\Delta(ax) = a (x \otimes 1 + 1 \otimes x) + ab \, x \otimes x$. Hence $a^2 b^2 = ab$, and $ab$ is $0$ or $1$. The antipode has $S(x) = cx$, since $\varepsilon \circ S = \varepsilon$. The law $S * 1_H = \eta \circ \varepsilon$ at $x$ says $cx + x + abc \, x = 0$, that is, $c (1 + ab) = 1$. So $ab = 1$ is impossible, and $ab = 0$. Conversely for $ab = 0$ we take $c = 1$ and get a Hopf algebra.

*The three cases.* The element $y = tx$ with $t \in K^\times$ satisfies $y^2 = (ta) y$ and $\Delta(y) = y \otimes 1 + 1 \otimes y + (b / t) \, y \otimes y$. So we can reach one of three cases.

- $a = 1$, $b = 0$: $H = K[x]/(x^2 - x)$ with $x$ primitive. The points over $K$ are $0$ and $1$ with addition, and $H \cong K \times K$. This is the constant group $\mathbb{Z}/2$.
- $a = 0$, $b = 1$: with $g = 1 + x$ we get $\Delta(g) = g \otimes g$ and $g^2 = 1 + x^2 = 1$. This is $\mu_2$.
- $a = b = 0$: this is $\alpha_2$.

They are not isomorphic. The first algebra has no nilpotent element except 0, and the other two have $x^2 = 0$. The Hopf algebra of $\mu_2$ has the group-like element $g \neq 1$. In the one of $\alpha_2$ an element $1 + tx$ is group-like only if $t^2 \, x \otimes x = 0$, so $t = 0$.
:::

::: solution exr:tnag-integers-real
Let $\omega$ be the forgetful functor on the real representations of $\mathbb{Z}$, and let $\omega_{\mathbb{C}}$ be the one on the complex representations $W$. The representation $W$ has an underlying real representation, and so $\theta \in G(\mathbb{R})$ gives a real linear map $\theta_W$. The multiplication by $i$ is a morphism of real representations. So $\theta_W$ is complex linear. The family $\theta_W$ is natural. It respects the tensor product over $\mathbb{C}$, since $W \otimes_{\mathbb{C}} W'$ is a quotient of $W \otimes_{\mathbb{R}} W'$ by a subrepresentation. On the unit $\mathbb{C} = \mathbb{R} \oplus \mathbb{R}$ it is the identity. By @thm:tnag-integers over $\mathbb{C}$ it is the action of one pair $(r, \chi)$ with $r \in \mathbb{C}$ and $\chi \colon \mathbb{C}^\times \to \mathbb{C}^\times$.

*The condition.* Let $\overline{W}$ be the space $W$ with the product $z * w = \bar{z} w$. It has the same underlying real representation, so $\theta_{\overline{W}} = \theta_W$. For $W = \mathbb{C}$ with $T = \lambda$ the eigenvalue of $T$ in $\overline{W}$ is $\bar{\lambda}$. So $\theta_{\overline{W}}$ is the product with $\chi(\bar{\lambda})$ in $\overline{W}$, which is the product with $\overline{\chi(\bar{\lambda})}$ in $W$. Hence $\chi(\lambda) = \overline{\chi(\bar{\lambda})}$. For $T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ on $W = \mathbb{C}^2$ the map $M = \log T$ is the same on $\overline{W}$, and $\exp(rM) = \exp(\bar{r} M)$ gives $r = \bar{r}$.

*The converse.* Let $r$ be real and let $\chi$ satisfy the condition. For a real representation $V$ let $\theta$ be the action of $(r, \chi)$ on $W = V \otimes_{\mathbb{R}} \mathbb{C}$. The complex conjugation $\kappa$ of $W$ commutes with $T$, so it maps $W_\lambda$ to $W_{\bar{\lambda}}$ and commutes with $M$. By the condition it commutes with $\theta$. So $\theta$ comes from a real linear map $\theta_V$ of $V$. These maps are natural and respect tensor products, since this holds after the extension to $\mathbb{C}$. So we get a point of $G(\mathbb{R})$.

The two constructions are inverse to each other. A point $\theta$ of $G(\mathbb{R})$ acts on the real representation $V \otimes \mathbb{C} = V \oplus iV$ as $\theta_V \otimes 1$. And if we start with $(r, \chi)$, then the family on a complex $W$ is again the action of $(r, \chi)$: the map $W \otimes_{\mathbb{R}} \mathbb{C} \to W$, $w \otimes z \mapsto zw$, is a morphism of complex representations. Both constructions respect products.
:::

::: solution exr:tnag-base-change
The morphism $\iota$ is complex linear, respects the degrees and commutes with $J$. Let $V'$ and $V''$ be the subspaces of $V$ on which $\iota$ is $i$ and $-i$. Then $V = V' \oplus V''$ as graded spaces. For $v \in V'$ we have $\iota(Jv) = J(\iota v) = J(iv) = -i \, Jv$. So $J$ maps $V'$ to $V''$, and in the same way $V''$ to $V'$. Since $J$ is bijective, $J \colon V' \to V''$ is a bijection.

*The functor $V \mapsto V'$ is an equivalence.* A morphism $h$ commutes with $\iota$, so it is a pair of maps $h' \colon V' \to W'$ and $h'' \colon V'' \to W''$. It commutes with $J$ exactly if $h'' = J h' J^{-1}$. This formula for $h''$ gives a complex linear map for each $h'$. The equation $J h'' = h' J$ on $V''$ follows, since $J^2 = (-1)^n$ on both sides. So the functor is fully faithful. For a graded space $U$ let $\overline{U}$ be the space $U$ with the product $z * u = \bar{z} u$. Put $V = U \oplus \overline{U}$, with $\iota = i$ on $U$ and $-i$ on $\overline{U}$, and $J(u, u') = ((-1)^n u', u)$ in degree $n$. This $J$ is semilinear and $J^2 = (-1)^n$. So $V$ is an object with $V' = U$.

*The object $X \oplus X$.* A vector $(x, y)$ with $(-y, x) = (ix, iy)$ is $(x, -ix)$. So $V'$ is a complex plane in degree 1. Its endomorphisms are the matrix algebra $M_2(\mathbb{C})$. They are the endomorphisms of $X \oplus X$ that commute with $\iota$, that is, $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C}$. After the extension to $\mathbb{C}$ the plane is a sum of two lines of degree 1, and the reason for the missing fibre functor is gone.
:::

::: solution exr:tnag-unipotent
*From 2 to 1.* Let $V \neq 0$ have finite dimension, and $V_r = \{ v : \rho(v) \in V \otimes C_r \}$. The $C_r$ increase and have the union $A$, so $V_r = V$ for large $r$. Let $r$ be the smallest number with $V_r \neq 0$. Suppose that $r \geq 1$, and let $v \in V_r$. Let $\pi \colon A \to A / C_{r - 1}$ be the projection. In $\Delta(C_r) \subseteq \sum_i C_i \otimes C_{r - i}$ the terms with $i \geq 1$ go to $0$ under $1 \otimes \pi$. So
$$ (\rho \otimes \pi) \rho(v) = (1 \otimes 1 \otimes \pi)(1 \otimes \Delta) \rho(v) \in V \otimes C_0 \otimes A / C_{r - 1} . $$
Write $(1 \otimes \pi) \rho(v) = \sum_k v_k \otimes a_k$ with linearly independent $a_k$. Then $\rho(v_k) \in V \otimes C_0$, so $v_k \in V_0 = 0$. Hence $(1 \otimes \pi) \rho(v) = 0$, and $v \in V_{r - 1} = 0$. This is a contradiction, so $V_0 \neq 0$. For $v \in V_0$ we have $\rho(v) = w \otimes 1$, and the counit gives $w = v$.

*From 1 to 2.* The dual space $A^*$ is an algebra with $(fg)(a) = \sum f(a_1) g(a_2)$, and it acts on each comodule by $f v = \sum v_0 f(v_1)$. Since $1 \in A$ is group-like, $f \mapsto f(1)$ is a homomorphism of algebras $A^* \to K$. Let $I$ be its kernel, an ideal, and $I^0 = A^*$. Put
$$ C_r = \{ a \in A : f(a) = 0 \text{ for all } f \in I^{r + 1} \} . $$
Then $C_0 = K$ and $C_r \subseteq C_{r + 1}$.

The union is $A$. Let $a \in A$, and let $U \subseteq A$ be a subcomodule of finite dimension that contains $a$. By 1 for $U$ and its quotients there is a chain $0 = U_0 \subset U_1 \subset \dots \subset U_n = U$ of subcomodules such that each $U_k / U_{k - 1}$ is a line with $\rho(v) = v \otimes 1$. On such a line $f$ acts as $f(1)$. So $I U_k \subseteq U_{k - 1}$ and $I^n U = 0$. For $f \in I^n$ this gives $\sum a_1 f(a_2) = 0$. We apply $\varepsilon$ and get $f(a) = 0$. So $a \in C_{n - 1}$.

The coproduct. Let $a \in C_r$. By @thm:rphf-finiteness $a$ and $1$ lie in a subcoalgebra $D$ of finite dimension. The restriction $A^* \to D^*$ is a surjective homomorphism of algebras. It maps $I$ onto $I_D = \{ f \in D^* : f(1) = 0 \}$, because a form on $D$ extends to $A$. So it maps $I^k$ onto $I_D^k$, and $D_k = C_k \cap D$ is the set of the $d \in D$ on which $I_D^{k + 1}$ is $0$. In finite dimension this says that the forms that are $0$ on $D_k$ are exactly $I_D^{k + 1}$. Put $D_{-1} = 0$.

Choose a basis of $D$ that contains a basis of each $D_k$. Let the level of a basis vector $b$ be the smallest $k$ with $b \in D_k$, or $\infty$. The dual basis vector $b^*$ is $0$ on $D_{k - 1}$ for each $k$ that is not larger than the level of $b$. So $b^* \in I_D^k$ for these $k$. Now let $\Delta(a) = \sum t_{bc} \, b \otimes c$. If the levels of $b$ and $c$ have a sum of at least $r + 1$, then there are $k$ and $l$, not larger than these levels, with $k + l = r + 1$. Then $b^* c^* \in I_D^{r + 1}$, and $t_{bc} = (b^* c^*)(a) = 0$. So $\Delta(a)$ is a sum of terms $b \otimes c$ whose levels have a sum of at most $r$, and it lies in $\sum_i C_i \otimes C_{r - i}$.

*The additive group.* In characteristic 0 a form $f$ on $K[x]$ is the sequence of the $f_n = f(x^n) / n!$, and the product is $(fg)_n = \sum_i f_i g_{n - i}$. So $A^* = K[[t]]$ with $f = \sum_n f_n t^n$, and $I = (t)$. Hence $C_r$ is the space of the polynomials of degree at most $r$.
:::
