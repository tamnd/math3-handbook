---
title: Solutions
---

## Check yourself

::: answer chk:brcr-opening
1. At the upper crossing the strand of $A$ lies in front, and at the lower crossing the strand of $B$.
2. There are six pairs, and each pair changes its order once. The sign is $(-1)^6 = 1$.
3. Six. One exchange changes the order of one pair only, and all six pairs must change their order.
:::

::: answer chk:brcr-braidings
1. It is the identity of $I \otimes I$. By @prop:brcr-unit $\lambda_I \circ \sigma_{I, I} = \rho_I$, and $\lambda_I = \rho_I$.
2. Two. A bicharacter is determined by $\chi(1, 1)$, and $\chi(1, 1)^2 = \chi(1, 0) = 1$. So $\chi(1, 1) = \pm 1$. Both are symmetries, since $\chi(1, 1)^2 = 1$.
3. The group $S_3$ is not abelian. So part 1 of @prop:brcr-bicharacters says that there is no braiding.
:::

::: answer chk:brcr-braid-group
1. The letter $s_2$ acts first. So $1 \mapsto 1 \mapsto 2$, $2 \mapsto 3 \mapsto 3$ and $3 \mapsto 2 \mapsto 1$, and $\pi(s_1 s_2) = (1\ 2\ 3)$. The strand from place 3 lies below at both crossings.
2. We have $s_1^2 \cdot x_1 = s_1 \cdot x_2 = x_2^{-1} x_1 x_2$. And $s_1^2 \cdot x_2 = s_1 \cdot (x_2^{-1} x_1 x_2)$ is $(x_2^{-1} x_1^{-1} x_2) \, x_2 \, (x_2^{-1} x_1 x_2) = x_2^{-1} x_1^{-1} x_2 x_1 x_2$. For $n = 2$ this is the full twist, and with $X = x_1 x_2$ both results are $X^{-1} x_i X$.
3. Only $b = 1$. Let $b = s_1^k$ fix $x_1$. It also fixes $X = x_1 x_2$, so it fixes $x_2$ and all of $F_2$. Then $s_1^{2k}$ is trivial too, and $X^k$ commutes with $x_1$. In a free group this holds for $k = 0$ only.
:::

::: answer chk:brcr-symmetric-group
1. By the fourth case of the proof with $j = 3$ and $k = 1$, $s_3 p_1 = s_3 s_1 s_2 s_3 = s_1 s_3 s_2 s_3 = s_1 s_2 s_3 s_2 = p_1 s_2$. So $h = s_2$.
2. Here $p_1 = s_1 s_2$, $p_2 = s_2$ and $p_3 = 1$. The six elements are $s_1 s_2$, $s_1 s_2 s_1$, $s_2$, $s_2 s_1$, $1$ and $s_1$.
:::

::: answer chk:brcr-coherence
1. By @eq:brcr-block $\beta_{2, 2} = (\beta_{1, 2} \otimes 1)(1 \otimes \beta_{1, 2}) = s_2 s_1 \, s_3 s_2$. The permutation is $1 \mapsto 3$, $2 \mapsto 4$, $3 \mapsto 1$, $4 \mapsto 2$.
2. For $a \, b$ the permutation must be trivial, so these are the powers of $s_1^2$. For $a \, a$ these are all elements of $B_2$.
3. Exactly if $\sigma_{B, A} \circ \sigma_{A, B} = 1$. Their braids are $s_1$ and $s_1^{-1}$. In a symmetric category they are always equal.
:::

::: answer chk:brcr-symmetric
1. We have $xy = -yx$, so $xyx = -y x x = -y x^2$. Since $x$ is odd, $x^2 = -x^2$, and $x^2 = 0$.
2. The unit object $I$ with the product $\lambda_I$. A morphism of monoids $I \to M$ keeps the unit, so it is $\eta_M$.
3. Only in the proof that $M \otimes N$ is commutative. The other steps use the laws of a monoid for $M$ and $N$, and that $P$ is commutative.
:::

::: answer chk:brcr-copy
1. For $p = 0$ and $p = 1$. The copy gives $(p, 0, 0, 1 - p)$ and two coins give $(p^2, p(1 - p), p(1 - p), (1 - p)^2)$. They agree exactly if $p(1 - p) = 0$.
2. Both naturality equations. Let $f(e_1) = e_1 + e_2$. Then $\Delta(f(e_1)) = e_1 \otimes e_1 + e_2 \otimes e_2$, but $f(e_1) \otimes f(e_1)$ has also the terms $e_1 \otimes e_2$ and $e_2 \otimes e_1$. And $\varepsilon(f(e_1)) = 1 + 1$, but $\varepsilon(e_1) = 1$.
3. Yes. The proof in @thm:brcr-fox uses the naturality of $\operatorname{del}$ and $\operatorname{del}_I = 1$ only.
:::

::: answer chk:brcr-center
1. In two places. The maps $\delta_X$ are natural in $X$ because $\gamma_X$ and $\gamma'_X$ are. The proof that the braiding is a morphism of the center uses the naturality of $\gamma$ for the morphism $\gamma'_X \colon Z' \otimes X \to X \otimes Z'$.
2. Condition @eq:brcr-crossed is empty for $g = 1$. So $V$ is a vector space with a linear action of $G$, a representation of $G$.
3. First $\sigma(v \otimes w) = w \otimes h^{-1} v$. Since $G$ is abelian, $h^{-1} v$ has the degree $g$. So the second step gives $h^{-1} v \otimes g^{-1} w$.
:::

## Exercises

::: solution exr:brcr-four-braids
We write a permutation $p$ as the list $p(1), p(2), p(3), p(4)$, and the last letter acts first.

- $s_1 s_2 s_3$ has the exponent sum 3 and the permutation $2, 3, 4, 1$.
- $s_1 s_2^{-1} s_1 s_2^{-1}$ has the exponent sum 0. The permutation of $s_1 s_2^{-1}$ is $2, 3, 1, 4$, and its square is $3, 1, 2, 4$.
- $s_2^2$ has the exponent sum 2 and the permutation $1, 2, 3, 4$.
- $s_1 s_3^{-1} s_2$ has the exponent sum 1. We get $1 \mapsto 1 \mapsto 1 \mapsto 2$, $2 \mapsto 3 \mapsto 4 \mapsto 4$, $3 \mapsto 2 \mapsto 2 \mapsto 1$ and $4 \mapsto 4 \mapsto 3 \mapsto 3$. The permutation is $2, 4, 1, 3$.
:::

::: solution exr:brcr-unit-strict
In a strict category $I \otimes I = I$. The first hexagon for $A$, $I$, $I$ is $\sigma_{A, I} = (1_I \otimes \sigma_{A, I}) \circ (\sigma_{A, I} \otimes 1_I) = \sigma_{A, I} \circ \sigma_{A, I}$. A braiding is invertible, so $\sigma_{A, I} = 1_A$.
:::

::: solution exr:brcr-klein-signs
Let $x$ and $y$ be the generators. A bicharacter is determined by the four values $\chi(x, x)$, $\chi(x, y)$, $\chi(y, x)$ and $\chi(y, y)$. Each choice of four signs is possible: if $a = x^{i} y^{j}$ and $b = x^{k} y^{l}$, then the product $\chi(x, x)^{ik} \chi(x, y)^{il} \chi(y, x)^{jk} \chi(y, y)^{jl}$ depends on the exponents modulo 2 only, and it satisfies @eq:brcr-bicharacter. So there are $2^4 = 16$. We have a symmetry exactly if $\chi(a, b) \, \chi(b, a) = 1$ for all $a, b$. For signs this says $\chi(a, b) = \chi(b, a)$, so $\chi(x, y) = \chi(y, x)$. There are $2^3 = 8$ of these.
:::

::: solution exr:brcr-conjugate
The braid relation is $(s_1 s_2) s_1 = s_2 (s_1 s_2)$. So $(s_1 s_2) \, s_1 \, (s_1 s_2)^{-1} = s_2$.
:::

::: solution exr:brcr-inverse-braiding
The maps $\bar\sigma_{A, B} \colon A \otimes B \to B \otimes A$ are isomorphisms. If we invert the naturality equation @eq:brcr-natural for $\sigma_{B, A}$ and $\sigma_{B', A'}$, we get the one for $\bar\sigma$. The inverse of the second hexagon for $B$, $C$, $A$ is
$$ \bar\sigma_{A, B \otimes C} = \sigma_{B \otimes C, A}^{-1} = \bigl( (\sigma_{B, A} \otimes 1_C) \circ (1_B \otimes \sigma_{C, A}) \bigr)^{-1} = (1_B \otimes \bar\sigma_{A, C}) \circ (\bar\sigma_{A, B} \otimes 1_C) . $$
This is the first hexagon for $\bar\sigma$. In the same way the first hexagon for $\sigma$ gives the second one for $\bar\sigma$. The equation $\bar\sigma_{A, B} = \sigma_{A, B}$ says $\sigma_{B, A} \circ \sigma_{A, B} = 1$. This is the definition of a symmetry.
:::

::: solution exr:brcr-abelianized
Let $Q$ be the largest abelian quotient of $B_n$. In $Q$ the braid relation $s_i s_{i + 1} s_i = s_{i + 1} s_i s_{i + 1}$ gives $s_i = s_{i + 1}$. So $Q$ is generated by one element $s$, the image of all $s_i$. The exponent sum $e \colon B_n \to \mathbb{Z}$ goes to an abelian group, so it gives a homomorphism $Q \to \mathbb{Z}$ with $s^k \mapsto k$. This is an isomorphism.
:::

::: solution exr:brcr-pure-three
A kernel is normal, and $\pi(s_1^2) = \pi(s_2^2) = 1$. So all three elements lie in $N$. With @eq:brcr-sl2 their images in $\operatorname{SL}_2(\mathbb{Z})$ are
$$ P^2 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} , \qquad Q^2 = \begin{pmatrix} 1 & 0 \\ -2 & 1 \end{pmatrix} , \qquad Q P^2 Q^{-1} = \begin{pmatrix} 3 & 2 \\ -2 & -1 \end{pmatrix} . $$
So they are different. The index of $N$ is the order of the image $S_3$, which is 6.
:::

::: solution exr:brcr-two-three
We have $a = s_1 s_2 s_1 = s_2 s_1 s_2$. So $a^2 = (s_1 s_2 s_1)(s_2 s_1 s_2) = (s_1 s_2)^3 = b^3$. This element commutes with $a$ and with $b$. Since $s_1 = b^{-1} a$ and $s_2 = s_1^{-1} b = a^{-1} b^2$, the elements $a$ and $b$ generate $B_3$. So $a^2$ is central.

Let $\Gamma = \langle a, b \mid a^2 = b^3 \rangle$. The computation gives a homomorphism $\Gamma \to B_3$ by @thm:pres-dyck. In $\Gamma$ put $t_1 = b^{-1} a$ and $t_2 = a^{-1} b^2$. Then $t_1 t_2 = b^{-1} b^2 = b$, so $t_1 t_2 t_1 = b \, b^{-1} a = a$ and $t_2 t_1 t_2 = a^{-1} b^2 \, b = a^{-1} b^3 = a$. So there is a homomorphism $B_3 \to \Gamma$ with $s_i \mapsto t_i$. Both composites fix the generators, so the two groups are isomorphic.
:::

::: solution exr:brcr-opposite
Write $\sigma = \sigma_{M, M}$ and $\mu' = \mu \circ \sigma$. By naturality, $\sigma \circ (\mu \otimes 1) = (1 \otimes \mu) \circ \sigma_{M \otimes M, M}$ and $\sigma \circ (1 \otimes \mu) = (\mu \otimes 1) \circ \sigma_{M, M \otimes M}$. The hexagons write the two braidings on the right as products of $\sigma_1 = \sigma \otimes 1$ and $\sigma_2 = 1 \otimes \sigma$. So
$$ \mu' \circ (\mu' \otimes 1) = \mu \circ (1 \otimes \mu) \circ \sigma_1 \sigma_2 \sigma_1 , \qquad \mu' \circ (1 \otimes \mu') = \mu \circ (\mu \otimes 1) \circ \sigma_2 \sigma_1 \sigma_2 . $$
These are equal by the associative law for $\mu$ and by @thm:brcr-yang-baxter. For the unit, $\sigma \circ (\eta \otimes 1) = 1 \otimes \eta$ by naturality and @prop:brcr-unit. So $\mu' \circ (\eta \otimes 1) = \mu \circ (1 \otimes \eta) = 1$, and the other side is similar. For $\sigma^{-1}$ use the same result for the braiding $\bar\sigma$ of @exr:brcr-inverse-braiding.
:::

::: solution exr:brcr-super-tensor
Let $e = x \otimes 1$ and $f = 1 \otimes x$. Then $e^2 = f^2 = 1$. By @eq:brcr-tensor-monoid $e f = x \otimes x$ and $f e = - x \otimes x$, since $x$ passes $x$. So $A \otimes A$ has the basis $1, e, f, ef$ and the relations $e^2 = f^2 = 1$ and $fe = -ef$. The matrices
$$ E = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \qquad F = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad E F = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} $$
satisfy the same relations. So $e \mapsto E$, $f \mapsto F$ gives a homomorphism of algebras $A \otimes A \to M_2(K)$. The matrices $1, E, F, EF$ are linearly independent because $2 \neq 0$. So it is an isomorphism.

With the swap, $e$ and $f$ commute, and we get a commutative algebra. By the Chinese remainder theorem $A \cong K \times K$ as an algebra without a grading, so the result is $K^4$ with the product by entries.
:::

::: solution exr:brcr-deterministic
Let $f \colon X \to Y$ be a morphism. The entry of $\operatorname{copy}_Y \circ f$ for $x$ and $(y, y')$ is $f(y \mid x)$ if $y = y'$, and 0 otherwise. The entry of $(f \otimes f) \circ \operatorname{copy}_X$ is $f(y \mid x) \, f(y' \mid x)$. If they agree, then $f(y \mid x) \, f(y' \mid x) = 0$ for $y \neq y'$. So for each $x$ at most one entry $f(y \mid x)$ is not 0. The sum is 1, so exactly one entry is 1. So $f$ is a map of sets. Conversely, for a map the two entries agree, since $1 \cdot 1 = 1$ and $0 \cdot 0 = 0$.
:::

::: solution exr:brcr-lean
The term `h` is naturality for the braiding of $Y$ and $Z$. The hexagon rewrites both sides of `h`. Then we compose with the last associator, and `simpa` removes the associators that cancel.

```lean
import Mathlib.CategoryTheory.Monoidal.Braided.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [BraidedCategory C] (X Y Z : C) :
    (α_ X Y Z).inv ≫ (β_ X Y).hom ▷ Z ≫ (α_ Y X Z).hom ≫ Y ◁ (β_ X Z).hom ≫
      (α_ Y Z X).inv ≫ (β_ Y Z).hom ▷ X ≫ (α_ Z Y X).hom =
    X ◁ (β_ Y Z).hom ≫ (α_ X Z Y).inv ≫ (β_ X Z).hom ▷ Y ≫ (α_ Z X Y).hom ≫
      Z ◁ (β_ X Y).hom := by
  have h : (β_ X (Y ⊗ Z)).hom ≫ (β_ Y Z).hom ▷ X =
      X ◁ (β_ Y Z).hom ≫ (β_ X (Z ⊗ Y)).hom :=
    (BraidedCategory.braiding_naturality_right X (β_ Y Z).hom).symm
  rw [BraidedCategory.braiding_tensor_right_hom,
    BraidedCategory.braiding_tensor_right_hom] at h
  have k := congrArg (· ≫ (α_ Z Y X).hom) h
  simpa using k
```
:::

::: solution exr:brcr-center-count
Give $D_4$ as the group of permutations of the corners of a square, and $Q_8$ by its left multiplication on its eight elements. Both groups have five classes: $1$, a central element $z$, and three classes of two elements (@prop:ctab-d4-q8). For $1$ and $z$ the centralizer is the whole group, with 5 irreducible representations. For each of the other classes the centralizer has order $8 / 2 = 4$, so it is abelian and has 4. The sum is $5 + 5 + 4 + 4 + 4 = 22$, and the program finds the same number for both.
:::

::: solution exr:brcr-weighted-flip
1. Both sides send $e_i \otimes e_j \otimes e_k$ to a multiple of $e_k \otimes e_j \otimes e_i$. On each side every pair changes its order once, with its own factor. So the multiple is $q_{ij} \, q_{ik} \, q_{jk}$ in both cases. We have $c^2(e_i \otimes e_j) = q_{ij} \, q_{ji} \, e_i \otimes e_j$. So $c^2 = 1$ exactly if $q_{11}$ and $q_{22}$ are $\pm 1$ and $q_{12} \, q_{21} = 1$.
2. Take $G = \mathbb{Z}^2$ with the basis $g_1, g_2$. There is exactly one bicharacter $\chi$ with $\chi(g_i, g_j) = q_{ij}$, namely $\chi(\sum_i a_i g_i, \sum_j b_j g_j) = \prod_{i, j} q_{ij}^{a_i b_j}$. Let $e_i$ have the degree $g_i$. Then $c = \sigma_{V, V}$ by @eq:brcr-chi. So part 1 is also a case of @thm:brcr-yang-baxter.
:::

::: solution exr:brcr-quadratic
1. An equivalence keeps simple objects. So $F(K_a) \cong K_{\varphi(a)}$ for a bijection $\varphi$ of $\mathbb{Z}/3$. Since $F(K_a) \otimes F(K_b) \cong F(K_a \otimes K_b) \cong F(K_{a + b})$, it is an automorphism. On $K_a \otimes K_a$ the map $\sigma$ is $\chi(a, a)$ times the identity. Since $F$ is linear, $F(\sigma) = \chi(a, a) \cdot 1$. On $F(K_a) \otimes F(K_a)$ the braiding is $\chi'(\varphi(a), \varphi(a)) \cdot 1$. Now @eq:brcr-braided-functor for $A = B = K_a$ gives $\chi(a, a) = \chi'(\varphi(a), \varphi(a))$.
2. The automorphisms are $\varphi(a) = a$ and $\varphi(a) = -a$, and $\chi'(-a, -a) = \chi'(a, a)$. So $\chi(1, 1) = \chi'(1, 1)$. The three braidings have the values $1$, $\zeta$ and $\zeta^2$, which are different.

The function $a \mapsto \chi(a, a)$ is a quadratic form on the group. The solution shows that it does not change under braided equivalence.
:::

::: solution exr:brcr-center-double
The maps $\sigma_{A, X}$ are natural in $X$ and invertible, and @eq:brcr-half is the first hexagon. So $(A, \sigma_{A, -})$ is an object of the center. By the naturality of $\sigma$ in the first argument each morphism $f \colon A \to B$ of $\mathcal{C}$ satisfies @eq:brcr-center-morphism. So the functor is full, and it is faithful since it keeps $f$. For the tensor product @eq:brcr-center-tensor gives $\delta_X = (\sigma_{A, X} \otimes 1_B) \circ (1_A \otimes \sigma_{B, X})$, and this is $\sigma_{A \otimes B, X}$ by the second hexagon. So the functor is monoidal with identities as structure maps. The braiding of the two images is $\sigma_{A, B}$, so the functor is braided for $\sigma$.

By @exr:brcr-inverse-braiding $\bar\sigma_{A, X} = \sigma_{X, A}^{-1}$ is a braiding too. The second functor is the first one for $\bar\sigma$, so it has the same properties, and it is braided for the braiding $\bar\sigma$ of $\mathcal{C}$.
:::

::: solution exr:brcr-faithful
1. An element of $B_2$ is $b = s_1^k$. If $b$ fixes all elements of $F_2$, then so does $b^2 = s_1^{2k}$. Here $s_1^2$ is the full twist, and by @prop:brcr-artin-action it acts by $x \mapsto X^{-1} x X$ with $X = x_1 x_2$. So $X^k$ commutes with $x_1$ in the free group on $x_1$ and $x_2$. For $k > 0$ the words $x_1 X^k$ and $X^k x_1$ are reduced and different, since the second letter is $x_1$ in the first word and $x_2$ in the second one. For $k < 0$ take inverses. So $k = 0$.
2. A program lists the $1 + 2 + 4 + \dots + 64 = 127$ words. It joins two words if one becomes the other by one step $s_1 s_2 s_1 \leftrightarrow s_2 s_1 s_2$. For the lengths $0, 1, \dots, 6$ it finds $1, 2, 4, 7, 12, 20, 33$ classes, together 79. Words in one class are equal in $B_3$. Then it computes the reduced words $b \cdot x_1$, $b \cdot x_2$, $b \cdot x_3$ for one word of each class, and it finds 79 different actions. So two words with the same action lie in the same class, and they are equal in $B_3$. The test `TestPositive` of the package `braids` does this.
:::
