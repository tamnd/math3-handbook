---
title: Solutions
---

## Check yourself

::: answer chk:hpfm-monoids
1. The one element acts as the identity. So each set has exactly one such structure, and the modules are the sets.
2. The first picture is equal to $\mu$, by the unit law. So the sizes are $(2, 2)$: the map sends 1 and 2 to 1, and 3 and 4 to 2.
3. There is one morphism $n \to 1$, and there are $n$ morphisms $1 \to n$.
:::

::: answer chk:hpfm-coalgebras
1. It is the sum of $d_i \otimes d_j \otimes d_k$ over $i + j + k = 2$. The six terms have the indices $(2, 0, 0)$, $(0, 2, 0)$, $(0, 0, 2)$, $(1, 1, 0)$, $(1, 0, 1)$ and $(0, 1, 1)$.
2. $(f * g)(e_{ij}) = \sum_k f(e_{ik}) g(e_{kj}) = 2$ for all $i, j$.
3. No. $\Delta(e_{11}) = e_{11} \otimes e_{11} + e_{12} \otimes e_{21}$.
:::

::: answer chk:hpfm-bialgebras
1. $\Delta(1) = 1 \otimes 1$ and $\varepsilon(1) = 1$. They are the two axioms that say that $\eta$ is a morphism of coalgebras.
2. $\Delta(xy) = xy \otimes 1 + x \otimes y + y \otimes x + 1 \otimes xy$.
3. There are none, since $\varepsilon(x)$ is 1 for a group-like and 0 for a primitive element.
:::

::: answer chk:hpfm-antipode
1. $S(vw) = S(w) S(v) = (-w)(-v) = wv$.
2. Part 5, since $K[G]$ is cocommutative.
3. $\sum S(x_1) x_2 S(x_3) = \sum \varepsilon(x_1) S(x_2) = S(x)$.
:::

::: answer chk:hpfm-hopf-monoids
1. In the use of @prop:hpfm-set-comonoid: the comonoid structure is unique, and each morphism is a morphism of comonoids.
2. $\beta(g \otimes h) = g \otimes gh$ and $\beta^{-1}(g \otimes h) = g \otimes g^{-1} h$.
3. $\beta(0 \otimes 0) = 0 \otimes 0$ and $\beta(0 \otimes 1) = 0 \otimes 0$, where 0 is the element of $M$ and not the zero vector.
:::

::: answer chk:hpfm-taft
1. $c(2, 1) = 1 + q$ and $c(3, 1) = 1 + q + q^2$. The first one is 0 for $q = -1$. The second one is 0 exactly if $q$ is a primitive third root of unity, or $q = 1$ in characteristic 3.
2. With $AB = x \otimes xg$ we get $\Delta(x^2) = A^2 + (1 + q) AB + B^2 = 1 \otimes x^2 + (1 + q) \, x \otimes xg + x^2 \otimes g^2$.
3. There $q^2 = 1$ means $(q - 1)^2 = 0$, so $q = 1$. There is no primitive second root of unity.
:::

::: answer chk:hpfm-frobenius
1. It is $x^2, x, 1$, since $\tau(x^i x^j) = 1$ exactly if $i + j = 2$.
2. No. Its kernel is spanned by $x$, and this is an ideal.
3. The solutions are 0 and the homomorphisms $S_3 \to \mathbb{C}^\times$. These are the constant function 1 and the sign.
:::

## Exercises

::: solution exr:hpfm-counit
Apply $\varepsilon \otimes \varepsilon'$ to $\Delta(c)$. We have $\sum \varepsilon(c_1) \varepsilon'(c_2) = \varepsilon\bigl( \sum c_1 \varepsilon'(c_2) \bigr) = \varepsilon(c)$, and in the same way it is $\varepsilon'\bigl( \sum \varepsilon(c_1) c_2 \bigr) = \varepsilon'(c)$. This is the proof that the unit of a monoid is unique, upside down.
:::

::: solution exr:hpfm-ordinal-count
A morphism $m \to n$ is a list of sizes $k_1, \dots, k_n \ge 0$ with the sum $m$. Write it as a row of $m$ dots and $n - 1$ bars, where the bars separate the groups. There are $\binom{m + n - 1}{m}$ such rows. For $m = 4$ and $n = 3$ this is $\binom{6}{4} = 15$.
:::

::: solution exr:hpfm-two-variables
$\Delta(x^2 y) = (x^2 \otimes 1 + 2 x \otimes x + 1 \otimes x^2)(y \otimes 1 + 1 \otimes y)$. This is
$$ x^2 y \otimes 1 + x^2 \otimes y + 2 xy \otimes x + 2 x \otimes xy + y \otimes x^2 + 1 \otimes x^2 y . $$
:::

::: solution exr:hpfm-cocommutative
The symmetry fixes $g \otimes g$, so $\sigma \circ \Delta = \Delta$ on the basis $G$ of $K[G]$. For $f \in K^G$ the function $\sigma(\Delta(f))$ sends $(g, h)$ to $f(hg)$. So $K^G$ is cocommutative exactly if $f(gh) = f(hg)$ for all $f$, $g$ and $h$. Take for $f$ the function that is 1 at $gh$ and 0 elsewhere. Then we get $gh = hg$.
:::

::: solution exr:hpfm-matrix-dual
Let $f_{ij}$ be the dual basis of $e_{ij}$. Then $(f_{ij} * f_{kl})(e_{ab}) = \sum_c f_{ij}(e_{ac}) f_{kl}(e_{cb})$. A term is 1 exactly if $a = i$, $c = j = k$ and $b = l$. So $f_{ij} * f_{kl}$ is $f_{il}$ for $j = k$ and 0 otherwise. This is the rule of the matrices $e_{ij}$. The unit is $\varepsilon = \sum_i f_{ii}$.
:::

::: solution exr:hpfm-maps
1. For $g \in G(C)$ we have $\Delta(f(g)) = (f \otimes f)(g \otimes g) = f(g) \otimes f(g)$ and $\varepsilon(f(g)) = \varepsilon(g) = 1$.
2. A homomorphism $G \to H$ extends to a linear map $K[G] \to K[H]$, and this respects products, units, coproducts and counits on the basis. Conversely, a map of bialgebras sends $G = G(K[G])$ to $G(K[H]) = H$ by part 1 and @prop:hpfm-grouplike, and it respects products. The two constructions are inverse to each other, since $G$ is a basis.
:::

::: solution exr:hpfm-functions
1. The functions $\delta_m \otimes \delta_n$ correspond to a basis of the functions on $M \times M$, so $K^M \otimes K^M$ is the algebra of these functions. Both sides of the coassociative law are $(l, m, n) \mapsto f(lmn)$. The counit laws are $f(1n) = f(n)$ and $f(m1) = f(m)$. Also $\Delta(f f')(m, n) = f(mn) f'(mn)$, so $\Delta$ respects products, and it sends the constant function 1 to 1. The map $\varepsilon$ is the evaluation at 1, a homomorphism.
2. $\Delta(f) = f \otimes f$ says $f(mn) = f(m) f(n)$, and $\varepsilon(f) = 1$ says $f(1) = 1$. So the group-like elements are the homomorphisms from $M$ to $K$ with its multiplication. They are independent in a space of dimension $|M|$ by @prop:hpfm-grouplike.
:::

::: solution exr:hpfm-matrices
In a bialgebra $\varepsilon \colon M_n(K) \to K$ is a homomorphism of algebras with $\varepsilon(1) = 1$. For $i \neq j$ we have $e_{ij}^2 = 0$, so $\varepsilon(e_{ij})^2 = 0$ and $\varepsilon(e_{ij}) = 0$. Then $\varepsilon(e_{ii}) = \varepsilon(e_{ij}) \varepsilon(e_{ji}) = 0$ for each $i$, with some $j \neq i$. So $\varepsilon(1) = \sum_i \varepsilon(e_{ii}) = 0$, a contradiction.
:::

::: solution exr:hpfm-matrix-functions
1. The algebra $A$ is a polynomial algebra, so $\Delta$ and $\varepsilon$ extend to homomorphisms. The laws of a coalgebra hold on the variables by @ex:hpfm-coalgebras, and all maps in them are homomorphisms, so they hold on $A$.
2. In matrices over the commutative ring $A \otimes A$, the matrix $(\Delta(x_{ij}))$ is the product of $(x_{ij} \otimes 1)$ and $(1 \otimes x_{ij})$. The determinant respects products, so $\Delta(\det) = (\det \otimes 1)(1 \otimes \det) = \det \otimes \det$. Also $\varepsilon(\det)$ is the determinant of the identity matrix, which is 1. In a Hopf algebra a group-like element is invertible. But the units of a polynomial ring over a field are the nonzero constants, and $\det$ is not constant.
:::

::: solution exr:hpfm-sl2
Let $D = ad - bc$. By @exr:hpfm-matrix-functions, $\Delta(D) = D \otimes D$ and $\varepsilon(D) = 1$. In $A \otimes A$ the image of $\Delta(D)$ is $1 \otimes 1$. So $\Delta$ and $\varepsilon$ are defined on the quotient $A$, and the axioms hold there.

The antipode comes from the inverse matrix: $S(a) = d$, $S(b) = -b$, $S(c) = -c$, $S(d) = a$. This respects $ad - bc = 1$, and $A$ is commutative, so $S$ extends to a homomorphism that also reverses products. By @lem:hpfm-generators we check the generators. For $a$ we have $\Delta(a) = a \otimes a + b \otimes c$, and $S(a) a + S(b) c = da - bc = 1 = \varepsilon(a)$. For $b$ we have $\Delta(b) = a \otimes b + b \otimes d$, and $S(a) b + S(b) d = db - bd = 0$. The generators $c$ and $d$ and the other side are the entries of the same two matrix products.
:::

::: solution exr:hpfm-dimension-two
Let $\ker \varepsilon = \mathbb{C} x$. This is an ideal, so $x^2 = cx$. After a change of $x$ we have $x^2 = 0$ or $x^2 = x$. The algebra has the basis $1, x$ and is commutative. By the counit laws $\Delta(x) - x \otimes 1 - 1 \otimes x$ is killed by $\varepsilon \otimes 1$ and by $1 \otimes \varepsilon$. So it is $t \, x \otimes x$ for some number $t$.

If $x^2 = 0$, then $0 = \Delta(x)^2 = 2 \, x \otimes x$, a contradiction. So $x^2 = x$, and $\Delta(x)^2 = x \otimes 1 + 1 \otimes x + (t^2 + 4t + 2) \, x \otimes x$. This must be $\Delta(x)$, so $t^2 + 3t + 2 = 0$ and $t \in \{-1, -2\}$.

For $t = -1$ the element $e = 1 - x$ satisfies $\Delta(e) = e \otimes e$ and $\varepsilon(e) = 1$. So it is group-like and hence invertible. But $e^2 = e$ gives $e = 1$, a contradiction. For $t = -2$ the element $g = 1 - 2x$ is group-like with $g^2 = 1$, and $1, g$ is a basis. So $H = \mathbb{C}[\mathbb{Z}/2]$.
:::

::: solution exr:hpfm-lean
A left inverse and a right inverse are equal by `left_inv_eq_right_inv`. Then we apply both maps to $x \otimes y$.

```lean
import Mathlib.RingTheory.HopfAlgebra.Convolution

open HopfAlgebra LinearMap TensorProduct WithConv

example {K H : Type*} [Field K] [Ring H] [HopfAlgebra K H]
    (hL : toConv (antipode K ∘ₗ mul' K H) * toConv (mul' K H) = 1)
    (hR : toConv (mul' K H) * toConv (mul' K H ∘ₗ
      map (antipode K) (antipode K) ∘ₗ (TensorProduct.comm K H H).toLinearMap) = 1)
    (x y : H) : antipode K (x * y) = antipode K y * antipode K x := by
  have h := left_inv_eq_right_inv hL hR
  have hxy := congrArg (fun f => f.ofConv (x ⊗ₜ[K] y)) h
  simpa using hxy
```

Mathlib has the result without the two assumptions, as `HopfAlgebra.antipode_mul_antidistrib`.
:::

::: solution exr:hpfm-grouplike-taft
Give $x^i g^j$ the degree $i$, and $x^i g^j \otimes x^k g^l$ the degree $i + k$. The product respects degrees, and $\Delta(g)$ and $\Delta(x)$ have the degrees 0 and 1. So $\Delta$ sends an element of degree $i$ to one of degree $i$. Let $u$ be group-like, and let $N$ be the largest degree that occurs in $u$. Then $\Delta(u)$ has only degrees up to $N$. But $u \otimes u$ has a part of degree $2N$ that is not 0, namely the tensor square of the part of $u$ of degree $N$. So $2N \le N$ and $N = 0$. Hence $u$ is in the span of the powers of $g$. This span is the coalgebra $K[\mathbb{Z}/n]$, and by @prop:hpfm-grouplike its group-like elements are the powers of $g$.
:::

::: solution exr:hpfm-frobenius-unique
Since $\Delta(a) = a \Delta(1)$, it is enough to find $c = \Delta(1)$. Let $e_1, \dots, e_n$ be a basis of $A$ and write $c = \sum_i e_i \otimes w_i$. From $\Delta(a) = c a$ and the counit law we get $a = \sum_i e_i \tau(w_i a)$ for all $a$. So $\tau(w_i a)$ is the coefficient of $e_i$ in $a$. The form $(x, y) \mapsto \tau(xy)$ is nondegenerate, so this determines each $w_i$.
:::

::: solution exr:hpfm-sub-bialgebra
The coalgebra laws hold on $B$, and $1 \in B$, so $B$ is a bialgebra. The map $\beta$ of $B$ is the restriction of the map $\beta$ of $H$ to $B \otimes B$. It is injective by @thm:hpfm-shear, and $B \otimes B$ has finite dimension, so it is bijective. By the theorem $B$ has an antipode $S_B$. In the monoid $\operatorname{Hom}(B, H)$ both $S_B$ and the restriction of $S$ are inverses of the inclusion, so they are equal and $S(B) \subseteq B$.

For $H = K[G]$ let $M$ be a finite submonoid of $G$ and $B = K[M]$. The result says that $M$ is a subgroup.
:::

::: hint exr:hpfm-commutative-pictures
Draw the element $S * (S \circ S)$ of $\operatorname{Hom}(H, H)$: a coproduct, one box on the left strand, two boxes on the right strand, and a product. First show that $\mu \circ (S \otimes S) = S \circ \mu$. This is part 2 of @thm:hpfm-antipode, where the pictures have a crossing, and $\mu \circ \sigma = \mu$ removes it. Now pull one box $S$ from each strand down through the product. The antipode axiom is left above it. For the dual result turn each picture upside down.
:::
